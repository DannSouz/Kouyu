/* =========================================================
   Kouyu — Core App, ChiUtils (Pinyin & Tones), i18n, Router & Catalog
   ========================================================= */

const ChiUtils = (() => {
  const TONE_MAP = {
    ā: ["a", 1], á: ["a", 2], ǎ: ["a", 3], à: ["a", 4],
    ē: ["e", 1], é: ["e", 2], ě: ["e", 3], è: ["e", 4],
    ī: ["i", 1], í: ["i", 2], ǐ: ["i", 3], ì: ["i", 4],
    ō: ["o", 1], ó: ["o", 2], ǒ: ["o", 3], ò: ["o", 4],
    ū: ["u", 1], ú: ["u", 2], ǔ: ["u", 3], ù: ["u", 4],
    ǖ: ["v", 1], ǘ: ["v", 2], ǚ: ["v", 3], ǜ: ["v", 4],
    ü: ["v", 5],
  };

  function isCJK(ch) {
    if (!ch) return false;
    const code = ch.charCodeAt(0);
    return code >= 0x4e00 && code <= 0x9fff;
  }

  function hasCJK(str) {
    for (const ch of String(str || "")) {
      if (isCJK(ch)) return true;
    }
    return false;
  }

  function getToneNumber(syllable) {
    const s = String(syllable || "").trim();
    for (const ch of s) {
      const low = ch.toLowerCase();
      if (TONE_MAP[low] && TONE_MAP[low][1] !== 5) {
        return TONE_MAP[low][1];
      }
    }
    const m = s.match(/([1-5])$/);
    if (m) return Number(m[1]);
    return 5;
  }

  function stripTones(str) {
    let out = "";
    for (const ch of String(str || "")) {
      const low = ch.toLowerCase();
      if (TONE_MAP[low]) {
        out += TONE_MAP[low][0];
      } else {
        out += low;
      }
    }
    return out.replace(/[1-5]$/g, "");
  }

  function normalizePinyinInput(str) {
    return stripTones(str).replace(/[^a-z0-9]/g, "");
  }

  function matchesChar(typedKey, expectedChar) {
    const k = typedKey.toLowerCase();
    const e = expectedChar.toLowerCase();
    if (k === e) return true;
    // Allow typing 'u' or 'v' interchangeably for ü (normalized to 'v')
    if (e === "v" && k === "u") return true;
    return false;
  }

  /**
   * Align Hanzi text + space-separated Pinyin string into study units:
   * [{ hanzi, pinyin, plain, tone, isPunct }]
   */
  function alignHanziPinyin(hanziText, pinyinText) {
    const text = String(hanziText || "").trim();
    const pyRaw = String(pinyinText || "").trim();
    const pyParts = pyRaw
      ? pyRaw.split(/\s+/).filter((p) => /[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü0-9]/.test(p))
      : [];

    const units = [];
    let pyIdx = 0;

    if (hasCJK(text)) {
      let latinBuf = "";
      const flushLatin = () => {
        if (!latinBuf) return;
        const plain = normalizePinyinInput(latinBuf);
        if (plain) {
          units.push({
            hanzi: latinBuf,
            pinyin: latinBuf,
            plain,
            tone: getToneNumber(latinBuf),
            isPunct: false,
          });
        }
        latinBuf = "";
      };

      for (const ch of text) {
        if (isCJK(ch)) {
          flushLatin();
          const py = pyParts[pyIdx] || "";
          if (pyParts[pyIdx] !== undefined) pyIdx++;
          const plain = normalizePinyinInput(py);
          units.push({
            hanzi: ch,
            pinyin: py || ch,
            plain,
            tone: getToneNumber(py),
            isPunct: !plain,
          });
        } else if (/[A-Za-z0-9]/.test(ch)) {
          latinBuf += ch;
        } else if (!/\s/.test(ch)) {
          flushLatin();
          units.push({
            hanzi: ch,
            pinyin: ch,
            plain: "",
            tone: 5,
            isPunct: true,
          });
        } else {
          flushLatin();
        }
      }
      flushLatin();
      return units;
    }

    // Fallback: pure Pinyin or Latin text
    const parts = (text || pyRaw).split(/\s+/).filter(Boolean);
    for (const part of parts) {
      const plain = normalizePinyinInput(part);
      units.push({
        hanzi: part,
        pinyin: part,
        plain,
        tone: getToneNumber(part),
        isPunct: !plain,
      });
    }
    return units;
  }

  function renderColoredPinyin(pinyinText) {
    const parts = String(pinyinText || "").trim().split(/\s+/).filter(Boolean);
    return parts
      .map((p) => {
        const tone = getToneNumber(p);
        return `<span class="tone-${tone}">${window.escapeHtml(p)}</span>`;
      })
      .join(" ");
  }

  return {
    isCJK,
    hasCJK,
    getToneNumber,
    stripTones,
    normalizePinyinInput,
    matchesChar,
    alignHanziPinyin,
    renderColoredPinyin,
  };
})();
window.ChiUtils = ChiUtils;

