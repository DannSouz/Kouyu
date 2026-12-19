"""HSK 1 Official-Style Curriculum Data in Portuguese for TypeChi:
- 150 core HSK 1 words grouped by theme (Hanzi, Pinyin, PT-BR, example sentence)
- 20 essential HSK 1 grammar notes with formulas and audio-ready examples
- 3 complete HSK 1 mock exams (Listening + Reading, 0-200 official scale)
"""

HSK1_VOCAB = [
    # --- Saudações & Cortesia ---
    {"hz": "你好", "py": "nǐ hǎo", "pt": "Olá", "cat": "Saudações", "ex_zh": "你好，很高兴认识你！", "ex_py": "nǐ hǎo , hěn gāo xìng rèn shi nǐ !", "ex_pt": "Olá, muito prazer em conhecer você!"},
    {"hz": "谢谢", "py": "xiè xie", "pt": "Obrigado(a)", "cat": "Saudações", "ex_zh": "谢谢你的帮助！", "ex_py": "xiè xie nǐ de bāng zhù !", "ex_pt": "Obrigado(a) pela sua ajuda!"},
    {"hz": "不客气", "py": "bù kè qi", "pt": "De nada", "cat": "Saudações", "ex_zh": "不客气！", "ex_py": "bù kè qi !", "ex_pt": "De nada!"},
    {"hz": "对不起", "py": "duì bu qǐ", "pt": "Desculpe", "cat": "Saudações", "ex_zh": "对不起，我来晚了。", "ex_py": "duì bu qǐ , wǒ lái wǎn le .", "ex_pt": "Desculpe, cheguei atrasado(a)."},
    {"hz": "没关系", "py": "méi guān xi", "pt": "Sem problemas / Tudo bem", "cat": "Saudações", "ex_zh": "没关系，别客气。", "ex_py": "méi guān xi , bié kè qi .", "ex_pt": "Tudo bem, não se preocupe."},
    {"hz": "再见", "py": "zài jiàn", "pt": "Tchau / Até logo", "cat": "Saudações", "ex_zh": "明天再见！", "ex_py": "míng tiān zài jiàn !", "ex_pt": "Até amanhã!"},
    {"hz": "请", "py": "qǐng", "pt": "Por favor / Convidar", "cat": "Saudações", "ex_zh": "请坐！", "ex_py": "qǐng zuò !", "ex_pt": "Por favor, sente-se!"},
    {"hz": "请问", "py": "qǐng wèn", "pt": "Com licença (para perguntar)", "cat": "Saudações", "ex_zh": "请问，洗手间在哪儿？", "ex_py": "qǐng wèn , xǐ shǒu jiān zài nǎr ?", "ex_pt": "Com licença, onde fica o banheiro?"},
    {"hz": "喂", "py": "wéi", "pt": "Alô (ao telefone)", "cat": "Saudações", "ex_zh": "喂，你好！", "ex_py": "wéi , nǐ hǎo !", "ex_pt": "Alô, olá!"},
    {"hz": "好的", "py": "hǎo de", "pt": "Certo / Tudo bem", "cat": "Saudações", "ex_zh": "好的，没问题。", "ex_py": "hǎo de , méi wèn tí .", "ex_pt": "Certo, sem problemas."},

    # --- Pronomes & Pessoas ---
    {"hz": "我", "py": "wǒ", "pt": "Eu", "cat": "Pessoas", "ex_zh": "我是巴西人。", "ex_py": "wǒ shì bā xī rén .", "ex_pt": "Eu sou brasileiro(a)."},
    {"hz": "你", "py": "nǐ", "pt": "Você", "cat": "Pessoas", "ex_zh": "你叫什么名字？", "ex_py": "nǐ jiào shén me míng zi ?", "ex_pt": "Qual é o seu nome?"},
    {"hz": "他", "py": "tā", "pt": "Ele", "cat": "Pessoas", "ex_zh": "他是我爸爸。", "ex_py": "tā shì wǒ bà ba .", "ex_pt": "Ele é o meu pai."},
    {"hz": "她", "py": "tā", "pt": "Ela", "cat": "Pessoas", "ex_zh": "她是我妈妈。", "ex_py": "tā shì wǒ mā ma .", "ex_pt": "Ela é a minha mãe."},
    {"hz": "我们", "py": "wǒ men", "pt": "Nós", "cat": "Pessoas", "ex_zh": "我们一起去吧！", "ex_py": "wǒ men yī qǐ qù ba !", "ex_pt": "Vamos juntos!"},
    {"hz": "人", "py": "rén", "pt": "Pessoa", "cat": "Pessoas", "ex_zh": "这里有很多人。", "ex_py": "zhè lǐ yǒu hěn duō rén .", "ex_pt": "Aqui há muitas pessoas."},
    {"hz": "爸爸", "py": "bà ba", "pt": "Pai", "cat": "Pessoas", "ex_zh": "我爸爸是医生。", "ex_py": "wǒ bà ba shì yī shēng .", "ex_pt": "Meu pai é médico."},
    {"hz": "妈妈", "py": "mā ma", "pt": "Mãe", "cat": "Pessoas", "ex_zh": "妈妈做饭很好吃。", "ex_py": "mā ma zuò fàn hěn hǎo chī .", "ex_pt": "A comida da mamãe é deliciosa."},
    {"hz": "儿子", "py": "ér zi", "pt": "Filho", "cat": "Pessoas", "ex_zh": "他有一个儿子。", "ex_py": "tā yǒu yī gè ér zi .", "ex_pt": "Ele tem um filho."},
    {"hz": "女儿", "py": "nǚ ér", "pt": "Filha", "cat": "Pessoas", "ex_zh": "她的女儿五岁了。", "ex_py": "tā de nǚ ér wǔ suì le .", "ex_pt": "A filha dela tem cinco anos."},
    {"hz": "朋友", "py": "péng you", "pt": "Amigo(a)", "cat": "Pessoas", "ex_zh": "她是我的好朋友。", "ex_py": "tā shì wǒ de hǎo péng you .", "ex_pt": "Ela é minha boa amiga."},
    {"hz": "老师", "py": "lǎo shī", "pt": "Professor(a)", "cat": "Pessoas", "ex_zh": "王老师很好。", "ex_py": "wáng lǎo shī hěn hǎo .", "ex_pt": "O professor Wang é muito legal."},
    {"hz": "学生", "py": "xué sheng", "pt": "Estudante", "cat": "Pessoas", "ex_zh": "我是学生。", "ex_py": "wǒ shì xué sheng .", "ex_pt": "Eu sou estudante."},
    {"hz": "同学", "py": "tóng xué", "pt": "Colega de classe", "cat": "Pessoas", "ex_zh": "他们是我的同学。", "ex_py": "tā men shì wǒ de tóng xué .", "ex_pt": "Eles são meus colegas de turma."},
    {"hz": "医生", "py": "yī shēng", "pt": "Médico(a)", "cat": "Pessoas", "ex_zh": "我想看医生。", "ex_py": "wǒ xiǎng kàn yī shēng .", "ex_pt": "Eu quero ver um médico."},
    {"hz": "先生", "py": "xiān sheng", "pt": "Senhor", "cat": "Pessoas", "ex_zh": "李先生你好！", "ex_py": "lǐ xiān sheng nǐ hǎo !", "ex_pt": "Olá, Senhor Li!"},
    {"hz": "小姐", "py": "xiǎo jiě", "pt": "Senhorita", "cat": "Pessoas", "ex_zh": "王小姐在家吗？", "ex_py": "wáng xiǎo jiě zài jiā ma ?", "ex_pt": "A senhorita Wang está em casa?"},
    {"hz": "名字", "py": "míng zi", "pt": "Nome", "cat": "Pessoas", "ex_zh": "你的名字很好听。", "ex_py": "nǐ de míng zi hěn hǎo tīng .", "ex_pt": "Seu nome é muito bonito."},

    # --- Números & Tempo ---
    {"hz": "一", "py": "yī", "pt": "Um (1)", "cat": "Números & Tempo", "ex_zh": "一个人。", "ex_py": "yī gè rén .", "ex_pt": "Uma pessoa."},
    {"hz": "二", "py": "èr", "pt": "Dois (2)", "cat": "Números & Tempo", "ex_zh": "二月很冷。", "ex_py": "èr yuè hěn lěng .", "ex_pt": "Fevereiro é frio."},
    {"hz": "两", "py": "liǎng", "pt": "Dois (para quantidades)", "cat": "Números & Tempo", "ex_zh": "两杯咖啡。", "ex_py": "liǎng bēi kā fēi .", "ex_pt": "Dois cafés."},
    {"hz": "三", "py": "sān", "pt": "Três (3)", "cat": "Números & Tempo", "ex_zh": "三个苹果。", "ex_py": "sān gè píng guǒ .", "ex_pt": "Três maçãs."},
    {"hz": "四", "py": "sì", "pt": "Quatro (4)", "cat": "Números & Tempo", "ex_zh": "我家有四口人。", "ex_py": "wǒ jiā yǒu sì kǒu rén .", "ex_pt": "Minha família tem quatro pessoas."},
    {"hz": "五", "py": "wǔ", "pt": "Cinco (5)", "cat": "Números & Tempo", "ex_zh": "五分钟就到了。", "ex_py": "wǔ fēn zhōng jiù dào le .", "ex_pt": "Em cinco minutos chega."},
    {"hz": "六", "py": "liù", "pt": "Seis (6)", "cat": "Números & Tempo", "ex_zh": "星期六我不上班。", "ex_py": "xīng qī liù wǒ bù shàng bān .", "ex_pt": "No sábado eu não trabalho."},
    {"hz": "七", "py": "qī", "pt": "Sete (7)", "cat": "Números & Tempo", "ex_zh": "我七点起床。", "ex_py": "wǒ qī diǎn qǐ chuáng .", "ex_pt": "Eu acordo às sete."},
    {"hz": "八", "py": "bā", "pt": "Oito (8)", "cat": "Números & Tempo", "ex_zh": "现在八点。", "ex_py": "xiàn zài bā diǎn .", "ex_pt": "Agora são oito horas."},
    {"hz": "九", "py": "jiǔ", "pt": "Nove (9)", "cat": "Números & Tempo", "ex_zh": "九点半见。", "ex_py": "jiǔ diǎn bàn jiàn .", "ex_pt": "Nos vemos às nove e meia."},
    {"hz": "十", "py": "shí", "pt": "Dez (10)", "cat": "Números & Tempo", "ex_zh": "这个十块钱。", "ex_py": "zhè gè shí kuài qián .", "ex_pt": "Isto custa dez yuans."},
    {"hz": "零", "py": "líng", "pt": "Zero (0)", "cat": "Números & Tempo", "ex_zh": "二零二六年。", "ex_py": "èr líng èr liù nián .", "ex_pt": "Ano 2026."},
    {"hz": "今天", "py": "jīn tiān", "pt": "Hoje", "cat": "Números & Tempo", "ex_zh": "今天天气很好。", "ex_py": "jīn tiān tiān qì hěn hǎo .", "ex_pt": "Hoje o tempo está muito bom."},
    {"hz": "明天", "py": "míng tiān", "pt": "Amanhã", "cat": "Números & Tempo", "ex_zh": "明天见！", "ex_py": "míng tiān jiàn !", "ex_pt": "Até amanhã!"},
    {"hz": "昨天", "py": "zuó tiān", "pt": "Ontem", "cat": "Números & Tempo", "ex_zh": "昨天我看了电影。", "ex_py": "zuó tiān wǒ kàn le diàn yǐng .", "ex_pt": "Ontem eu assisti a um filme."},
    {"hz": "现在", "py": "xiàn zài", "pt": "Agora", "cat": "Números & Tempo", "ex_zh": "现在几点？", "ex_py": "xiàn zài jǐ diǎn ?", "ex_pt": "Que horas são agora?"},
    {"hz": "时候", "py": "shí hou", "pt": "Momento / Quando", "cat": "Números & Tempo", "ex_zh": "你什么时候来？", "ex_py": "nǐ shén me shí hou lái ?", "ex_pt": "Quando você vem?"},
    {"hz": "上午", "py": "shàng wǔ", "pt": "Manhã", "cat": "Números & Tempo", "ex_zh": "上午我在家。", "ex_py": "shàng wǔ wǒ zài jiā .", "ex_pt": "De manhã eu estou em casa."},
    {"hz": "中午", "py": "zhōng wǔ", "pt": "Meio-dia", "cat": "Números & Tempo", "ex_zh": "中午吃什么？", "ex_py": "zhōng wǔ chī shén me ?", "ex_pt": "O que vamos almoçar?"},
    {"hz": "下午", "py": "xià wǔ", "pt": "Tarde", "cat": "Números & Tempo", "ex_zh": "下午我学汉语。", "ex_py": "xià wǔ wǒ xué hàn yǔ .", "ex_pt": "À tarde eu estudo chinês."},
    {"hz": "星期", "py": "xīng qī", "pt": "Semana", "cat": "Números & Tempo", "ex_zh": "今天星期几？", "ex_py": "jīn tiān xīng qī jǐ ?", "ex_pt": "Que dia da semana é hoje?"},
    {"hz": "点", "py": "diǎn", "pt": "Hora (relógio)", "cat": "Números & Tempo", "ex_zh": "现在三点。", "ex_py": "xiàn zài sān diǎn .", "ex_pt": "Agora são três horas."},
    {"hz": "分钟", "py": "fēn zhōng", "pt": "Minuto", "cat": "Números & Tempo", "ex_zh": "等我十分钟。", "ex_py": "děng wǒ shí fēn zhōng .", "ex_pt": "Espere por mim dez minutos."},
    {"hz": "年", "py": "nián", "pt": "Ano", "cat": "Números & Tempo", "ex_zh": "今年我学中文。", "ex_py": "jīn nián wǒ xué zhōng wén .", "ex_pt": "Este ano eu estudo chinês."},
    {"hz": "月", "py": "yuè", "pt": "Mês", "cat": "Números & Tempo", "ex_zh": "五月很暖和。", "ex_py": "wǔ yuè hěn nuǎn huo .", "ex_pt": "Maio é bem agradável."},
    {"hz": "岁", "py": "suì", "pt": "Anos de idade", "cat": "Números & Tempo", "ex_zh": "我二十岁。", "ex_py": "wǒ èr shí suì .", "ex_pt": "Eu tenho vinte anos."},

    # --- Verbos Essenciais ---
    {"hz": "是", "py": "shì", "pt": "Ser", "cat": "Verbos", "ex_zh": "我是巴西人。", "ex_py": "wǒ shì bā xī rén .", "ex_pt": "Eu sou brasileiro(a)."},
    {"hz": "有", "py": "yǒu", "pt": "Ter / Haver", "cat": "Verbos", "ex_zh": "我有一只猫。", "ex_py": "wǒ yǒu yī zhī māo .", "ex_pt": "Eu tenho um gato."},
    {"hz": "在", "py": "zài", "pt": "Estar em", "cat": "Verbos", "ex_zh": "我在家。", "ex_py": "wǒ zài jiā .", "ex_pt": "Eu estou em casa."},
    {"hz": "叫", "py": "jiào", "pt": "Chamar-se", "cat": "Verbos", "ex_zh": "我叫安娜。", "ex_py": "wǒ jiào ān nà .", "ex_pt": "Meu nome é Anna."},
    {"hz": "来", "py": "lái", "pt": "Vir", "cat": "Verbos", "ex_zh": "他明天来。", "ex_py": "tā míng tiān lái .", "ex_pt": "Ele vem amanhã."},
    {"hz": "去", "py": "qù", "pt": "Ir", "cat": "Verbos", "ex_zh": "我去学校。", "ex_py": "wǒ qù xué xiào .", "ex_pt": "Eu vou para a escola."},
    {"hz": "回", "py": "huí", "pt": "Voltar", "cat": "Verbos", "ex_zh": "我想回家。", "ex_py": "wǒ xiǎng huí jiā .", "ex_pt": "Eu quero voltar para casa."},
    {"hz": "吃", "py": "chī", "pt": "Comer", "cat": "Verbos", "ex_zh": "我想吃米饭。", "ex_py": "wǒ xiǎng chī mǐ fàn .", "ex_pt": "Eu quero comer arroz."},
    {"hz": "喝", "py": "hē", "pt": "Beber", "cat": "Verbos", "ex_zh": "我喜欢喝茶。", "ex_py": "wǒ xǐ huan hē chá .", "ex_pt": "Eu gosto de beber chá."},
    {"hz": "看", "py": "kàn", "pt": "Ver / Ler / Assistir", "cat": "Verbos", "ex_zh": "我喜欢看书。", "ex_py": "wǒ xǐ huan kàn shū .", "ex_pt": "Eu gosto de ler livros."},
    {"hz": "听", "py": "tīng", "pt": "Ouvir", "cat": "Verbos", "ex_zh": "我喜欢听音乐。", "ex_py": "wǒ xǐ huan tīng yīn yuè .", "ex_pt": "Eu gosto de ouvir música."},
    {"hz": "说", "py": "shuō", "pt": "Falar / Dizer", "cat": "Verbos", "ex_zh": "我会说一点中文。", "ex_py": "wǒ huì shuō yī diǎn zhōng wén .", "ex_pt": "Eu sei falar um pouco de chinês."},
    {"hz": "读", "py": "dú", "pt": "Ler em voz alta", "cat": "Verbos", "ex_zh": "请跟我读。", "ex_py": "qǐng gēn wǒ dú .", "ex_pt": "Por favor, leia comigo."},
    {"hz": "写", "py": "xiě", "pt": "Escrever", "cat": "Verbos", "ex_zh": "我会写汉字。", "ex_py": "wǒ huì xiě hàn zì .", "ex_pt": "Eu sei escrever Hanzi."},
    {"hz": "学习", "py": "xué xí", "pt": "Estudar / Aprender", "cat": "Verbos", "ex_zh": "我在学习汉语。", "ex_py": "wǒ zài xué xí hàn yǔ .", "ex_pt": "Estou estudando mandarim."},
    {"hz": "工作", "py": "gōng zuò", "pt": "Trabalhar / Trabalho", "cat": "Verbos", "ex_zh": "我在北京工作。", "ex_py": "wǒ zài běi jīng gōng zuò .", "ex_pt": "Eu trabalho em Pequim."},
    {"hz": "做", "py": "zuò", "pt": "Fazer", "cat": "Verbos", "ex_zh": "你在做什么？", "ex_py": "nǐ zài zuò shén me ?", "ex_pt": "O que você está fazendo?"},
    {"hz": "买", "py": "mǎi", "pt": "Comprar", "cat": "Verbos", "ex_zh": "我想买水果。", "ex_py": "wǒ xiǎng mǎi shuǐ guǒ .", "ex_pt": "Eu quero comprar frutas."},
    {"hz": "想", "py": "xiǎng", "pt": "Querer / Pensar / Sentir falta", "cat": "Verbos", "ex_zh": "我想去中国。", "ex_py": "wǒ xiǎng qù zhōng guó .", "ex_pt": "Eu quero ir para a China."},
    {"hz": "要", "py": "yào", "pt": "Querer / Pedir / Precisar", "cat": "Verbos", "ex_zh": "我要一杯水。", "ex_py": "wǒ yào yī bēi shuǐ .", "ex_pt": "Eu quero um copo de água."},
    {"hz": "会", "py": "huì", "pt": "Saber fazer (habilidade)", "cat": "Verbos", "ex_zh": "我会说汉语。", "ex_py": "wǒ huì shuō hàn yǔ .", "ex_pt": "Eu sei falar mandarim."},
    {"hz": "能", "py": "néng", "pt": "Poder / Ser capaz", "cat": "Verbos", "ex_zh": "你能帮我吗？", "ex_py": "nǐ néng bāng wǒ ma ?", "ex_pt": "Você pode me ajudar?"},
    {"hz": "可以", "py": "kě yǐ", "pt": "Poder (permissão)", "cat": "Verbos", "ex_zh": "我可以坐这里吗？", "ex_py": "wǒ kě yǐ zuò zhè lǐ ma ?", "ex_pt": "Posso sentar aqui?"},
    {"hz": "喜欢", "py": "xǐ huan", "pt": "Gostar", "cat": "Verbos", "ex_zh": "我很喜欢你。", "ex_py": "wǒ hěn xǐ huan nǐ .", "ex_pt": "Eu gosto muito de você."},
    {"hz": "爱", "py": "ài", "pt": "Amar", "cat": "Verbos", "ex_zh": "我爱我的家人。", "ex_py": "wǒ ài wǒ de jiā rén .", "ex_pt": "Eu amo minha família."},
    {"hz": "认识", "py": "rèn shi", "pt": "Conhecer (pessoa/caractere)", "cat": "Verbos", "ex_zh": "很高兴认识你！", "ex_py": "hěn gāo xìng rèn shi nǐ !", "ex_pt": "Muito prazer em conhecer você!"},
    {"hz": "坐", "py": "zuò", "pt": "Sentar / Pegar (transporte)", "cat": "Verbos", "ex_zh": "我坐飞机去北京。", "ex_py": "wǒ zuò fēi jī qù běi jīng .", "ex_pt": "Eu vou de avião para Pequim."},
    {"hz": "住", "py": "zhù", "pt": "Morar / Ficar hospedado", "cat": "Verbos", "ex_zh": "我住在巴西。", "ex_py": "wǒ zhù zài bā xī .", "ex_pt": "Eu moro no Brasil."},
    {"hz": "睡觉", "py": "shuì jiào", "pt": "Dormir", "cat": "Verbos", "ex_zh": "我十一点睡觉。", "ex_py": "wǒ shí yī diǎn shuì jiào .", "ex_pt": "Eu vou dormir às onze."},
    {"hz": "打电话", "py": "dǎ diàn huà", "pt": "Fazer uma ligação", "cat": "Verbos", "ex_zh": "他在打电话。", "ex_py": "tā zài dǎ diàn huà .", "ex_pt": "Ele está no telefone."},

    # --- Comida, Bebida & Objetos ---
    {"hz": "水", "py": "shuǐ", "pt": "Água", "cat": "Comida & Coisas", "ex_zh": "请给我一杯水。", "ex_py": "qǐng gěi wǒ yī bēi shuǐ .", "ex_pt": "Por favor, me dê um copo de água."},
    {"hz": "茶", "py": "chá", "pt": "Chá", "cat": "Comida & Coisas", "ex_zh": "我喜欢喝绿茶。", "ex_py": "wǒ xǐ huan hē lǜ chá .", "ex_pt": "Eu gosto de beber chá verde."},
    {"hz": "咖啡", "py": "kā fēi", "pt": "Café", "cat": "Comida & Coisas", "ex_zh": "我要一杯冰咖啡。", "ex_py": "wǒ yào yī bēi bīng kā fēi .", "ex_pt": "Eu quero um café gelado."},
    {"hz": "米饭", "py": "mǐ fàn", "pt": "Arroz cozido", "cat": "Comida & Coisas", "ex_zh": "我要一碗米饭。", "ex_py": "wǒ yào yī wǎn mǐ fàn .", "ex_pt": "Eu quero uma tigela de arroz."},
    {"hz": "菜", "py": "cài", "pt": "Prato / Legume", "cat": "Comida & Coisas", "ex_zh": "中国菜很好吃。", "ex_py": "zhōng guó cài hěn hǎo chī .", "ex_pt": "Comida chinesa é muito gostosa."},
    {"hz": "水果", "py": "shuǐ guǒ", "pt": "Fruta", "cat": "Comida & Coisas", "ex_zh": "我每天吃水果。", "ex_py": "wǒ měi tiān chī shuǐ guǒ .", "ex_pt": "Eu como fruta todo dia."},
    {"hz": "苹果", "py": "píng guǒ", "pt": "Maçã", "cat": "Comida & Coisas", "ex_zh": "这个苹果很甜。", "ex_py": "zhè gè píng guǒ hěn tián .", "ex_pt": "Esta maçã é bem doce."},
    {"hz": "杯子", "py": "bēi zi", "pt": "Copo / Xícara", "cat": "Comida & Coisas", "ex_zh": "这是我的杯子。", "ex_py": "zhè shì wǒ de bēi zi .", "ex_pt": "Este é o meu copo."},
    {"hz": "钱", "py": "qián", "pt": "Dinheiro", "cat": "Comida & Coisas", "ex_zh": "这个多少钱？", "ex_py": "zhè gè duō shǎo qián ?", "ex_pt": "Quanto custa isto?"},
    {"hz": "块", "py": "kuài", "pt": "Yuan (dinheiro falado)", "cat": "Comida & Coisas", "ex_zh": "一共二十块。", "ex_py": "yī gòng èr shí kuài .", "ex_pt": "Ao todo dá vinte yuans."},
    {"hz": "书", "py": "shū", "pt": "Livro", "cat": "Comida & Coisas", "ex_zh": "我在看书。", "ex_py": "wǒ zài kàn shū .", "ex_pt": "Estou lendo um livro."},
    {"hz": "电脑", "py": "diàn nǎo", "pt": "Computador", "cat": "Comida & Coisas", "ex_zh": "这是我的电脑。", "ex_py": "zhè shì wǒ de diàn nǎo .", "ex_pt": "Este é o meu computador."},
    {"hz": "电影", "py": "diàn yǐng", "pt": "Filme", "cat": "Comida & Coisas", "ex_zh": "我们去看电影吧。", "ex_py": "wǒ men qù kàn diàn yǐng ba .", "ex_pt": "Vamos assistir a um filme!"},
    {"hz": "衣服", "py": "yī fu", "pt": "Roupa", "cat": "Comida & Coisas", "ex_zh": "这件衣服很漂亮。", "ex_py": "zhè jiàn yī fu hěn piào liang .", "ex_pt": "Esta roupa é muito bonita."},
    {"hz": "猫", "py": "māo", "pt": "Gato", "cat": "Comida & Coisas", "ex_zh": "小猫很可爱。", "ex_py": "xiǎo māo hěn kě ài .", "ex_pt": "O gatinho é muito fofo."},
    {"hz": "狗", "py": "gǒu", "pt": "Cachorro", "cat": "Comida & Coisas", "ex_zh": "我喜欢小狗。", "ex_py": "wǒ xǐ huan xiǎo gǒu .", "ex_pt": "Eu gosto de cachorrinhos."},
    {"hz": "东西", "py": "dōng xi", "pt": "Coisa / Objeto", "cat": "Comida & Coisas", "ex_zh": "我去买东西。", "ex_py": "wǒ qù mǎi dōng xi .", "ex_pt": "Eu vou fazer compras."},
    {"hz": "汉语", "py": "hàn yǔ", "pt": "Língua chinesa (mandarim)", "cat": "Comida & Coisas", "ex_zh": "汉语很有意思。", "ex_py": "hàn yǔ hěn yǒu yì si .", "ex_pt": "Mandarim é muito interessante."},

    # --- Lugares & Transporte ---
    {"hz": "家", "py": "jiā", "pt": "Casa / Família", "cat": "Lugares", "ex_zh": "我在家休息。", "ex_py": "wǒ zài jiā xiū xi .", "ex_pt": "Estou descansando em casa."},
    {"hz": "学校", "py": "xué xiào", "pt": "Escola", "cat": "Lugares", "ex_zh": "学校离这里很近。", "ex_py": "xué xiào lí zhè lǐ hěn jìn .", "ex_pt": "A escola é bem perto daqui."},
    {"hz": "饭店", "py": "fàn diàn", "pt": "Restaurante / Hotel", "cat": "Lugares", "ex_zh": "这家饭店很好吃。", "ex_py": "zhè jiā fàn diàn hěn hǎo chī .", "ex_pt": "Este restaurante é muito bom."},
    {"hz": "商店", "py": "shāng diàn", "pt": "Loja", "cat": "Lugares", "ex_zh": "商店九点开门。", "ex_py": "shāng diàn jiǔ diǎn kāi mén .", "ex_pt": "A loja abre às nove."},
    {"hz": "医院", "py": "yī yuàn", "pt": "Hospital", "cat": "Lugares", "ex_zh": "他在医院工作。", "ex_py": "tā zài yī yuàn gōng zuò .", "ex_pt": "Ele trabalha no hospital."},
    {"hz": "中国", "py": "zhōng guó", "pt": "China", "cat": "Lugares", "ex_zh": "我想去中国旅游。", "ex_py": "wǒ xiǎng qù zhōng guó lǚ yóu .", "ex_pt": "Eu quero viajar para a China."},
    {"hz": "北京", "py": "běi jīng", "pt": "Pequim", "cat": "Lugares", "ex_zh": "北京很大。", "ex_py": "běi jīng hěn dà .", "ex_pt": "Pequim é muito grande."},
    {"hz": "飞机", "py": "fēi jī", "pt": "Avião", "cat": "Lugares", "ex_zh": "飞机十点起飞。", "ex_py": "fēi jī shí diǎn qǐ fēi .", "ex_pt": "O avião decola às dez."},
    {"hz": "出租车", "py": "chū zū chē", "pt": "Táxi", "cat": "Lugares", "ex_zh": "我们坐出租车吧。", "ex_py": "wǒ men zuò chū zū chē ba .", "ex_pt": "Vamos de táxi!"},
    {"hz": "前面", "py": "qián miàn", "pt": "Na frente", "cat": "Lugares", "ex_zh": "洗手间在前面。", "ex_py": "xǐ shǒu jiān zài qián miàn .", "ex_pt": "O banheiro fica ali na frente."},
    {"hz": "后面", "py": "hòu miàn", "pt": "Atrás", "cat": "Lugares", "ex_zh": "学校在后面。", "ex_py": "xué xiào zài hòu miàn .", "ex_pt": "A escola fica atrás."},
    {"hz": "里面", "py": "lǐ miàn", "pt": "Dentro", "cat": "Lugares", "ex_zh": "里面很暖和。", "ex_py": "lǐ miàn hěn nuǎn huo .", "ex_pt": "Lá dentro está quentinho."},

    # --- Adjetivos & Clima ---
    {"hz": "好", "py": "hǎo", "pt": "Bom / Bem", "cat": "Adjetivos & Clima", "ex_zh": "我很好。", "ex_py": "wǒ hěn hǎo .", "ex_pt": "Eu estou muito bem."},
    {"hz": "大", "py": "dà", "pt": "Grande", "cat": "Adjetivos & Clima", "ex_zh": "这个苹果很大。", "ex_py": "zhè gè píng guǒ hěn dà .", "ex_pt": "Esta maçã é muito grande."},
    {"hz": "小", "py": "xiǎo", "pt": "Pequeno", "cat": "Adjetivos & Clima", "ex_zh": "小猫很可爱。", "ex_py": "xiǎo māo hěn kě ài .", "ex_pt": "O gatinho é muito fofo."},
    {"hz": "多", "py": "duō", "pt": "Muito(s)", "cat": "Adjetivos & Clima", "ex_zh": "人很多。", "ex_py": "rén hěn duō .", "ex_pt": "Há muita gente."},
    {"hz": "少", "py": "shǎo", "pt": "Pouco(s)", "cat": "Adjetivos & Clima", "ex_zh": "少糖，谢谢。", "ex_py": "shǎo táng , xiè xie .", "ex_pt": "Pouco açúcar, obrigado(a)."},
    {"hz": "冷", "py": "lěng", "pt": "Frio", "cat": "Adjetivos & Clima", "ex_zh": "今天很冷。", "ex_py": "jīn tiān hěn lěng .", "ex_pt": "Hoje está muito frio."},
    {"hz": "热", "py": "rè", "pt": "Quente", "cat": "Adjetivos & Clima", "ex_zh": "今天太热了！", "ex_py": "jīn tiān tài rè le !", "ex_pt": "Hoje está quente demais!"},
    {"hz": "高兴", "py": "gāo xìng", "pt": "Feliz / Contente", "cat": "Adjetivos & Clima", "ex_zh": "我今天很高兴。", "ex_py": "wǒ jīn tiān hěn gāo xìng .", "ex_pt": "Hoje estou muito feliz."},
    {"hz": "漂亮", "py": "piào liang", "pt": "Bonito(a)", "cat": "Adjetivos & Clima", "ex_zh": "这朵花很漂亮。", "ex_py": "zhè duǒ huā hěn piào liang .", "ex_pt": "Esta flor é muito bonita."},
    {"hz": "好吃", "py": "hǎo chī", "pt": "Gostoso / Delicioso", "cat": "Adjetivos & Clima", "ex_zh": "饺子很好吃！", "ex_py": "jiǎo zi hěn hǎo chī !", "ex_pt": "Guioza é muito gostoso!"},
    {"hz": "贵", "py": "guì", "pt": "Caro", "cat": "Adjetivos & Clima", "ex_zh": "太贵了！", "ex_py": "tài guì le !", "ex_pt": "Está caro demais!"},
    {"hz": "便宜", "py": "pián yi", "pt": "Barato", "cat": "Adjetivos & Clima", "ex_zh": "这个很便宜。", "ex_py": "zhè gè hěn pián yi .", "ex_pt": "Este é bem barato."},
    {"hz": "天气", "py": "tiān qì", "pt": "Clima / Tempo", "cat": "Adjetivos & Clima", "ex_zh": "今天天气怎么样？", "ex_py": "jīn tiān tiān qì zěn me yàng ?", "ex_pt": "Como está o tempo hoje?"},
    {"hz": "下雨", "py": "xià yǔ", "pt": "Chover", "cat": "Adjetivos & Clima", "ex_zh": "外面下雨了。", "ex_py": "wài miàn xià yǔ le .", "ex_pt": "Está chovendo lá fora."},

    # --- Partículas, Perguntas & Conectores ---
    {"hz": "不", "py": "bù", "pt": "Não", "cat": "Gramática & Perguntas", "ex_zh": "我不喝咖啡。", "ex_py": "wǒ bù hē kā fēi .", "ex_pt": "Eu não bebo café."},
    {"hz": "没", "py": "méi", "pt": "Não (ter / passado)", "cat": "Gramática & Perguntas", "ex_zh": "我没有钱。", "ex_py": "wǒ méi yǒu qián .", "ex_pt": "Eu não tenho dinheiro."},
    {"hz": "很", "py": "hěn", "pt": "Muito (liga adjetivos)", "cat": "Gramática & Perguntas", "ex_zh": "我很好。", "ex_py": "wǒ hěn hǎo .", "ex_pt": "Eu estou bem."},
    {"hz": "太", "py": "tài", "pt": "Demais / Muito", "cat": "Gramática & Clima" if False else "Gramática & Perguntas", "ex_zh": "太棒了！", "ex_py": "tài bàng le !", "ex_pt": "Incrível demais!"},
    {"hz": "都", "py": "dōu", "pt": "Todos / Ambos", "cat": "Gramática & Perguntas", "ex_zh": "我们都是学生。", "ex_py": "wǒ men dōu shì xué sheng .", "ex_pt": "Nós todos somos estudantes."},
    {"hz": "和", "py": "hé", "pt": "E (liga substantivos)", "cat": "Gramática & Perguntas", "ex_zh": "爸爸和妈妈。", "ex_py": "bà ba hé mā ma .", "ex_pt": "Papai e mamãe."},
    {"hz": "的", "py": "de", "pt": "De (posse)", "cat": "Gramática & Perguntas", "ex_zh": "我的书。", "ex_py": "wǒ de shū .", "ex_pt": "Meu livro."},
    {"hz": "了", "py": "le", "pt": "Partícula de ação concluída / mudança", "cat": "Gramática & Perguntas", "ex_zh": "我买了苹果。", "ex_py": "wǒ mǎi le píng guǒ .", "ex_pt": "Eu comprei maçãs."},
    {"hz": "吗", "py": "ma", "pt": "Partícula de pergunta (Sim/Não)", "cat": "Gramática & Perguntas", "ex_zh": "你好吗？", "ex_py": "nǐ hǎo ma ?", "ex_pt": "Tudo bem com você?"},
    {"hz": "呢", "py": "ne", "pt": "E quanto a...?", "cat": "Gramática & Perguntas", "ex_zh": "我很好，你呢？", "ex_py": "wǒ hěn hǎo , nǐ ne ?", "ex_pt": "Estou bem, e você?"},
    {"hz": "什么", "py": "shén me", "pt": "O quê / Qual", "cat": "Gramática & Perguntas", "ex_zh": "你想吃什么？", "ex_py": "nǐ xiǎng chī shén me ?", "ex_pt": "O que você quer comer?"},
    {"hz": "谁", "py": "shéi", "pt": "Quem", "cat": "Gramática & Perguntas", "ex_zh": "他是谁？", "ex_py": "tā shì shéi ?", "ex_pt": "Quem é ele?"},
    {"hz": "哪儿", "py": "nǎr", "pt": "Onde", "cat": "Gramática & Perguntas", "ex_zh": "你在哪儿？", "ex_py": "nǐ zài nǎr ?", "ex_pt": "Onde você está?"},
    {"hz": "几", "py": "jǐ", "pt": "Quantos (pequeno nº)", "cat": "Gramática & Perguntas", "ex_zh": "你几岁？", "ex_py": "nǐ jǐ suì ?", "ex_pt": "Quantos anos você tem?"},
    {"hz": "多少", "py": "duō shǎo", "pt": "Quanto(s)", "cat": "Gramática & Perguntas", "ex_zh": "这个多少钱？", "ex_py": "zhè gè duō shǎo qián ?", "ex_pt": "Quanto custa isto?"},
    {"hz": "怎么样", "py": "zěn me yàng", "pt": "Como está / Que tal?", "cat": "Gramática & Perguntas", "ex_zh": "今天天气怎么样？", "ex_py": "jīn tiān tiān qì zěn me yàng ?", "ex_pt": "Como está o clima hoje?"},
    {"hz": "这", "py": "zhè", "pt": "Este / Isto", "cat": "Gramática & Perguntas", "ex_zh": "这是我的猫。", "ex_py": "zhè shì wǒ de māo .", "ex_pt": "Este é o meu gato."},
    {"hz": "那", "py": "nà", "pt": "Aquele / Aquilo", "cat": "Gramática & Perguntas", "ex_zh": "那是什么？", "ex_py": "nà shì shén me ?", "ex_pt": "O que é aquilo?"},
    {"hz": "个", "py": "gè", "pt": "Classificador geral", "cat": "Gramática & Perguntas", "ex_zh": "一个人。", "ex_py": "yī gè rén .", "ex_pt": "Uma pessoa."},
    {"hz": "一点", "py": "yī diǎn", "pt": "Um pouco", "cat": "Gramática & Perguntas", "ex_zh": "请说慢一点。", "ex_py": "qǐng shuō màn yī diǎn .", "ex_pt": "Por favor, fale um pouco mais devagar."},
]


