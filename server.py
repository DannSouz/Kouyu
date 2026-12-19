import base64
import hashlib
import html
import json
import mimetypes
import os
import re
import sqlite3
import sys
import threading
import time
import urllib.parse
import urllib.request
import uuid
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from hsk1_data import HSK1_EXAMS, HSK1_GRAMMAR, HSK1_VOCAB
from pinyin_engine import CHAR_PINYIN, hanzi_to_pinyin, is_cjk

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
MEDIA_DIR = DATA_DIR / "media"
TTS_CACHE_DIR = DATA_DIR / "tts_cache"
DB_PATH = DATA_DIR / "typechi_local.db"

DATA_DIR.mkdir(parents=True, exist_ok=True)
MEDIA_DIR.mkdir(parents=True, exist_ok=True)
TTS_CACHE_DIR.mkdir(parents=True, exist_ok=True)

PORT = int(os.environ.get("TYPECHI_PORT", "8766"))
AUTO_SHUTDOWN = (
    os.environ.get("TYPECHI_AUTO_SHUTDOWN", "0") == "1"
    or "--auto-shutdown" in sys.argv
)

_CLIENT_LOCK = threading.Lock()
_ACTIVE_CLIENTS: dict[str, float] = {}
_CLIENT_SEEN = False
_LAST_CLOSE_AT: float | None = None
_SERVER_STARTED_AT = time.monotonic()


# ---------------------------------------------------------------------------
# Database Setup & Seed Data
# ---------------------------------------------------------------------------