/* ---------------- i18n ---------------- */
const I18N = {
  pt: {
    nav_explore: "Trilha HSK",
    nav_tones: "4 Tons",
    nav_wordbook: "Vocabulário",
    nav_grammar: "Gramática",
    nav_quizzes: "Quizzes",
    nav_exam: "Simulado",
    nav_stats: "Progresso",
    btn_add_video: "+ Nova aula",
    hero_eyebrow: "NÍVEL HSK · TRILHA DO ZERO + SIMULADOR OFICIAL",
    hero_title_1: "HSK1 em português",
    hero_sub: "O HSK1 é o primeiro nível oficial de chinês mandarim. Ideal para começar do zero: ouça e fale com Shadowing, domine os 4 tons, estude vocabulário com áudio nativo, gramática visual e simulados de 0 a 200.",
    sort_newest: "Ordem da Trilha",
    sort_shortest: "Mais curtas",
    lvl_all: "Todos",
    cat_all: "Todas",
    videos_to_practice: "lições e vídeos",
    import_yt_short: "Importar YouTube / Criar roteiro",
    back_home: "Trilha HSK",
    sound_on: "Som ligado",
    sound_off: "Som mudo",
    edit_subs: "Editar lição",
    listen_through: "Ouvir lição inteira",
    lt_banner: "Ouvindo a lição inteira sem pausas — acostume o ouvido aos tons primeiro!",
    start_dictation: "Voltar para a prática",
    shadow_speak: "Falar agora",
    aid_answer: "Resposta",
    aid_translation: "Tradução",
    wb_title: "Meu Vocabulário HSK",
    wb_start_review: "Revisar flashcards",
    stuck_msg: "Se travar no Pinyin, tudo bem conferir a resposta",
    show_answer_btn: "Ver resposta",
  },
  en: {
    nav_explore: "HSK Track",
    nav_tones: "4 Tones",
    nav_wordbook: "Wordbook",
    nav_grammar: "Grammar",
    nav_quizzes: "Quizzes",
    nav_exam: "Mock Exam",
    nav_stats: "Progress",
    btn_add_video: "+ New lesson",
    hero_eyebrow: "HSK LEVEL · FROM-ZERO TRACK + OFFICIAL SIMULATOR",
    hero_title_1: "HSK1 Interactive Hub",
    hero_sub: "HSK1 is the first official Mandarin Chinese level. Ideal to start from zero: listen and speak with Shadowing, master the 4 tones, study vocabulary with native audio, visual grammar, and 0–200 mock exams.",
    sort_newest: "Track Order",
    sort_shortest: "Shortest",
    lvl_all: "All",
    cat_all: "All",
    videos_to_practice: "lessons & videos",
    import_yt_short: "Import YouTube / Create script",
    back_home: "HSK Track",
    sound_on: "Sound on",
    sound_off: "Sound off",
    edit_subs: "Edit lesson",
    listen_through: "Listen to whole lesson",
    lt_banner: "Listening straight through — get used to the melody and tones first!",
    start_dictation: "Back to practice",
    shadow_speak: "Speak now",
    aid_answer: "Answer",
    aid_translation: "Translation",
    wb_title: "My HSK Wordbook",
    wb_start_review: "Review flashcards",
    stuck_msg: "Stuck on the Pinyin? It's OK to peek at the answer",
    show_answer_btn: "Show answer",
  },
};