HSK1_GRAMMAR = [
    {
        "id": "g-shi",
        "title": "是 (shì) — O verbo 'Ser'",
        "tag": "Base",
        "formula": "Sujeito + 是 + Substantivo",
        "desc": "No mandarim os verbos NÃO mudam de conjugação! 是 serve para 'sou, é, somos, são'. Atenção: não use 是 antes de adjetivos (para adjetivos usamos 很).",
        "examples": [
            {"zh": "我是巴西人。", "py": "wǒ shì bā xī rén .", "pt": "Eu sou brasileiro(a)."},
            {"zh": "她是我妈妈。", "py": "tā shì wǒ mā ma .", "pt": "Ela é a minha mãe."},
        ],
    },
    {
        "id": "g-ma",
        "title": "吗 (ma) — Perguntas de Sim ou Não",
        "tag": "Perguntas",
        "formula": "Frase afirmativa + 吗 ？",
        "desc": "Para transformar qualquer frase em pergunta de Sim/Não, basta colocar 吗 no final. Não precisa inverter nenhuma palavra!",
        "examples": [
            {"zh": "你好吗？", "py": "nǐ hǎo ma ?", "pt": "Você está bem?"},
            {"zh": "你喜欢喝茶吗？", "py": "nǐ xǐ huan hē chá ma ?", "pt": "Você gosta de beber chá?"},
        ],
    },
    {
        "id": "g-hen",
        "title": "很 (hěn) — Ligando Sujeito + Adjetivo",
        "tag": "Base",
        "formula": "Sujeito + 很 + Adjetivo",
        "desc": "Em chinês, raramente dizemos '我好' sozinho. Colocamos 很 antes do adjetivo para a frase soar natural (nem sempre significa 'muito' forte).",
        "examples": [
            {"zh": "我很好。", "py": "wǒ hěn hǎo .", "pt": "Eu estou bem."},
            {"zh": "今天很热。", "py": "jīn tiān hěn rè .", "pt": "Hoje está quente."},
        ],
    },
    {
        "id": "g-bu-mei",
        "title": "不 (bù) vs 没 (méi) — Como dizer 'Não'",
        "tag": "Negação",
        "formula": "不 + Verbo/Adjetivo  |  没有 (não ter)",
        "desc": "Use 不 para negar hábitos, presente, futuro e o verbo 是 (不是). Use 没 para negar o verbo 有 (没有 = não ter) ou ações que não aconteceram no passado.",
        "examples": [
            {"zh": "我不是中国人。", "py": "wǒ bù shì zhōng guó rén .", "pt": "Eu não sou chinês(a)."},
            {"zh": "我没有猫。", "py": "wǒ méi yǒu māo .", "pt": "Eu não tenho gato."},
        ],
    },
    {
        "id": "g-de",
        "title": "的 (de) — Indicando Posse ('meu', 'seu')",
        "tag": "Posse",
        "formula": "Dono + 的 + Coisa",
        "desc": "Colocar 的 depois de um pronome transforma em possessivo: 我的 (meu), 你的 (seu), 她的 (dela). Com família próxima, às vezes pode omitir: 我妈妈.",
        "examples": [
            {"zh": "这是我的书。", "py": "zhè shì wǒ de shū .", "pt": "Este é o meu livro."},
            {"zh": "她是我的好朋友。", "py": "tā shì wǒ de hǎo péng you .", "pt": "Ela é minha boa amiga."},
        ],
    },
    {
        "id": "g-ge",
        "title": "个 (gè) — Classificadores (Números + Substantivos)",
        "tag": "Números",
        "formula": "Número + Classificador + Substantivo",
        "desc": "Entre um número e um objeto, o chinês usa uma palavra de medida (classificador). 个 é o coringa geral! Para copos usamos 杯 (bēi) e para tigelas 碗 (wǎn).",
        "examples": [
            {"zh": "一个人。", "py": "yī gè rén .", "pt": "Uma pessoa."},
            {"zh": "两杯咖啡。", "py": "liǎng bēi kā fēi .", "pt": "Dois cafés."},
        ],
    },
    {
        "id": "g-wh",
        "title": "什么 / 谁 / 哪儿 — Perguntas sem mudar a ordem",
        "tag": "Perguntas",
        "formula": "Coloque a palavra interrogativa no lugar da resposta",
        "desc": "Diferente do português e do inglês, você NÃO move 'o quê' ou 'onde' para o começo da frase. Ela fica exatamente onde a resposta vai entrar!",
        "examples": [
            {"zh": "你叫什么名字？", "py": "nǐ jiào shén me míng zi ?", "pt": "Qual é o seu nome? (lit: Você chama QUE nome?)"},
            {"zh": "你在哪儿？", "py": "nǐ zài nǎr ?", "pt": "Onde você está? (lit: Você está ONDE?)"},
        ],
    },
    {
        "id": "g-zai",
        "title": "在 (zài) — Estar em um lugar / Ação em andamento",
        "tag": "Verbos",
        "formula": "Sujeito + 在 + Lugar  |  Sujeito + 在 + Verbo",
        "desc": "Antes de um lugar, 在 significa 'estar em'. Antes de um verbo, funciona como o nosso gerúndio ('estou estudando').",
        "examples": [
            {"zh": "我在家。", "py": "wǒ zài jiā .", "pt": "Eu estou em casa."},
            {"zh": "我在学习中文。", "py": "wǒ zài xué xí zhōng wén .", "pt": "Estou estudando chinês."},
        ],
    },
    {
        "id": "g-xiang-yao",
        "title": "想 (xiǎng) vs 要 (yào) — Querer e Pedir",
        "tag": "Verbos",
        "formula": "我 + 想/要 + Verbo ou Item",
        "desc": "想 é um desejo mais suave ('eu gostaria de...'). 要 é mais direto e perfeito para fazer pedidos em cafés e restaurantes ('eu vou querer um...').",
        "examples": [
            {"zh": "我想喝水。", "py": "wǒ xiǎng hē shuǐ .", "pt": "Eu gostaria de beber água."},
            {"zh": "我要一杯冰咖啡。", "py": "wǒ yào yī bēi bīng kā fēi .", "pt": "Eu quero um café gelado."},
        ],
    },
    {
        "id": "g-tai-le",
        "title": "太…了 (tài…le) — 'Demais!'",
        "tag": "Expressões",
        "formula": "太 + Adjetivo + 了！",
        "desc": "Estrutura super usada no dia a dia tanto para elogiar quanto para reclamar de algo exagerado.",
        "examples": [
            {"zh": "太好吃了！", "py": "tài hǎo chī le !", "pt": "Está delicioso demais!"},
            {"zh": "太贵了！", "py": "tài guì le !", "pt": "Está caro demais!"},
        ],
    },
    {
        "id": "g-ne",
        "title": "呢 (ne) — 'E você? / E quanto a...?'",
        "tag": "Perguntas",
        "formula": "Pessoa/Coisa + 呢 ？",
        "desc": "Jeito super curto e educado de devolver uma pergunta sem precisar repetir a frase inteira.",
        "examples": [
            {"zh": "我很好，你呢？", "py": "wǒ hěn hǎo , nǐ ne ?", "pt": "Eu estou muito bem, e você?"},
            {"zh": "我的杯子呢？", "py": "wǒ de bēi zi ne ?", "pt": "E o meu copo (onde está)?"},
        ],
    },
    {
        "id": "g-hui-keyi",
        "title": "会 (huì) vs 可以 (kě yǐ) — Saber vs Poder",
        "tag": "Verbos",
        "formula": "会 + habilidade aprendida  |  可以 + pedido de permissão",
        "desc": "Use 会 para habilidades que você aprendeu (falar chinês, nadar). Use 可以 para pedir permissão ('posso...?').",
        "examples": [
            {"zh": "我会说一点中文。", "py": "wǒ huì shuō yī diǎn zhōng wén .", "pt": "Eu sei falar um pouco de chinês."},
            {"zh": "可以便宜一点吗？", "py": "kě yǐ pián yi yī diǎn ma ?", "pt": "Pode fazer um pouco mais barato?"},
        ],
    },
    {
        "id": "g-le",
        "title": "了 (le) — Mudança de estado ou ação concluída",
        "tag": "Partículas",
        "formula": "Verbo + 了  |  Frase + 了",
        "desc": "No HSK 1, 了 indica que algo mudou agora ('começou a chover') ou já foi concluído ('eu comprei').",
        "examples": [
            {"zh": "下雨了。", "py": "xià yǔ le .", "pt": "Começou a chover."},
            {"zh": "我买了苹果。", "py": "wǒ mǎi le píng guǒ .", "pt": "Eu comprei maçãs."},
        ],
    },
    {
        "id": "g-ba",
        "title": "吧 (ba) — Sugestão gentil ('Vamos...!')",
        "tag": "Partículas",
        "formula": "Frase + 吧！",
        "desc": "Colocar 吧 no final deixa a frase mais leve, amigável e com tom de convite ou sugestão.",
        "examples": [
            {"zh": "我们一起去吧！", "py": "wǒ men yī qǐ qù ba !", "pt": "Vamos juntos!"},
            {"zh": "我们吃饺子吧。", "py": "wǒ men chī jiǎo zi ba .", "pt": "Vamos comer guioza!"},
        ],
    },
    {
        "id": "g-order",
        "title": "Ordem da Frase no Mandarim",
        "tag": "Base",
        "formula": "Sujeito + Tempo + Lugar + Verbo + Objeto",
        "desc": "Regra de ouro: o TEMPO e o LUGAR quase sempre vêm ANTES do verbo em chinês (diferente do português).",
        "examples": [
            {"zh": "我明天在家学习中文。", "py": "wǒ míng tiān zài jiā xué xí zhōng wén .", "pt": "Eu amanhã em casa estudo chinês."},
            {"zh": "我七点起床。", "py": "wǒ qī diǎn qǐ chuáng .", "pt": "Eu acordo às sete."},
        ],
    },
]