def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    conn = get_db()
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS videos (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            source_type TEXT NOT NULL DEFAULT 'youtube',
            youtube_id TEXT,
            media_path TEXT,
            thumbnail_url TEXT,
            author TEXT DEFAULT 'TypeChi Studio',
            level TEXT NOT NULL DEFAULT 'Do Zero',
            category TEXT NOT NULL DEFAULT 'Trilha Do Zero',
            duration INTEGER DEFAULT 0,
            views INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS subtitles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            idx INTEGER NOT NULL,
            start_ms INTEGER NOT NULL,
            end_ms INTEGER NOT NULL,
            text TEXT NOT NULL,
            pinyin TEXT DEFAULT '',
            translation_pt TEXT DEFAULT '',
            FOREIGN KEY (video_id) REFERENCES videos(id) ON DELETE CASCADE
        );
        CREATE INDEX IF NOT EXISTS idx_subtitles_video ON subtitles(video_id, idx);

        CREATE TABLE IF NOT EXISTS progress (
            video_id TEXT NOT NULL,
            subtitle_idx INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 1,
            mistakes INTEGER NOT NULL DEFAULT 0,
            mode TEXT NOT NULL DEFAULT 'common',
            updated_at TEXT NOT NULL,
            PRIMARY KEY (video_id, subtitle_idx),
            FOREIGN KEY (video_id) REFERENCES videos(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS notebook_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            subtitle_idx INTEGER NOT NULL,
            user_text TEXT NOT NULL DEFAULT '',
            has_errors INTEGER NOT NULL DEFAULT 0,
            highlights_json TEXT NOT NULL DEFAULT '[]',
            note TEXT NOT NULL DEFAULT '',
            replays INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL,
            UNIQUE (video_id, subtitle_idx),
            FOREIGN KEY (video_id) REFERENCES videos(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS wordbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL UNIQUE,
            pinyin TEXT NOT NULL DEFAULT '',
            translation TEXT NOT NULL DEFAULT '',
            context_sentence TEXT NOT NULL DEFAULT '',
            video_id TEXT,
            mastery INTEGER NOT NULL DEFAULT 0,
            next_review_at TEXT NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS daily_stats (
            date_str TEXT PRIMARY KEY,
            sentences INTEGER NOT NULL DEFAULT 0,
            words_caught INTEGER NOT NULL DEFAULT 0,
            no_mistakes INTEGER NOT NULL DEFAULT 0
        );
        """
    )
    conn.commit()
    seed_initial_videos(conn)
    conn.close()


# Verified beginner Mandarin YouTube videos with Simplified Chinese captions
SEED_VIDEOS = [
    {
        "id": "yt-QsIZAfU4ysw",
        "title": "Slow Chinese Vlog for Absolute Beginners (Apenas HSK 1)",
        "source_type": "youtube",
        "youtube_id": "QsIZAfU4ysw",
        "thumbnail_url": "https://i.ytimg.com/vi/QsIZAfU4ysw/hqdefault.jpg",
        "author": "jiayouchinese · YouTube",
        "level": "HSK 1",
        "category": "Vídeos Lentos",
        "duration": 637,
    },
    {
        "id": "yt-Yyi60H6Cqvc",
        "title": "Peppa Pig em Mandarim — Aniversário do George (Legenda ZH)",
        "source_type": "youtube",
        "youtube_id": "Yyi60H6Cqvc",
        "thumbnail_url": "https://i.ytimg.com/vi/Yyi60H6Cqvc/hqdefault.jpg",
        "author": "TryTryChinese · Desenho",
        "level": "HSK 1",
        "category": "Desenhos & Histórias",
        "duration": 285,
    },
    {
        "id": "yt-jf3sp-UVHDU",
        "title": "História Lenta (HSK 1–2): Xiaoyu Vai ao Mercado",
        "source_type": "youtube",
        "youtube_id": "jf3sp-UVHDU",
        "thumbnail_url": "https://i.ytimg.com/vi/jf3sp-UVHDU/hqdefault.jpg",
        "author": "Storytime in Chinese",
        "level": "HSK 1-2",
        "category": "Desenhos & Histórias",
        "duration": 280,
    },
    {
        "id": "yt-uyDVYs-0wLI",
        "title": "História Lenta (HSK 1–2): Xiaoyu Lava Roupas",
        "source_type": "youtube",
        "youtube_id": "uyDVYs-0wLI",
        "thumbnail_url": "https://i.ytimg.com/vi/uyDVYs-0wLI/hqdefault.jpg",
        "author": "Storytime in Chinese",
        "level": "HSK 1-2",
        "category": "Desenhos & Histórias",
        "duration": 236,
    },
    {
        "id": "yt-ZAUkRrl0Pdk",
        "title": "História Lenta (HSK 1–2): Xiaoyu Fica Resfriada",
        "source_type": "youtube",
        "youtube_id": "ZAUkRrl0Pdk",
        "thumbnail_url": "https://i.ytimg.com/vi/ZAUkRrl0Pdk/hqdefault.jpg",
        "author": "Storytime in Chinese",
        "level": "HSK 1-2",
        "category": "Desenhos & Histórias",
        "duration": 322,
    },
    {
        "id": "yt-MYQrQvbR8Vk",
        "title": "我的一天 · Minha Rotina Diária (HSK 1–2 Podcast)",
        "source_type": "youtube",
        "youtube_id": "MYQrQvbR8Vk",
        "thumbnail_url": "https://i.ytimg.com/vi/MYQrQvbR8Vk/hqdefault.jpg",
        "author": "Chinese Daily Podcast",
        "level": "HSK 1-2",
        "category": "Vídeos Lentos",
        "duration": 547,
    },
]

# Structured HSK 1 guided track (short, speakable phrases ideal for Shadowing from zero)
OFFLINE_TTS_LESSONS = [
    {
        "id": "hsk1-01-tones",
        "title": "HSK 1 · Lição 01 — Os 4 Tons do Mandarim (mā má mǎ mà)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 45,
        "lines": [
            ("妈", "mā", "Mãe — 1º tom: alto e reto (como segurar uma nota musical)"),
            ("麻", "má", "Cânhamo / formigando — 2º tom: subindo (como perguntar 'oi?')"),
            ("马", "mǎ", "Cavalo — 3º tom: desce grave e sobe levemente"),
            ("骂", "mà", "Brigar / xingar — 4º tom: cai firme e rápido"),
            ("妈妈好。", "mā ma hǎo .", "Olá, mamãe! (segundo 'ma' é neutro, bem curtinho)"),
            ("好不好？", "hǎo bù hǎo ?", "Tudo bem? / Pode ser?"),
            ("谢谢。", "xiè xie .", "Obrigado(a). (4º tom + neutro)"),
            ("不客气。", "bù kè qi .", "De nada!"),
        ],
    },
    {
        "id": "hsk1-02-greetings",
        "title": "HSK 1 · Lição 02 — Saudações Essenciais (你好 · 再见)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 50,
        "lines": [
            ("你好！", "nǐ hǎo !", "Olá! (literalmente: 'você bem')"),
            ("您好！", "nín hǎo !", "Olá! (forma respeitosa/formal)"),
            ("早上好！", "zǎo shang hǎo !", "Bom dia!"),
            ("晚上好！", "wǎn shang hǎo !", "Boa noite! (ao cumprimentar)"),
            ("晚安！", "wǎn ān !", "Boa noite! (ao ir dormir)"),
            ("你好吗？", "nǐ hǎo ma ?", "Tudo bem com você?"),
            ("我很好。", "wǒ hěn hǎo .", "Eu estou muito bem."),
            ("对不起。", "duì bu qǐ .", "Desculpe / Sinto muito."),
            ("没关系。", "méi guān xi .", "Sem problemas / Tudo bem."),
            ("再见！", "zài jiàn !", "Tchau! Até logo!"),
        ],
    },
    {
        "id": "hsk1-03-intro",
        "title": "HSK 1 · Lição 03 — Apresentação Pessoal (我叫… · 我是…)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 55,
        "lines": [
            ("你叫什么名字？", "nǐ jiào shén me míng zi ?", "Qual é o seu nome?"),
            ("我叫安娜。", "wǒ jiào ān nà .", "Meu nome é Anna."),
            ("很高兴认识你。", "hěn gāo xìng rèn shi nǐ .", "Muito prazer em conhecer você."),
            ("你是哪国人？", "nǐ shì nǎ guó rén ?", "De que país você é?"),
            ("我是巴西人。", "wǒ shì bā xī rén .", "Eu sou brasileiro(a)."),
            ("我不是中国人。", "wǒ bù shì zhōng guó rén .", "Eu não sou chinês(a)."),
            ("我在学汉语。", "wǒ zài xué hàn yǔ .", "Estou estudando mandarim."),
            ("我会说一点中文。", "wǒ huì shuō yī diǎn zhōng wén .", "Eu sei falar um pouquinho de chinês."),
            ("请说慢一点。", "qǐng shuō màn yī diǎn .", "Por favor, fale um pouco mais devagar."),
        ],
    },
    {
        "id": "hsk1-04-numbers",
        "title": "HSK 1 · Lição 04 — Números, Quantidades e Idade (一到十)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 50,
        "lines": [
            ("一，二，三。", "yī , èr , sān .", "Um, dois, três."),
            ("四，五，六。", "sì , wǔ , liù .", "Quatro, cinco, seis."),
            ("七，八，九，十。", "qī , bā , jiǔ , shí .", "Sete, oito, nove, dez."),
            ("一个人。", "yī gè rén .", "Uma pessoa."),
            ("两杯水。", "liǎng bēi shuǐ .", "Dois copos de água (liǎng = dois para quantidades)."),
            ("三个苹果。", "sān gè píng guǒ .", "Três maçãs."),
            ("你几岁？", "nǐ jǐ suì ?", "Quantos anos você tem? (para crianças)"),
            ("你多大？", "nǐ duō dà ?", "Quantos anos você tem? (para adultos)"),
            ("我二十岁。", "wǒ èr shí suì .", "Eu tenho vinte anos."),
        ],
    },
    {
        "id": "hsk1-05-family",
        "title": "HSK 1 · Lição 05 — Família e Pessoas (爸爸 · 妈妈 · 朋友)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 50,
        "lines": [
            ("这是我爸爸。", "zhè shì wǒ bà ba .", "Este é o meu pai."),
            ("这是我妈妈。", "zhè shì wǒ mā ma .", "Esta é a minha mãe."),
            ("他是我哥哥。", "tā shì wǒ gē ge .", "Ele é o meu irmão mais velho."),
            ("她是我妹妹。", "tā shì wǒ mèi mei .", "Ela é a minha irmã mais nova."),
            ("你家有几口人？", "nǐ jiā yǒu jǐ kǒu rén ?", "Quantas pessoas há na sua família?"),
            ("我家有四口人。", "wǒ jiā yǒu sì kǒu rén .", "Minha família tem quatro pessoas."),
            ("她是我的好朋友。", "tā shì wǒ de hǎo péng you .", "Ela é minha boa amiga."),
            ("他是我的老师。", "tā shì wǒ de lǎo shī .", "Ele é o meu professor."),
            ("我爱我的家人。", "wǒ ài wǒ de jiā rén .", "Eu amo a minha família."),
        ],
    },
    {
        "id": "hsk1-06-time",
        "title": "HSK 1 · Lição 06 — Dias, Meses e Horas (今天 · 几点)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Trilha HSK 1",
        "duration": 50,
        "lines": [
            ("今天星期几？", "jīn tiān xīng qī jǐ ?", "Que dia da semana é hoje?"),
            ("今天星期一。", "jīn tiān xīng qī yī .", "Hoje é segunda-feira."),
            ("明天见！", "míng tiān jiàn !", "Até amanhã!"),
            ("现在几点？", "xiàn zài jǐ diǎn ?", "Que horas são agora?"),
            ("现在八点。", "xiàn zài bā diǎn .", "Agora são oito horas."),
            ("现在九点半。", "xiàn zài jiǔ diǎn bàn .", "Agora são nove e meia."),
            ("我七点起床。", "wǒ qī diǎn qǐ chuáng .", "Eu acordo às sete."),
            ("我十一点睡觉。", "wǒ shí yī diǎn shuì jiào .", "Eu vou dormir às onze."),
        ],
    },
    {
        "id": "hsk1-07-cafe",
        "title": "HSK 1 · Lição 07 — Pedindo Café, Chá e Água (我要一杯…)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Comida & Café",
        "duration": 50,
        "lines": [
            ("你想喝什么？", "nǐ xiǎng hē shén me ?", "O que você quer beber?"),
            ("我想喝水。", "wǒ xiǎng hē shuǐ .", "Eu quero beber água."),
            ("我要一杯茶。", "wǒ yào yī bēi chá .", "Eu quero uma xícara de chá."),
            ("我要一杯冰咖啡。", "wǒ yào yī bēi bīng kā fēi .", "Eu quero um café gelado."),
            ("你喜欢喝茶吗？", "nǐ xǐ huan hē chá ma ?", "Você gosta de beber chá?"),
            ("我喜欢喝绿茶。", "wǒ xǐ huan hē lǜ chá .", "Eu gosto de beber chá verde."),
            ("请给我一杯热水。", "qǐng gěi wǒ yī bēi rè shuǐ .", "Por favor, me dê um copo de água quente."),
            ("谢谢你！", "xiè xie nǐ !", "Obrigado(a)!"),
        ],
    },
    {
        "id": "hsk1-08-food",
        "title": "HSK 1 · Lição 08 — Comida e Restaurante (吃米饭 · 很好吃)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Comida & Café",
        "duration": 50,
        "lines": [
            ("你想吃什么？", "nǐ xiǎng chī shén me ?", "O que você quer comer?"),
            ("我想吃米饭。", "wǒ xiǎng chī mǐ fàn .", "Eu quero comer arroz."),
            ("我喜欢吃中国菜。", "wǒ xǐ huan chī zhōng guó cài .", "Eu gosto de comer comida chinesa."),
            ("我们吃饺子吧。", "wǒ men chī jiǎo zi ba .", "Vamos comer guioza (jiaozi)!"),
            ("请给我菜单。", "qǐng gěi wǒ cài dān .", "Por favor, me dê o cardápio."),
            ("这个很好吃！", "zhè gè hěn hǎo chī !", "Isto está muito gostoso!"),
            ("太好吃了！", "tài hǎo chī le !", "Está delicioso demais!"),
            ("买单，谢谢。", "mǎi dān , xiè xie .", "A conta, por favor."),
        ],
    },
    {
        "id": "hsk1-09-shopping",
        "title": "HSK 1 · Lição 09 — Compras e Preços (多少钱 · 太贵了)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Dia a Dia",
        "duration": 50,
        "lines": [
            ("这个多少钱？", "zhè gè duō shǎo qián ?", "Quanto custa isto?"),
            ("这个五十块。", "zhè gè wǔ shí kuài .", "Isto custa cinquenta yuans."),
            ("太贵了！", "tài guì le !", "Está caro demais!"),
            ("可以便宜一点吗？", "kě yǐ pián yi yī diǎn ma ?", "Pode fazer um pouco mais barato?"),
            ("好的，四十块。", "hǎo de , sì shí kuài .", "Tudo bem, quarenta yuans."),
            ("我很喜欢这个。", "wǒ hěn xǐ huan zhè gè .", "Eu gosto muito deste."),
            ("很漂亮！", "hěn piào liang !", "Muito bonito!"),
            ("我买这个。", "wǒ mǎi zhè gè .", "Eu vou comprar este."),
        ],
    },
    {
        "id": "hsk1-10-places",
        "title": "HSK 1 · Lição 10 — Lugares e Direções (在哪儿 · 去哪儿)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Viagem",
        "duration": 50,
        "lines": [
            ("你在哪儿？", "nǐ zài nǎr ?", "Onde você está?"),
            ("我在家。", "wǒ zài jiā .", "Eu estou em casa."),
            ("你去哪儿？", "nǐ qù nǎr ?", "Aonde você vai?"),
            ("我去学校。", "wǒ qù xué xiào .", "Eu vou para a escola."),
            ("请问，洗手间在哪儿？", "qǐng wèn , xǐ shǒu jiān zài nǎr ?", "Com licença, onde fica o banheiro?"),
            ("在前面。", "zài qián miàn .", "Fica ali na frente."),
            ("在后面。", "zài hòu miàn .", "Fica atrás."),
            ("我想去北京。", "wǒ xiǎng qù běi jīng .", "Eu quero ir para Pequim."),
        ],
    },
    {
        "id": "hsk1-11-weather",
        "title": "HSK 1 · Lição 11 — Clima e Sensações (今天天气很好)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Dia a Dia",
        "duration": 50,
        "lines": [
            ("今天天气怎么样？", "jīn tiān tiān qì zěn me yàng ?", "Como está o tempo hoje?"),
            ("今天天气很好。", "jīn tiān tiān qì hěn hǎo .", "Hoje o tempo está muito bom."),
            ("今天很热。", "jīn tiān hěn rè .", "Hoje está muito quente."),
            ("今天很冷。", "jīn tiān hěn lěng .", "Hoje está muito frio."),
            ("下雨了。", "xià yǔ le .", "Está chovendo / Começou a chover."),
            ("我很高兴！", "wǒ hěn gāo xìng !", "Eu estou muito feliz!"),
            ("我有点累。", "wǒ yǒu diǎn lèi .", "Estou um pouco cansado(a)."),
            ("太棒了！", "tài bàng le !", "Incrível! / Muito bom!"),
        ],
    },
    {
        "id": "hsk1-12-hobbies",
        "title": "HSK 1 · Lição 12 — Atividades e Hobbies (看书 · 听音乐)",
        "author": "Kouyu · Trilha HSK 1",
        "level": "HSK 1",
        "category": "Dia a Dia",
        "duration": 50,
        "lines": [
            ("你喜欢做什么？", "nǐ xǐ huan zuò shén me ?", "O que você gosta de fazer?"),
            ("我喜欢看书。", "wǒ xǐ huan kàn shū .", "Eu gosto de ler livros."),
            ("我喜欢听音乐。", "wǒ xǐ huan tīng yīn yuè .", "Eu gosto de ouvir música."),
            ("我喜欢看电影。", "wǒ xǐ huan kàn diàn yǐng .", "Eu gosto de assistir filmes."),
            ("你在做什么？", "nǐ zài zuò shén me ?", "O que você está fazendo?"),
            ("我在学习中文。", "wǒ zài xué xí zhōng wén .", "Estou estudando chinês."),
            ("我们一起去吧！", "wǒ men yī qǐ qù ba !", "Vamos juntos!"),
            ("没问题！", "méi wèn tí !", "Sem problema!"),
        ],
    },
]


def seed_initial_videos(conn: sqlite3.Connection) -> None:
    base_time = datetime.now()
    # Seed offline guided lessons first (so newest-first shows Trilha Do Zero cleanly on top!)
    total_lessons = len(OFFLINE_TTS_LESSONS)
    for order_idx, lesson in enumerate(OFFLINE_TTS_LESSONS):
        exists = conn.execute("SELECT 1 FROM videos WHERE id = ?", (lesson["id"],)).fetchone()
        if exists:
            continue
        # Give Aula 01 the newest timestamp so "Recentes" lists Aula 01 -> Aula 10 in order!
        ts = (base_time + timedelta(seconds=(total_lessons - order_idx) * 10)).isoformat()
        conn.execute(
            """
            INSERT OR IGNORE INTO videos
            (id, title, source_type, youtube_id, thumbnail_url, author, level, category, duration, views, created_at)
            VALUES (?, ?, 'tts', NULL, '', ?, ?, ?, ?, 0, ?)
            """,
            (
                lesson["id"],
                lesson["title"],
                lesson["author"],
                lesson["level"],
                lesson["category"],
                lesson["duration"],
                ts,
            ),
        )
        for idx, (zh_text, py_text, pt_text) in enumerate(lesson["lines"]):
            conn.execute(
                """
                INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (lesson["id"], idx, idx * 5000, (idx + 1) * 5000, zh_text, py_text, pt_text),
            )

    for order_idx, v in enumerate(SEED_VIDEOS):
        ts = (base_time - timedelta(seconds=(order_idx + 1) * 10)).isoformat()
        conn.execute(
            """
            INSERT OR IGNORE INTO videos
            (id, title, source_type, youtube_id, thumbnail_url, author, level, category, duration, views, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                v["id"],
                v["title"],
                v["source_type"],
                v["youtube_id"],
                v["thumbnail_url"],
                v["author"],
                v["level"],
                v["category"],
                v["duration"],
                0,
                ts,
            ),
        )
    conn.commit()


# ---------------------------------------------------------------------------
# YouTube Innertube Caption & Metadata Extraction (Chinese-first)
# ---------------------------------------------------------------------------

def extract_youtube_id(url_or_id: str) -> str:
    text = url_or_id.strip()
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", text):
        return text
    patterns = [
        r"(?:v=|/v/|youtu\.be/|/embed/|/shorts/)([A-Za-z0-9_-]{11})",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            return m.group(1)
    raise ValueError("URL ou ID do YouTube inválido.")


def clean_caption_text(raw: str) -> str:
    txt = html.unescape(raw)
    txt = txt.replace("\n", " ").replace("\r", " ")
    txt = re.sub(r"\[[^\]]*\]", "", txt)
    txt = re.sub(r"\([^)]*\)", "", txt)
    txt = re.sub(r"（[^）]*）", "", txt)
    txt = txt.replace("♪", "").replace("♫", "")
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt


def fetch_youtube_info_and_captions(video_id: str) -> dict:
    payload = json.dumps(
        {
            "context": {
                "client": {
                    "clientName": "ANDROID",
                    "clientVersion": "20.10.38",
                    "hl": "zh-CN",
                }
            },
            "videoId": video_id,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://www.youtube.com/youtubei/v1/player?prettyPrint=false",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "com.google.android.youtube/20.10.38",
        },
    )
    with urllib.request.urlopen(req, timeout=12) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    vd = data.get("videoDetails", {})
    title = vd.get("title") or f"YouTube Video ({video_id})"
    author = vd.get("author") or "YouTube"
    duration = int(vd.get("lengthSeconds") or 0)
    thumbnail = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"

    tracks = (
        data.get("captions", {})
        .get("playerCaptionsTracklistRenderer", {})
        .get("captionTracks", [])
    )

    # Prefer manual Simplified Chinese (zh-Hans / zh-CN / zh), then Traditional, then ASR Chinese
    zh_tracks = [t for t in tracks if t.get("languageCode", "").lower().startswith("zh")]

    def track_rank(t: dict) -> tuple[int, int]:
        is_asr = 1 if t.get("kind") == "asr" else 0
        code = (t.get("languageCode") or "").lower()
        if code in ("zh-hans", "zh-cn"):
            lang_prio = 0
        elif code in ("zh", "zh-sg"):
            lang_prio = 1
        elif code in ("zh-hant", "zh-tw", "zh-hk"):
            lang_prio = 2
        else:
            lang_prio = 3
        return (is_asr, lang_prio)

    zh_tracks.sort(key=track_rank)

    subtitles = []
    if zh_tracks:
        cap_url = zh_tracks[0]["baseUrl"]
        cap_req = urllib.request.Request(
            cap_url, headers={"User-Agent": "com.google.android.youtube/20.10.38"}
        )
        with urllib.request.urlopen(cap_req, timeout=12) as cap_resp:
            cap_xml = cap_resp.read().decode("utf-8", errors="ignore")
        subtitles = parse_youtube_xml_captions(cap_xml)

    return {
        "youtube_id": video_id,
        "title": title,
        "author": author,
        "duration": duration,
        "thumbnail_url": thumbnail,
        "subtitles": subtitles,
    }


def _cjk_or_word_len(text: str) -> int:
    cjk_cnt = sum(1 for ch in text if is_cjk(ch))
    if cjk_cnt > 0:
        return cjk_cnt
    return len(text.split())


def parse_youtube_xml_captions(xml_text: str) -> list[dict]:
    root = ET.fromstring(xml_text)
    raw_items = []
    p_nodes = list(root.iter("p"))
    if p_nodes:
        for node in p_nodes:
            t_ms = int(node.attrib.get("t", "0"))
            d_ms = int(node.attrib.get("d", "2500"))
            txt = clean_caption_text("".join(node.itertext()))
            if not txt:
                continue
            raw_items.append({"start_ms": t_ms, "end_ms": t_ms + max(d_ms, 900), "text": txt})
    else:
        for node in root.iter("text"):
            start_s = float(node.attrib.get("start", "0"))
            dur_s = float(node.attrib.get("dur", "2.5"))
            txt = clean_caption_text("".join(node.itertext()))
            if not txt:
                continue
            start_ms = int(start_s * 1000)
            end_ms = int((start_s + max(dur_s, 0.9)) * 1000)
            raw_items.append({"start_ms": start_ms, "end_ms": end_ms, "text": txt})

    merged = []
    for item in raw_items:
        if not merged:
            merged.append(item)
            continue
        prev = merged[-1]
        gap = item["start_ms"] - prev["end_ms"]
        prev_len = _cjk_or_word_len(prev["text"])
        curr_len = _cjk_or_word_len(item["text"])
        ends_sentence = bool(re.search(r"[。！？.!?\"'」』]$", prev["text"]))
        if (
            not ends_sentence
            and gap < 650
            and prev_len < 8
            and (prev_len + curr_len) <= 18
            and (item["end_ms"] - prev["start_ms"]) <= 7500
        ):
            sep = "" if (any(is_cjk(c) for c in prev["text"]) and any(is_cjk(c) for c in item["text"])) else " "
            prev["text"] = f"{prev['text']}{sep}{item['text']}"
            prev["end_ms"] = max(prev["end_ms"], item["end_ms"])
        else:
            if prev["end_ms"] > item["start_ms"] and item["start_ms"] > prev["start_ms"] + 400:
                prev["end_ms"] = item["start_ms"]
            merged.append(item)

    result = []
    for i, m in enumerate(merged):
        # Fast local pinyin conversion (online enrichment runs lazily if needed)
        py = hanzi_to_pinyin(m["text"], allow_online=False)
        result.append(
            {
                "idx": i,
                "start_ms": m["start_ms"],
                "end_ms": max(m["end_ms"], m["start_ms"] + 900),
                "text": m["text"],
                "pinyin": py,
            }
        )
    return result


# ---------------------------------------------------------------------------
# SRT / VTT Parser
# ---------------------------------------------------------------------------

def parse_timestamp_to_ms(ts: str) -> int:
    ts = ts.strip().replace(",", ".")
    parts = ts.split(":")
    if len(parts) == 2:
        h = 0
        m, s = parts
    elif len(parts) == 3:
        h, m, s = parts
    else:
        return 0
    sec_parts = s.split(".")
    sec = int(sec_parts[0])
    ms = int(sec_parts[1].ljust(3, "0")[:3]) if len(sec_parts) > 1 else 0
    return ((int(h) * 3600) + (int(m) * 60) + sec) * 1000 + ms


def parse_srt_or_vtt(content: str) -> list[dict]:
    content = content.replace("\r\n", "\n").replace("\r", "\n")
    blocks = re.split(r"\n\s*\n", content.strip())
    items = []
    time_re = re.compile(
        r"(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{1,3})\s*-->\s*(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{1,3})"
    )
    for block in blocks:
        lines = [ln.strip() for ln in block.split("\n") if ln.strip()]
        if not lines:
            continue
        time_line_idx = None
        m = None
        for i, ln in enumerate(lines):
            m = time_re.search(ln)
            if m:
                time_line_idx = i
                break
        if time_line_idx is None or m is None:
            continue
        start_ms = parse_timestamp_to_ms(m.group(1))
        end_ms = parse_timestamp_to_ms(m.group(2))
        text_lines = lines[time_line_idx + 1 :]
        txt = clean_caption_text(re.sub(r"<[^>]+>", "", " ".join(text_lines)))
        if txt:
            items.append(
                {
                    "idx": len(items),
                    "start_ms": start_ms,
                    "end_ms": max(end_ms, start_ms + 900),
                    "text": txt,
                    "pinyin": hanzi_to_pinyin(txt, allow_online=False),
                }
            )
    return items


# ---------------------------------------------------------------------------
# Translation Helper (Mandarin -> PT-BR)
# ---------------------------------------------------------------------------

def translate_text(text: str, target_lang: str = "pt") -> str:
    text = text.strip()
    if not text:
        return ""
    q = urllib.parse.quote(text)
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=zh-CN&tl={urllib.parse.quote(target_lang)}&dt=t&q={q}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return "".join(seg[0] for seg in data[0] if seg and seg[0]).strip()


# ---------------------------------------------------------------------------
# HTTP Request Handler
# ---------------------------------------------------------------------------

class TypeChiHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args) -> None:
        if not sys.stdout:
            return
        try:
            sys.stdout.write(
                f"[{datetime.now().strftime('%H:%M:%S')}] {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}\n"
            )
            sys.stdout.flush()
        except Exception:
            pass

    def send_json(self, data, status: int = 200) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def serve_file(self, file_path: Path) -> None:
        if not file_path.exists() or not file_path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return
        mime, _ = mimetypes.guess_type(str(file_path))
        if not mime:
            mime = "application/octet-stream"
        file_size = file_path.stat().st_size
        range_header = self.headers.get("Range")

        if range_header:
            m = re.match(r"bytes=(\d+)-(\d*)", range_header)
            if m:
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else file_size - 1
                end = min(end, file_size - 1)
                if start <= end < file_size:
                    length = end - start + 1
                    self.send_response(HTTPStatus.PARTIAL_CONTENT)
                    self.send_header("Content-Type", mime)
                    self.send_header("Content-Range", f"bytes {start}-{end}/{file_size}")
                    self.send_header("Accept-Ranges", "bytes")
                    self.send_header("Content-Length", str(length))
                    self.end_headers()
                    with open(file_path, "rb") as f:
                        f.seek(start)
                        remaining = length
                        while remaining > 0:
                            chunk = f.read(min(65536, remaining))
                            if not chunk:
                                break
                            self.wfile.write(chunk)
                            remaining -= len(chunk)
                    return

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", mime)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(file_size))
        if file_path.suffix in {".html", ".js", ".css"}:
            self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                self.wfile.write(chunk)

    # ---------------- GET ----------------
    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/" or path == "/index.html":
            self.serve_file(STATIC_DIR / "index.html")
            return
        if path.startswith("/static/"):
            rel = path[len("/static/"):].lstrip("/")
            target = (STATIC_DIR / rel).resolve()
            if str(target).startswith(str(STATIC_DIR.resolve())):
                self.serve_file(target)
                return
            self.send_error(HTTPStatus.FORBIDDEN)
            return
        if path.startswith("/media/"):
            rel = path[len("/media/"):].lstrip("/")
            target = (MEDIA_DIR / rel).resolve()
            if str(target).startswith(str(MEDIA_DIR.resolve())):
                self.serve_file(target)
                return
            self.send_error(HTTPStatus.FORBIDDEN)
            return

        if path == "/api/videos":
            self.handle_list_videos()
            return
        if path.startswith("/api/videos/"):
            vid = urllib.parse.unquote(path[len("/api/videos/"):])
            self.handle_get_video(vid)
            return
        if path == "/api/stats/today":
            self.handle_stats_today()
            return
        if path == "/api/notebooks":
            self.handle_list_notebooks()
            return
        if path == "/api/wordbook":
            self.handle_list_wordbook()
            return
        if path == "/api/hsk1/data":
            self.send_json(
                {
                    "vocab": HSK1_VOCAB,
                    "grammar": HSK1_GRAMMAR,
                    "exams": HSK1_EXAMS,
                }
            )
            return
        if path == "/api/tts":
            qs = urllib.parse.parse_qs(parsed.query)
            text = (qs.get("text") or [""])[0].strip()
            self.handle_tts_audio(text)
            return
        if path == "/api/youtube/search":
            qs = urllib.parse.parse_qs(parsed.query)
            q = (qs.get("q") or [""])[0].strip()
            self.handle_youtube_search(q)
            return

        self.serve_file(STATIC_DIR / "index.html")

    # ---------------- POST ----------------
    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/client/ping":
            qs = urllib.parse.parse_qs(parsed.query)
            cid = (qs.get("id") or ["default"])[0]
            global _CLIENT_SEEN, _LAST_CLOSE_AT
            with _CLIENT_LOCK:
                _ACTIVE_CLIENTS[cid] = time.monotonic()
                _CLIENT_SEEN = True
                _LAST_CLOSE_AT = None
            self.send_json({"ok": True})
            return

        if path == "/api/client/closing":
            qs = urllib.parse.parse_qs(parsed.query)
            cid = (qs.get("id") or ["default"])[0]
            with _CLIENT_LOCK:
                _ACTIVE_CLIENTS.pop(cid, None)
                if not _ACTIVE_CLIENTS:
                    _LAST_CLOSE_AT = time.monotonic()
            self.send_json({"ok": True})
            return

        try:
            body = self.read_json_body()
        except Exception as exc:
            self.send_json({"error": f"JSON inválido: {exc}"}, 400)
            return

        if path == "/api/import/youtube":
            self.handle_import_youtube(body)
        elif path == "/api/import/local":
            self.handle_import_local(body)
        elif path == "/api/import/tts":
            self.handle_import_tts(body)
        elif path == "/api/translate":
            self.handle_translate(body)
        elif path == "/api/pinyin":
            self.handle_pinyin(body)
        elif path == "/api/progress":
            self.handle_save_progress(body)
        elif path == "/api/notebook/entry":
            self.handle_save_notebook_entry(body)
        elif path == "/api/wordbook/bulk":
            self.handle_add_wordbook_bulk(body)
        elif path == "/api/wordbook":
            self.handle_add_wordbook(body)
        elif path.startswith("/api/videos/") and path.endswith("/subtitles"):
            vid = urllib.parse.unquote(path[len("/api/videos/"):-len("/subtitles")])
            self.handle_update_subtitles(vid, body)
        else:
            self.send_json({"error": "Endpoint não encontrado"}, 404)

    # ---------------- PATCH ----------------
    def do_PATCH(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        try:
            body = self.read_json_body()
        except Exception as exc:
            self.send_json({"error": f"JSON inválido: {exc}"}, 400)
            return

        if path.startswith("/api/wordbook/"):
            wid = path[len("/api/wordbook/"):]
            self.handle_update_wordbook(wid, body)
        else:
            self.send_json({"error": "Endpoint não encontrado"}, 404)

    # ---------------- DELETE ----------------
    def do_DELETE(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if path.startswith("/api/videos/"):
            vid = urllib.parse.unquote(path[len("/api/videos/"):])
            conn = get_db()
            row = conn.execute("SELECT media_path FROM videos WHERE id = ?", (vid,)).fetchone()
            conn.execute("DELETE FROM videos WHERE id = ?", (vid,))
            conn.commit()
            conn.close()
            if row and row["media_path"]:
                mp = MEDIA_DIR / row["media_path"]
                if mp.exists():
                    try:
                        mp.unlink()
                    except OSError:
                        pass
            self.send_json({"ok": True})
        elif path.startswith("/api/wordbook/"):
            wid = path[len("/api/wordbook/"):]
            conn = get_db()
            conn.execute("DELETE FROM wordbook WHERE id = ?", (wid,))
            conn.commit()
            conn.close()
            self.send_json({"ok": True})
        else:
            self.send_json({"error": "Endpoint não encontrado"}, 404)

    # ---------------- API Implementations ----------------

    def handle_tts_audio(self, text: str) -> None:
        if not text:
            self.send_error(HTTPStatus.BAD_REQUEST, "Texto vazio")
            return
        key = hashlib.sha1(text.encode("utf-8")).hexdigest()[:20]
        cache_file = TTS_CACHE_DIR / f"{key}.mp3"
        if not cache_file.exists() or cache_file.stat().st_size == 0:
            try:
                q = urllib.parse.quote(text[:200])
                url = f"https://translate.googleapis.com/translate_tts?ie=UTF-8&client=gtx&tl=zh-CN&q={q}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=10) as resp:
                    mp3_bytes = resp.read()
                if not mp3_bytes:
                    raise RuntimeError("Áudio vazio")
                cache_file.write_bytes(mp3_bytes)
            except Exception as exc:
                self.send_json({"error": f"Falha ao gerar áudio zh-CN: {exc}"}, 502)
                return

        raw = cache_file.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "audio/mpeg")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "public, max-age=86400")
        self.end_headers()
        self.wfile.write(raw)

    def handle_list_videos(self) -> None:
        conn = get_db()
        rows = conn.execute(
            """
            SELECT v.*,
                   (SELECT COUNT(*) FROM subtitles s WHERE s.video_id = v.id) AS line_count,
                   (SELECT COUNT(*) FROM progress p WHERE p.video_id = v.id AND p.completed = 1) AS completed_count,
                   (SELECT COUNT(*) FROM notebook_entries n WHERE n.video_id = v.id AND n.user_text != '') AS notebook_count
            FROM videos v
            ORDER BY v.created_at DESC
            """
        ).fetchall()
        conn.close()
        self.send_json({"videos": [dict(r) for r in rows]})

    def handle_get_video(self, video_id: str) -> None:
        conn = get_db()
        video = conn.execute("SELECT * FROM videos WHERE id = ?", (video_id,)).fetchone()
        if not video:
            conn.close()
            self.send_json({"error": "Vídeo não encontrado"}, 404)
            return

        video_dict = dict(video)
        subs = conn.execute(
            "SELECT * FROM subtitles WHERE video_id = ? ORDER BY idx ASC", (video_id,)
        ).fetchall()

        if not subs and video_dict["source_type"] == "youtube" and video_dict["youtube_id"]:
            try:
                info = fetch_youtube_info_and_captions(video_dict["youtube_id"])
                fetched_subs = info.get("subtitles", [])
                for s in fetched_subs:
                    conn.execute(
                        """
                        INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt)
                        VALUES (?, ?, ?, ?, ?, ?, '')
                        """,
                        (video_id, s["idx"], s["start_ms"], s["end_ms"], s["text"], s.get("pinyin", "")),
                    )
                if info.get("duration") and not video_dict.get("duration"):
                    conn.execute("UPDATE videos SET duration = ? WHERE id = ?", (info["duration"], video_id))
                    video_dict["duration"] = info["duration"]
                conn.commit()
                subs = conn.execute(
                    "SELECT * FROM subtitles WHERE video_id = ? ORDER BY idx ASC", (video_id,)
                ).fetchall()
            except Exception as exc:
                video_dict["caption_fetch_error"] = str(exc)

        conn.execute("UPDATE videos SET views = views + 1 WHERE id = ?", (video_id,))
        conn.commit()

        prog = conn.execute(
            "SELECT subtitle_idx, completed, mistakes, mode FROM progress WHERE video_id = ?",
            (video_id,),
        ).fetchall()
        nb = conn.execute(
            "SELECT subtitle_idx, user_text, has_errors, highlights_json, note, replays, updated_at FROM notebook_entries WHERE video_id = ?",
            (video_id,),
        ).fetchall()
        conn.close()

        self.send_json(
            {
                "video": video_dict,
                "subtitles": [dict(s) for s in subs],
                "progress": {r["subtitle_idx"]: dict(r) for r in prog},
                "notebook": {r["subtitle_idx"]: dict(r) for r in nb},
            }
        )

    def handle_pinyin(self, body: dict) -> None:
        text = (body.get("text") or "").strip()
        subtitle_id = body.get("subtitle_id")
        if not text:
            self.send_json({"pinyin": ""})
            return
        py = hanzi_to_pinyin(text, allow_online=True)
        if subtitle_id and py:
            conn = get_db()
            conn.execute("UPDATE subtitles SET pinyin = ? WHERE id = ?", (py, subtitle_id))
            conn.commit()
            conn.close()
        self.send_json({"pinyin": py})

    def handle_import_youtube(self, body: dict) -> None:
        url = (body.get("url") or "").strip()
        level = body.get("level") or "HSK 1"
        category = body.get("category") or "Vídeos Lentos"
        manual_srt = (body.get("srt") or "").strip()
        custom_title = (body.get("title") or "").strip()

        try:
            yt_id = extract_youtube_id(url)
        except ValueError as exc:
            self.send_json({"error": str(exc)}, 400)
            return

        try:
            info = fetch_youtube_info_and_captions(yt_id)
        except Exception as exc:
            if not manual_srt:
                self.send_json(
                    {"error": f"Não foi possível obter informações do YouTube: {exc}"},
                    502,
                )
                return
            info = {
                "youtube_id": yt_id,
                "title": custom_title or f"YouTube Video ({yt_id})",
                "author": "YouTube",
                "duration": 0,
                "thumbnail_url": f"https://i.ytimg.com/vi/{yt_id}/hqdefault.jpg",
                "subtitles": [],
            }

        subtitles = parse_srt_or_vtt(manual_srt) if manual_srt else info.get("subtitles", [])
        if not subtitles:
            self.send_json(
                {
                    "error": "Este vídeo não possui legendas em chinês (zh-CN/zh-Hans) disponíveis automaticamente. Cole um arquivo .SRT/.VTT no campo opcional abaixo para importá-lo!"
                },
                422,
            )
            return

        vid = f"yt-{yt_id}-{uuid.uuid4().hex[:6]}"
        now = datetime.now().isoformat()
        conn = get_db()
        conn.execute(
            """
            INSERT INTO videos (id, title, source_type, youtube_id, thumbnail_url, author, level, category, duration, views, created_at)
            VALUES (?, ?, 'youtube', ?, ?, ?, ?, ?, ?, 0, ?)
            """,
            (
                vid,
                custom_title or info["title"],
                yt_id,
                info["thumbnail_url"],
                info["author"],
                level,
                category,
                info["duration"],
                now,
            ),
        )
        for s in subtitles:
            conn.execute(
                "INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt) VALUES (?, ?, ?, ?, ?, ?, '')",
                (vid, s["idx"], s["start_ms"], s["end_ms"], s["text"], s.get("pinyin", "")),
            )
        conn.commit()
        conn.close()
        self.send_json({"id": vid, "line_count": len(subtitles)}, 201)

    def handle_import_local(self, body: dict) -> None:
        title = (body.get("title") or "").strip() or "Aula Local em Chinês"
        filename = (body.get("filename") or "media.mp4").strip()
        media_b64 = body.get("media_base64") or ""
        srt_text = (body.get("srt") or "").strip()
        level = body.get("level") or "HSK 1"
        category = body.get("category") or "Dia a Dia"

        if not media_b64:
            self.send_json({"error": "Envie um arquivo de vídeo ou áudio (.mp4, .webm, .mp3, .wav)."}, 400)
            return

        subtitles = parse_srt_or_vtt(srt_text) if srt_text else []
        if not subtitles:
            self.send_json({"error": "Envie ou cole legendas em chinês no formato .SRT ou .VTT."}, 400)
            return

        ext = Path(filename).suffix.lower()
        if ext not in {".mp4", ".webm", ".ogg", ".mp3", ".wav", ".m4a"}:
            ext = ".mp4"
        vid = f"local-{uuid.uuid4().hex[:10]}"
        saved_name = f"{vid}{ext}"
        if "," in media_b64:
            media_b64 = media_b64.split(",", 1)[1]
        raw_bytes = base64.b64decode(media_b64)
        with open(MEDIA_DIR / saved_name, "wb") as f:
            f.write(raw_bytes)

        duration = int(subtitles[-1]["end_ms"] / 1000) if subtitles else 0
        now = datetime.now().isoformat()
        conn = get_db()
        conn.execute(
            """
            INSERT INTO videos (id, title, source_type, media_path, thumbnail_url, author, level, category, duration, views, created_at)
            VALUES (?, ?, 'local', ?, '', 'Meu Arquivo Local', ?, ?, ?, 0, ?)
            """,
            (vid, title, saved_name, level, category, duration, now),
        )
        for s in subtitles:
            conn.execute(
                "INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt) VALUES (?, ?, ?, ?, ?, ?, '')",
                (vid, s["idx"], s["start_ms"], s["end_ms"], s["text"], s.get("pinyin", "")),
            )
        conn.commit()
        conn.close()
        self.send_json({"id": vid, "line_count": len(subtitles)}, 201)

    def handle_import_tts(self, body: dict) -> None:
        title = (body.get("title") or "").strip() or "Roteiro Personalizado de Chinês"
        script = (body.get("script") or "").strip()
        level = body.get("level") or "Do Zero"
        category = body.get("category") or "Trilha Do Zero"

        raw_lines = [ln.strip() for ln in script.splitlines() if ln.strip()]
        if len(raw_lines) == 1 and "|" not in raw_lines[0]:
            raw_lines = [s.strip() for s in re.split(r"(?<=[。！？.!?])\s*", raw_lines[0]) if s.strip()]
        if not raw_lines:
            self.send_json({"error": "Cole pelo menos uma frase em chinês (Hanzi ou Pinyin)."}, 400)
            return

        vid = f"tts-{uuid.uuid4().hex[:10]}"
        now = datetime.now().isoformat()
        conn = get_db()
        conn.execute(
            """
            INSERT INTO videos (id, title, source_type, thumbnail_url, author, level, category, duration, views, created_at)
            VALUES (?, ?, 'tts', '', 'Roteiro Personalizado (Áudio zh-CN)', ?, ?, ?, 0, ?)
            """,
            (vid, title, level, category, len(raw_lines) * 5, now),
        )
        for idx, line in enumerate(raw_lines):
            # Support optional "Hanzi | Pinyin | Tradução" syntax in custom scripts!
            parts = [p.strip() for p in line.split("|")]
            zh_text = parts[0]
            py_text = parts[1] if len(parts) >= 2 and parts[1] else hanzi_to_pinyin(zh_text, allow_online=True)
            pt_text = parts[2] if len(parts) >= 3 else ""
            conn.execute(
                "INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (vid, idx, idx * 5000, (idx + 1) * 5000, zh_text, py_text, pt_text),
            )
        conn.commit()
        conn.close()
        self.send_json({"id": vid, "line_count": len(raw_lines)}, 201)

    def handle_update_subtitles(self, video_id: str, body: dict) -> None:
        subs = body.get("subtitles") or []
        conn = get_db()
        conn.execute("DELETE FROM subtitles WHERE video_id = ?", (video_id,))
        for idx, s in enumerate(subs):
            txt = (s.get("text") or "").strip()
            if not txt:
                continue
            py = (s.get("pinyin") or "").strip() or hanzi_to_pinyin(txt, allow_online=False)
            conn.execute(
                """
                INSERT INTO subtitles (video_id, idx, start_ms, end_ms, text, pinyin, translation_pt)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    video_id,
                    idx,
                    int(s.get("start_ms", idx * 3000)),
                    int(s.get("end_ms", (idx + 1) * 3000)),
                    txt,
                    py,
                    s.get("translation_pt", ""),
                ),
            )
        conn.commit()
        conn.close()
        self.send_json({"ok": True})

    def handle_translate(self, body: dict) -> None:
        text = (body.get("text") or "").strip()
        target_lang = body.get("target_lang") or "pt"
        subtitle_id = body.get("subtitle_id")

        if not text:
            self.send_json({"translation": ""})
            return

        if subtitle_id and target_lang == "pt":
            conn = get_db()
            row = conn.execute("SELECT translation_pt FROM subtitles WHERE id = ?", (subtitle_id,)).fetchone()
            conn.close()
            if row and row["translation_pt"]:
                self.send_json({"translation": row["translation_pt"]})
                return

        try:
            translated = translate_text(text, target_lang)
        except Exception as exc:
            self.send_json({"translation": "", "error": str(exc)}, 502)
            return

        if subtitle_id and target_lang == "pt" and translated:
            conn = get_db()
            conn.execute("UPDATE subtitles SET translation_pt = ? WHERE id = ?", (translated, subtitle_id))
            conn.commit()
            conn.close()

        self.send_json({"translation": translated})

    def handle_save_progress(self, body: dict) -> None:
        video_id = body.get("video_id")
        subtitle_idx = int(body.get("subtitle_idx", 0))
        mistakes = int(body.get("mistakes", 0))
        words_caught = int(body.get("words_caught", 0))
        mode = body.get("mode") or "common"
        now = datetime.now().isoformat()
        today = date.today().isoformat()

        conn = get_db()
        conn.execute(
            """
            INSERT INTO progress (video_id, subtitle_idx, completed, mistakes, mode, updated_at)
            VALUES (?, ?, 1, ?, ?, ?)
            ON CONFLICT(video_id, subtitle_idx) DO UPDATE SET
                completed = 1,
                mistakes = MIN(mistakes, excluded.mistakes),
                mode = excluded.mode,
                updated_at = excluded.updated_at
            """,
            (video_id, subtitle_idx, mistakes, mode, now),
        )
        conn.execute(
            """
            INSERT INTO daily_stats (date_str, sentences, words_caught, no_mistakes)
            VALUES (?, 1, ?, ?)
            ON CONFLICT(date_str) DO UPDATE SET
                sentences = sentences + 1,
                words_caught = words_caught + excluded.words_caught,
                no_mistakes = no_mistakes + excluded.no_mistakes
            """,
            (today, words_caught, 1 if mistakes == 0 else 0),
        )
        conn.commit()
        stats = conn.execute("SELECT * FROM daily_stats WHERE date_str = ?", (today,)).fetchone()
        conn.close()
        self.send_json({"stats": dict(stats)})

    def handle_stats_today(self) -> None:
        today = date.today().isoformat()
        conn = get_db()
        row = conn.execute("SELECT * FROM daily_stats WHERE date_str = ?", (today,)).fetchone()
        conn.close()
        if row:
            self.send_json({"stats": dict(row)})
        else:
            self.send_json({"stats": {"date_str": today, "sentences": 0, "words_caught": 0, "no_mistakes": 0}})

    def handle_list_notebooks(self) -> None:
        conn = get_db()
        rows = conn.execute(
            """
            SELECT v.id, v.title, v.level, v.category, v.thumbnail_url,
                   (SELECT COUNT(*) FROM subtitles s WHERE s.video_id = v.id) AS total_lines,
                   COUNT(n.id) AS written_lines,
                   SUM(CASE WHEN n.has_errors = 1 THEN 1 ELSE 0 END) AS red_lines,
                   MAX(n.updated_at) AS last_updated
            FROM videos v
            JOIN notebook_entries n ON n.video_id = v.id
            WHERE n.user_text != ''
            GROUP BY v.id
            ORDER BY last_updated DESC
            """
        ).fetchall()
        conn.close()
        self.send_json({"notebooks": [dict(r) for r in rows]})

    def handle_save_notebook_entry(self, body: dict) -> None:
        video_id = body.get("video_id")
        subtitle_idx = int(body.get("subtitle_idx", 0))
        user_text = body.get("user_text")
        has_errors = body.get("has_errors")
        highlights = body.get("highlights")
        note = body.get("note")
        inc_replay = bool(body.get("increment_replay"))
        now = datetime.now().isoformat()

        conn = get_db()
        existing = conn.execute(
            "SELECT * FROM notebook_entries WHERE video_id = ? AND subtitle_idx = ?",
            (video_id, subtitle_idx),
        ).fetchone()

        final_user_text = user_text if user_text is not None else (existing["user_text"] if existing else "")
        final_has_errors = int(bool(has_errors)) if has_errors is not None else (existing["has_errors"] if existing else 0)
        final_highlights = json.dumps(highlights) if highlights is not None else (existing["highlights_json"] if existing else "[]")
        final_note = note if note is not None else (existing["note"] if existing else "")
        final_replays = (existing["replays"] if existing else 0) + (1 if inc_replay else 0)

        conn.execute(
            """
            INSERT INTO notebook_entries (video_id, subtitle_idx, user_text, has_errors, highlights_json, note, replays, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(video_id, subtitle_idx) DO UPDATE SET
                user_text = excluded.user_text,
                has_errors = excluded.has_errors,
                highlights_json = excluded.highlights_json,
                note = excluded.note,
                replays = excluded.replays,
                updated_at = excluded.updated_at
            """,
            (video_id, subtitle_idx, final_user_text, final_has_errors, final_highlights, final_note, final_replays, now),
        )
        conn.commit()
        conn.close()
        self.send_json({"ok": True, "replays": final_replays})

    def handle_youtube_search(self, query: str) -> None:
        if not query:
            self.send_json({"results": []})
            return
        try:
            payload = json.dumps(
                {
                    "context": {
                        "client": {
                            "clientName": "WEB",
                            "clientVersion": "2.20241101.00.00",
                            "hl": "en",
                        }
                    },
                    "query": query,
                }
            ).encode("utf-8")
            req = urllib.request.Request(
                "https://www.youtube.com/youtubei/v1/search?prettyPrint=false",
                data=payload,
                headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode("utf-8"))

            results = []
            seen = set()

            def walk(obj):
                if isinstance(obj, dict):
                    if "videoRenderer" in obj:
                        vr = obj["videoRenderer"]
                        vid = vr.get("videoId")
                        title = "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
                        author = "".join(r.get("text", "") for r in vr.get("ownerText", {}).get("runs", []))
                        dur = vr.get("lengthText", {}).get("simpleText", "")
                        if vid and title and vid not in seen:
                            seen.add(vid)
                            results.append(
                                {
                                    "youtube_id": vid,
                                    "title": title,
                                    "author": author,
                                    "duration_text": dur,
                                    "thumbnail_url": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                                }
                            )
                    for v in obj.values():
                        walk(v)
                elif isinstance(obj, list):
                    for it in obj:
                        walk(it)

            walk(data)
            self.send_json({"results": results[:10]})
        except Exception as exc:
            self.send_json({"error": str(exc), "results": []}, 502)

    def handle_list_wordbook(self) -> None:
        conn = get_db()
        rows = conn.execute("SELECT * FROM wordbook ORDER BY next_review_at ASC, created_at DESC").fetchall()
        conn.close()
        self.send_json({"words": [dict(r) for r in rows]})

    def handle_add_wordbook_bulk(self, body: dict) -> None:
        items = body.get("words") or []
        now = datetime.now().isoformat()
        conn = get_db()
        added = 0
        for item in items:
            word = (item.get("word") or "").strip()
            if not word:
                continue
            pinyin = (item.get("pinyin") or "").strip() or hanzi_to_pinyin(word, allow_online=False)
            translation = (item.get("translation") or "").strip()
            context = (item.get("context_sentence") or "").strip()
            conn.execute(
                """
                INSERT INTO wordbook (word, pinyin, translation, context_sentence, video_id, mastery, next_review_at, created_at)
                VALUES (?, ?, ?, ?, 'hsk1-official', 0, ?, ?)
                ON CONFLICT(word) DO UPDATE SET
                    pinyin = CASE WHEN excluded.pinyin != '' THEN excluded.pinyin ELSE wordbook.pinyin END,
                    translation = CASE WHEN excluded.translation != '' THEN excluded.translation ELSE wordbook.translation END,
                    context_sentence = CASE WHEN excluded.context_sentence != '' THEN excluded.context_sentence ELSE wordbook.context_sentence END
                """,
                (word, pinyin, translation, context, now, now),
            )
            added += 1
        conn.commit()
        conn.close()
        self.send_json({"ok": True, "added": added}, 201)

    def handle_add_wordbook(self, body: dict) -> None:
        word = (body.get("word") or "").strip()
        pinyin = (body.get("pinyin") or "").strip()
        translation = (body.get("translation") or "").strip()
        context = (body.get("context_sentence") or "").strip()
        video_id = body.get("video_id")
        if not word:
            self.send_json({"error": "Palavra vazia"}, 400)
            return

        if not pinyin:
            pinyin = hanzi_to_pinyin(word, allow_online=True)

        if not translation:
            try:
                translation = translate_text(word, "pt")
            except Exception:
                translation = ""

        now = datetime.now().isoformat()
        conn = get_db()
        conn.execute(
            """
            INSERT INTO wordbook (word, pinyin, translation, context_sentence, video_id, mastery, next_review_at, created_at)
            VALUES (?, ?, ?, ?, ?, 0, ?, ?)
            ON CONFLICT(word) DO UPDATE SET
                pinyin = CASE WHEN excluded.pinyin != '' THEN excluded.pinyin ELSE wordbook.pinyin END,
                translation = CASE WHEN excluded.translation != '' THEN excluded.translation ELSE wordbook.translation END,
                context_sentence = CASE WHEN excluded.context_sentence != '' THEN excluded.context_sentence ELSE wordbook.context_sentence END
            """,
            (word, pinyin, translation, context, video_id, now, now),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM wordbook WHERE word = ?", (word,)).fetchone()
        conn.close()
        self.send_json({"word": dict(row)}, 201)

    def handle_update_wordbook(self, wid: str, body: dict) -> None:
        rating = body.get("rating", "good")
        conn = get_db()
        row = conn.execute("SELECT * FROM wordbook WHERE id = ?", (wid,)).fetchone()
        if not row:
            conn.close()
            self.send_json({"error": "Palavra não encontrada"}, 404)
            return
        mastery = row["mastery"]
        if rating == "again":
            mastery = 0
            delta = timedelta(minutes=10)
        elif rating == "easy":
            mastery = min(3, mastery + 2)
            delta = timedelta(days=4 if mastery >= 3 else 2)
        else:
            mastery = min(3, mastery + 1)
            delta = timedelta(days=1 if mastery == 1 else (3 if mastery == 2 else 7))
        next_review = (datetime.now() + delta).isoformat()
        conn.execute(
            "UPDATE wordbook SET mastery = ?, next_review_at = ? WHERE id = ?",
            (mastery, next_review, wid),
        )
        conn.commit()
        updated = conn.execute("SELECT * FROM wordbook WHERE id = ?", (wid,)).fetchone()
        conn.close()
        self.send_json({"word": dict(updated)})


def _start_auto_shutdown_watchdog(server: ThreadingHTTPServer) -> None:
    def _watch() -> None:
        while True:
            time.sleep(0.5)
            now = time.monotonic()
            should_stop = False
            with _CLIENT_LOCK:
                stale = [cid for cid, ts in _ACTIVE_CLIENTS.items() if now - ts > 90.0]
                for cid in stale:
                    _ACTIVE_CLIENTS.pop(cid, None)

                if not _CLIENT_SEEN:
                    if now - _SERVER_STARTED_AT > 30.0:
                        should_stop = True
                elif not _ACTIVE_CLIENTS:
                    if _LAST_CLOSE_AT is None or (now - _LAST_CLOSE_AT) >= 3.5:
                        should_stop = True

            if should_stop:
                try:
                    server.shutdown()
                except Exception:
                    pass
                return

    threading.Thread(target=_watch, daemon=True).start()


def main() -> None:
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")

    init_db()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), TypeChiHandler)
    if AUTO_SHUTDOWN:
        _start_auto_shutdown_watchdog(server)
    print(f"Kouyu rodando em http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrando servidor...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