window.AppState = {
  lang: localStorage.getItem("Kouyu_lang") || "pt",
  soundEnabled: localStorage.getItem("Kouyu_sound") !== "false",
  showHanzi: localStorage.getItem("Kouyu_show_hanzi") !== "false",
  showPinyin: localStorage.getItem("Kouyu_show_pinyin") !== "false",
  toneColors: localStorage.getItem("Kouyu_tone_colors") !== "false",
  requireTones: localStorage.getItem("Kouyu_require_tones") === "true",
  route: "explore",
  videos: [],
  filters: { search: "", level: "all", category: "all", sort: "newest" },
  todayStats: { sentences: 0, words_caught: 0, no_mistakes: 0 },
};

/* ---------------- Audio Feedback (Web Audio Synth) ---------------- */
const SoundFX = (() => {
  let ctx = null;
  function getCtx() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) ctx = new AC();
    }
    return ctx;
  }
  function beep(freq, dur, type = "sine", gainVal = 0.06) {
    if (!window.AppState.soundEnabled) return;
    const c = getCtx();
    if (!c) return;
    if (c.state === "suspended") c.resume();
    const osc = c.createOscillator();
    const gain = c.createGain();
    osc.type = type;
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(gainVal, c.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, c.currentTime + dur);
    osc.connect(gain);
    gain.connect(c.destination);
    osc.start();
    osc.stop(c.currentTime + dur);
  }
  return {
    tick: () => beep(640, 0.04, "triangle", 0.045),
    wrong: () => beep(170, 0.11, "sawtooth", 0.055),
    success: () => {
      beep(523.25, 0.09, "sine", 0.07);
      setTimeout(() => beep(659.25, 0.12, "sine", 0.07), 70);
      setTimeout(() => beep(783.99, 0.18, "sine", 0.07), 140);
    },
  };
})();
window.SoundFX = SoundFX;

/* ---------------- Helpers ---------------- */
async function apiFetch(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.error || `Erro HTTP ${res.status}`);
  }
  return data;
}
window.apiFetch = apiFetch;

