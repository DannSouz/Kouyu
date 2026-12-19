"""Zero-dependency Pinyin helper & compact HSK 1-3 character dictionary for TypeChi."""

import json
import re
import urllib.parse
import urllib.request

# Compact built-in HSK 1-3 + daily Mandarin character-to-pinyin map (fallback / offline)
CHAR_PINYIN: dict[str, str] = {
    # Pronouns & core grammar
    "我": "wǒ", "你": "nǐ", "您": "nín", "他": "tā", "她": "tā", "它": "tā",
    "们": "men", "这": "zhè", "那": "nà", "哪": "nǎ", "谁": "shéi", "什": "shén",
    "么": "me", "怎": "zěn", "几": "jǐ", "多": "duō", "少": "shǎo", "的": "de",
    "得": "de", "地": "de", "了": "le", "吗": "ma", "呢": "ne", "吧": "ba",
    "啊": "a", "呀": "ya", "哦": "ò", "喂": "wéi", "不": "bù", "没": "méi",
    "很": "hěn", "太": "tài", "真": "zhēn", "最": "zuì", "都": "dōu", "也": "yě",
    "还": "hái", "就": "jiù", "才": "cái", "再": "zài", "又": "yòu", "在": "zài",
    "正": "zhèng", "着": "zhe", "过": "guò", "和": "hé", "跟": "gēn", "给": "gěi",
    "对": "duì", "从": "cóng", "到": "dào", "向": "xiàng", "往": "wǎng", "把": "bǎ",
    "被": "bèi", "比": "bǐ", "因": "yīn", "为": "wèi", "所": "suǒ", "以": "yǐ",
    "但": "dàn", "是": "shì", "有": "yǒu", "如": "rú", "果": "guǒ", "虽": "suī",
    "然": "rán", "可": "kě", "能": "néng", "会": "huì", "要": "yào", "想": "xiǎng",
    "应": "yīng", "该": "gāi", "须": "xū", "必": "bì", "让": "ràng", "请": "qǐng",
    # Numbers & measure words
    "零": "líng", "〇": "líng", "一": "yī", "二": "èr", "两": "liǎng", "三": "sān",
    "四": "sì", "五": "wǔ", "六": "liù", "七": "qī", "八": "bā", "九": "jiǔ",
    "十": "shí", "百": "bǎi", "千": "qiān", "万": "wàn", "半": "bàn", "第": "dì",
    "个": "gè", "杯": "bēi", "碗": "wǎn", "瓶": "píng", "本": "běn", "张": "zhāng",
    "件": "jiàn", "条": "tiáo", "双": "shuāng", "只": "zhī", "位": "wèi", "家": "jiā",
    "次": "cì", "些": "xiē", "点": "diǎn", "块": "kuài", "毛": "máo", "元": "yuán",
    "分": "fēn", "岁": "suì", "号": "hào", "种": "zhǒng", "份": "fèn",
    # Greetings, polite & common verbs
    "好": "hǎo", "早": "zǎo", "上": "shàng", "中": "zhōng", "午": "wǔ", "下": "xià",
    "晚": "wǎn", "安": "ān", "谢": "xiè", "客": "kè", "气": "qì", "起": "qǐ",
    "关": "guān", "系": "xì", "见": "jiàn", "欢": "huān", "迎": "yíng", "问": "wèn",
    "叫": "jiào", "姓": "xìng", "名": "míng", "字": "zì", "认": "rèn", "识": "shi",
    "高": "gāo", "兴": "xìng", "来": "lái", "去": "qù", "回": "huí", "进": "jìn",
    "出": "chū", "坐": "zuò", "站": "zhàn", "走": "zǒu", "跑": "pǎo", "看": "kàn",
    "听": "tīng", "说": "shuō", "读": "dú", "写": "xiě", "学": "xué", "习": "xí",
    "教": "jiāo", "做": "zuò", "工": "gōng", "作": "zuò", "吃": "chī", "喝": "hē",
    "买": "mǎi", "卖": "mài", "开": "kāi", "睡": "shuì", "觉": "jiào", "洗": "xǐ",
    "穿": "chuān", "带": "dài", "拿": "ná", "放": "fàng", "找": "zhǎo", "用": "yòng",
    "帮": "bāng", "助": "zhù", "爱": "ài", "喜": "xǐ", "知": "zhī", "道": "dào",
    "懂": "dǒng", "明": "míng", "白": "bái", "忘": "wàng", "记": "jì", "希": "xī",
    "望": "wàng", "等": "děng", "完": "wán", "始": "shǐ", "结": "jié", "束": "shù",
    "打": "dǎ", "玩": "wán", "笑": "xiào", "哭": "kū", "唱": "chàng", "跳": "tiào",
    "画": "huà", "拍": "pāi", "送": "sòng", "收": "shōu", "住": "zhù", "离": "lí",
    # People, family & countries
    "人": "rén", "爸": "bà", "妈": "mā", "哥": "gē", "姐": "jiě", "弟": "dì",
    "妹": "mèi", "爷": "yé", "奶": "nǎi", "儿": "ér", "子": "zi", "女": "nǚ",
    "男": "nán", "孩": "hái", "朋": "péng", "友": "you", "同": "tóng", "老": "lǎo",
    "师": "shī", "生": "shēng", "医": "yī", "先": "xiān", "小": "xiǎo", "大": "dà",
    "巴": "bā", "西": "xī", "国": "guó", "美": "měi", "英": "yīng", "日": "rì",
    "法": "fǎ", "德": "dé", "汉": "hàn", "语": "yǔ", "文": "wén", "话": "huà",
    # Time & calendar
    "今": "jīn", "天": "tiān", "昨": "zuó", "年": "nián", "月": "yuè", "星": "xīng",
    "期": "qī", "周": "zhōu", "时": "shí", "候": "hou", "现": "xiàn", "钟": "zhōng",
    "刻": "kè", "每": "měi", "常": "cháng", "经": "jīng", "总": "zǒng", "刚": "gāng",
    "马": "mǎ", "快": "kuài", "慢": "màn", "久": "jiǔ", "前": "qián", "后": "hòu",
    # Food & drink
    "饭": "fàn", "菜": "cài", "肉": "ròu", "鱼": "yú", "鸡": "jī", "蛋": "dàn",
    "面": "miàn", "包": "bāo", "米": "mǐ", "汤": "tāng", "水": "shuǐ", "茶": "chá",
    "咖": "kā", "啡": "fēi", "牛": "niú", "果": "guǒ", "汁": "zhī", "酒": "jiǔ",
    "冰": "bīng", "热": "rè", "甜": "tián", "辣": "là", "酸": "suān", "苦": "kǔ",
    "咸": "xián", "香": "xiāng", "糖": "táng", "盐": "yán", "苹": "píng", "香": "xiāng",
    "蕉": "jiāo", "西": "xī", "瓜": "guā", "饺": "jiǎo", "单": "dān", "餐": "cān",
    "厅": "tīng", "馆": "guǎn", "店": "diàn",
    # Places, transport & directions
    "里": "lǐ", "外": "wài", "左": "zuǒ", "右": "yòu", "边": "biān", "旁": "páng",
    "对": "duì", "面": "miàn", "远": "yuǎn", "近": "jìn", "路": "lù", "街": "jiē",
    "手": "shǒu", "间": "jiān", "房": "fáng", "校": "xiào", "司": "sī", "院": "yuàn",
    "银": "yín", "行": "háng", "超": "chāo", "市": "shì", "场": "chǎng", "园": "yuán",
    "铁": "tiě", "车": "chē", "飞": "fēi", "机": "jī", "票": "piào", "酒": "jiǔ",
    "护": "hù", "照": "zhào", "地": "dì", "图": "tú", "北": "běi", "京": "jīng",
    "海": "hǎi", "南": "nán", "东": "dōng", "直": "zhí", "转": "zhuǎn", "拐": "guǎi",
    # Adjectives & everyday nouns
    "新": "xīn", "旧": "jiù", "长": "cháng", "短": "duǎn", "贵": "guì", "便": "pián",
    "宜": "yi", "冷": "lěng", "暖": "nuǎn", "晴": "qíng", "阴": "yīn", "雨": "yǔ",
    "雪": "xuě", "风": "fēng", "红": "hóng", "蓝": "lán", "绿": "lǜ", "黄": "huáng",
    "黑": "hēi", "粉": "fěn", "漂": "piào", "亮": "liang", "帅": "shuài", "忙": "máng",
    "累": "lèi", "饿": "è", "渴": "kě", "饱": "bǎo", "开": "kāi", "心": "xīn",
    "难": "nán", "容": "róng", "易": "yì", "简": "jiǎn", "重": "zhòng", "轻": "qīng",
    "干": "gān", "净": "jìng", "舒": "shū", "服": "fu", "错": "cuò", "棒": "bàng",
    "钱": "qián", "书": "shū", "电": "diàn", "脑": "nǎo", "视": "shì", "影": "yǐng",
    "音": "yīn", "乐": "yuè", "歌": "gē", "猫": "māo", "狗": "gǒu", "花": "huā",
    "树": "shù", "山": "shān", "河": "hé", "衣": "yī", "鞋": "xié", "帽": "mào",
    "杯": "bēi", "桌": "zhuō", "椅": "yǐ", "床": "chuáng", "门": "mén", "窗": "chuāng",
    "灯": "dēng", "笔": "bǐ", "纸": "zhǐ", "事": "shì", "情": "qíng", "题": "tí",
    "意": "yì", "思": "si", "声": "shēng", "调": "diào", "拼": "pīn", "骂": "mà",
    "麻": "má", "烦": "fan", "礼": "lǐ", "物": "wù", "生": "shēng", "快": "kuài",
    "乐": "lè", "身": "shēn", "体": "tǐ", "健": "jiàn", "康": "kāng", "休": "xiū",
    "息": "xi", "锻": "duàn", "炼": "liàn", "运": "yùn", "动": "dòng", "旅": "lǚ",
    "游": "yóu", "泳": "yǒng", "散": "sàn", "步": "bù", "刷": "shuā", "牙": "yá",
    "脸": "liǎn", "澡": "zǎo", "床": "chuáng", "班": "bān", "课": "kè", "试": "shì",
    "试": "shì", "卡": "kǎ", "现": "xiàn", "金": "jīn", "微": "wēi", "信": "xìn",
    "扫": "sǎo", "码": "mǎ", "付": "fù", "款": "kuǎn", "袋": "dài", "颜": "yán",
    "色": "sè", "号": "hào", "码": "mǎ", "折": "zhé",
}