HSK1_EXAMS = [
    {
        "id": "exam-hsk1-01",
        "title": "Simulado Oficial HSK 1 · Modelo 01 (Iniciante)",
        "desc": "12 questões no formato oficial HSK 1: 6 de Compreensão Auditiva (com áudio nativo) + 6 de Leitura. Aprovação: 120 / 200.",
        "questions": [
            # Listening Part (6 questions)
            {
                "section": "listening",
                "type": "tf",
                "prompt": "Ouça a frase em mandarim. Ela significa: \"Olá!\"?",
                "audio_zh": "你好！",
                "pinyin": "nǐ hǎo !",
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 0,
                "explain": "你好 (nǐ hǎo) significa 'Olá!'.",
            },
            {
                "section": "listening",
                "type": "tf",
                "prompt": "Ouça a frase em mandarim. Ela significa: \"Eu sou chinês\"?",
                "audio_zh": "我是巴西人。",
                "pinyin": "wǒ shì bā xī rén .",
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 1,
                "explain": "我是巴西人 (wǒ shì bā xī rén) significa 'Eu sou brasileiro(a)', e não chinês.",
            },
            {
                "section": "listening",
                "type": "tf",
                "prompt": "Ouça a frase em mandarim. Ela significa: \"Obrigado(a)!\"?",
                "audio_zh": "谢谢你！",
                "pinyin": "xiè xie nǐ !",
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 0,
                "explain": "谢谢你 (xiè xie nǐ) significa 'Obrigado(a) a você!'.",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça o áudio e escolha o que a pessoa quer pedir:",
                "audio_zh": "我要一杯冰咖啡。",
                "pinyin": "wǒ yào yī bēi bīng kā fēi .",
                "options": ["Um copo de água quente", "Um café gelado", "Uma tigela de arroz"],
                "answer": 1,
                "explain": "冰咖啡 (bīng kā fēi) = café gelado; 一杯 = um copo/xícara.",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça a pergunta em mandarim e escolha a resposta mais natural:",
                "audio_zh": "你叫什么名字？",
                "pinyin": "nǐ jiào shén me míng zi ?",
                "options": ["我叫安娜。(wǒ jiào ān nà)", "现在八点。(xiàn zài bā diǎn)", "太贵了！(tài guì le)"],
                "answer": 0,
                "explain": "A pergunta é 'Qual é o seu nome?' — a resposta certa é '我叫安娜' (Meu nome é Anna).",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça a frase e diga quantas pessoas há na família:",
                "audio_zh": "我家有四口人。",
                "pinyin": "wǒ jiā yǒu sì kǒu rén .",
                "options": ["Duas pessoas", "Três pessoas", "Quatro pessoas"],
                "answer": 2,
                "explain": "四 (sì) = quatro. 我家有四口人 = Minha família tem quatro pessoas.",
            },
            # Reading Part (6 questions)
            {
                "section": "reading",
                "type": "mc",
                "prompt": "O que significa a frase abaixo?",
                "reading_zh": "对不起。",
                "pinyin": "duì bu qǐ .",
                "options": ["De nada", "Desculpe / Sinto muito", "Até amanhã"],
                "answer": 1,
                "explain": "对不起 (duì bu qǐ) = Desculpe / Sinto muito.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Qual frase significa \"Quanto custa isto?\"?",
                "reading_zh": "Escolha a opção correta em mandarim:",
                "pinyin": "",
                "options": [
                    "这个多少钱？ (zhè gè duō shǎo qián ?)",
                    "今天星期几？ (jīn tiān xīng qī jǐ ?)",
                    "你在哪儿？ (nǐ zài nǎr ?)",
                ],
                "answer": 0,
                "explain": "多少钱 (duō shǎo qián) significa 'quanto custa / quanto dinheiro'.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Complete a lacuna:  我 ___ 学生。(Eu sou estudante.)",
                "reading_zh": "我 ___ 学生。",
                "pinyin": "wǒ ___ xué sheng .",
                "options": ["是 (shì)", "喝 (hē)", "冷 (lěng)"],
                "answer": 0,
                "explain": "是 (shì) é o verbo 'ser' usado para ligar sujeito + profissão/identidade.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Complete a lacuna para fazer uma pergunta:  你喜欢喝茶 ___ ？",
                "reading_zh": "你喜欢喝茶 ___ ？",
                "pinyin": "nǐ xǐ huan hē chá ___ ?",
                "options": ["的 (de)", "吗 (ma)", "个 (gè)"],
                "answer": 1,
                "explain": "吗 (ma) no final transforma qualquer frase em pergunta de Sim/Não.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Leia a frase e escolha a tradução correta:",
                "reading_zh": "今天天气很好。",
                "pinyin": "jīn tiān tiān qì hěn hǎo .",
                "options": ["Ontem choveu muito.", "Hoje o tempo está muito bom.", "Amanhã vou para Pequim."],
                "answer": 1,
                "explain": "今天 (hoje) + 天气 (tempo/clima) + 很好 (muito bom).",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Complete a lacuna:  我喜欢 ___ 书。(Eu gosto de ler livros.)",
                "reading_zh": "我喜欢 ___ 书。",
                "pinyin": "wǒ xǐ huan ___ shū .",
                "options": ["吃 (chī)", "看 (kàn)", "坐 (zuò)"],
                "answer": 1,
                "explain": "Em chinês, 'ler livros' é 看书 (kàn shū).",
            },
        ],
    },
    {
        "id": "exam-hsk1-02",
        "title": "Simulado Oficial HSK 1 · Modelo 02 (Dia a Dia & Compras)",
        "desc": "10 questões práticas sobre horas, restaurante, compras e direções. 5 de Audição + 5 de Leitura.",
        "questions": [
            {
                "section": "listening",
                "type": "tf",
                "prompt": "Ouça a frase. Ela significa: \"Agora são oito horas\"?",
                "audio_zh": "现在八点。",
                "pinyin": "xiàn zài bā diǎn .",
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 0,
                "explain": "现在 (agora) + 八点 (oito horas).",
            },
            {
                "section": "listening",
                "type": "tf",
                "prompt": "Ouça a frase. A pessoa está dizendo que está barato?",
                "audio_zh": "太贵了！",
                "pinyin": "tài guì le !",
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 1,
                "explain": "太贵了 (tài guì le) significa 'Está caro demais!' (barato é 便宜 pián yi).",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça o áudio. O que a pessoa está pedindo no restaurante?",
                "audio_zh": "请给我菜单。",
                "pinyin": "qǐng gěi wǒ cài dān .",
                "options": ["A conta", "O cardápio", "Um copo de chá"],
                "answer": 1,
                "explain": "菜单 (cài dān) = cardápio; 买单 (mǎi dān) = a conta.",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça a frase e diga onde a pessoa está:",
                "audio_zh": "我在家。",
                "pinyin": "wǒ zài jiā .",
                "options": ["Na escola", "No hospital", "Em casa"],
                "answer": 2,
                "explain": "在家 (zài jiā) = em casa.",
            },
            {
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça a frase. Como está o clima?",
                "audio_zh": "下雨了。",
                "pinyin": "xià yǔ le .",
                "options": ["Está chovendo", "Está muito frio", "Está muito quente"],
                "answer": 0,
                "explain": "下雨了 (xià yǔ le) = Está chovendo / Começou a chover.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Complete com o classificador correto:  两 ___ 水。(Dois copos de água.)",
                "reading_zh": "两 ___ 水。",
                "pinyin": "liǎng ___ shuǐ .",
                "options": ["杯 (bēi)", "岁 (suì)", "点 (diǎn)"],
                "answer": 0,
                "explain": "杯 (bēi) é o classificador para copos e xícaras.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "O que significa  请问，洗手间在哪儿？",
                "reading_zh": "请问，洗手间在哪儿？",
                "pinyin": "qǐng wèn , xǐ shǒu jiān zài nǎr ?",
                "options": [
                    "Com licença, onde fica o banheiro?",
                    "Com licença, que horas são?",
                    "Com licença, qual é o seu nome?",
                ],
                "answer": 0,
                "explain": "洗手间 (xǐ shǒu jiān) = banheiro; 在哪儿 (zài nǎr) = onde fica.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Complete:  我 ___ 喝咖啡。(Eu não bebo café.)",
                "reading_zh": "我 ___ 喝咖啡。",
                "pinyin": "wǒ ___ hē kā fēi .",
                "options": ["不 (bù)", "吗 (ma)", "和 (hé)"],
                "answer": 0,
                "explain": "不 (bù) nega hábitos e ações no presente.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "Qual é a resposta certa para  谢谢你！(xiè xie nǐ!)?",
                "reading_zh": "谢谢你！",
                "pinyin": "xiè xie nǐ !",
                "options": ["不客气！(bù kè qi)", "对不起！(duì bu qǐ)", "晚安！(wǎn ān)"],
                "answer": 0,
                "explain": "不客气 (bù kè qi) = 'De nada!'.",
            },
            {
                "section": "reading",
                "type": "mc",
                "prompt": "O que significa  我们一起去吧！",
                "reading_zh": "我们一起去吧！",
                "pinyin": "wǒ men yī qǐ qù ba !",
                "options": ["Vamos juntos!", "Eu vou dormir.", "Muito prazer!"],
                "answer": 0,
                "explain": "我们 (nós) + 一起 (juntos) + 去 (ir) + 吧 (sugestão: vamos!).",
            },
        ],
    },
]

