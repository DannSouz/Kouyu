/* =========================================================
   TypeChi — 6-Mode Quizzes, Lesson Exercises & Progress Dashboard
   ========================================================= */

const QuizzesStats = (() => {
  const ERR_KEY = "typechi_error_words";
  const QSTAT_KEY = "typechi_quiz_stats";
  const EXHIST_KEY = "typechi_exam_history";

  let hskVocab = [];
  let currentMode = "standard";
  let currentQuestions = [];
  let qIdx = 0;
  let qCorrect = 0;
  let qAnswered = false;
  let returnToStudyVideoId = null;

  /* ---------------- Local Persistence Helpers ---------------- */
  function getErrorWords() {
    try {
      return JSON.parse(localStorage.getItem(ERR_KEY) || "[]");
    } catch (_) {
      return [];
    }
  }

  function recordErrorWord(wordObj) {
    if (!wordObj || !wordObj.hz) return;
    const list = getErrorWords();
    if (!list.some((w) => w.hz === wordObj.hz)) {
      list.unshift({
        hz: wordObj.hz,
        py: wordObj.py || "",
        pt: wordObj.pt || "",
        ex_zh: wordObj.ex_zh || "",
        ex_pt: wordObj.ex_pt || "",
      });
      localStorage.setItem(ERR_KEY, JSON.stringify(list.slice(0, 120)));
    }
    syncErrorBadge();
  }

  function removeErrorWord(hz) {
    const list = getErrorWords().filter((w) => w.hz !== hz);
    localStorage.setItem(ERR_KEY, JSON.stringify(list));
    syncErrorBadge();
  }

  function getQuizStats() {
    try {
      return JSON.parse(localStorage.getItem(QSTAT_KEY) || '{"total":0,"correct":0,"sessions":0}');
    } catch (_) {
      return { total: 0, correct: 0, sessions: 0 };
    }
  }

  function recordQuizAnswer(isRight) {
    const s = getQuizStats();
    s.total += 1;
    if (isRight) s.correct += 1;
    localStorage.setItem(QSTAT_KEY, JSON.stringify(s));
  }

  function recordQuizSession() {
    const s = getQuizStats();
    s.sessions += 1;
    localStorage.setItem(QSTAT_KEY, JSON.stringify(s));
  }

  function getExamHistory() {
    try {
      return JSON.parse(localStorage.getItem(EXHIST_KEY) || "[]");
    } catch (_) {
      return [];
    }
  }

  function recordExamHistory(entry) {
    const hist = getExamHistory();
    hist.unshift({
      ...entry,
      date: new Date().toLocaleString("pt-BR", { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" }),
    });
    localStorage.setItem(EXHIST_KEY, JSON.stringify(hist.slice(0, 60)));
  }

  function syncErrorBadge() {
    const cnt = getErrorWords().length;
    const el = document.getElementById("quiz-errors-badge");
    if (el) el.textContent = `${cnt} ${cnt === 1 ? "ERRO SALVO" : "ERROS SALVOS"}`;
  }

  async function ensureVocab() {
    if (hskVocab.length) return hskVocab;
    const data = await window.apiFetch("/api/hsk1/data");
    hskVocab = data.vocab || [];
    return hskVocab;
  }

  const GRAMMAR_QUIZ_BANK = [
    { prompt: "Complete: 我 ___ 巴西人。(Eu sou brasileiro.)", zh: "我 ___ 巴西人。", py: "wǒ ___ bā xī rén .", opts: ["是 (shì)", "喝 (hē)", "很 (hěn)"], ans: 0, exp: "是 (shì) é o verbo 'ser' usado para identidade/nacionalidade." },
    { prompt: "Complete a pergunta: 你好 ___ ？(Você está bem?)", zh: "你好 ___ ？", py: "nǐ hǎo ___ ?", opts: ["的 (de)", "吗 (ma)", "了 (le)"], ans: 1, exp: "吗 (ma) no final transforma a frase em pergunta de Sim/Não." },
    { prompt: "Negação de hábitos: 我 ___ 喝咖啡。(Eu não bebo café.)", zh: "我 ___ 喝咖啡。", py: "wǒ ___ hē kā fēi .", opts: ["不 (bù)", "没 (méi)", "吗 (ma)"], ans: 0, exp: "不 (bù) nega ações habituais e presente." },
    { prompt: "Negação de 有 (ter): 我 ___ 有猫。(Eu não tenho gato.)", zh: "我 ___ 有猫。", py: "wǒ ___ yǒu māo .", opts: ["不 (bù)", "没 (méi)", "很 (hěn)"], ans: 1, exp: "O verbo 有 (yǒu) sempre nega com 没 → 没有 (méi yǒu)." },
    { prompt: "Posse: 这是我 ___ 书。(Este é o meu livro.)", zh: "这是我 ___ 书。", py: "zhè shì wǒ ___ shū .", opts: ["的 (de)", "个 (gè)", "吧 (ba)"], ans: 0, exp: "的 (de) indica posse ('meu', 'seu')." },
    { prompt: "Classificador de copo: 两 ___ 水。(Dois copos de água.)", zh: "两 ___ 水。", py: "liǎng ___ shuǐ .", opts: ["杯 (bēi)", "岁 (suì)", "点 (diǎn)"], ans: 0, exp: "杯 (bēi) é usado para copos e xícaras." },
    { prompt: "Localização: 我 ___ 家。(Eu estou em casa.)", zh: "我 ___ 家。", py: "wǒ ___ jiā .", opts: ["在 (zài)", "是 (shì)", "叫 (jiào)"], ans: 0, exp: "在 (zài) antes de lugar significa 'estar em'." },
    { prompt: "Expressão 'demais': 太贵 ___ ！(Está caro demais!)", zh: "太贵 ___ ！", py: "tài guì ___ !", opts: ["了 (le)", "吗 (ma)", "呢 (ne)"], ans: 0, exp: "A estrutura fixa é 太 + adjetivo + 了." },
    { prompt: "Sugestão gentil: 我们一起去 ___ ！(Vamos juntos!)", zh: "我们一起去 ___ ！", py: "wǒ men yī qǐ qù ___ !", opts: ["吧 (ba)", "的 (de)", "很 (hěn)"], ans: 0, exp: "吧 (ba) no final dá tom de convite/sugestão." },
    { prompt: "Devolver pergunta: 我很好，你 ___ ？(Estou bem, e você?)", zh: "我很好，你 ___ ？", py: "wǒ hěn hǎo , nǐ ___ ?", opts: ["呢 (ne)", "吗 (ma)", "了 (le)"], ans: 0, exp: "呢 (ne) devolve a pergunta ('e quanto a você?')." },
    { prompt: "Habilidade aprendida: 我 ___ 说一点中文。(Sei falar um pouco de chinês.)", zh: "我 ___ 说一点中文。", py: "wǒ ___ shuō yī diǎn zhōng wén .", opts: ["会 (huì)", "是 (shì)", "在 (zài)"], ans: 0, exp: "会 (huì) indica habilidade aprendida." },
    { prompt: "Classificador geral: 一 ___ 人。(Uma pessoa.)", zh: "一 ___ 人。", py: "yī ___ rén .", opts: ["个 (gè)", "杯 (bēi)", "块 (kuài)"], ans: 0, exp: "个 (gè) é o classificador coringa mais usado no HSK 1." },
  ];

  /* ---------------- Open Quizzes Hub ---------------- */
  async function openQuizzesHome() {
    await ensureVocab();
    returnToStudyVideoId = null;
    syncErrorBadge();
    document.getElementById("quiz-home-panel")?.classList.remove("hidden");
    document.getElementById("quiz-runner-panel")?.classList.add("hidden");
    document.getElementById("quiz-result-panel")?.classList.add("hidden");
  }

  function shuffle(arr) {
    return [...arr].sort(() => Math.random() - 0.5);
  }

  async function startQuizMode(modeName) {
    await ensureVocab();
    currentMode = modeName;
    returnToStudyVideoId = null;
    let qs = [];

    if (modeName === "grammar") {
      qs = shuffle(GRAMMAR_QUIZ_BANK)
        .slice(0, 10)
        .map((g) => ({
          badge: "📖 QUIZ DE GRAMÁTICA",
          prompt: g.prompt,
          displayZh: g.zh,
          displayPy: g.py,
          audioZh: "",
          options: g.opts,
          answer: g.ans,
          explain: g.exp,
          wordObj: null,
        }));
    } else if (modeName === "errors") {
      const errs = getErrorWords();
      if (!errs.length) {
        window.showToast("Você não tem erros salvos ainda! Faça um quiz ou simulado primeiro.");
        return;
      }
      qs = shuffle(errs)
        .slice(0, 10)
        .map((target) => {
          const dists = shuffle(hskVocab.filter((w) => w.hz !== target.hz)).slice(0, 3);
          const opts = shuffle([target, ...dists]);
          return {
            badge: "🔁 QUIZ DE ERROS",
            prompt: "Qual é o significado desta palavra que você errou antes?",
            displayZh: target.hz,
            displayPy: target.py,
            audioZh: target.hz,
            options: opts.map((o) => o.pt),
            answer: opts.findIndex((o) => o.hz === target.hz),
            explain: `${target.hz} (${target.py}) = ${target.pt}.`,
            wordObj: target,
            clearOnRight: true,
          };
        });
    } else if (modeName === "srs") {
      const res = await window.apiFetch("/api/wordbook");
      const words = res.words || [];
      if (!words.length) {
        window.showToast("Seu Vocabulário SRS está vazio! Adicione palavras em Vocabulário primeiro.");
        return;
      }
      qs = shuffle(words)
        .slice(0, 10)
        .map((w) => {
          const target = { hz: w.word, py: w.pinyin || "", pt: w.translation || w.word, srsId: w.id };
          const dists = shuffle(hskVocab.filter((x) => x.hz !== target.hz && x.pt !== target.pt)).slice(0, 3);
          const opts = shuffle([target, ...dists]);
          return {
            badge: "🧠 QUIZ SRS (SUAS PALAVRAS)",
            prompt: "Escolha o significado correto (atualiza seu domínio SRS):",
            displayZh: target.hz,
            displayPy: target.py,
            audioZh: target.hz,
            options: opts.map((o) => o.pt),
            answer: opts.findIndex((o) => o.hz === target.hz),
            explain: `${target.hz} (${target.py}) = ${target.pt}.`,
            wordObj: target,
            srsId: w.id,
          };
        });
    } else {
      const pool = shuffle(hskVocab).slice(0, 10);
      qs = pool.map((target) => {
        const dists = shuffle(hskVocab.filter((w) => w.hz !== target.hz)).slice(0, 3);
        const opts = shuffle([target, ...dists]);

        if (modeName === "pinyin") {
          return {
            badge: "🔤 QUIZ DE PINYIN",
            prompt: "Qual é o Pinyin (com tons) correto para este Hanzi?",
            displayZh: target.hz,
            displayPy: "",
            audioZh: "",
            options: opts.map((o) => o.py),
            answer: opts.findIndex((o) => o.hz === target.hz),
            explain: `${target.hz} se lê "${target.py}" e significa "${target.pt}".`,
            wordObj: target,
          };
        }
        if (modeName === "listening") {
          return {
            badge: "🎧 QUIZ DE ESCUTA (ÁUDIO MP3)",
            prompt: "Ouça o áudio em mandarim e escolha a palavra correta:",
            displayZh: "",
            displayPy: "",
            audioZh: target.hz,
            options: opts.map((o) => `${o.hz} (${o.py}) — ${o.pt}`),
            answer: opts.findIndex((o) => o.hz === target.hz),
            explain: `Você ouviu: ${target.hz} (${target.py}) = ${target.pt}.`,
            wordObj: target,
          };
        }
        // standard
        return {
          badge: "🎯 QUIZ PADRÃO",
          prompt: "Qual é o significado desta palavra HSK 1?",
          displayZh: target.hz,
          displayPy: target.py,
          audioZh: target.hz,
          options: opts.map((o) => o.pt),
          answer: opts.findIndex((o) => o.hz === target.hz),
          explain: `${target.hz} (${target.py}) = ${target.pt}.`,
          wordObj: target,
        };
      });
    }

    launchQuizRunner(qs, modeName);
  }

  /* ---------------- Exercícios em cada Lição ---------------- */
  async function startLessonExercises(video, subtitles) {
    if (!subtitles || subtitles.length < 2) {
      window.showToast("Esta lição precisa de pelo menos 2 frases para gerar exercícios.");
      return;
    }
    await ensureVocab();
    returnToStudyVideoId = video?.id || null;
    currentMode = "lesson";

    const chosen = shuffle(subtitles).slice(0, Math.min(6, subtitles.length));
    const qs = chosen.map((sub, i) => {
      const others = shuffle(subtitles.filter((s) => s.idx !== sub.idx)).slice(0, 2);
      const opts = shuffle([sub, ...others]);
      const isListen = i % 2 === 0;
      const targetWord = { hz: sub.text, py: sub.pinyin || "", pt: sub.translation_pt || sub.text };

      if (isListen) {
        return {
          badge: `✏️ EXERCÍCIO DA LIÇÃO · ESCUTA`,
          prompt: "Ouça a frase desta lição e escolha o significado correto:",
          displayZh: "",
          displayPy: "",
          audioZh: sub.text,
          options: opts.map((o) => o.translation_pt || o.text),
          answer: opts.findIndex((o) => o.idx === sub.idx),
          explain: `${sub.text} (${sub.pinyin || ""}) = ${sub.translation_pt || ""}`,
          wordObj: targetWord,
        };
      }
      return {
        badge: `✏️ EXERCÍCIO DA LIÇÃO · LEITURA`,
        prompt: "O que significa esta frase da lição?",
        displayZh: sub.text,
        displayPy: sub.pinyin || "",
        audioZh: sub.text,
        options: opts.map((o) => o.translation_pt || o.text),
        answer: opts.findIndex((o) => o.idx === sub.idx),
        explain: `${sub.text} (${sub.pinyin || ""}) = ${sub.translation_pt || ""}`,
        wordObj: targetWord,
      };
    });

    window.navigateTo("quizzes", "keep-runner");
    launchQuizRunner(qs, "lesson");
  }

  function launchQuizRunner(qs, modeName) {
    currentQuestions = qs;
    currentMode = modeName;
    qIdx = 0;
    qCorrect = 0;
    document.getElementById("quiz-home-panel").classList.add("hidden");
    document.getElementById("quiz-result-panel").classList.add("hidden");
    document.getElementById("quiz-runner-panel").classList.remove("hidden");
    document.getElementById("btn-quiz-back").textContent = returnToStudyVideoId ? "← Voltar para a lição" : "← Voltar aos Quizzes";
    renderQuizQuestion();
  }

  function renderQuizQuestion() {
    const q = currentQuestions[qIdx];
    qAnswered = false;
    document.getElementById("quiz-q-counter").textContent = `${qIdx + 1} / ${currentQuestions.length}`;
    document.getElementById("quiz-mode-badge").textContent = q.badge;
    document.getElementById("quiz-q-prompt").textContent = q.prompt;

    const audioBox = document.getElementById("quiz-audio-box");
    const dispBox = document.getElementById("quiz-display-box");
    const expEl = document.getElementById("quiz-explain");
    const nextBtn = document.getElementById("btn-quiz-next");

    expEl.classList.add("hidden");
    nextBtn.classList.add("hidden");

    if (q.audioZh && !q.displayZh) {
      audioBox.classList.remove("hidden");
      dispBox.classList.add("hidden");
      if (window.speakZhText) window.speakZhText(q.audioZh, 0.78);
    } else {
      audioBox.classList.toggle("hidden", !q.audioZh);
      dispBox.classList.toggle("hidden", !q.displayZh);
      document.getElementById("quiz-display-zh").textContent = q.displayZh || "";
      document.getElementById("quiz-display-py").innerHTML = q.displayPy
        ? window.ChiUtils.renderColoredPinyin(q.displayPy)
        : "";
    }

    const optsEl = document.getElementById("quiz-options");
    optsEl.innerHTML = q.options
      .map(
        (opt, i) =>
          `<button type="button" class="exam-opt-btn" data-qopt="${i}">${String.fromCharCode(65 + i)}. ${window.escapeHtml(opt)}</button>`
      )
      .join("");

    optsEl.querySelectorAll("[data-qopt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (qAnswered) return;
        qAnswered = true;
        const chosen = Number(btn.dataset.qopt);
        const isRight = chosen === q.answer;
        recordQuizAnswer(isRight);
        if (isRight) {
          qCorrect++;
          window.SoundFX.success();
          if (q.clearOnRight && q.wordObj?.hz) removeErrorWord(q.wordObj.hz);
        } else {
          window.SoundFX.wrong();
          if (q.wordObj) recordErrorWord(q.wordObj);
        }

        // Update SRS mastery if Quiz SRS
        if (q.srsId) {
          window.apiFetch(`/api/wordbook/${q.srsId}`, {
            method: "PATCH",
            body: JSON.stringify({ rating: isRight ? "good" : "again" }),
          }).catch(() => {});
        }

        optsEl.querySelectorAll(".exam-opt-btn").forEach((b, i) => {
          b.disabled = true;
          if (i === q.answer) b.classList.add("opt-correct");
          else if (i === chosen && !isRight) b.classList.add("opt-wrong");
        });

        expEl.innerHTML = `<strong>${isRight ? "✓ Correto!" : "✗ Salvo no Quiz de Erros:"}</strong> ${window.escapeHtml(q.explain)}`;
        expEl.classList.remove("hidden");
        nextBtn.textContent = qIdx < currentQuestions.length - 1 ? "Próxima →" : "Ver resultado →";
        nextBtn.classList.remove("hidden");
      });
    });
  }

  function showQuizResult() {
    recordQuizSession();
    document.getElementById("quiz-runner-panel").classList.add("hidden");
    document.getElementById("quiz-result-panel").classList.remove("hidden");
    const total = currentQuestions.length;
    const pct = total ? Math.round((qCorrect / total) * 100) : 0;
    document.getElementById("quiz-res-score").textContent = `${qCorrect} / ${total} (${pct}%)`;
    const badge = document.getElementById("quiz-res-badge");
    badge.textContent = pct >= 70 ? "🎉 太棒了！Excelente!" : "Continue praticando — erros salvos para revisão!";
    badge.classList.toggle("failed", pct < 70);
    document.getElementById("quiz-res-sub").textContent =
      `Precisão geral nos quizzes atualizada no painel Progresso.`;
    document.getElementById("btn-quiz-home").textContent = returnToStudyVideoId
      ? "Voltar para a lição"
      : "Voltar aos Quizzes";
  }

  /* ---------------- Progress & Statistics Dashboard ---------------- */
  async function openStatsView() {
    const kpiGrid = document.getElementById("stats-kpi-grid");
    const histEl = document.getElementById("stats-exam-history");
    const errsEl = document.getElementById("stats-errors-list");
    if (!kpiGrid) return;

    let videos = [];
    let words = [];
    try {
      const [vRes, wRes] = await Promise.all([
        window.apiFetch("/api/videos"),
        window.apiFetch("/api/wordbook"),
      ]);
      videos = vRes.videos || [];
      words = wRes.words || [];
    } catch (_) {}

    const lessonsStarted = videos.filter((v) => (v.completed_count || 0) > 0).length;
    const phrasesDone = videos.reduce((acc, v) => acc + (v.completed_count || 0), 0);
    const masteredWords = words.filter((w) => (w.mastery || 0) >= 2).length;
    const qStats = getQuizStats();
    const qAcc = qStats.total ? Math.round((qStats.correct / qStats.total) * 100) : 0;
    const examHist = getExamHistory();
    const avgExam = examHist.length
      ? Math.round(examHist.reduce((a, e) => a + (e.total || 0), 0) / examHist.length)
      : 0;
    const passedExams = examHist.filter((e) => (e.total || 0) >= 120).length;

    kpiGrid.innerHTML = `
      <div class="stat-kpi-card">
        <span class="stat-kpi-val">${phrasesDone}</span>
        <span class="stat-kpi-label">Frases praticadas</span>
        <span class="stat-kpi-sub">${lessonsStarted} de ${videos.length} lições iniciadas</span>
      </div>
      <div class="stat-kpi-card">
        <span class="stat-kpi-val">${words.length}</span>
        <span class="stat-kpi-label">Palavras no SRS</span>
        <span class="stat-kpi-sub">${masteredWords} dominadas</span>
      </div>
      <div class="stat-kpi-card">
        <span class="stat-kpi-val">${qAcc}%</span>
        <span class="stat-kpi-label">Precisão nos Quizzes</span>
        <span class="stat-kpi-sub">${qStats.correct} acertos de ${qStats.total} questões</span>
      </div>
      <div class="stat-kpi-card">
        <span class="stat-kpi-val">${examHist.length ? avgExam + "/200" : "—"}</span>
        <span class="stat-kpi-label">Média nos Simulados</span>
        <span class="stat-kpi-sub">${examHist.length} feitos · ${passedExams} aprovados</span>
      </div>
    `;

    if (!examHist.length) {
      histEl.innerHTML = `<p style="color:var(--ink-muted);margin:0">Você ainda não concluiu nenhum simulado HSK 1. Faça o Modelo 01 na aba <strong>Simulado</strong> para registrar seu primeiro resultado!</p>`;
    } else {
      histEl.innerHTML = examHist
        .map(
          (e) => `
          <div class="exam-hist-row">
            <div>
              <strong>${window.escapeHtml(e.title)}</strong>
              <div style="font-size:12.5px;color:var(--ink-muted)">${window.escapeHtml(e.date)} · Audição ${e.listen}/100 · Leitura ${e.read}/100</div>
            </div>
            <span class="grammar-tag" style="background:${e.total >= 120 ? "#e7f3ec" : "#faece9"};color:${e.total >= 120 ? "#1f5c3a" : "#9e3324"}">
              ${e.total >= 120 ? "✓ Aprovado" : "• Revisar"} · ${e.total}/200
            </span>
          </div>
        `
        )
        .join("");
    }

    const errs = getErrorWords();
    if (!errs.length) {
      errsEl.innerHTML = `<p style="color:var(--ink-muted);margin:0">Nenhum erro pendente — excelente! 🎉</p>`;
    } else {
      errsEl.innerHTML = errs
        .map(
          (w) => `
          <button type="button" class="vocab-chip" data-err-speak="${window.escapeHtml(w.hz)}" title="${window.escapeHtml(w.pt)} — clique para ouvir">
            <span class="vc-hanzi">${window.escapeHtml(w.hz)}</span>
            <span class="vc-pinyin">${window.ChiUtils.renderColoredPinyin(w.py)}</span>
          </button>
        `
        )
        .join("");
      errsEl.querySelectorAll("[data-err-speak]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (window.speakZhText) window.speakZhText(btn.dataset.errSpeak, 0.72);
        });
      });
    }
  }

  /* ---------------- Events ---------------- */
  document.addEventListener("DOMContentLoaded", () => {
    syncErrorBadge();

    document.getElementById("quiz-modes-grid")?.addEventListener("click", (e) => {
      const card = e.target.closest("[data-quiz-mode]");
      if (!card) return;
      startQuizMode(card.dataset.quizMode);
    });

    document.getElementById("btn-quiz-play-audio")?.addEventListener("click", () => {
      const q = currentQuestions[qIdx];
      if (q?.audioZh && window.speakZhText) window.speakZhText(q.audioZh, 0.78);
    });
    document.getElementById("btn-quiz-play-slow")?.addEventListener("click", () => {
      const q = currentQuestions[qIdx];
      if (q?.audioZh && window.speakZhText) window.speakZhText(q.audioZh, 0.55);
    });
    document.getElementById("btn-quiz-next")?.addEventListener("click", () => {
      if (qIdx < currentQuestions.length - 1) {
        qIdx++;
        renderQuizQuestion();
      } else {
        showQuizResult();
      }
    });

    const goBackFromQuiz = () => {
      if (returnToStudyVideoId) {
        const vid = returnToStudyVideoId;
        returnToStudyVideoId = null;
        window.navigateTo("study", vid);
      } else {
        openQuizzesHome();
      }
    };
    document.getElementById("btn-quiz-back")?.addEventListener("click", goBackFromQuiz);
    document.getElementById("btn-quiz-home")?.addEventListener("click", goBackFromQuiz);
    document.getElementById("btn-quiz-retry")?.addEventListener("click", () => {
      if (currentMode === "lesson") {
        launchQuizRunner(shuffle(currentQuestions), "lesson");
      } else {
        startQuizMode(currentMode);
      }
    });

    document.getElementById("btn-stats-go-errors")?.addEventListener("click", () => {
      window.navigateTo("quizzes");
      startQuizMode("errors");
    });
  });

  return {
    openQuizzesHome,
    openStatsView,
    startLessonExercises,
    recordErrorWord,
    recordExamHistory,
  };
})();
window.QuizzesStats = QuizzesStats;