_TONE_VOWELS = {
    "ā": ("a", 1), "á": ("a", 2), "ǎ": ("a", 3), "à": ("a", 4),
    "ē": ("e", 1), "é": ("e", 2), "ě": ("e", 3), "è": ("e", 4),
    "ī": ("i", 1), "í": ("i", 2), "ǐ": ("i", 3), "ì": ("i", 4),
    "ō": ("o", 1), "ó": ("o", 2), "ǒ": ("o", 3), "ò": ("o", 4),
    "ū": ("u", 1), "ú": ("u", 2), "ǔ": ("u", 3), "ù": ("u", 4),
    "ǖ": ("ü", 1), "ǘ": ("ü", 2), "ǚ": ("ü", 3), "ǜ": ("ü", 4),
}


def is_cjk(ch: str) -> bool:
    code = ord(ch)
    return 0x4E00 <= code <= 0x9FFF


def has_cjk(text: str) -> bool:
    return any(is_cjk(ch) for ch in text)


def strip_tones(pinyin: str) -> str:
    out = []
    for ch in pinyin:
        low = ch.lower()
        if low in _TONE_VOWELS:
            out.append(_TONE_VOWELS[low][0].replace("ü", "v"))
        elif low == "ü":
            out.append("v")
        else:
            out.append(low)
    return "".join(out)