function formatTime(sec) {
  sec = Math.max(0, Math.floor(sec || 0));
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m}:${String(s).padStart(2, "0")}`;
}
window.formatTime = formatTime;

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}
window.escapeHtml = escapeHtml;

let toastTimer = null;
function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.add("hidden"), 2800);
}
window.showToast = showToast;

function applyI18n() {
  const dict = I18N[window.AppState.lang] || I18N.pt;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (dict[key]) el.textContent = dict[key];
  });
  updateStatsDisplay();
}

function updateStatsDisplay() {
  const s = window.AppState.todayStats;
  const isEn = window.AppState.lang === "en";
  const text = isEn
    ? `${s.sentences} phrases practiced today`
    : `${s.sentences} frases praticadas hoje`;
  const exploreEl = document.getElementById("explore-stats-text");
  if (exploreEl) exploreEl.textContent = (isEn ? "Today's Practice: " : "Prática de hoje: ") + text;
}
window.updateStatsDisplay = updateStatsDisplay;

async function refreshTodayStats() {
  try {
    const res = await apiFetch("/api/stats/today");
    window.AppState.todayStats = res.stats;
    updateStatsDisplay();
  } catch (_) {}
}
window.refreshTodayStats = refreshTodayStats;

/* ---------------- Router ---------------- */
function navigateTo(route, param = null) {
  if (window.StudyPlayer && window.AppState.route === "study" && route !== "study") {
    window.StudyPlayer.pause();
  }
  if (window.HSK1Hub?.stopWriterLoop) {
    window.HSK1Hub.stopWriterLoop();
  }

  window.AppState.route = route;
  document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
  const target = document.getElementById(`view-${route}`);
  if (target) target.classList.add("active");

  document.querySelectorAll(".nav-link").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.route === route);
  });

  if (route === "explore") {
    loadCatalog();
  } else if (route === "study" && param) {
    window.StudyPlayer.openVideo(param);
  } else if (route === "notebook") {
    if (param) {
      window.StudyTools.openNotebookDetail(param);
    } else {
      window.StudyTools.loadNotebookLibrary();
    }
  } else if (route === "wordbook") {
    window.HSK1Hub?.initVocabExplorer();
    window.StudyTools?.loadWordbook();
  } else if (route === "grammar") {
    window.HSK1Hub?.openGrammarView();
  } else if (route === "quizzes") {
    if (param !== "keep-runner") window.QuizzesStats?.openQuizzesHome();
  } else if (route === "exam") {
    window.HSK1Hub?.openExamHome();
  } else if (route === "stats") {
    window.QuizzesStats?.openStatsView();
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}
window.navigateTo = navigateTo;

/* ---------------- Explore Catalog ---------------- */
async function loadCatalog() {
  try {
    const data = await apiFetch("/api/videos");
    window.AppState.videos = data.videos || [];
    renderCatalog();
  } catch (err) {
    showToast("Erro ao carregar aulas: " + err.message);
  }
}
window.loadCatalog = loadCatalog;

function renderCatalog() {
  const { search, level, category, sort } = window.AppState.filters;
  let list = [...window.AppState.videos];

  if (search) {
    const q = search.toLowerCase();
    list = list.filter(
      (v) =>
        (v.title || "").toLowerCase().includes(q) ||
        (v.author || "").toLowerCase().includes(q) ||
        (v.category || "").toLowerCase().includes(q) ||
        (v.level || "").toLowerCase().includes(q)
    );
  }
  if (level !== "all") {
    list = list.filter((v) => v.level === level);
  }
  if (category !== "all") {
    list = list.filter((v) => v.category === category);
  }

  if (sort === "popular") {
    list.sort((a, b) => (b.views || 0) - (a.views || 0));
  } else if (sort === "shortest") {
    list.sort((a, b) => (a.duration || 9999) - (b.duration || 9999));
  } else {
    list.sort((a, b) => (b.created_at || "").localeCompare(a.created_at || ""));
  }

  document.getElementById("video-count-num").textContent = list.length;
  const grid = document.getElementById("video-grid");
  if (!list.length) {
    grid.innerHTML = `<div class="card" style="padding:28px;grid-column:1/-1;text-align:center;color:var(--ink-muted)">Nenhuma aula ou vídeo encontrado com esses filtros.</div>`;
    return;
  }

  grid.innerHTML = list
    .map((v) => {
      const pct = v.line_count > 0 ? Math.min(100, Math.round((v.completed_count / v.line_count) * 100)) : 0;
      const thumbHtml = v.thumbnail_url
        ? `<img src="${escapeHtml(v.thumbnail_url)}" alt="${escapeHtml(v.title)}" loading="lazy" />`
        : `<div class="thumb-placeholder"><span style="font-family:var(--font-zh);font-size:32px">${v.source_type === "tts" ? "中" : "🎬"}</span><small>${v.source_type === "tts" ? "TRILHA ÁUDIO zh-CN" : "MÍDIA LOCAL"}</small></div>`;
      const linesLabel = v.line_count > 0 ? `${v.line_count} frases` : "Legenda ZH pronta";
      return `
        <article class="video-card" data-vid="${escapeHtml(v.id)}">
          <div class="video-thumb-wrap">
            ${thumbHtml}
            <span class="level-badge" data-level="${escapeHtml(v.level)}">${escapeHtml(v.level)}</span>
            <span class="duration-badge">${formatTime(v.duration)}</span>
            <button class="btn-delete-card" data-del="${escapeHtml(v.id)}" title="Excluir aula">×</button>
          </div>
          <div class="video-card-body">
            <h3 class="video-card-title">${escapeHtml(v.title)}</h3>
            <div class="video-card-meta">
              <span>${escapeHtml(v.category)} · ${linesLabel}</span>
              <span>${pct > 0 ? pct + "%" : ""}</span>
            </div>
            <div class="card-progress-bar">
              <div class="card-progress-fill" style="width:${pct}%"></div>
            </div>
          </div>
        </article>
      `;
    })
    .join("");

  grid.querySelectorAll(".video-card").forEach((card) => {
    card.addEventListener("click", (e) => {
      const delBtn = e.target.closest("[data-del]");
      if (delBtn) {
        e.stopPropagation();
        deleteVideo(delBtn.dataset.del);
        return;
      }
      navigateTo("study", card.dataset.vid);
    });
  });
}

async function deleteVideo(vid) {
  if (!confirm("Remover esta aula/vídeo da sua biblioteca local?")) return;
  try {
    await apiFetch(`/api/videos/${encodeURIComponent(vid)}`, { method: "DELETE" });
    showToast("Aula removida.");
    loadCatalog();
  } catch (err) {
    showToast("Erro: " + err.message);
  }
}

/* ---------------- Add Video Modal ---------------- */
function openUploadModal() {
  document.getElementById("modal-upload").classList.remove("hidden");
  document.getElementById("yt-search-error")?.classList.add("hidden");
  document.getElementById("yt-error").classList.add("hidden");
  document.getElementById("local-error").classList.add("hidden");
  document.getElementById("tts-error").classList.add("hidden");
}

function closeUploadModal() {
  document.getElementById("modal-upload").classList.add("hidden");
}

function initUploadModal() {
  document.getElementById("btn-start-quick").addEventListener("click", openUploadModal);
  document.getElementById("btn-inline-add").addEventListener("click", openUploadModal);
  document.getElementById("btn-close-upload").addEventListener("click", closeUploadModal);

  document.getElementById("upload-tabs").addEventListener("click", (e) => {
    const btn = e.target.closest(".tab-btn");
    if (!btn) return;
    const tab = btn.dataset.tab;
    document.querySelectorAll("#upload-tabs .tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
    document.getElementById("form-search").classList.toggle("hidden", tab !== "search");
    document.getElementById("form-youtube").classList.toggle("hidden", tab !== "youtube");
    document.getElementById("form-local").classList.toggle("hidden", tab !== "local");
    document.getElementById("form-tts").classList.toggle("hidden", tab !== "tts");
  });

  // Tab 0: Direct YouTube Search
  async function runYtSearch() {
    const q = document.getElementById("yt-search-input").value.trim();
    const resEl = document.getElementById("yt-search-results");
    const errEl = document.getElementById("yt-search-error");
    if (!q) return;
    errEl.classList.add("hidden");
    resEl.innerHTML = `<p class="yt-search-placeholder">Buscando no YouTube...</p>`;
    try {
      const data = await apiFetch(`/api/youtube/search?q=${encodeURIComponent(q)}`);
      const items = data.results || [];
      if (!items.length) {
        resEl.innerHTML = `<p class="yt-search-placeholder">Nenhum vídeo encontrado. Tente termos como "Slow Chinese HSK 1" ou "Storytime in Chinese"!</p>`;
        return;
      }
      resEl.innerHTML = items
        .map(
          (it) => `
          <div class="yt-result-item">
            <img src="${escapeHtml(it.thumbnail_url)}" alt="" />
            <div class="yt-result-info">
              <div class="yt-result-title" title="${escapeHtml(it.title)}">${escapeHtml(it.title)}</div>
              <div class="yt-result-meta">${escapeHtml(it.author)} ${it.duration_text ? "· " + escapeHtml(it.duration_text) : ""}</div>
            </div>
            <button type="button" class="btn-primary-pill btn-sm" data-import-yt="${escapeHtml(it.youtube_id)}">Importar</button>
          </div>
        `
        )
        .join("");

      resEl.querySelectorAll("[data-import-yt]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          btn.disabled = true;
          btn.textContent = "Importando...";
          errEl.classList.add("hidden");
          try {
            const res = await apiFetch("/api/import/youtube", {
              method: "POST",
              body: JSON.stringify({
                url: btn.dataset.importYt,
                level: document.getElementById("yt-search-level").value,
                category: document.getElementById("yt-search-category").value,
              }),
            });
            closeUploadModal();
            showToast(`Vídeo importado com ${res.line_count} frases!`);
            navigateTo("study", res.id);
          } catch (err) {
            errEl.textContent = err.message;
            errEl.classList.remove("hidden");
            btn.disabled = false;
            btn.textContent = "Importar";
          }
        });
      });
    } catch (err) {
      errEl.textContent = err.message;
      errEl.classList.remove("hidden");
    }
  }

  document.getElementById("btn-yt-search").addEventListener("click", runYtSearch);
  document.getElementById("yt-search-input").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      runYtSearch();
    }
  });

  // Read .srt file automatically into textarea
  document.getElementById("local-srt-file").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      document.getElementById("local-srt-text").value = reader.result;
    };
    reader.readAsText(file);
  });

  // Form 1: YouTube
  document.getElementById("form-youtube").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errEl = document.getElementById("yt-error");
    const btn = document.getElementById("btn-submit-yt");
    errEl.classList.add("hidden");
    btn.disabled = true;
    btn.textContent = "Importando legendas ZH...";
    try {
      const res = await apiFetch("/api/import/youtube", {
        method: "POST",
        body: JSON.stringify({
          url: document.getElementById("yt-url-input").value,
          level: document.getElementById("yt-level").value,
          category: document.getElementById("yt-category").value,
          title: document.getElementById("yt-title-input").value,
          srt: document.getElementById("yt-srt-input").value,
        }),
      });
      closeUploadModal();
      e.target.reset();
      showToast(`Importado com ${res.line_count} frases!`);
      navigateTo("study", res.id);
    } catch (err) {
      errEl.textContent = err.message;
      errEl.classList.remove("hidden");
    } finally {
      btn.disabled = false;
      btn.textContent = "Importar do YouTube";
    }
  });

  // Form 2: Local media + SRT
  document.getElementById("form-local").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errEl = document.getElementById("local-error");
    const btn = document.getElementById("btn-submit-local");
    errEl.classList.add("hidden");
    const mediaFile = document.getElementById("local-media-file").files[0];
    if (!mediaFile) return;

    btn.disabled = true;
    btn.textContent = "Enviando arquivo...";
    try {
      const b64 = await new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(mediaFile);
      });
      const res = await apiFetch("/api/import/local", {
        method: "POST",
        body: JSON.stringify({
          title: document.getElementById("local-title").value,
          filename: mediaFile.name,
          media_base64: b64,
          srt: document.getElementById("local-srt-text").value,
          level: document.getElementById("local-level").value,
          category: document.getElementById("local-category").value,
        }),
      });
      closeUploadModal();
      e.target.reset();
      showToast(`Arquivo importado com ${res.line_count} frases!`);
      navigateTo("study", res.id);
    } catch (err) {
      errEl.textContent = err.message;
      errEl.classList.remove("hidden");
    } finally {
      btn.disabled = false;
      btn.textContent = "Importar arquivo local";
    }
  });

  // Form 3: Offline TTS Script
  document.getElementById("form-tts").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errEl = document.getElementById("tts-error");
    errEl.classList.add("hidden");
    try {
      const res = await apiFetch("/api/import/tts", {
        method: "POST",
        body: JSON.stringify({
          title: document.getElementById("tts-title").value,
          script: document.getElementById("tts-script").value,
          level: document.getElementById("tts-level").value,
          category: document.getElementById("tts-category").value,
        }),
      });
      closeUploadModal();
      e.target.reset();
      showToast(`Aula offline criada com ${res.line_count} frases!`);
      navigateTo("study", res.id);
    } catch (err) {
      errEl.textContent = err.message;
      errEl.classList.remove("hidden");
    }
  });
}

/* ---------------- Native Mandarin Audio Engine (Cached MP3 + Web Speech Fallback) ---------------- */
let activeZhAudio = null;

function stopZhAudio() {
  if (activeZhAudio) {
    try {
      activeZhAudio.pause();
      activeZhAudio.currentTime = 0;
    } catch (_) {}
    activeZhAudio = null;
  }
  if (window.speechSynthesis) {
    try { window.speechSynthesis.cancel(); } catch (_) {}
  }
}
window.stopZhAudio = stopZhAudio;

function speakZhText(text, rate = 0.8, callbacks = {}) {
  const clean = String(text || "").trim();
  if (!clean) return;
  stopZhAudio();

  const clampedRate = Math.max(0.5, Math.min(1.5, Number(rate) || 0.8));
  const audio = new Audio(`/api/tts?text=${encodeURIComponent(clean)}`);
  audio.playbackRate = clampedRate;
  activeZhAudio = audio;

  let finished = false;
  const finish = () => {
    if (finished) return;
    finished = true;
    if (activeZhAudio === audio) activeZhAudio = null;
    if (typeof callbacks.onEnd === "function") callbacks.onEnd();
  };

  audio.onplay = () => {
    if (typeof callbacks.onStart === "function") callbacks.onStart();
  };
  audio.onended = finish;
  audio.onerror = () => {
    // Fallback to browser Web Speech if offline and not yet cached
    if (window.speechSynthesis) {
      const u = new SpeechSynthesisUtterance(clean);
      u.lang = "zh-CN";
      u.rate = clampedRate;
      const voices = window.speechSynthesis.getVoices();
      const zhVoice = voices.find((v) => v.lang.startsWith("zh-CN")) || voices.find((v) => v.lang.startsWith("zh"));
      if (zhVoice) u.voice = zhVoice;
      u.onstart = () => { if (typeof callbacks.onStart === "function") callbacks.onStart(); };
      u.onend = finish;
      u.onerror = finish;
      window.speechSynthesis.speak(u);
    } else {
      finish();
    }
  };

  audio.play().catch(() => {
    audio.onerror();
  });
}
window.speakZhText = speakZhText;

function initTonesLab() {
  document.getElementById("btn-open-tones-banner")?.addEventListener("click", () => navigateTo("tones"));

  document.querySelectorAll("[data-speak-zh]").forEach((btn) => {
    btn.addEventListener("click", () => {
      speakZhText(btn.dataset.speakZh, Number(btn.dataset.rate || 0.6));
    });
  });

  const QUIZ_POOL = [
    { hz: "妈", py: "mā", tone: 1, pt: "mãe" },
    { hz: "麻", py: "má", tone: 2, pt: "formigando" },
    { hz: "马", py: "mǎ", tone: 3, pt: "cavalo" },
    { hz: "骂", py: "mà", tone: 4, pt: "brigar" },
    { hz: "八", py: "bā", tone: 1, pt: "oito" },
    { hz: "十", py: "shí", tone: 2, pt: "dez" },
    { hz: "你", py: "nǐ", tone: 3, pt: "você" },
    { hz: "是", py: "shì", tone: 4, pt: "ser" },
    { hz: "茶", py: "chá", tone: 2, pt: "chá" },
    { hz: "好", py: "hǎo", tone: 3, pt: "bom" },
    { hz: "谢", py: "xiè", tone: 4, pt: "agradecer" },
    { hz: "一", py: "yī", tone: 1, pt: "um" },
  ];
  let currentQuiz = null;
  const fbEl = document.getElementById("tone-quiz-feedback");
  const playBtn = document.getElementById("btn-tone-quiz-play");

  function pickAndPlayQuiz() {
    currentQuiz = QUIZ_POOL[Math.floor(Math.random() * QUIZ_POOL.length)];
    speakZhText(currentQuiz.hz, 0.6);
    if (fbEl) {
      fbEl.style.color = "var(--ink-muted)";
      fbEl.textContent = "Ouviu? Agora escolha qual dos 4 tons tocou! (Clique em 'Ouvir sílaba' para repetir)";
    }
  }

  playBtn?.addEventListener("click", () => {
    if (!currentQuiz) pickAndPlayQuiz();
    else speakZhText(currentQuiz.hz, 0.6);
  });

  document.getElementById("tone-quiz-options")?.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-tone-guess]");
    if (!btn) return;
    if (!currentQuiz) {
      pickAndPlayQuiz();
      return;
    }
    const guess = Number(btn.dataset.toneGuess);
    if (guess === currentQuiz.tone) {
      window.SoundFX.success();
      if (fbEl) {
        fbEl.style.color = "#237058";
        fbEl.textContent = `✓ Acertou! Era ${currentQuiz.hz} (${currentQuiz.py} · ${currentQuiz.tone}º tom — "${currentQuiz.pt}"). Ouvindo o próximo...`;
      }
      setTimeout(pickAndPlayQuiz, 1400);
    } else {
      window.SoundFX.wrong();
      if (fbEl) {
        fbEl.style.color = "#DC2626";
        fbEl.textContent = `Quase! Tente ouvir de novo (clique em 'Ouvir sílaba') ou teste outro tom.`;
      }
    }
  });
}

/* ---------------- Init ---------------- */
document.addEventListener("DOMContentLoaded", () => {
  initTonesLab();
  const langSelect = document.getElementById("lang-select");
  langSelect.value = window.AppState.lang;
  langSelect.addEventListener("change", () => {
    window.AppState.lang = langSelect.value;
    localStorage.setItem("Kouyu_lang", langSelect.value);
    applyI18n();
  });

  document.getElementById("brand-link").addEventListener("click", (e) => {
    e.preventDefault();
    navigateTo("explore");
  });
  document.querySelectorAll(".nav-link").forEach((btn) => {
    btn.addEventListener("click", () => navigateTo(btn.dataset.route));
  });
  document.getElementById("btn-back-explore").addEventListener("click", () => navigateTo("explore"));

  document.getElementById("explore-search").addEventListener("input", (e) => {
    window.AppState.filters.search = e.target.value;
    renderCatalog();
  });
  document.getElementById("level-pills").addEventListener("click", (e) => {
    const pill = e.target.closest(".pill");
    if (!pill) return;
    document.querySelectorAll("#level-pills .pill").forEach((p) => p.classList.toggle("active", p === pill));
    window.AppState.filters.level = pill.dataset.level;
    renderCatalog();
  });
  document.getElementById("category-pills").addEventListener("click", (e) => {
    const pill = e.target.closest(".pill");
    if (!pill) return;
    document.querySelectorAll("#category-pills .pill").forEach((p) => p.classList.toggle("active", p === pill));
    window.AppState.filters.category = pill.dataset.category;
    renderCatalog();
  });
  document.getElementById("sort-pills").addEventListener("click", (e) => {
    const pill = e.target.closest(".pill");
    if (!pill) return;
    document.querySelectorAll("#sort-pills .pill").forEach((p) => p.classList.toggle("active", p === pill));
    window.AppState.filters.sort = pill.dataset.sort;
    renderCatalog();
  });

  const soundBtn = document.getElementById("btn-sound-toggle");
  function syncSoundBtn() {
    soundBtn.textContent = window.AppState.soundEnabled ? "🔊 Som ligado" : "🔇 Som mudo";
  }
  syncSoundBtn();
  soundBtn.addEventListener("click", () => {
    window.AppState.soundEnabled = !window.AppState.soundEnabled;
    localStorage.setItem("Kouyu_sound", String(window.AppState.soundEnabled));
    syncSoundBtn();
  });

  initUploadModal();
  applyI18n();
  refreshTodayStats();
  loadCatalog();

  // Client lifecycle heartbeat (auto-shutdown when launched from Windows shortcut)
  const clientId = (window.crypto && crypto.randomUUID)
    ? crypto.randomUUID()
    : `c_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;
  const sendPing = () => {
    fetch(`/api/client/ping?id=${encodeURIComponent(clientId)}`, {
      method: "POST",
      keepalive: true,
    }).catch(() => {});
  };
  const sendClosing = () => {
    const url = `/api/client/closing?id=${encodeURIComponent(clientId)}`;
    if (navigator.sendBeacon) {
      navigator.sendBeacon(url);
    } else {
      fetch(url, { method: "POST", keepalive: true }).catch(() => {});
    }
  };
  sendPing();
  setInterval(sendPing, 3000);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) sendPing();
  });
  window.addEventListener("pagehide", sendClosing);
  window.addEventListener("beforeunload", sendClosing);
});
