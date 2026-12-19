# 🌿 Kouyu (中文 STUDIO)

Aplicativo web **100% local**, gratuito e sem dependências externas (apenas **Python 3 stdlib + SQLite + HTML/CSS/JS**) no mesmo molde do **Mimetic**, adaptado especialmente para aprender **chinês mandarim do zero** — ouvindo, digitando em Pinyin, reconhecendo Hanzi e dominando os 4 tons com visual **Pastel Jade & Flor de Cerejeira**.

---

## ✨ Recursos Principais

- **Catálogo "Do Zero" + HSK 1 + Vídeos Reais do YouTube (16 aulas iniciais):**
  - **10 aulas guiadas offline (`zh-CN`)** na *Trilha Do Zero & HSK 1*: Os 4 Tons (`mā má mǎ mà`), Primeiras Saudações, Números e Idade, Apresentação Pessoal, Família, Pedindo Café e Chá, Restaurante Chinês, Compras e Preços, Horas e Rotina, Viagem e Direções — todas com **Hanzi + Pinyin com tons + tradução em PT-BR**.
  - **6 vídeos reais do YouTube** já verificados com legendas em chinês simplificado (*Slow Chinese Vlog HSK 1*, *Peppa Pig em Mandarim*, *Storytime in Chinese HSK 1–2*, *Minha Rotina Diária*).
  - **Busca direta no YouTube**, importação por link com legendas chinesas (`zh-Hans`/`zh-CN`/`zh`), upload de arquivos locais + `.srt`/`.vtt` e criador de aulas offline (aceita só Hanzi ou `Hanzi | Pinyin | Tradução`).
- **Digitação em Pinyin pensada para quem começa do zero:**
  - Digite **Pinyin sem acentos** (ex.: `ni hao`) e veja o **Hanzi (`你好`) + Pinyin colorido pelos 4 tons (`nǐ hǎo`)** aparecerem automaticamente ao completar cada sílaba (`v` ou `u` funcionam para `ü`).
  - **Botões rápidos na tela de estudo:**
    - `汉 Hanzi: ON/OFF` — esconda ou exiba os caracteres.
    - `Pīn Pinyin: ON/OFF` — desligue o Pinyin mantendo o Hanzi ligado para treinar leitura de Hanzi!
    - `🎨 Tons coloridos: ON/OFF` — cores fixas para os 4 tons (`1º mā`, `2º má`, `3º mǎ`, `4º mà`, neutro).
    - `1–4 Exigir nº do tom: OFF/ON` — ative quando quiser treinar os tons digitando `ni3 hao3` (`5` ou `0` para tom neutro).
- **Os 5 modos de estudo do Mimetic adaptados para mandarim:**
  1. **Tap to Arrange:** monte a frase tocando nos blocos (Hanzi + Pinyin colorido) na ordem ouvida.
  2. **Common words** *(padrão, `0.75x`)*: digite em Pinyin as palavras essenciais do HSK 1 enquanto termos extras ficam visíveis.
  3. **Every word** *(`1x`)*: digitação completa sílaba por sílaba em Pinyin.
  4. **Dictation:** escreva a frase inteira em **Pinyin** ou **Hanzi** e receba correção em caneta vermelha com Hanzi + Pinyin acima.
  5. **Shadowing (100% liberado, `zh-CN`):** ouça o modelo, fale em mandarim no microfone, receba notas de **Pronúncia & Tons** e **Fluência**, clique em qualquer caractere para dicas de som (`zh/ch/sh`, `j/q/x`, `ü`, tons) e ouça sua própria gravação.
- **Caderno de Ditado Progressivo (A4) & Vocabulário SRS (`zh-CN`):**
  - Caderno exibe pares Hanzi + Pinyin colorido, marcações em vermelho, marca-texto amarelo, anotações e impressão A4.
  - Flashcards com pronúncia `zh-CN`, Hanzi + Pinyin colorido e revisão espaçada.
- **Porta dedicada (`8766`):** roda lado a lado com o Mimetic (`8765`) sem conflito de porta!

---

## 🚀 Como Executar

### Pré-requisitos
- **Python 3.10+** (nenhum pacote `pip` externo é necessário).
- Navegador **Microsoft Edge** ou **Google Chrome** (recomendado para vozes `zh-CN` e reconhecimento de voz na *Web Speech API*).

### Início Rápido (Windows)
- **Modo aplicativo (sem janela de terminal, desliga sozinho ao fechar):** dê duplo clique em **`launch_kouyu.vbs`**.
- **Modo terminal:** dê duplo clique em **`start.bat`** ou execute:
  ```powershell
  python server.py
  ```
- Acesse: **`http://localhost:8766`**

---

## ⌨️ Atalhos de Teclado

| Tecla | Ação |
| :--- | :--- |
| `Esc` | Play / Pause da frase atual |
| `Tab` *(segurar)* | Revelar Pinyin + Hanzi em âmbar |
| `Enter` *(segurar)* | Ver tradução em português *(no modo Dictation: corrigir / próxima linha)* |
| `←` / `→` | Frase anterior / Próxima frase |
| `v` | Equivale a `ü` (ex.: `lv` para `lǜ`) |
| `1`–`4` / `5` | Número do tom quando o modo *"Exigir nº do tom"* estiver ativo |