def _fetch_google_romanization(text: str) -> str:
    q = urllib.parse.quote(text.strip())
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=zh-CN&tl=en&dt=rm&q={q}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    # Google returns romanization in data[0][-1][3] (source transliteration)
    if data and isinstance(data[0], list):
        parts = []
        for seg in data[0]:
            if isinstance(seg, list) and len(seg) >= 4 and isinstance(seg[3], str) and seg[3].strip():
                parts.append(seg[3].strip())
        if parts:
            return " ".join(parts)
    return ""


def _split_pinyin_syllables(raw_py: str) -> list[str]:
    """Split joined pinyin words (like 'Nǐ hǎo, wǒ jiào Ānnà') into individual syllables."""
    raw_py = raw_py.replace("'", " ").replace("’", " ")
    # Regex matching valid pinyin syllables with tone marks
    syllable_re = re.compile(
        r"(?:zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?"
        r"(?:[aāáǎàeēéěèoōóǒòuūúǔùiīíǐìüǖǘǚǜv]+(?:ng|n|r)?)",
        re.IGNORECASE,
    )
    tokens: list[str] = []
    for word in re.findall(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+|[^\sA-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]", raw_py):
        if re.match(r"^[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+$", word):
            # Split compound words like 'Nǐhǎo' -> ['Nǐ', 'hǎo']
            matches = syllable_re.findall(word)
            if matches and "".join(matches).lower() == word.lower():
                tokens.extend(m.lower() for m in matches)
            else:
                tokens.append(word.lower())
        else:
            tokens.append(word)
    return tokens


def hanzi_to_pinyin(text: str, allow_online: bool = True) -> str:
    """Convert Chinese text to space-separated tone-marked Pinyin aligned to characters."""
    text = (text or "").strip()
    if not text:
        return ""
    if not has_cjk(text):
        return text

    cjk_chars = [ch for ch in text if is_cjk(ch)]
    all_known = all(ch in CHAR_PINYIN for ch in cjk_chars)

    # Try Google romanization for natural contextual pinyin (handles polyphones & unknown chars)
    if allow_online and (not all_known or len(cjk_chars) > 1):
        try:
            rm = _fetch_google_romanization(text)
            if rm:
                syllables = [s for s in _split_pinyin_syllables(rm) if re.match(r"^[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+$", s, re.I)]
                if len(syllables) == len(cjk_chars):
                    out = []
                    si = 0
                    for ch in text:
                        if is_cjk(ch):
                            out.append(syllables[si])
                            si += 1
                        elif not ch.isspace():
                            out.append(ch)
                    return " ".join(out)
                # Even if count differs slightly, if all chars aren't known locally, return cleaned romanization
                if not all_known:
                    return rm.lower()
        except Exception:
            pass

    # Fallback: character-by-character local dictionary
    out = []
    for ch in text:
        if is_cjk(ch):
            out.append(CHAR_PINYIN.get(ch, ch))
        elif not ch.isspace():
            out.append(ch)
    return " ".join(out)