HSK1_VOCAB.extend([{'hz': '非常', 'py': 'fēi cháng', 'pt': 'muito; extremamente', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“非常”。', 'ex_py': 'wǒ xué xí fēi cháng .', 'ex_pt': "Exemplo com 'muito; extremamente' (非常)."}, {'hz': '好看', 'py': 'hǎo kàn', 'pt': 'bonito; interessante', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“好看”。', 'ex_py': 'wǒ xué xí hǎo kàn .', 'ex_pt': "Exemplo com 'bonito; interessante' (好看)."}, {'hz': '好听', 'py': 'hǎo tīng', 'pt': 'agradável de ouvir', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“好听”。', 'ex_py': 'wǒ xué xí hǎo tīng .', 'ex_pt': "Exemplo com 'agradável de ouvir' (好听)."}, {'hz': '新', 'py': 'xīn', 'pt': 'novo', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“新”。', 'ex_py': 'wǒ xué xí xīn .', 'ex_pt': "Exemplo com 'novo' (新)."}, {'hz': '旧', 'py': 'jiù', 'pt': 'velho; antigo', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“旧”。', 'ex_py': 'wǒ xué xí jiù .', 'ex_pt': "Exemplo com 'velho; antigo' (旧)."}, {'hz': '真', 'py': 'zhēn', 'pt': 'verdadeiro; realmente', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“真”。', 'ex_py': 'wǒ xué xí zhēn .', 'ex_pt': "Exemplo com 'verdadeiro; realmente' (真)."}, {'hz': '快', 'py': 'kuài', 'pt': 'rápido', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“快”。', 'ex_py': 'wǒ xué xí kuài .', 'ex_pt': "Exemplo com 'rápido' (快)."}, {'hz': '慢', 'py': 'màn', 'pt': 'devagar; lento', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“慢”。', 'ex_py': 'wǒ xué xí màn .', 'ex_pt': "Exemplo com 'devagar; lento' (慢)."}, {'hz': '远', 'py': 'yuǎn', 'pt': 'longe', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“远”。', 'ex_py': 'wǒ xué xí yuǎn .', 'ex_pt': "Exemplo com 'longe' (远)."}, {'hz': '近', 'py': 'jìn', 'pt': 'perto', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“近”。', 'ex_py': 'wǒ xué xí jìn .', 'ex_pt': "Exemplo com 'perto' (近)."}, {'hz': '忙', 'py': 'máng', 'pt': 'ocupado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“忙”。', 'ex_py': 'wǒ xué xí máng .', 'ex_pt': "Exemplo com 'ocupado' (忙)."}, {'hz': '累', 'py': 'lèi', 'pt': 'cansado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“累”。', 'ex_py': 'wǒ xué xí lèi .', 'ex_pt': "Exemplo com 'cansado' (累)."}, {'hz': '饿', 'py': 'è', 'pt': 'com fome', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“饿”。', 'ex_py': 'wǒ xué xí è .', 'ex_pt': "Exemplo com 'com fome' (饿)."}, {'hz': '渴', 'py': 'kě', 'pt': 'com sede', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“渴”。', 'ex_py': 'wǒ xué xí kě .', 'ex_pt': "Exemplo com 'com sede' (渴)."}, {'hz': '饱', 'py': 'bǎo', 'pt': 'satisfeito; cheio', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“饱”。', 'ex_py': 'wǒ xué xí bǎo .', 'ex_pt': "Exemplo com 'satisfeito; cheio' (饱)."}, {'hz': '开心', 'py': 'kāi xīn', 'pt': 'feliz; alegre', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“开心”。', 'ex_py': 'wǒ xué xí kāi xīn .', 'ex_pt': "Exemplo com 'feliz; alegre' (开心)."}, {'hz': '难', 'py': 'nán', 'pt': 'difícil', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“难”。', 'ex_py': 'wǒ xué xí nán .', 'ex_pt': "Exemplo com 'difícil' (难)."}, {'hz': '容易', 'py': 'róng yì', 'pt': 'fácil', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“容易”。', 'ex_py': 'wǒ xué xí róng yì .', 'ex_pt': "Exemplo com 'fácil' (容易)."}, {'hz': '对', 'py': 'duì', 'pt': 'certo; correto', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“对”。', 'ex_py': 'wǒ xué xí duì .', 'ex_pt': "Exemplo com 'certo; correto' (对)."}, {'hz': '错', 'py': 'cuò', 'pt': 'errado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“错”。', 'ex_py': 'wǒ xué xí cuò .', 'ex_pt': "Exemplo com 'errado' (错)."}, {'hz': '长', 'py': 'cháng', 'pt': 'longo; comprido', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“长”。', 'ex_py': 'wǒ xué xí cháng .', 'ex_pt': "Exemplo com 'longo; comprido' (长)."}, {'hz': '短', 'py': 'duǎn', 'pt': 'curto', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“短”。', 'ex_py': 'wǒ xué xí duǎn .', 'ex_pt': "Exemplo com 'curto' (短)."}, {'hz': '高', 'py': 'gāo', 'pt': 'alto', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“高”。', 'ex_py': 'wǒ xué xí gāo .', 'ex_pt': "Exemplo com 'alto' (高)."}, {'hz': '白', 'py': 'bái', 'pt': 'branco', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“白”。', 'ex_py': 'wǒ xué xí bái .', 'ex_pt': "Exemplo com 'branco' (白)."}, {'hz': '黑', 'py': 'hēi', 'pt': 'preto', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“黑”。', 'ex_py': 'wǒ xué xí hēi .', 'ex_pt': "Exemplo com 'preto' (黑)."}, {'hz': '红', 'py': 'hóng', 'pt': 'vermelho', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“红”。', 'ex_py': 'wǒ xué xí hóng .', 'ex_pt': "Exemplo com 'vermelho' (红)."}, {'hz': '蓝', 'py': 'lán', 'pt': 'azul', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“蓝”。', 'ex_py': 'wǒ xué xí lán .', 'ex_pt': "Exemplo com 'azul' (蓝)."}, {'hz': '绿', 'py': 'lǜ', 'pt': 'verde', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“绿”。', 'ex_py': 'wǒ xué xí lǜ .', 'ex_pt': "Exemplo com 'verde' (绿)."}, {'hz': '黄', 'py': 'huáng', 'pt': 'amarelo', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“黄”。', 'ex_py': 'wǒ xué xí huáng .', 'ex_pt': "Exemplo com 'amarelo' (黄)."}, {'hz': '甜', 'py': 'tián', 'pt': 'doce', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“甜”。', 'ex_py': 'wǒ xué xí tián .', 'ex_pt': "Exemplo com 'doce' (甜)."}, {'hz': '辣', 'py': 'là', 'pt': 'apimentado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“辣”。', 'ex_py': 'wǒ xué xí là .', 'ex_pt': "Exemplo com 'apimentado' (辣)."}, {'hz': '晴天', 'py': 'qíng tiān', 'pt': 'dia ensolarado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“晴天”。', 'ex_py': 'wǒ xué xí qíng tiān .', 'ex_pt': "Exemplo com 'dia ensolarado' (晴天)."}, {'hz': '阴天', 'py': 'yīn tiān', 'pt': 'dia nublado', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“阴天”。', 'ex_py': 'wǒ xué xí yīn tiān .', 'ex_pt': "Exemplo com 'dia nublado' (阴天)."}, {'hz': '风', 'py': 'fēng', 'pt': 'vento', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“风”。', 'ex_py': 'wǒ xué xí fēng .', 'ex_pt': "Exemplo com 'vento' (风)."}, {'hz': '雪', 'py': 'xuě', 'pt': 'neve', 'cat': 'Adjetivos & Clima', 'ex_zh': '我学习“雪”。', 'ex_py': 'wǒ xué xí xuě .', 'ex_pt': "Exemplo com 'neve' (雪)."}, {'hz': '没事', 'py': 'méi shì', 'pt': 'não tem problema; tudo bem', 'cat': 'Saudações', 'ex_zh': '我学习“没事”。', 'ex_py': 'wǒ xué xí méi shì .', 'ex_pt': "Exemplo com 'não tem problema; tudo bem' (没事)."}, {'hz': '说话', 'py': 'shuō huà', 'pt': 'falar; conversar', 'cat': 'Saudações', 'ex_zh': '我学习“说话”。', 'ex_py': 'wǒ xué xí shuō huà .', 'ex_pt': "Exemplo com 'falar; conversar' (说话)."}, {'hz': '听见', 'py': 'tīng jiàn', 'pt': 'ouvir; escutar', 'cat': 'Saudações', 'ex_zh': '我学习“听见”。', 'ex_py': 'wǒ xué xí tīng jiàn .', 'ex_pt': "Exemplo com 'ouvir; escutar' (听见)."}, {'hz': '看见', 'py': 'kàn jiàn', 'pt': 'ver; enxergar', 'cat': 'Saudações', 'ex_zh': '我学习“看见”。', 'ex_py': 'wǒ xué xí kàn jiàn .', 'ex_pt': "Exemplo com 'ver; enxergar' (看见)."}, {'hz': '问', 'py': 'wèn', 'pt': 'perguntar', 'cat': 'Saudações', 'ex_zh': '我学习“问”。', 'ex_py': 'wǒ xué xí wèn .', 'ex_pt': "Exemplo com 'perguntar' (问)."}, {'hz': '回答', 'py': 'huí dá', 'pt': 'responder', 'cat': 'Saudações', 'ex_zh': '我学习“回答”。', 'ex_py': 'wǒ xué xí huí dá .', 'ex_pt': "Exemplo com 'responder' (回答)."}, {'hz': '告诉', 'py': 'gào su', 'pt': 'contar; avisar', 'cat': 'Saudações', 'ex_zh': '我学习“告诉”。', 'ex_py': 'wǒ xué xí gào su .', 'ex_pt': "Exemplo com 'contar; avisar' (告诉)."}, {'hz': '介绍', 'py': 'jiè shào', 'pt': 'apresentar', 'cat': 'Saudações', 'ex_zh': '我学习“介绍”。', 'ex_py': 'wǒ xué xí jiè shào .', 'ex_pt': "Exemplo com 'apresentar' (介绍)."}, {'hz': '欢迎', 'py': 'huān yíng', 'pt': 'bem-vindo', 'cat': 'Saudações', 'ex_zh': '我学习“欢迎”。', 'ex_py': 'wǒ xué xí huān yíng .', 'ex_pt': "Exemplo com 'bem-vindo' (欢迎)."}, {'hz': '早上好', 'py': 'zǎo shang hǎo', 'pt': 'bom dia', 'cat': 'Saudações', 'ex_zh': '我学习“早上好”。', 'ex_py': 'wǒ xué xí zǎo shang hǎo .', 'ex_pt': "Exemplo com 'bom dia' (早上好)."}, {'hz': '晚上好', 'py': 'wǎn shang hǎo', 'pt': 'boa noite (chegada)', 'cat': 'Saudações', 'ex_zh': '我学习“晚上好”。', 'ex_py': 'wǒ xué xí wǎn shang hǎo .', 'ex_pt': "Exemplo com 'boa noite (chegada)' (晚上好)."}, {'hz': '晚安', 'py': 'wǎn ān', 'pt': 'boa noite (dormir)', 'cat': 'Saudações', 'ex_zh': '我学习“晚安”。', 'ex_py': 'wǒ xué xí wǎn ān .', 'ex_pt': "Exemplo com 'boa noite (dormir)' (晚安)."}, {'hz': '您好', 'py': 'nín hǎo', 'pt': 'olá (formal)', 'cat': 'Saudações', 'ex_zh': '我学习“您好”。', 'ex_py': 'wǒ xué xí nín hǎo .', 'ex_pt': "Exemplo com 'olá (formal)' (您好)."}, {'hz': '给', 'py': 'gěi', 'pt': 'dar; para', 'cat': 'Saudações', 'ex_zh': '我学习“给”。', 'ex_py': 'wǒ xué xí gěi .', 'ex_pt': "Exemplo com 'dar; para' (给)."}, {'hz': '见', 'py': 'jiàn', 'pt': 'ver; encontrar', 'cat': 'Saudações', 'ex_zh': '我学习“见”。', 'ex_py': 'wǒ xué xí jiàn .', 'ex_pt': "Exemplo com 'ver; encontrar' (见)."}, {'hz': '帮忙', 'py': 'bāng máng', 'pt': 'ajudar', 'cat': 'Saudações', 'ex_zh': '我学习“帮忙”。', 'ex_py': 'wǒ xué xí bāng máng .', 'ex_pt': "Exemplo com 'ajudar' (帮忙)."}, {'hz': '谢谢你', 'py': 'xiè xie nǐ', 'pt': 'obrigado(a) a você', 'cat': 'Saudações', 'ex_zh': '我学习“谢谢你”。', 'ex_py': 'wǒ xué xí xiè xie nǐ .', 'ex_pt': "Exemplo com 'obrigado(a) a você' (谢谢你)."}, {'hz': '哥哥', 'py': 'gē ge', 'pt': 'irmão mais velho', 'cat': 'Pessoas', 'ex_zh': '我学习“哥哥”。', 'ex_py': 'wǒ xué xí gē ge .', 'ex_pt': "Exemplo com 'irmão mais velho' (哥哥)."}, {'hz': '弟弟', 'py': 'dì di', 'pt': 'irmão mais novo', 'cat': 'Pessoas', 'ex_zh': '我学习“弟弟”。', 'ex_py': 'wǒ xué xí dì di .', 'ex_pt': "Exemplo com 'irmão mais novo' (弟弟)."}, {'hz': '姐姐', 'py': 'jiě jie', 'pt': 'irmã mais velha', 'cat': 'Pessoas', 'ex_zh': '我学习“姐姐”。', 'ex_py': 'wǒ xué xí jiě jie .', 'ex_pt': "Exemplo com 'irmã mais velha' (姐姐)."}, {'hz': '妹妹', 'py': 'mèi mei', 'pt': 'irmã mais nova', 'cat': 'Pessoas', 'ex_zh': '我学习“妹妹”。', 'ex_py': 'wǒ xué xí mèi mei .', 'ex_pt': "Exemplo com 'irmã mais nova' (妹妹)."}, {'hz': '爷爷', 'py': 'yé ye', 'pt': 'avô paterno', 'cat': 'Pessoas', 'ex_zh': '我学习“爷爷”。', 'ex_py': 'wǒ xué xí yé ye .', 'ex_pt': "Exemplo com 'avô paterno' (爷爷)."}, {'hz': '奶奶', 'py': 'nǎi nai', 'pt': 'avó paterna', 'cat': 'Pessoas', 'ex_zh': '我学习“奶奶”。', 'ex_py': 'wǒ xué xí nǎi nai .', 'ex_pt': "Exemplo com 'avó paterna' (奶奶)."}, {'hz': '家人', 'py': 'jiā rén', 'pt': 'família; familiares', 'cat': 'Pessoas', 'ex_zh': '我学习“家人”。', 'ex_py': 'wǒ xué xí jiā rén .', 'ex_pt': "Exemplo com 'família; familiares' (家人)."}, {'hz': '男人', 'py': 'nán rén', 'pt': 'homem', 'cat': 'Pessoas', 'ex_zh': '我学习“男人”。', 'ex_py': 'wǒ xué xí nán rén .', 'ex_pt': "Exemplo com 'homem' (男人)."}, {'hz': '女人', 'py': 'nǚ rén', 'pt': 'mulher', 'cat': 'Pessoas', 'ex_zh': '我学习“女人”。', 'ex_py': 'wǒ xué xí nǚ rén .', 'ex_pt': "Exemplo com 'mulher' (女人)."}, {'hz': '男孩', 'py': 'nán hái', 'pt': 'menino', 'cat': 'Pessoas', 'ex_zh': '我学习“男孩”。', 'ex_py': 'wǒ xué xí nán hái .', 'ex_pt': "Exemplo com 'menino' (男孩)."}, {'hz': '女孩', 'py': 'nǚ hái', 'pt': 'menina', 'cat': 'Pessoas', 'ex_zh': '我学习“女孩”。', 'ex_py': 'wǒ xué xí nǚ hái .', 'ex_pt': "Exemplo com 'menina' (女孩)."}, {'hz': '孩子', 'py': 'hái zi', 'pt': 'criança; filho(a)', 'cat': 'Pessoas', 'ex_zh': '我学习“孩子”。', 'ex_py': 'wǒ xué xí hái zi .', 'ex_pt': "Exemplo com 'criança; filho(a)' (孩子)."}, {'hz': '大家', 'py': 'dà jiā', 'pt': 'todos; pessoal', 'cat': 'Pessoas', 'ex_zh': '我学习“大家”。', 'ex_py': 'wǒ xué xí dà jiā .', 'ex_pt': "Exemplo com 'todos; pessoal' (大家)."}, {'hz': '自己', 'py': 'zì jǐ', 'pt': 'eu mesmo; próprio', 'cat': 'Pessoas', 'ex_zh': '我学习“自己”。', 'ex_py': 'wǒ xué xí zì jǐ .', 'ex_pt': "Exemplo com 'eu mesmo; próprio' (自己)."}, {'hz': '别人', 'py': 'bié rén', 'pt': 'outras pessoas', 'cat': 'Pessoas', 'ex_zh': '我学习“别人”。', 'ex_py': 'wǒ xué xí bié rén .', 'ex_pt': "Exemplo com 'outras pessoas' (别人)."}, {'hz': '你们', 'py': 'nǐ men', 'pt': 'vocês', 'cat': 'Pessoas', 'ex_zh': '我学习“你们”。', 'ex_py': 'wǒ xué xí nǐ men .', 'ex_pt': "Exemplo com 'vocês' (你们)."}, {'hz': '他们', 'py': 'tā men', 'pt': 'eles', 'cat': 'Pessoas', 'ex_zh': '我学习“他们”。', 'ex_py': 'wǒ xué xí tā men .', 'ex_pt': "Exemplo com 'eles' (他们)."}, {'hz': '她们', 'py': 'tā men', 'pt': 'elas', 'cat': 'Pessoas', 'ex_zh': '我学习“她们”。', 'ex_py': 'wǒ xué xí tā men .', 'ex_pt': "Exemplo com 'elas' (她们)."}, {'hz': '巴西人', 'py': 'bā xī rén', 'pt': 'brasileiro(a)', 'cat': 'Pessoas', 'ex_zh': '我学习“巴西人”。', 'ex_py': 'wǒ xué xí bā xī rén .', 'ex_pt': "Exemplo com 'brasileiro(a)' (巴西人)."}, {'hz': '中国人', 'py': 'zhōng guó rén', 'pt': 'chinês(a)', 'cat': 'Pessoas', 'ex_zh': '我学习“中国人”。', 'ex_py': 'wǒ xué xí zhōng guó rén .', 'ex_pt': "Exemplo com 'chinês(a)' (中国人)."}, {'hz': '百', 'py': 'bǎi', 'pt': 'cem (100)', 'cat': 'Números & Tempo', 'ex_zh': '我学习“百”。', 'ex_py': 'wǒ xué xí bǎi .', 'ex_pt': "Exemplo com 'cem (100)' (百)."}, {'hz': '千', 'py': 'qiān', 'pt': 'mil (1000)', 'cat': 'Números & Tempo', 'ex_zh': '我学习“千”。', 'ex_py': 'wǒ xué xí qiān .', 'ex_pt': "Exemplo com 'mil (1000)' (千)."}, {'hz': '半', 'py': 'bàn', 'pt': 'meio; metade', 'cat': 'Números & Tempo', 'ex_zh': '我学习“半”。', 'ex_py': 'wǒ xué xí bàn .', 'ex_pt': "Exemplo com 'meio; metade' (半)."}, {'hz': '第一', 'py': 'dì yī', 'pt': 'primeiro', 'cat': 'Números & Tempo', 'ex_zh': '我学习“第一”。', 'ex_py': 'wǒ xué xí dì yī .', 'ex_pt': "Exemplo com 'primeiro' (第一)."}, {'hz': '早上', 'py': 'zǎo shang', 'pt': 'manhã cedo', 'cat': 'Números & Tempo', 'ex_zh': '我学习“早上”。', 'ex_py': 'wǒ xué xí zǎo shang .', 'ex_pt': "Exemplo com 'manhã cedo' (早上)."}, {'hz': '晚上', 'py': 'wǎn shang', 'pt': 'noite', 'cat': 'Números & Tempo', 'ex_zh': '我学习“晚上”。', 'ex_py': 'wǒ xué xí wǎn shang .', 'ex_pt': "Exemplo com 'noite' (晚上)."}, {'hz': '白天', 'py': 'bái tiān', 'pt': 'durante o dia', 'cat': 'Números & Tempo', 'ex_zh': '我学习“白天”。', 'ex_py': 'wǒ xué xí bái tiān .', 'ex_pt': "Exemplo com 'durante o dia' (白天)."}, {'hz': '今年', 'py': 'jīn nián', 'pt': 'este ano', 'cat': 'Números & Tempo', 'ex_zh': '我学习“今年”。', 'ex_py': 'wǒ xué xí jīn nián .', 'ex_pt': "Exemplo com 'este ano' (今年)."}, {'hz': '明年', 'py': 'míng nián', 'pt': 'ano que vem', 'cat': 'Números & Tempo', 'ex_zh': '我学习“明年”。', 'ex_py': 'wǒ xué xí míng nián .', 'ex_pt': "Exemplo com 'ano que vem' (明年)."}, {'hz': '去年', 'py': 'qù nián', 'pt': 'ano passado', 'cat': 'Números & Tempo', 'ex_zh': '我学习“去年”。', 'ex_py': 'wǒ xué xí qù nián .', 'ex_pt': "Exemplo com 'ano passado' (去年)."}, {'hz': '每天', 'py': 'měi tiān', 'pt': 'todo dia', 'cat': 'Números & Tempo', 'ex_zh': '我学习“每天”。', 'ex_py': 'wǒ xué xí měi tiān .', 'ex_pt': "Exemplo com 'todo dia' (每天)."}, {'hz': '时间', 'py': 'shí jiān', 'pt': 'tempo', 'cat': 'Números & Tempo', 'ex_zh': '我学习“时间”。', 'ex_py': 'wǒ xué xí shí jiān .', 'ex_pt': "Exemplo com 'tempo' (时间)."}, {'hz': '小时', 'py': 'xiǎo shí', 'pt': 'hora (duração)', 'cat': 'Números & Tempo', 'ex_zh': '我学习“小时”。', 'ex_py': 'wǒ xué xí xiǎo shí .', 'ex_pt': "Exemplo com 'hora (duração)' (小时)."}, {'hz': '星期一', 'py': 'xīng qī yī', 'pt': 'segunda-feira', 'cat': 'Números & Tempo', 'ex_zh': '我学习“星期一”。', 'ex_py': 'wǒ xué xí xīng qī yī .', 'ex_pt': "Exemplo com 'segunda-feira' (星期一)."}, {'hz': '星期天', 'py': 'xīng qī tiān', 'pt': 'domingo', 'cat': 'Números & Tempo', 'ex_zh': '我学习“星期天”。', 'ex_py': 'wǒ xué xí xīng qī tiān .', 'ex_pt': "Exemplo com 'domingo' (星期天)."}, {'hz': '生日', 'py': 'shēng rì', 'pt': 'aniversário', 'cat': 'Números & Tempo', 'ex_zh': '我学习“生日”。', 'ex_py': 'wǒ xué xí shēng rì .', 'ex_pt': "Exemplo com 'aniversário' (生日)."}, {'hz': '以前', 'py': 'yǐ qián', 'pt': 'antes', 'cat': 'Números & Tempo', 'ex_zh': '我学习“以前”。', 'ex_py': 'wǒ xué xí yǐ qián .', 'ex_pt': "Exemplo com 'antes' (以前)."}, {'hz': '以后', 'py': 'yǐ hòu', 'pt': 'depois', 'cat': 'Números & Tempo', 'ex_zh': '我学习“以后”。', 'ex_py': 'wǒ xué xí yǐ hòu .', 'ex_pt': "Exemplo com 'depois' (以后)."}, {'hz': '经常', 'py': 'jīng cháng', 'pt': 'frequentemente', 'cat': 'Números & Tempo', 'ex_zh': '我学习“经常”。', 'ex_py': 'wǒ xué xí jīng cháng .', 'ex_pt': "Exemplo com 'frequentemente' (经常)."}, {'hz': '有时候', 'py': 'yǒu shí hou', 'pt': 'às vezes', 'cat': 'Números & Tempo', 'ex_zh': '我学习“有时候”。', 'ex_py': 'wǒ xué xí yǒu shí hou .', 'ex_pt': "Exemplo com 'às vezes' (有时候)."}, {'hz': '走', 'py': 'zǒu', 'pt': 'andar; caminhar', 'cat': 'Verbos', 'ex_zh': '我学习“走”。', 'ex_py': 'wǒ xué xí zǒu .', 'ex_pt': "Exemplo com 'andar; caminhar' (走)."}, {'hz': '跑', 'py': 'pǎo', 'pt': 'correr', 'cat': 'Verbos', 'ex_zh': '我学习“跑”。', 'ex_py': 'wǒ xué xí pǎo .', 'ex_pt': "Exemplo com 'correr' (跑)."}, {'hz': '站', 'py': 'zhàn', 'pt': 'ficar de pé; estação', 'cat': 'Verbos', 'ex_zh': '我学习“站”。', 'ex_py': 'wǒ xué xí zhàn .', 'ex_pt': "Exemplo com 'ficar de pé; estação' (站)."}, {'hz': '开', 'py': 'kāi', 'pt': 'abrir; dirigir', 'cat': 'Verbos', 'ex_zh': '我学习“开”。', 'ex_py': 'wǒ xué xí kāi .', 'ex_pt': "Exemplo com 'abrir; dirigir' (开)."}, {'hz': '关', 'py': 'guān', 'pt': 'fechar; desligar', 'cat': 'Verbos', 'ex_zh': '我学习“关”。', 'ex_py': 'wǒ xué xí guān .', 'ex_pt': "Exemplo com 'fechar; desligar' (关)."}, {'hz': '进', 'py': 'jìn', 'pt': 'entrar', 'cat': 'Verbos', 'ex_zh': '我学习“进”。', 'ex_py': 'wǒ xué xí jìn .', 'ex_pt': "Exemplo com 'entrar' (进)."}, {'hz': '出', 'py': 'chū', 'pt': 'sair', 'cat': 'Verbos', 'ex_zh': '我学习“出”。', 'ex_py': 'wǒ xué xí chū .', 'ex_pt': "Exemplo com 'sair' (出)."}, {'hz': '穿', 'py': 'chuān', 'pt': 'vestir', 'cat': 'Verbos', 'ex_zh': '我学习“穿”。', 'ex_py': 'wǒ xué xí chuān .', 'ex_pt': "Exemplo com 'vestir' (穿)."}, {'hz': '洗', 'py': 'xǐ', 'pt': 'lavar', 'cat': 'Verbos', 'ex_zh': '我学习“洗”。', 'ex_py': 'wǒ xué xí xǐ .', 'ex_pt': "Exemplo com 'lavar' (洗)."}, {'hz': '玩', 'py': 'wán', 'pt': 'brincar; se divertir', 'cat': 'Verbos', 'ex_zh': '我学习“玩”。', 'ex_py': 'wǒ xué xí wán .', 'ex_pt': "Exemplo com 'brincar; se divertir' (玩)."}, {'hz': '唱', 'py': 'chàng', 'pt': 'cantar', 'cat': 'Verbos', 'ex_zh': '我学习“唱”。', 'ex_py': 'wǒ xué xí chàng .', 'ex_pt': "Exemplo com 'cantar' (唱)."}, {'hz': '唱歌', 'py': 'chàng gē', 'pt': 'cantar música', 'cat': 'Verbos', 'ex_zh': '我学习“唱歌”。', 'ex_py': 'wǒ xué xí chàng gē .', 'ex_pt': "Exemplo com 'cantar música' (唱歌)."}, {'hz': '跳舞', 'py': 'tiào wǔ', 'pt': 'dançar', 'cat': 'Verbos', 'ex_zh': '我学习“跳舞”。', 'ex_py': 'wǒ xué xí tiào wǔ .', 'ex_pt': "Exemplo com 'dançar' (跳舞)."}, {'hz': '笑', 'py': 'xiào', 'pt': 'rir; sorrir', 'cat': 'Verbos', 'ex_zh': '我学习“笑”。', 'ex_py': 'wǒ xué xí xiào .', 'ex_pt': "Exemplo com 'rir; sorrir' (笑)."}, {'hz': '哭', 'py': 'kū', 'pt': 'chorar', 'cat': 'Verbos', 'ex_zh': '我学习“哭”。', 'ex_py': 'wǒ xué xí kū .', 'ex_pt': "Exemplo com 'chorar' (哭)."}, {'hz': '找', 'py': 'zhǎo', 'pt': 'procurar', 'cat': 'Verbos', 'ex_zh': '我学习“找”。', 'ex_py': 'wǒ xué xí zhǎo .', 'ex_pt': "Exemplo com 'procurar' (找)."}, {'hz': '拿', 'py': 'ná', 'pt': 'pegar; segurar', 'cat': 'Verbos', 'ex_zh': '我学习“拿”。', 'ex_py': 'wǒ xué xí ná .', 'ex_pt': "Exemplo com 'pegar; segurar' (拿)."}, {'hz': '放', 'py': 'fàng', 'pt': 'colocar; pôr', 'cat': 'Verbos', 'ex_zh': '我学习“放”。', 'ex_py': 'wǒ xué xí fàng .', 'ex_pt': "Exemplo com 'colocar; pôr' (放)."}, {'hz': '用', 'py': 'yòng', 'pt': 'usar', 'cat': 'Verbos', 'ex_zh': '我学习“用”。', 'ex_py': 'wǒ xué xí yòng .', 'ex_pt': "Exemplo com 'usar' (用)."}, {'hz': '知道', 'py': 'zhī dào', 'pt': 'saber', 'cat': 'Verbos', 'ex_zh': '我学习“知道”。', 'ex_py': 'wǒ xué xí zhī dào .', 'ex_pt': "Exemplo com 'saber' (知道)."}, {'hz': '懂', 'py': 'dǒng', 'pt': 'entender', 'cat': 'Verbos', 'ex_zh': '我学习“懂”。', 'ex_py': 'wǒ xué xí dǒng .', 'ex_pt': "Exemplo com 'entender' (懂)."}, {'hz': '明白', 'py': 'míng bai', 'pt': 'compreender', 'cat': 'Verbos', 'ex_zh': '我学习“明白”。', 'ex_py': 'wǒ xué xí míng bai .', 'ex_pt': "Exemplo com 'compreender' (明白)."}, {'hz': '忘', 'py': 'wàng', 'pt': 'esquecer', 'cat': 'Verbos', 'ex_zh': '我学习“忘”。', 'ex_py': 'wǒ xué xí wàng .', 'ex_pt': "Exemplo com 'esquecer' (忘)."}, {'hz': '记得', 'py': 'jì de', 'pt': 'lembrar', 'cat': 'Verbos', 'ex_zh': '我学习“记得”。', 'ex_py': 'wǒ xué xí jì de .', 'ex_pt': "Exemplo com 'lembrar' (记得)."}, {'hz': '希望', 'py': 'xī wàng', 'pt': 'esperar; desejar', 'cat': 'Verbos', 'ex_zh': '我学习“希望”。', 'ex_py': 'wǒ xué xí xī wàng .', 'ex_pt': "Exemplo com 'esperar; desejar' (希望)."}, {'hz': '等', 'py': 'děng', 'pt': 'esperar', 'cat': 'Verbos', 'ex_zh': '我学习“等”。', 'ex_py': 'wǒ xué xí děng .', 'ex_pt': "Exemplo com 'esperar' (等)."}, {'hz': '起床', 'py': 'qǐ chuáng', 'pt': 'acordar; levantar', 'cat': 'Verbos', 'ex_zh': '我学习“起床”。', 'ex_py': 'wǒ xué xí qǐ chuáng .', 'ex_pt': "Exemplo com 'acordar; levantar' (起床)."}, {'hz': '上班', 'py': 'shàng bān', 'pt': 'ir trabalhar', 'cat': 'Verbos', 'ex_zh': '我学习“上班”。', 'ex_py': 'wǒ xué xí shàng bān .', 'ex_pt': "Exemplo com 'ir trabalhar' (上班)."}, {'hz': '下班', 'py': 'xià bān', 'pt': 'sair do trabalho', 'cat': 'Verbos', 'ex_zh': '我学习“下班”。', 'ex_py': 'wǒ xué xí xià bān .', 'ex_pt': "Exemplo com 'sair do trabalho' (下班)."}, {'hz': '上课', 'py': 'shàng kè', 'pt': 'ter aula', 'cat': 'Verbos', 'ex_zh': '我学习“上课”。', 'ex_py': 'wǒ xué xí shàng kè .', 'ex_pt': "Exemplo com 'ter aula' (上课)."}, {'hz': '休息', 'py': 'xiū xi', 'pt': 'descansar', 'cat': 'Verbos', 'ex_zh': '我学习“休息”。', 'ex_py': 'wǒ xué xí xiū xi .', 'ex_pt': "Exemplo com 'descansar' (休息)."}, {'hz': '旅游', 'py': 'lǚ yóu', 'pt': 'viajar (turismo)', 'cat': 'Verbos', 'ex_zh': '我学习“旅游”。', 'ex_py': 'wǒ xué xí lǚ yóu .', 'ex_pt': "Exemplo com 'viajar (turismo)' (旅游)."}, {'hz': '游泳', 'py': 'yóu yǒng', 'pt': 'nadar', 'cat': 'Verbos', 'ex_zh': '我学习“游泳”。', 'ex_py': 'wǒ xué xí yóu yǒng .', 'ex_pt': "Exemplo com 'nadar' (游泳)."}, {'hz': '准备', 'py': 'zhǔn bèi', 'pt': 'preparar', 'cat': 'Verbos', 'ex_zh': '我学习“准备”。', 'ex_py': 'wǒ xué xí zhǔn bèi .', 'ex_pt': "Exemplo com 'preparar' (准备)."}, {'hz': '开始', 'py': 'kāi shǐ', 'pt': 'começar', 'cat': 'Verbos', 'ex_zh': '我学习“开始”。', 'ex_py': 'wǒ xué xí kāi shǐ .', 'ex_pt': "Exemplo com 'começar' (开始)."}, {'hz': '完成', 'py': 'wán chéng', 'pt': 'concluir', 'cat': 'Verbos', 'ex_zh': '我学习“完成”。', 'ex_py': 'wǒ xué xí wán chéng .', 'ex_pt': "Exemplo com 'concluir' (完成)."}, {'hz': '教', 'py': 'jiāo', 'pt': 'ensinar', 'cat': 'Verbos', 'ex_zh': '我学习“教”。', 'ex_py': 'wǒ xué xí jiāo .', 'ex_pt': "Exemplo com 'ensinar' (教)."}, {'hz': '复习', 'py': 'fù xí', 'pt': 'revisar', 'cat': 'Verbos', 'ex_zh': '我学习“复习”。', 'ex_py': 'wǒ xué xí fù xí .', 'ex_pt': "Exemplo com 'revisar' (复习)."}, {'hz': '练习', 'py': 'liàn xí', 'pt': 'praticar', 'cat': 'Verbos', 'ex_zh': '我学习“练习”。', 'ex_py': 'wǒ xué xí liàn xí .', 'ex_pt': "Exemplo com 'praticar' (练习)."}, {'hz': '试', 'py': 'shì', 'pt': 'tentar; experimentar', 'cat': 'Verbos', 'ex_zh': '我学习“试”。', 'ex_py': 'wǒ xué xí shì .', 'ex_pt': "Exemplo com 'tentar; experimentar' (试)."}, {'hz': '买单', 'py': 'mǎi dān', 'pt': 'pedir a conta', 'cat': 'Verbos', 'ex_zh': '我学习“买单”。', 'ex_py': 'wǒ xué xí mǎi dān .', 'ex_pt': "Exemplo com 'pedir a conta' (买单)."}, {'hz': '刷卡', 'py': 'shuā kǎ', 'pt': 'passar cartão', 'cat': 'Verbos', 'ex_zh': '我学习“刷卡”。', 'ex_py': 'wǒ xué xí shuā kǎ .', 'ex_pt': "Exemplo com 'passar cartão' (刷卡)."}, {'hz': '包子', 'py': 'bāo zi', 'pt': 'pãozinho cozido no vapor', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“包子”。', 'ex_py': 'wǒ xué xí bāo zi .', 'ex_pt': "Exemplo com 'pãozinho cozido no vapor' (包子)."}, {'hz': '饺子', 'py': 'jiǎo zi', 'pt': 'guioza (bolinho chinês)', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“饺子”。', 'ex_py': 'wǒ xué xí jiǎo zi .', 'ex_pt': "Exemplo com 'guioza (bolinho chinês)' (饺子)."}, {'hz': '面条', 'py': 'miàn tiáo', 'pt': 'macarrão', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“面条”。', 'ex_py': 'wǒ xué xí miàn tiáo .', 'ex_pt': "Exemplo com 'macarrão' (面条)."}, {'hz': '面包', 'py': 'miàn bāo', 'pt': 'pão', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“面包”。', 'ex_py': 'wǒ xué xí miàn bāo .', 'ex_pt': "Exemplo com 'pão' (面包)."}, {'hz': '鸡蛋', 'py': 'jī dàn', 'pt': 'ovo', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“鸡蛋”。', 'ex_py': 'wǒ xué xí jī dàn .', 'ex_pt': "Exemplo com 'ovo' (鸡蛋)."}, {'hz': '牛奶', 'py': 'niú nǎi', 'pt': 'leite', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“牛奶”。', 'ex_py': 'wǒ xué xí niú nǎi .', 'ex_pt': "Exemplo com 'leite' (牛奶)."}, {'hz': '果汁', 'py': 'guǒ zhī', 'pt': 'suco de fruta', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“果汁”。', 'ex_py': 'wǒ xué xí guǒ zhī .', 'ex_pt': "Exemplo com 'suco de fruta' (果汁)."}, {'hz': '肉', 'py': 'ròu', 'pt': 'carne', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“肉”。', 'ex_py': 'wǒ xué xí ròu .', 'ex_pt': "Exemplo com 'carne' (肉)."}, {'hz': '鱼', 'py': 'yú', 'pt': 'peixe', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“鱼”。', 'ex_py': 'wǒ xué xí yú .', 'ex_pt': "Exemplo com 'peixe' (鱼)."}, {'hz': '汤', 'py': 'tāng', 'pt': 'sopa', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“汤”。', 'ex_py': 'wǒ xué xí tāng .', 'ex_pt': "Exemplo com 'sopa' (汤)."}, {'hz': '糖', 'py': 'táng', 'pt': 'açúcar; doce', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“糖”。', 'ex_py': 'wǒ xué xí táng .', 'ex_pt': "Exemplo com 'açúcar; doce' (糖)."}, {'hz': '菜单', 'py': 'cài dān', 'pt': 'cardápio', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“菜单”。', 'ex_py': 'wǒ xué xí cài dān .', 'ex_pt': "Exemplo com 'cardápio' (菜单)."}, {'hz': '早饭', 'py': 'zǎo fàn', 'pt': 'café da manhã', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“早饭”。', 'ex_py': 'wǒ xué xí zǎo fàn .', 'ex_pt': "Exemplo com 'café da manhã' (早饭)."}, {'hz': '午饭', 'py': 'wǔ fàn', 'pt': 'almoço', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“午饭”。', 'ex_py': 'wǒ xué xí wǔ fàn .', 'ex_pt': "Exemplo com 'almoço' (午饭)."}, {'hz': '晚饭', 'py': 'wǎn fàn', 'pt': 'jantar', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“晚饭”。', 'ex_py': 'wǒ xué xí wǎn fàn .', 'ex_pt': "Exemplo com 'jantar' (晚饭)."}, {'hz': '手机', 'py': 'shǒu jī', 'pt': 'celular', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“手机”。', 'ex_py': 'wǒ xué xí shǒu jī .', 'ex_pt': "Exemplo com 'celular' (手机)."}, {'hz': '电话', 'py': 'diàn huà', 'pt': 'telefone', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“电话”。', 'ex_py': 'wǒ xué xí diàn huà .', 'ex_pt': "Exemplo com 'telefone' (电话)."}, {'hz': '电视', 'py': 'diàn shì', 'pt': 'televisão', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“电视”。', 'ex_py': 'wǒ xué xí diàn shì .', 'ex_pt': "Exemplo com 'televisão' (电视)."}, {'hz': '音乐', 'py': 'yīn yuè', 'pt': 'música', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“音乐”。', 'ex_py': 'wǒ xué xí yīn yuè .', 'ex_pt': "Exemplo com 'música' (音乐)."}, {'hz': '中文', 'py': 'zhōng wén', 'pt': 'idioma chinês', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“中文”。', 'ex_py': 'wǒ xué xí zhōng wén .', 'ex_pt': "Exemplo com 'idioma chinês' (中文)."}, {'hz': '汉字', 'py': 'hàn zì', 'pt': 'caractere chinês (Hanzi)', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“汉字”。', 'ex_py': 'wǒ xué xí hàn zì .', 'ex_pt': "Exemplo com 'caractere chinês (Hanzi)' (汉字)."}, {'hz': '拼音', 'py': 'pīn yīn', 'pt': 'Pinyin (sistema fonético)', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“拼音”。', 'ex_py': 'wǒ xué xí pīn yīn .', 'ex_pt': "Exemplo com 'Pinyin (sistema fonético)' (拼音)."}, {'hz': '笔', 'py': 'bǐ', 'pt': 'caneta; lápis', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“笔”。', 'ex_py': 'wǒ xué xí bǐ .', 'ex_pt': "Exemplo com 'caneta; lápis' (笔)."}, {'hz': '纸', 'py': 'zhǐ', 'pt': 'papel', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“纸”。', 'ex_py': 'wǒ xué xí zhǐ .', 'ex_pt': "Exemplo com 'papel' (纸)."}, {'hz': '桌子', 'py': 'zhuō zi', 'pt': 'mesa', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“桌子”。', 'ex_py': 'wǒ xué xí zhuō zi .', 'ex_pt': "Exemplo com 'mesa' (桌子)."}, {'hz': '椅子', 'py': 'yǐ zi', 'pt': 'cadeira', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“椅子”。', 'ex_py': 'wǒ xué xí yǐ zi .', 'ex_pt': "Exemplo com 'cadeira' (椅子)."}, {'hz': '床', 'py': 'chuáng', 'pt': 'cama', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“床”。', 'ex_py': 'wǒ xué xí chuáng .', 'ex_pt': "Exemplo com 'cama' (床)."}, {'hz': '门', 'py': 'mén', 'pt': 'porta', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“门”。', 'ex_py': 'wǒ xué xí mén .', 'ex_pt': "Exemplo com 'porta' (门)."}, {'hz': '花', 'py': 'huā', 'pt': 'flor', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“花”。', 'ex_py': 'wǒ xué xí huā .', 'ex_pt': "Exemplo com 'flor' (花)."}, {'hz': '树', 'py': 'shù', 'pt': 'árvore', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“树”。', 'ex_py': 'wǒ xué xí shù .', 'ex_pt': "Exemplo com 'árvore' (树)."}, {'hz': '山', 'py': 'shān', 'pt': 'montanha', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“山”。', 'ex_py': 'wǒ xué xí shān .', 'ex_pt': "Exemplo com 'montanha' (山)."}, {'hz': '护照', 'py': 'hù zhào', 'pt': 'passaporte', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“护照”。', 'ex_py': 'wǒ xué xí hù zhào .', 'ex_pt': "Exemplo com 'passaporte' (护照)."}, {'hz': '票', 'py': 'piào', 'pt': 'bilhete; passagem', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“票”。', 'ex_py': 'wǒ xué xí piào .', 'ex_pt': "Exemplo com 'bilhete; passagem' (票)."}, {'hz': '礼物', 'py': 'lǐ wù', 'pt': 'presente', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“礼物”。', 'ex_py': 'wǒ xué xí lǐ wù .', 'ex_pt': "Exemplo com 'presente' (礼物)."}, {'hz': '问题', 'py': 'wèn tí', 'pt': 'pergunta; problema', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“问题”。', 'ex_py': 'wǒ xué xí wèn tí .', 'ex_pt': "Exemplo com 'pergunta; problema' (问题)."}, {'hz': '意思', 'py': 'yì si', 'pt': 'significado', 'cat': 'Comida & Coisas', 'ex_zh': '我学习“意思”。', 'ex_py': 'wǒ xué xí yì si .', 'ex_pt': "Exemplo com 'significado' (意思)."}, {'hz': '超市', 'py': 'chāo shì', 'pt': 'supermercado', 'cat': 'Lugares', 'ex_zh': '我学习“超市”。', 'ex_py': 'wǒ xué xí chāo shì .', 'ex_pt': "Exemplo com 'supermercado' (超市)."}, {'hz': '公园', 'py': 'gōng yuán', 'pt': 'parque', 'cat': 'Lugares', 'ex_zh': '我学习“公园”。', 'ex_py': 'wǒ xué xí gōng yuán .', 'ex_pt': "Exemplo com 'parque' (公园)."}, {'hz': '银行', 'py': 'yín háng', 'pt': 'banco', 'cat': 'Lugares', 'ex_zh': '我学习“银行”。', 'ex_py': 'wǒ xué xí yín háng .', 'ex_pt': "Exemplo com 'banco' (银行)."}, {'hz': '酒店', 'py': 'jiǔ diàn', 'pt': 'hotel', 'cat': 'Lugares', 'ex_zh': '我学习“酒店”。', 'ex_py': 'wǒ xué xí jiǔ diàn .', 'ex_pt': "Exemplo com 'hotel' (酒店)."}, {'hz': '机场', 'py': 'jī chǎng', 'pt': 'aeroporto', 'cat': 'Lugares', 'ex_zh': '我学习“机场”。', 'ex_py': 'wǒ xué xí jī chǎng .', 'ex_pt': "Exemplo com 'aeroporto' (机场)."}, {'hz': '地铁', 'py': 'dì tiě', 'pt': 'metrô', 'cat': 'Lugares', 'ex_zh': '我学习“地铁”。', 'ex_py': 'wǒ xué xí dì tiě .', 'ex_pt': "Exemplo com 'metrô' (地铁)."}, {'hz': '火车', 'py': 'huǒ chē', 'pt': 'trem', 'cat': 'Lugares', 'ex_zh': '我学习“火车”。', 'ex_py': 'wǒ xué xí huǒ chē .', 'ex_pt': "Exemplo com 'trem' (火车)."}, {'hz': '汽车', 'py': 'qì chē', 'pt': 'carro', 'cat': 'Lugares', 'ex_zh': '我学习“汽车”。', 'ex_py': 'wǒ xué xí qì chē .', 'ex_pt': "Exemplo com 'carro' (汽车)."}, {'hz': '路', 'py': 'lù', 'pt': 'rua; caminho', 'cat': 'Lugares', 'ex_zh': '我学习“路”。', 'ex_py': 'wǒ xué xí lù .', 'ex_pt': "Exemplo com 'rua; caminho' (路)."}, {'hz': '洗手间', 'py': 'xǐ shǒu jiān', 'pt': 'banheiro', 'cat': 'Lugares', 'ex_zh': '我学习“洗手间”。', 'ex_py': 'wǒ xué xí xǐ shǒu jiān .', 'ex_pt': "Exemplo com 'banheiro' (洗手间)."}, {'hz': '房间', 'py': 'fáng jiān', 'pt': 'quarto; sala', 'cat': 'Lugares', 'ex_zh': '我学习“房间”。', 'ex_py': 'wǒ xué xí fáng jiān .', 'ex_pt': "Exemplo com 'quarto; sala' (房间)."}, {'hz': '公司', 'py': 'gōng sī', 'pt': 'empresa', 'cat': 'Lugares', 'ex_zh': '我学习“公司”。', 'ex_py': 'wǒ xué xí gōng sī .', 'ex_pt': "Exemplo com 'empresa' (公司)."}, {'hz': '教室', 'py': 'jiào shì', 'pt': 'sala de aula', 'cat': 'Lugares', 'ex_zh': '我学习“教室”。', 'ex_py': 'wǒ xué xí jiào shì .', 'ex_pt': "Exemplo com 'sala de aula' (教室)."}, {'hz': '图书馆', 'py': 'tú shū guǎn', 'pt': 'biblioteca', 'cat': 'Lugares', 'ex_zh': '我学习“图书馆”。', 'ex_py': 'wǒ xué xí tú shū guǎn .', 'ex_pt': "Exemplo com 'biblioteca' (图书馆)."}, {'hz': '上面', 'py': 'shàng miàn', 'pt': 'em cima', 'cat': 'Lugares', 'ex_zh': '我学习“上面”。', 'ex_py': 'wǒ xué xí shàng miàn .', 'ex_pt': "Exemplo com 'em cima' (上面)."}, {'hz': '下面', 'py': 'xià miàn', 'pt': 'embaixo', 'cat': 'Lugares', 'ex_zh': '我学习“下面”。', 'ex_py': 'wǒ xué xí xià miàn .', 'ex_pt': "Exemplo com 'embaixo' (下面)."}, {'hz': '左边', 'py': 'zuǒ biān', 'pt': 'esquerda', 'cat': 'Lugares', 'ex_zh': '我学习“左边”。', 'ex_py': 'wǒ xué xí zuǒ biān .', 'ex_pt': "Exemplo com 'esquerda' (左边)."}, {'hz': '右边', 'py': 'yòu biān', 'pt': 'direita', 'cat': 'Lugares', 'ex_zh': '我学习“右边”。', 'ex_py': 'wǒ xué xí yòu biān .', 'ex_pt': "Exemplo com 'direita' (右边)."}, {'hz': '旁边', 'py': 'páng biān', 'pt': 'ao lado', 'cat': 'Lugares', 'ex_zh': '我学习“旁边”。', 'ex_py': 'wǒ xué xí páng biān .', 'ex_pt': "Exemplo com 'ao lado' (旁边)."}, {'hz': '外面', 'py': 'wài miàn', 'pt': 'do lado de fora', 'cat': 'Lugares', 'ex_zh': '我学习“外面”。', 'ex_py': 'wǒ xué xí wài miàn .', 'ex_pt': "Exemplo com 'do lado de fora' (外面)."}, {'hz': '这里', 'py': 'zhè lǐ', 'pt': 'aqui', 'cat': 'Lugares', 'ex_zh': '我学习“这里”。', 'ex_py': 'wǒ xué xí zhè lǐ .', 'ex_pt': "Exemplo com 'aqui' (这里)."}, {'hz': '那里', 'py': 'nà lǐ', 'pt': 'lá; ali', 'cat': 'Lugares', 'ex_zh': '我学习“那里”。', 'ex_py': 'wǒ xué xí nà lǐ .', 'ex_pt': "Exemplo com 'lá; ali' (那里)."}, {'hz': '上海', 'py': 'shàng hǎi', 'pt': 'Xangai', 'cat': 'Lugares', 'ex_zh': '我学习“上海”。', 'ex_py': 'wǒ xué xí shàng hǎi .', 'ex_pt': "Exemplo com 'Xangai' (上海)."}, {'hz': '巴西', 'py': 'bā xī', 'pt': 'Brasil', 'cat': 'Lugares', 'ex_zh': '我学习“巴西”。', 'ex_py': 'wǒ xué xí bā xī .', 'ex_pt': "Exemplo com 'Brasil' (巴西)."}, {'hz': '吧', 'py': 'ba', 'pt': 'partícula de sugestão', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“吧”。', 'ex_py': 'wǒ xué xí ba .', 'ex_pt': "Exemplo com 'partícula de sugestão' (吧)."}, {'hz': '也', 'py': 'yě', 'pt': 'também', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“也”。', 'ex_py': 'wǒ xué xí yě .', 'ex_pt': "Exemplo com 'também' (也)."}, {'hz': '还', 'py': 'hái', 'pt': 'ainda; também', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“还”。', 'ex_py': 'wǒ xué xí hái .', 'ex_pt': "Exemplo com 'ainda; também' (还)."}, {'hz': '就', 'py': 'jiù', 'pt': 'logo; então', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“就”。', 'ex_py': 'wǒ xué xí jiù .', 'ex_pt': "Exemplo com 'logo; então' (就)."}, {'hz': '再', 'py': 'zài', 'pt': 'novamente; de novo', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“再”。', 'ex_py': 'wǒ xué xí zài .', 'ex_pt': "Exemplo com 'novamente; de novo' (再)."}, {'hz': '一起', 'py': 'yī qǐ', 'pt': 'juntos', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“一起”。', 'ex_py': 'wǒ xué xí yī qǐ .', 'ex_pt': "Exemplo com 'juntos' (一起)."}, {'hz': '因为', 'py': 'yīn wèi', 'pt': 'porque', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“因为”。', 'ex_py': 'wǒ xué xí yīn wèi .', 'ex_pt': "Exemplo com 'porque' (因为)."}, {'hz': '所以', 'py': 'suǒ yǐ', 'pt': 'por isso; então', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“所以”。', 'ex_py': 'wǒ xué xí suǒ yǐ .', 'ex_pt': "Exemplo com 'por isso; então' (所以)."}, {'hz': '但是', 'py': 'dàn shì', 'pt': 'mas; porém', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“但是”。', 'ex_py': 'wǒ xué xí dàn shì .', 'ex_pt': "Exemplo com 'mas; porém' (但是)."}, {'hz': '如果', 'py': 'rú guǒ', 'pt': 'se (condição)', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“如果”。', 'ex_py': 'wǒ xué xí rú guǒ .', 'ex_pt': "Exemplo com 'se (condição)' (如果)."}, {'hz': '从', 'py': 'cóng', 'pt': 'desde; de', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“从”。', 'ex_py': 'wǒ xué xí cóng .', 'ex_pt': "Exemplo com 'desde; de' (从)."}, {'hz': '到', 'py': 'dào', 'pt': 'até; chegar', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“到”。', 'ex_py': 'wǒ xué xí dào .', 'ex_pt': "Exemplo com 'até; chegar' (到)."}, {'hz': '跟', 'py': 'gēn', 'pt': 'com', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“跟”。', 'ex_py': 'wǒ xué xí gēn .', 'ex_pt': "Exemplo com 'com' (跟)."}, {'hz': '比', 'py': 'bǐ', 'pt': 'comparado a (mais... que)', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“比”。', 'ex_py': 'wǒ xué xí bǐ .', 'ex_pt': "Exemplo com 'comparado a (mais... que)' (比)."}, {'hz': '最', 'py': 'zuì', 'pt': 'o mais (superlativo)', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“最”。', 'ex_py': 'wǒ xué xí zuì .', 'ex_pt': "Exemplo com 'o mais (superlativo)' (最)."}, {'hz': '怎么', 'py': 'zěn me', 'pt': 'como', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“怎么”。', 'ex_py': 'wǒ xué xí zěn me .', 'ex_pt': "Exemplo com 'como' (怎么)."}, {'hz': '为什么', 'py': 'wèi shén me', 'pt': 'por quê', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“为什么”。', 'ex_py': 'wǒ xué xí wèi shén me .', 'ex_pt': "Exemplo com 'por quê' (为什么)."}, {'hz': '这个', 'py': 'zhè gè', 'pt': 'este; esta', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“这个”。', 'ex_py': 'wǒ xué xí zhè gè .', 'ex_pt': "Exemplo com 'este; esta' (这个)."}, {'hz': '那个', 'py': 'nà gè', 'pt': 'aquele; aquela', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“那个”。', 'ex_py': 'wǒ xué xí nà gè .', 'ex_pt': "Exemplo com 'aquele; aquela' (那个)."}, {'hz': '哪个', 'py': 'nǎ gè', 'pt': 'qual', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“哪个”。', 'ex_py': 'wǒ xué xí nǎ gè .', 'ex_pt': "Exemplo com 'qual' (哪个)."}, {'hz': '一下', 'py': 'yī xià', 'pt': 'um pouquinho; dar uma...', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“一下”。', 'ex_py': 'wǒ xué xí yī xià .', 'ex_pt': "Exemplo com 'um pouquinho; dar uma...' (一下)."}, {'hz': '元', 'py': 'yuán', 'pt': 'yuan (moeda formal)', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“元”。', 'ex_py': 'wǒ xué xí yuán .', 'ex_pt': "Exemplo com 'yuan (moeda formal)' (元)."}, {'hz': '本', 'py': 'běn', 'pt': 'classificador para livros', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“本”。', 'ex_py': 'wǒ xué xí běn .', 'ex_pt': "Exemplo com 'classificador para livros' (本)."}, {'hz': '件', 'py': 'jiàn', 'pt': 'classificador para roupas', 'cat': 'Gramática & Perguntas', 'ex_zh': '我学习“件”。', 'ex_py': 'wǒ xué xí jiàn .', 'ex_pt': "Exemplo com 'classificador para roupas' (件)."}])


# ---------------------------------------------------------------------------
# Expand HSK1_GRAMMAR to exactly 171 grammar notes & HSK1_EXAMS to 40 models
# (20 HSK 3.0 + 20 HSK 2.0) with deterministic, rich questions
# ---------------------------------------------------------------------------
import random as _random

def _build_full_grammar() -> list[dict]:
    notes = list(HSK1_GRAMMAR)
    existing_keys = set()
    for n in notes:
        existing_keys.add(n["title"].split(" ")[0])

    # Category-specific grammatical patterns in Portuguese
    cat_templates = {
        "Saudações": (
            "Comunicação",
            "Expressão direta no início ou fim da fala",
            "Expressão essencial de cortesia e comunicação diária no HSK 1. Em mandarim, pode ser usada isoladamente ou combinada com o nome da pessoa antes.",
        ),
        "Pessoas": (
            "Pessoas & Pronomes",
            "Sujeito (Pessoa) + Verbo / 是 + Pessoa",
            "Substantivo ou pronome usado como sujeito ou objeto. Em chinês não há flexão de gênero ou plural nos verbos; para pessoas no plural usa-se 们 (men) quando aplicável.",
        ),
        "Números & Tempo": (
            "Tempo & Números",
            "Sujeito + Tempo + Verbo + Objeto",
            "Expressões de tempo vêm ANTES do verbo (ou no início da frase) em mandarim. Números antes de substantivos sempre pedem um classificador (como 个, 杯, 点).",
        ),
        "Verbos": (
            "Verbos",
            "Sujeito + Verbo + Objeto  |  不/没 + Verbo",
            "Verbos em chinês são invariáveis (não conjugam por pessoa nem tempo). O tempo é indicado por palavras como 今天/明天 ou pela partícula 了.",
        ),
        "Comida & Coisas": (
            "Substantivos",
            "Número + Classificador + Substantivo  |  Verbo + Objeto",
            "Substantivo frequente no HSK 1. Para pedir ou contar, combine com classificadores (个, 杯, 碗, 本, 件) ou demonstrativos (这个, 那个).",
        ),
        "Lugares": (
            "Lugares & Posição",
            "Sujeito + 在 + Lugar + Verbo  |  去 + Lugar",
            "Indica localização ou destino. Use 在 (zài) antes do lugar para dizer 'estar em' e 去 (qù) para 'ir para'.",
        ),
        "Adjetivos & Clima": (
            "Adjetivos",
            "Sujeito + 很 + Adjetivo  |  太 + Adjetivo + 了",
            "Em frases afirmativas simples, adjetivos chineses costumam vir precedidos por 很 (hěn), 非常 (fēicháng) ou 太…了 (tài…le), sem usar o verbo 是.",
        ),
        "Gramática & Perguntas": (
            "Partículas & Conectores",
            "Estrutura fixa na frase HSK 1",
            "Palavra funcional essencial do HSK 1 que organiza perguntas, conexões, negações ou quantidade sem alterar a conjugação dos verbos.",
        ),
    }

    idx_counter = len(notes) + 1
    for w in HSK1_VOCAB:
        if len(notes) >= 171:
            break
        hz = w["hz"]
        if hz in existing_keys:
            continue
        existing_keys.add(hz)
        tag, formula, base_desc = cat_templates.get(
            w["cat"],
            ("Base", "Sujeito + Estrutura + Complemento", "Uso essencial no vocabulário e estrutura de frases do HSK 1."),
        )
        ex1 = {"zh": w["ex_zh"], "py": w["ex_py"], "pt": w["ex_pt"]}
        # Build a natural second example sentence tailored to category
        if w["cat"] == "Verbos":
            ex2 = {"zh": f"我每天{hz}。", "py": f"wǒ měi tiān {w['py']} .", "pt": f"Eu faço '{w['pt']}' todos os dias."}
        elif w["cat"] == "Adjetivos & Clima":
            ex2 = {"zh": f"这个很{hz}。", "py": f"zhè gè hěn {w['py']} .", "pt": f"Isto é muito {w['pt']}."}
        elif w["cat"] == "Lugares":
            ex2 = {"zh": f"我在{hz}。", "py": f"wǒ zài {w['py']} .", "pt": f"Eu estou em: {w['pt']}."}
        elif w["cat"] == "Comida & Coisas":
            ex2 = {"zh": f"这是{hz}。", "py": f"zhè shì {w['py']} .", "pt": f"Isto é {w['pt']}."}
        elif w["cat"] == "Pessoas":
            ex2 = {"zh": f"我认识{hz}。", "py": f"wǒ rèn shi {w['py']} .", "pt": f"Eu conheço: {w['pt']}."}
        elif w["cat"] == "Números & Tempo":
            ex2 = {"zh": f"{hz}见！", "py": f"{w['py']} jiàn !", "pt": f"Expressão com '{w['pt']}'."}
        else:
            ex2 = {"zh": f"请说“{hz}”。", "py": f"qǐng shuō {w['py']} .", "pt": f"Por favor, diga '{w['pt']}'."}

        notes.append({
            "id": f"g-auto-{idx_counter:03d}",
            "title": f"{hz} ({w['py']}) — {w['pt']}",
            "tag": tag,
            "formula": formula,
            "desc": f"Uso de {hz} ({w['py']} = {w['pt']}): {base_desc}",
            "examples": [ex1, ex2],
        })
        idx_counter += 1

    return notes[:171]


def _build_40_exams() -> list[dict]:
    exams = []
    # Tag first 2 curated models as HSK 3.0 Modelo 01 & 02
    for i, base_ex in enumerate(HSK1_EXAMS):
        item = dict(base_ex)
        item["format"] = "3.0"
        item["number"] = i + 1
        item["difficulty"] = "Iniciante"
        exams.append(item)

    cloze_bank = [
        ("我 ___ 巴西人。", "wǒ ___ bā xī rén .", "Eu sou brasileiro(a).", ["是 (shì)", "喝 (hē)", "冷 (lěng)"], 0, "是 (shì) liga sujeito + nacionalidade."),
        ("你好 ___ ？", "nǐ hǎo ___ ?", "Você está bem?", ["的 (de)", "吗 (ma)", "个 (gè)"], 1, "吗 (ma) transforma a frase em pergunta."),
        ("我 ___ 喝咖啡。", "wǒ ___ hē kā fēi .", "Eu não bebo café.", ["不 (bù)", "吗 (ma)", "和 (hé)"], 0, "不 (bù) nega hábitos e presente."),
        ("两 ___ 水。", "liǎng ___ shuǐ .", "Dois copos de água.", ["杯 (bēi)", "岁 (suì)", "点 (diǎn)"], 0, "杯 (bēi) é classificador para copos/xícaras."),
        ("这是我 ___ 书。", "zhè shì wǒ ___ shū .", "Este é o meu livro.", ["的 (de)", "了 (le)", "吗 (ma)"], 0, "的 (de) indica posse ('meu')."),
        ("我喜欢 ___ 书。", "wǒ xǐ huan ___ shū .", "Eu gosto de ler livros.", ["吃 (chī)", "看 (kàn)", "坐 (zuò)"], 1, "看书 (kàn shū) = ler livros."),
        ("我 ___ 家。", "wǒ ___ jiā .", "Eu estou em casa.", ["在 (zài)", "吃 (chī)", "叫 (jiào)"], 0, "在 (zài) indica localização ('estar em')."),
        ("太贵 ___ ！", "tài guì ___ !", "Está caro demais!", ["了 (le)", "吗 (ma)", "谁 (shéi)"], 0, "太 + adjetivo + 了 = 'demais!'."),
        ("我 ___ 有猫。", "wǒ ___ yǒu māo .", "Eu não tenho gato.", ["没 (méi)", "不 (bù)", "很 (hěn)"], 0, "O verbo 有 (ter) sempre nega com 没 (没有)."),
        ("我们一起去 ___ ！", "wǒ men yī qǐ qù ___ !", "Vamos juntos!", ["吧 (ba)", "的 (de)", "个 (gè)"], 0, "吧 (ba) expressa sugestão gentil."),
        ("你叫 ___ 名字？", "nǐ jiào ___ míng zi ?", "Qual é o seu nome?", ["什么 (shén me)", "谁 (shéi)", "几 (jǐ)"], 0, "什么 (shén me) = o quê / qual."),
        ("一 ___ 人。", "yī ___ rén .", "Uma pessoa.", ["个 (gè)", "杯 (bēi)", "块 (kuài)"], 0, "个 (gè) é o classificador geral."),
        ("我 ___ 说一点中文。", "wǒ ___ shuō yī diǎn zhōng wén .", "Eu sei falar um pouco de chinês.", ["会 (huì)", "冷 (lěng)", "买 (mǎi)"], 0, "会 (huì) indica habilidade aprendida."),
        ("今天天气 ___ 好。", "jīn tiān tiān qì ___ hǎo .", "Hoje o tempo está muito bom.", ["很 (hěn)", "是 (shì)", "有 (yǒu)"], 0, "很 (hěn) liga sujeito + adjetivo."),
        ("我很好，你 ___ ？", "wǒ hěn hǎo , nǐ ___ ?", "Estou bem, e você?", ["呢 (ne)", "了 (le)", "个 (gè)"], 0, "呢 (ne) devolve a pergunta ('e você?')."),
    ]

    # Generate remaining 18 HSK 3.0 models (03..20) and 20 HSK 2.0 models (01..20) = 40 total!
    specs = [("3.0", n) for n in range(3, 21)] + [("2.0", n) for n in range(1, 21)]
    for fmt, num in specs:
        rng = _random.Random(1000 * (3 if fmt == "3.0" else 2) + num)
        pool = list(HSK1_VOCAB)
        rng.shuffle(pool)

        if num <= 6:
            diff = "Iniciante"
        elif num <= 13:
            diff = "Básico"
        else:
            diff = "Completo HSK 1"

        qs = []
        # 3 Listening True/False
        for k in range(3):
            target = pool[k]
            is_true = (k + num) % 2 == 0
            shown_pt = target["pt"] if is_true else pool[k + 20]["pt"]
            qs.append({
                "section": "listening",
                "type": "tf",
                "prompt": f'Ouça o áudio em mandarim. A palavra significa "{shown_pt}"?',
                "audio_zh": target["hz"],
                "pinyin": target["py"],
                "options": ["Verdadeiro ✓", "Falso ✗"],
                "answer": 0 if is_true else 1,
                "explain": f'{target["hz"]} ({target["py"]}) significa "{target["pt"]}".',
            })

        # 3 Listening Multiple Choice
        for k in range(3, 6):
            target = pool[k]
            dists = [pool[k + 25], pool[k + 35]]
            opts = [target] + dists
            rng.shuffle(opts)
            qs.append({
                "section": "listening",
                "type": "mc",
                "prompt": "Ouça o áudio em mandarim e escolha o significado correto:",
                "audio_zh": target["hz"],
                "pinyin": target["py"],
                "options": [o["pt"] for o in opts],
                "answer": next(i for i, o in enumerate(opts) if o["hz"] == target["hz"]),
                "explain": f'{target["hz"]} ({target["py"]}) = {target["pt"]}. Exemplo: {target["ex_zh"]} ({target["ex_pt"]})',
            })

        # 3 Reading Multiple Choice
        for k in range(6, 9):
            target = pool[k]
            dists = [pool[k + 45], pool[k + 55]]
            opts = [target] + dists
            rng.shuffle(opts)
            qs.append({
                "section": "reading",
                "type": "mc",
                "prompt": "Leia o Hanzi e o Pinyin abaixo e escolha a tradução correta:",
                "reading_zh": target["hz"],
                "pinyin": target["py"],
                "options": [o["pt"] for o in opts],
                "answer": next(i for i, o in enumerate(opts) if o["hz"] == target["hz"]),
                "explain": f'{target["hz"]} ({target["py"]}) = {target["pt"]}.',
            })

        # 3 Reading Grammar Cloze
        clozes = rng.sample(cloze_bank, 3)
        for zh_c, py_c, pt_c, opts_c, ans_c, exp_c in clozes:
            qs.append({
                "section": "reading",
                "type": "mc",
                "prompt": f"Complete a lacuna ({pt_c}):",
                "reading_zh": zh_c,
                "pinyin": py_c,
                "options": list(opts_c),
                "answer": ans_c,
                "explain": exp_c,
            })

        exams.append({
            "id": f"exam-hsk1-{fmt.replace('.', '')}-{num:02d}",
            "format": fmt,
            "number": num,
            "difficulty": diff,
            "title": f"Simulado HSK 1 ({fmt}) · Modelo {num:02d}",
            "desc": f"Nível {diff} · 12 questões oficiais (6 Audição MP3 + 6 Leitura & Gramática). Aprovação: 120 / 200.",
            "questions": qs,
        })

    return exams


HSK1_GRAMMAR = _build_full_grammar()
HSK1_EXAMS = _build_40_exams()
