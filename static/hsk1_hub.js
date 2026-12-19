/* =========================================================
   TypeChi — HSK 1 Hub (Official Vocab, Grammar Guide & Exam Simulator)
   ========================================================= */

const HSK1Hub = (() => {
  let loaded = false;
  let vocabList = [];
  let grammarList = [];
  let examModels = [];

  let activeVocabCat = "all";
  let vocabSearch = "";
  let activeGrammarTag = "all";
  let grammarSearch = "";
  let activeExamFmt = "all";
  let examTimerHandle = null;
  let examStartMs = 0;

  // Word Detail & HanziWriter state
  let wdList = [];
  let wdIdx = 0;
  let wdWriters = [];
  let wdOutlineOn = true;
  let wdLooping = false;
  let wdAnimRunId = 0;

  // Exam runner state
  let currentExam = null;
  let examQIdx = 0;
  let examAnswers = [];
  let examAnsweredCurrent = false;

  async function ensureLoaded() {
    if (loaded) return;
    try {
      const data = await window.apiFetch("/api/hsk1/data");
      vocabList = data.vocab || [];
      grammarList = data.grammar || [];
      examModels = data.exams || [];
      loaded = true;
    } catch (err) {
      window.showToast("Erro ao carregar dados HSK 1: " + err.message);
    }
  }

  /* ---------------- 1. Official HSK 1 Vocabulary Explorer ---------------- */
  async function initVocabExplorer() {
    await ensureLoaded();
    const catsEl = document.getElementById("hsk1-vocab-cats");
    if (catsEl && !catsEl.dataset.ready) {
      const cats = ["all", ...new Set(vocabList.map((w) => w.cat))];
      catsEl.innerHTML = cats
        .map(
          (c) =>
            `<button class="pill ${c === activeVocabCat ? "active" : ""}" data-vcat="${window.escapeHtml(c)}">${c === "all" ? `Todas (${vocabList.length})` : window.escapeHtml(c)}</button>`
        )
        .join("");
      catsEl.dataset.ready = "1";
      catsEl.addEventListener("click", (e) => {
        const pill = e.target.closest("[data-vcat]");
        if (!pill) return;
        activeVocabCat = pill.dataset.vcat;
        catsEl.querySelectorAll(".pill").forEach((p) => p.classList.toggle("active", p === pill));
        renderVocabGrid();
      });
    }
    renderVocabGrid();
  }

  function getFilteredVocab() {
    let list = vocabList;
    if (activeVocabCat !== "all") {
      list = list.filter((w) => w.cat === activeVocabCat);
    }
    if (vocabSearch) {
      const q = vocabSearch.toLowerCase();
      list = list.filter(
        (w) =>
          w.hz.includes(q) ||
          w.py.toLowerCase().includes(q) ||
          window.ChiUtils.stripTones(w.py).includes(q) ||
          w.pt.toLowerCase().includes(q)
      );
    }
    return list;
  }

  function renderVocabGrid() {
    const grid = document.getElementById("hsk1-vocab-grid");
    if (!grid) return;
    const list = getFilteredVocab();
    if (!list.length) {
      grid.className = "hsk1-vocab-sections";
      grid.innerHTML = `<div class="card" style="padding:24px;color:var(--ink-muted)">Nenhuma palavra encontrada.</div>`;
      return;
    }

    // Group words by category (exact HSK Simulator section + square tile button layout!)
    const groups = new Map();
    list.forEach((w, globalIdx) => {
      if (!groups.has(w.cat)) groups.set(w.cat, []);
      groups.get(w.cat).push({ w, globalIdx });
    });

    grid.className = "hsk1-vocab-sections";
    grid.innerHTML = [...groups.entries()]
      .map(
        ([cat, items]) => `
        <div class="hsk1-cat-section">
          <div class="hsk1-cat-section-head">
            <h3>${window.escapeHtml(cat)}</h3>
            <span>${items.length} palavras</span>
          </div>
          <div class="hsk1-tiles-grid">
            ${items
              .map(
                ({ w, globalIdx }) => `
                <button type="button" class="hsk1-tile-btn" data-open-wd="${globalIdx}" title="Clique para ouvir, ver ordem dos traços e desenhar ${window.escapeHtml(w.hz)}">
                  <span class="hsk1-tile-hz">${window.escapeHtml(w.hz)}</span>
                  <span class="hsk1-tile-py">${window.ChiUtils.renderColoredPinyin(w.py)}</span>
                  <span class="hsk1-tile-pt">${window.escapeHtml(w.pt)}</span>
                </button>
              `
              )
              .join("")}
          </div>
        </div>
      `
      )
      .join("");

    grid.querySelectorAll("[data-open-wd]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.openWd);
        openWordDetail(list, idx);
      });
    });
  }

  /* ---------------- Full-Page Editorial Word Detail + HanziWriter ---------------- */
  function renderRubySentence(zhText, pyText, targetHz) {
    const units = window.ChiUtils.alignHanziPinyin(zhText, pyText || "");
    return units
      .map((u) => {
        if (u.isPunct) {
          return `<span class="wd-ex-ruby-unit"><span class="wd-ex-ruby-hz">${window.escapeHtml(u.hanzi)}</span><span class="wd-ex-ruby-py">&nbsp;</span></span>`;
        }
        const isTarget = targetHz && targetHz.includes(u.hanzi);
        return `<span class="wd-ex-ruby-unit"><span class="wd-ex-ruby-hz ${isTarget ? "is-target" : ""}">${window.escapeHtml(u.hanzi)}</span><span class="wd-ex-ruby-py">${window.escapeHtml(u.pinyin)}</span></span>`;
      })
      .join("");
  }

  function openWordDetail(list, idx) {
    if (!list || !list[idx]) return;
    wdList = list;
    wdIdx = idx;
    const w = wdList[wdIdx];

    stopWriterLoop();

    // Switch to full-page word-detail view
    document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
    document.getElementById("view-word-detail")?.classList.add("active");
    document.querySelectorAll(".nav-link").forEach((b) => b.classList.toggle("active", b.dataset.route === "wordbook"));
    window.AppState.route = "word-detail";
    window.scrollTo({ top: 0, behavior: "smooth" });

    // Breadcrumb & 2-column Hero
    const bcEl = document.getElementById("wd-bc-word");
    if (bcEl) bcEl.textContent = w.hz;
    document.getElementById("wd-cat-tag").textContent = (w.cat || "HSK 1").toUpperCase();
    document.getElementById("wd-main-hz").textContent = w.hz;
    document.getElementById("wd-main-py").innerHTML = window.ChiUtils.renderColoredPinyin(w.py);
    const heroTitle = document.getElementById("wd-hero-title");
    if (heroTitle) heroTitle.textContent = `${w.hz} — ${w.pt}`;

    const saveBtn = document.getElementById("btn-wd-save-srs");
    if (saveBtn) saveBtn.textContent = "+ Salvar nos Flashcards";

    // Play native MP3 pronunciation automatically
    if (window.speakZhText) window.speakZhText(w.hz, 0.75);

    // Mount HanziWriter stroke-order boxes
    const boxesEl = document.getElementById("wd-writer-boxes");
    const statusEl = document.getElementById("wd-writer-status");
    boxesEl.innerHTML = "";
    wdWriters = [];

    const chars = [...w.hz].filter((ch) => window.ChiUtils.isCJK(ch));
    if (typeof window.HanziWriter === "undefined") {
      boxesEl.innerHTML = chars
        .map((ch) => `<div class="hanzi-grid-box"><span style="font-family:var(--font-zh);font-size:88px;color:#1a1a2e">${window.escapeHtml(ch)}</span></div>`)
        .join("");
      statusEl.textContent = "Visualização estática (conecte-se à internet para animar os traços).";
    } else {
      chars.forEach((ch, ci) => {
        const box = document.createElement("div");
        box.className = "hanzi-grid-box";
        box.id = `hanzi-box-${ci}`;
        boxesEl.appendChild(box);
        const writer = window.HanziWriter.create(box.id, ch, {
          width: 146,
          height: 146,
          padding: 10,
          strokeColor: "#1a1a2e",
          radicalColor: "#9e3324",
          outlineColor: "#c8c2b4",
          drawingColor: "#9e3324",
          drawingWidth: 18,
          showOutline: wdOutlineOn,
          showCharacter: true,
          strokeAnimationSpeed: 1,
          delayBetweenStrokes: 260,
        });
        wdWriters.push({ ch, writer });
      });
      statusEl.textContent =
        'Clique em "▶ Animar traços" (loop) ou "✍️ Praticar desenhando" (anima uma vez e libera o desenho).';
    }

    // Example Sentences Stack (Ruby Hanzi + Pinyin + Italic PT + Ouvir frase)
    const matchedGrammar = grammarList.find((g) => g.title.startsWith(w.hz + " ") || g.title.startsWith(w.hz + "("));
    const examples = [];
    if (w.ex_zh) examples.push({ zh: w.ex_zh, py: w.ex_py || "", pt: w.ex_pt || "" });
    if (matchedGrammar?.examples) {
      for (const ex of matchedGrammar.examples) {
        if (!examples.some((e) => e.zh === ex.zh)) examples.push(ex);
      }
    }
    const exStack = document.getElementById("wd-examples-stack");
    if (exStack) {
      exStack.innerHTML = examples
        .map(
          (ex, ei) => `
          <div class="wd-example-card">
            <div class="wd-ex-ruby-line">${renderRubySentence(ex.zh, ex.py, w.hz)}</div>
            <div class="wd-ex-pt-italic">${window.escapeHtml(ex.pt)}</div>
            <button type="button" class="wd-ex-listen-btn" data-wd-ex-play="${ei}">🔊 Ouvir frase</button>
          </div>
        `
        )
        .join("");
      exStack.querySelectorAll("[data-wd-ex-play]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const ex = examples[Number(btn.dataset.wdExPlay)];
          if (ex?.zh && window.speakZhText) window.speakZhText(ex.zh, 0.72);
        });
      });
    }

    // Gold Left-Border Grammar Callout
    const gTextEl = document.getElementById("wd-grammar-note-text");
    if (gTextEl) {
      if (matchedGrammar) {
        gTextEl.innerHTML = `<strong>${window.escapeHtml(matchedGrammar.formula)}</strong> — ${window.escapeHtml(matchedGrammar.desc)}`;
      } else {
        gTextEl.textContent = `Palavra essencial da categoria ${w.cat} no HSK 1. Pratique ouvir a pronúncia (${w.py}) e usar "${w.hz}" em frases curtas do dia a dia.`;
      }
    }

    // Related Words in the Same Category
    const sameCat = vocabList.filter((x) => x.cat === w.cat && x.hz !== w.hz).slice(0, 10);
    const relLabel = document.getElementById("wd-related-label");
    if (relLabel) relLabel.textContent = `Mais ${w.cat} em HSK 1 (${sameCat.length})`;
    const relRow = document.getElementById("wd-related-row");
    if (relRow) {
      relRow.innerHTML = sameCat
        .map(
          (rw, ri) => `
          <button type="button" class="vocab-chip" data-rel-idx="${ri}">
            <span class="vc-hanzi">${window.escapeHtml(rw.hz)}</span>
            <span class="vc-pinyin">${window.ChiUtils.renderColoredPinyin(rw.py)}</span>
          </button>
        `
        )
        .join("");
      relRow.querySelectorAll("[data-rel-idx]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const rw = sameCat[Number(btn.dataset.relIdx)];
          const fullIdx = vocabList.findIndex((x) => x.hz === rw.hz);
          openWordDetail(vocabList, fullIdx >= 0 ? fullIdx : 0);
        });
      });
    }

    // Prev / Next Large Cards
    const prevBtn = document.getElementById("btn-wd-prev");
    const nextBtn = document.getElementById("btn-wd-next");
    const prevW = wdIdx > 0 ? wdList[wdIdx - 1] : null;
    const nextW = wdIdx < wdList.length - 1 ? wdList[wdIdx + 1] : null;
    if (prevBtn) {
      prevBtn.disabled = !prevW;
      document.getElementById("wd-prev-hz").textContent = prevW ? prevW.hz : "—";
      document.getElementById("wd-prev-py").textContent = prevW ? prevW.py : "";
    }
    if (nextBtn) {
      nextBtn.disabled = !nextW;
      document.getElementById("wd-next-hz").textContent = nextW ? nextW.hz : "—";
      document.getElementById("wd-next-py").textContent = nextW ? nextW.py : "";
    }
  }

  function stopWriterLoop() {
    wdLooping = false;
    wdAnimRunId++;
    const btn = document.getElementById("btn-wd-animate");
    if (btn) btn.textContent = "▶ Animar traços";
  }

  async function animateAllWritersLoop() {
    if (!wdWriters.length) return;
    const btn = document.getElementById("btn-wd-animate");
    const statusEl = document.getElementById("wd-writer-status");

    if (wdLooping) {
      stopWriterLoop();
      statusEl.textContent = "Animação pausada. Clique em '▶ Animar traços' ou '✍️ Praticar desenhando'.";
      return;
    }

    wdLooping = true;
    const runId = ++wdAnimRunId;
    if (btn) btn.textContent = "⏹ Parar animação";
    statusEl.textContent = "Animando os traços em loop... (clique em '⏹ Parar animação' ou '✍️ Praticar desenhando')";

    while (wdLooping && runId === wdAnimRunId) {
      for (const item of wdWriters) {
        if (!wdLooping || runId !== wdAnimRunId) break;
        await new Promise((resolve) => {
          item.writer.animateCharacter({ onComplete: resolve });
        });
      }
      if (!wdLooping || runId !== wdAnimRunId) break;
      await new Promise((resolve) => setTimeout(resolve, 750));
    }
  }

  async function startDrawingQuiz() {
    if (!wdWriters.length) return;
    stopWriterLoop();
    const runId = ++wdAnimRunId;
    const statusEl = document.getElementById("wd-writer-status");

    // Animate once before starting drawing practice
    statusEl.textContent = "Observe a ordem dos traços uma vez e depois desenhe...";
    for (const item of wdWriters) {
      if (runId !== wdAnimRunId) return;
      await new Promise((resolve) => {
        item.writer.animateCharacter({ onComplete: resolve });
      });
    }
    if (runId !== wdAnimRunId) return;

    let step = 0;
    function quizNext() {
      if (runId !== wdAnimRunId) return;
      if (step >= wdWriters.length) {
        window.SoundFX.success();
        statusEl.textContent = "🎉 太棒了！Você desenhou todos os traços na ordem certa!";
        return;
      }
      const { ch, writer } = wdWriters[step];
      statusEl.textContent = `✍️ Sua vez! Desenhe "${ch}" traço por traço dentro do quadro.`;
      writer.quiz({
        showHintAfterMisses: 2,
        highlightOnComplete: true,
        onCorrectStroke: () => {
          window.SoundFX.tick();
        },
        onMistake: () => {
          window.SoundFX.wrong();
          statusEl.textContent = `Quase! Siga a direção do traço em "${ch}" (dica aparece após 2 tentativas).`;
        },
        onComplete: () => {
          step++;
          quizNext();
        },
      });
    }

    quizNext();
  }

  /* ---------------- 2. HSK 1 Grammar Guide ---------------- */
  async function openGrammarView() {
    await ensureLoaded();
    const tagsEl = document.getElementById("hsk1-grammar-tags");
    if (tagsEl && !tagsEl.dataset.ready) {
      const tags = ["all", ...new Set(grammarList.map((g) => g.tag))];
      tagsEl.innerHTML = tags
        .map(
          (t) =>
            `<button class="pill ${t === activeGrammarTag ? "active" : ""}" data-gtag="${window.escapeHtml(t)}">${t === "all" ? `Todas (${grammarList.length})` : window.escapeHtml(t)}</button>`
        )
        .join("");
      tagsEl.dataset.ready = "1";
      tagsEl.addEventListener("click", (e) => {
        const pill = e.target.closest("[data-gtag]");
        if (!pill) return;
        activeGrammarTag = pill.dataset.gtag;
        tagsEl.querySelectorAll(".pill").forEach((p) => p.classList.toggle("active", p === pill));
        renderGrammarGrid();
      });
    }
    renderGrammarGrid();
  }

  function renderGrammarGrid() {
    const grid = document.getElementById("hsk1-grammar-grid");
    if (!grid) return;
    let list =
      activeGrammarTag === "all"
        ? grammarList
        : grammarList.filter((g) => g.tag === activeGrammarTag);

    if (grammarSearch) {
      const q = grammarSearch.toLowerCase();
      list = list.filter(
        (g) =>
          g.title.toLowerCase().includes(q) ||
          g.desc.toLowerCase().includes(q) ||
          g.tag.toLowerCase().includes(q) ||
          g.formula.toLowerCase().includes(q)
      );
    }

    const cntEl = document.getElementById("hsk1-grammar-shown-count");
    if (cntEl) cntEl.textContent = `${list.length} ${list.length === 1 ? "nota" : "notas"}`;

    if (!list.length) {
      grid.innerHTML = `<div class="card" style="padding:24px;grid-column:1/-1;color:var(--ink-muted)">Nenhuma nota gramatical encontrada.</div>`;
      return;
    }

    grid.innerHTML = list
      .map(
        (g) => `
        <article class="grammar-card">
          <span class="grammar-tag">${window.escapeHtml(g.tag)}</span>
          <h3 class="grammar-title">${window.escapeHtml(g.title)}</h3>
          <div class="grammar-formula">${window.escapeHtml(g.formula)}</div>
          <p class="grammar-desc">${window.escapeHtml(g.desc)}</p>
          <div class="grammar-examples">
            ${g.examples
              .map(
                (ex) => `
                <div class="grammar-ex-row">
                  <div>
                    <div class="grammar-ex-zh">${window.escapeHtml(ex.zh)}</div>
                    <div class="grammar-ex-py">${window.ChiUtils.renderColoredPinyin(ex.py)}</div>
                    <div class="grammar-ex-pt">${window.escapeHtml(ex.pt)}</div>
                  </div>
                  <button type="button" class="btn-transport" data-gram-speak="${window.escapeHtml(ex.zh)}" title="Ouvir exemplo">🔊</button>
                </div>
              `
              )
              .join("")}
          </div>
        </article>
      `
      )
      .join("");

    grid.querySelectorAll("[data-gram-speak]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (window.speakZhText) window.speakZhText(btn.dataset.gramSpeak, 0.72);
      });
    });
  }

  /* ---------------- 3. HSK 1 Official Exam Simulator (40 Models: 20 HSK 3.0 + 20 HSK 2.0) ---------------- */
  function getExamScores() {
    try {
      return JSON.parse(localStorage.getItem("typechi_exam_scores") || "{}");
    } catch (_) {
      return {};
    }
  }

  function saveExamScore(examId, score) {
    if (!examId || examId === "random") return;
    const scores = getExamScores();
    scores[examId] = Math.max(scores[examId] || 0, score);
    localStorage.setItem("typechi_exam_scores", JSON.stringify(scores));
  }

  function stopExamTimer() {
    if (examTimerHandle) {
      clearInterval(examTimerHandle);
      examTimerHandle = null;
    }
  }

  function startExamTimer() {
    stopExamTimer();
    examStartMs = Date.now();
    const el = document.getElementById("exam-timer-pill");
    const tick = () => {
      const sec = Math.floor((Date.now() - examStartMs) / 1000);
      const mm = String(Math.floor(sec / 60)).padStart(2, "0");
      const ss = String(sec % 60).padStart(2, "0");
      if (el) el.textContent = `⏱ ${mm}:${ss}`;
    };
    tick();
    examTimerHandle = setInterval(tick, 1000);
  }

  function getExamTierInfo(num) {
    if (num <= 5) return { label: "INICIAL", flames: '🔥🔥<span class="flame-off">🔥</span>', color: "#2d7a4f" };
    if (num <= 15) return { label: "OFICIAL", flames: "🔥🔥🔥", color: "#2d5f9a" };
    return { label: "HARD", flames: "🔥🔥🔥", color: "#9e3324" };
  }

  async function openExamHome() {
    await ensureLoaded();
    stopExamTimer();
    document.getElementById("exam-home-panel")?.classList.remove("hidden");
    document.getElementById("exam-runner-panel")?.classList.add("hidden");
    document.getElementById("exam-result-panel")?.classList.add("hidden");
    renderExamModelsGrid();
  }

  function renderExamModelsGrid() {
    const container = document.getElementById("exam-models-grid");
    if (!container) return;
    const scores = getExamScores();

    const sections = [];
    if (activeExamFmt === "all" || activeExamFmt === "2.0") {
      sections.push({
        label: "FORMATO 2.0",
        items: examModels.filter((m) => (m.format || "3.0") === "2.0"),
      });
    }
    if (activeExamFmt === "all" || activeExamFmt === "3.0") {
      sections.push({
        label: "FORMATO 3.0",
        items: examModels.filter((m) => (m.format || "3.0") === "3.0"),
      });
    }

    container.innerHTML = sections
      .map(
        (sec) => `
        <div class="exam-section-block">
          <div class="nv-sec-label">${sec.label}</div>
          <div class="exam-pdf-grid">
            ${sec.items
              .map((m) => {
                const num = m.number || 1;
                const tier = getExamTierInfo(num);
                const best = scores[m.id];
                const statusHtml =
                  best !== undefined
                    ? `<div class="exam-pdf-status ${best >= 120 ? "done-ok" : ""}">${best >= 120 ? "✓ Aprovado" : "• Realizado"} · ${best}/200</div>`
                    : `<div class="exam-pdf-status">Não realizado</div>`;
                return `
                  <article class="exam-pdf-card">
                    <span class="exam-pdf-kicker">HSK 1</span>
                    <h3 class="exam-pdf-title">HSK1 · Simulado ${num}</h3>
                    <div class="exam-pdf-tier"><span style="color:${tier.color}">${tier.flames}</span> ${tier.label}</div>
                    ${statusHtml}
                    <button type="button" class="exam-pdf-btn" data-start-exam="${window.escapeHtml(m.id)}">▶ Acessar</button>
                  </article>
                `;
              })
              .join("")}
          </div>
        </div>
      `
      )
      .join("");

    container.querySelectorAll("[data-start-exam]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const model = examModels.find((m) => m.id === btn.dataset.startExam);
        if (model) startExam(model);
      });
    });
  }

  function buildRandomExam() {
    const pool = [...vocabList].sort(() => Math.random() - 0.5);
    const qs = [];
    // 5 Listening MC questions
    for (let i = 0; i < 5 && i < pool.length; i++) {
      const target = pool[i];
      const distractors = pool
        .filter((w) => w.hz !== target.hz)
        .sort(() => Math.random() - 0.5)
        .slice(0, 2);
      const opts = [target, ...distractors].sort(() => Math.random() - 0.5);
      qs.push({
        section: "listening",
        type: "mc",
        prompt: "Ouça a palavra em mandarim e escolha o significado correto:",
        audio_zh: target.hz,
        pinyin: target.py,
        options: opts.map((o) => o.pt),
        answer: opts.findIndex((o) => o.hz === target.hz),
        explain: `${target.hz} (${target.py}) = ${target.pt}. Exemplo: ${target.ex_zh} (${target.ex_pt})`,
      });
    }
    // 5 Reading MC questions
    for (let i = 5; i < 10 && i < pool.length; i++) {
      const target = pool[i];
      const distractors = pool
        .filter((w) => w.hz !== target.hz)
        .sort(() => Math.random() - 0.5)
        .slice(0, 2);
      const opts = [target, ...distractors].sort(() => Math.random() - 0.5);
      qs.push({
        section: "reading",
        type: "mc",
        prompt: "Leia a palavra HSK 1 e escolha a tradução correta:",
        reading_zh: target.hz,
        pinyin: target.py,
        options: opts.map((o) => o.pt),
        answer: opts.findIndex((o) => o.hz === target.hz),
        explain: `${target.hz} (${target.py}) = ${target.pt}.`,
      });
    }
    return { id: "random", title: "Simulado Aleatório HSK 1", questions: qs };
  }

  function startExam(model) {
    currentExam = model;
    examQIdx = 0;
    examAnswers = [];
    document.getElementById("exam-home-panel").classList.add("hidden");
    document.getElementById("exam-result-panel").classList.add("hidden");
    document.getElementById("exam-runner-panel").classList.remove("hidden");
    startExamTimer();
    renderExamQuestion();
  }

  function renderExamQuestion() {
    const q = currentExam.questions[examQIdx];
    examAnsweredCurrent = false;
    const total = currentExam.questions.length;
    document.getElementById("exam-q-counter").textContent = `Questão ${examQIdx + 1} / ${total}`;
    document.getElementById("exam-section-badge").textContent =
      q.section === "listening" ? "PARTE 1 · COMPREENSÃO AUDITIVA (AUDIÇÃO)" : "PARTE 2 · COMPREENSÃO DE LEITURA";
    document.getElementById("exam-q-prompt").textContent = q.prompt;

    const audioBox = document.getElementById("exam-audio-box");
    const readBox = document.getElementById("exam-reading-box");
    const expEl = document.getElementById("exam-explain");
    const nextBtn = document.getElementById("btn-exam-next");

    expEl.classList.add("hidden");
    nextBtn.classList.add("hidden");

    if (q.section === "listening") {
      audioBox.classList.remove("hidden");
      readBox.classList.add("hidden");
      if (window.speakZhText) window.speakZhText(q.audio_zh, 0.78);
    } else {
      audioBox.classList.add("hidden");
      readBox.classList.remove("hidden");
      document.getElementById("exam-reading-zh").textContent = q.reading_zh || "";
      document.getElementById("exam-reading-py").innerHTML = q.pinyin
        ? window.ChiUtils.renderColoredPinyin(q.pinyin)
        : "";
    }

    const optsEl = document.getElementById("exam-options");
    optsEl.innerHTML = q.options
      .map(
        (opt, idx) =>
          `<button type="button" class="exam-opt-btn" data-opt-idx="${idx}">${String.fromCharCode(65 + idx)}. ${window.escapeHtml(opt)}</button>`
      )
      .join("");

    optsEl.querySelectorAll(".exam-opt-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (examAnsweredCurrent) return;
        examAnsweredCurrent = true;
        const chosen = Number(btn.dataset.optIdx);
        const isRight = chosen === q.answer;
        examAnswers.push({ q, chosen, isRight });

        optsEl.querySelectorAll(".exam-opt-btn").forEach((b, i) => {
          b.disabled = true;
          if (i === q.answer) b.classList.add("opt-correct");
          else if (i === chosen && !isRight) b.classList.add("opt-wrong");
        });

        if (isRight) window.SoundFX.success();
        else {
          window.SoundFX.wrong();
          const hzKey = q.audio_zh || q.reading_zh || "";
          if (hzKey && window.ChiUtils.hasCJK(hzKey)) {
            window.QuizzesStats?.recordErrorWord({
              hz: hzKey,
              py: q.pinyin || "",
              pt: q.explain || "",
            });
          }
        }

        expEl.innerHTML = `<strong>${isRight ? "✓ Correto!" : "✗ Atenção:"}</strong> ${window.escapeHtml(q.explain)}`;
        expEl.classList.remove("hidden");
        nextBtn.textContent = examQIdx < total - 1 ? "Próxima questão →" : "Ver resultado (0–200) →";
        nextBtn.classList.remove("hidden");
      });
    });
  }

  function showExamResult() {
    stopExamTimer();
    const elapsedSec = Math.max(1, Math.floor((Date.now() - examStartMs) / 1000));
    const timeStr = `${String(Math.floor(elapsedSec / 60)).padStart(2, "0")}:${String(elapsedSec % 60).padStart(2, "0")}`;
    document.getElementById("exam-runner-panel").classList.add("hidden");
    document.getElementById("exam-result-panel").classList.remove("hidden");

    const listenAns = examAnswers.filter((a) => a.q.section === "listening");
    const readAns = examAnswers.filter((a) => a.q.section === "reading");
    const listenScore = listenAns.length
      ? Math.round((listenAns.filter((a) => a.isRight).length / listenAns.length) * 100)
      : 0;
    const readScore = readAns.length
      ? Math.round((readAns.filter((a) => a.isRight).length / readAns.length) * 100)
      : 0;
    const totalScore = listenScore + readScore;
    const passed = totalScore >= 120;
    if (currentExam?.id) saveExamScore(currentExam.id, totalScore);
    window.QuizzesStats?.recordExamHistory({
      id: currentExam?.id || "exam",
      title: currentExam?.title || "Simulado HSK 1",
      listen: listenScore,
      read: readScore,
      total: totalScore,
    });

    document.getElementById("exam-score-big").textContent = `${totalScore} / 200`;
    const badge = document.getElementById("exam-pass-badge");
    badge.textContent = passed ? "🎉 Aprovado no HSK 1! (mínimo 120)" : "Continue praticando! (mínimo 120 para aprovação)";
    badge.classList.toggle("failed", !passed);
    document.getElementById("exam-breakdown").textContent =
      `Audição: ${listenScore} / 100  ·  Leitura: ${readScore} / 100  ·  Tempo: ${timeStr}`;

    const revEl = document.getElementById("exam-review-list");
    revEl.innerHTML = examAnswers
      .map(
        (a, i) => `
        <div class="exam-review-item ${a.isRight ? "rev-ok" : "rev-err"}">
          <div><strong>Q${i + 1} (${a.q.section === "listening" ? "Audição" : "Leitura"}):</strong> ${a.isRight ? "✓ Acertou" : "✗ Errou"} — ${window.escapeHtml(a.q.explain)}</div>
        </div>
      `
      )
      .join("");
  }

  async function renderHomeSamples() {
    await ensureLoaded();
    const cntEl = document.getElementById("home-vocab-count");
    if (cntEl && vocabList.length) cntEl.textContent = String(vocabList.length);
    const gCntEl = document.getElementById("home-grammar-count");
    if (gCntEl && grammarList.length) gCntEl.textContent = String(grammarList.length);
    const eCntEl = document.getElementById("home-exam-count");
    if (eCntEl && examModels.length) eCntEl.textContent = String(examModels.length);

    const vEl = document.getElementById("home-vocab-sample");
    if (vEl && vocabList.length) {
      const sample = vocabList.slice(0, 18);
      vEl.innerHTML = sample
        .map(
          (w, i) => `
          <button type="button" class="vocab-chip" data-sample-v="${i}" title="${window.escapeHtml(w.pt)} — clique para ver traços e ouvir">
            <span class="vc-hanzi">${window.escapeHtml(w.hz)}</span>
            <span class="vc-pinyin">${window.ChiUtils.renderColoredPinyin(w.py)}</span>
          </button>
        `
        )
        .join("");
      vEl.querySelectorAll("[data-sample-v]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const idx = Number(btn.dataset.sampleV);
          openWordDetail(sample, idx);
        });
      });
    }

    const gEl = document.getElementById("home-grammar-sample");
    if (gEl && grammarList.length) {
      gEl.innerHTML = grammarList
        .slice(0, 20)
        .map((g) => {
          const shortTitle = g.title.split("—")[0].trim();
          return `
            <button type="button" class="vocab-chip" data-sample-g="${window.escapeHtml(g.tag)}">
              <span class="vc-hanzi" style="font-size:16px">${window.escapeHtml(shortTitle)}</span>
              <span class="vc-pinyin">${window.escapeHtml(g.tag)}</span>
            </button>
          `;
        })
        .join("");
      gEl.querySelectorAll("[data-sample-g]").forEach((btn) => {
        btn.addEventListener("click", () => {
          activeGrammarTag = btn.dataset.sampleG;
          window.navigateTo("grammar");
        });
      });
    }
  }

  /* ---------------- Sub-tabs & Events ---------------- */
  document.addEventListener("DOMContentLoaded", () => {
    renderHomeSamples();

    document.getElementById("card-go-lessons")?.addEventListener("click", () => {
      document.getElementById("home-lessons-anchor")?.scrollIntoView({ behavior: "smooth" });
    });

    document.querySelectorAll("[data-jump-route]").forEach((el) => {
      el.addEventListener("click", () => {
        const route = el.dataset.jumpRoute;
        const wbTab = el.dataset.wbTab;
        window.navigateTo(route);
        if (route === "wordbook" && wbTab) {
          switchWbTab(wbTab);
        }
      });
    });
    const tabHsk1 = document.getElementById("btn-wb-tab-hsk1");
    const tabMine = document.getElementById("btn-wb-tab-mine");
    const panelHsk1 = document.getElementById("wb-panel-hsk1");
    const panelMine = document.getElementById("wb-panel-mine");

    function switchWbTab(which) {
      const isHsk1 = which === "hsk1";
      tabHsk1?.classList.toggle("active-subtab", isHsk1);
      tabMine?.classList.toggle("active-subtab", !isHsk1);
      panelHsk1?.classList.toggle("hidden", !isHsk1);
      panelMine?.classList.toggle("hidden", isHsk1);
      if (isHsk1) initVocabExplorer();
      else window.StudyTools?.loadWordbook();
    }

    tabHsk1?.addEventListener("click", () => switchWbTab("hsk1"));
    tabMine?.addEventListener("click", () => switchWbTab("mine"));
    document.getElementById("btn-start-review")?.addEventListener("click", () => {
      switchWbTab("mine");
    });

    document.getElementById("hsk1-vocab-search")?.addEventListener("input", (e) => {
      vocabSearch = e.target.value.trim();
      renderVocabGrid();
    });

    document.getElementById("btn-import-theme-srs")?.addEventListener("click", async () => {
      const list = getFilteredVocab();
      if (!list.length) return;
      try {
        const res = await window.apiFetch("/api/wordbook/bulk", {
          method: "POST",
          body: JSON.stringify({
            words: list.map((w) => ({
              word: w.hz,
              pinyin: w.py,
              translation: w.pt,
              context_sentence: `${w.ex_zh} (${w.ex_pt})`,
            })),
          }),
        });
        window.showToast(`${res.added} palavras HSK 1 adicionadas aos seus Flashcards!`);
        window.StudyTools?.loadWordbook();
      } catch (err) {
        window.showToast("Erro: " + err.message);
      }
    });

    // Word Detail Modal controls
    document.getElementById("btn-close-word-detail")?.addEventListener("click", () => {
      stopWriterLoop();
      document.getElementById("modal-word-detail")?.classList.add("hidden");
    });
    document.getElementById("modal-word-detail")?.addEventListener("click", (e) => {
      if (e.target.id === "modal-word-detail") {
        stopWriterLoop();
        e.target.classList.add("hidden");
      }
    });
    document.getElementById("btn-wd-speak")?.addEventListener("click", () => {
      const w = wdList[wdIdx];
      if (w && window.speakZhText) window.speakZhText(w.hz, 0.78);
    });
    document.getElementById("btn-wd-slow")?.addEventListener("click", () => {
      const w = wdList[wdIdx];
      if (w && window.speakZhText) window.speakZhText(w.hz, 0.55);
    });
    document.getElementById("btn-wd-speak-ex")?.addEventListener("click", () => {
      const w = wdList[wdIdx];
      if (w?.ex_zh && window.speakZhText) window.speakZhText(w.ex_zh, 0.72);
    });
    document.getElementById("btn-wd-save-srs")?.addEventListener("click", async (e) => {
      const w = wdList[wdIdx];
      if (!w) return;
      try {
        await window.apiFetch("/api/wordbook", {
          method: "POST",
          body: JSON.stringify({
            word: w.hz,
            pinyin: w.py,
            translation: w.pt,
            context_sentence: `${w.ex_zh} (${w.ex_pt})`,
          }),
        });
        e.currentTarget.textContent = "✓ Salvo nos Flashcards";
        window.showToast(`"${w.hz}" salvo nos Flashcards SRS!`);
      } catch (err) {
        window.showToast("Erro: " + err.message);
      }
    });
    document.getElementById("btn-wd-animate")?.addEventListener("click", animateAllWritersLoop);
    document.getElementById("btn-wd-quiz")?.addEventListener("click", startDrawingQuiz);
    document.getElementById("btn-wd-outline")?.addEventListener("click", (e) => {
      wdOutlineOn = !wdOutlineOn;
      e.currentTarget.textContent = `👁 Contorno: ${wdOutlineOn ? "ON" : "OFF"}`;
      wdWriters.forEach(({ writer }) => {
        if (wdOutlineOn) writer.showOutline();
        else writer.hideOutline();
      });
    });
    document.getElementById("btn-wd-prev")?.addEventListener("click", () => {
      if (wdIdx > 0) openWordDetail(wdList, wdIdx - 1);
    });
    document.getElementById("btn-wd-next")?.addEventListener("click", () => {
      if (wdIdx < wdList.length - 1) openWordDetail(wdList, wdIdx + 1);
    });

    document.getElementById("hsk1-grammar-search")?.addEventListener("input", (e) => {
      grammarSearch = e.target.value.trim();
      renderGrammarGrid();
    });

    document.getElementById("exam-format-pills")?.addEventListener("click", (e) => {
      const pill = e.target.closest("[data-efmt]");
      if (!pill) return;
      activeExamFmt = pill.dataset.efmt;
      document.querySelectorAll("#exam-format-pills .pill").forEach((p) => p.classList.toggle("active", p === pill));
      renderExamModelsGrid();
    });

    document.getElementById("btn-start-random-exam-top")?.addEventListener("click", async () => {
      await ensureLoaded();
      startExam(buildRandomExam());
    });

    document.getElementById("btn-wd-go-grammar")?.addEventListener("click", () => {
      stopWriterLoop();
      window.navigateTo("grammar");
    });

    // Exam controls
    document.getElementById("btn-exam-back")?.addEventListener("click", openExamHome);
    document.getElementById("btn-exam-list-back")?.addEventListener("click", openExamHome);
    document.getElementById("btn-exam-retry")?.addEventListener("click", () => {
      if (currentExam) startExam(currentExam);
    });
    document.getElementById("btn-exam-play-audio")?.addEventListener("click", () => {
      const q = currentExam?.questions[examQIdx];
      if (q?.audio_zh && window.speakZhText) window.speakZhText(q.audio_zh, 0.78);
    });
    document.getElementById("btn-exam-play-slow")?.addEventListener("click", () => {
      const q = currentExam?.questions[examQIdx];
      if (q?.audio_zh && window.speakZhText) window.speakZhText(q.audio_zh, 0.55);
    });
    document.getElementById("btn-exam-next")?.addEventListener("click", () => {
      if (examQIdx < currentExam.questions.length - 1) {
        examQIdx++;
        renderExamQuestion();
      } else {
        showExamResult();
      }
    });
  });

  return {
    renderHomeSamples,
    initVocabExplorer,
    openGrammarView,
    openExamHome,
    stopWriterLoop,
  };
})();
window.HSK1Hub = HSK1Hub;
