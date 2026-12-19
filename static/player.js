/* =========================================================
   Kouyu — Unified Player & All 5 Mandarin Study Modes
   ========================================================= */

// Core beginner / HSK 1 characters (blanked in "Common words" mode)
const COMMON_ZH_CHARS = new Set(
  "我你您他她它们这那哪谁什么怎几多少的得了吗呢吧不没很太也都还在和给对从到是有可能会要想请一二两三四五六七八九十零个杯碗点块岁好早中晚安谢客气起关见问叫名字认识高兴来去回坐走看听说读写学习做吃喝买睡洗穿找帮爱喜欢知道懂忘等玩笑住人爸妈哥姐弟妹朋友老师生大小巴西国汉语文话今天明年星期时候现钟每快慢饭菜肉米汤水茶咖啡牛果汁冰热甜辣好吃单里外左右旁边远近路手间校院车机票酒护照地北高新旧贵便宜冷暖红蓝绿黑漂亮忙累饿渴开心难容易错棒钱书电影音乐歌猫狗花衣桌床门灯笔纸事意思".split("")
);

let ytApiReady = false;
window.onYouTubeIframeAPIReady = () => {
  ytApiReady = true;
};

const StudyPlayer = (() => {
  let video = null;
  let subtitles = [];
  let progressMap = {};
  let notebookMap = {};
  let currentIdx = 0;
  let mode = "shadowing"; // shadowing (default for beginners!) | arrange | common | every | dictation
  let skipSpace = true;
  let loopEnabled = true;
  let listenThrough = false;
  let playbackRate = 0.75;
  let isPlaying = false;
  let hasStartedVideo = false;
  let redoFilterIndices = null;

  // Media drivers
  let ytPlayer = null;
  let pollTimer = null;
  let repeatTimer = null;
  let ttsSpeaking = false;
  let lastSeekAt = 0;

  // Typing state for current line
  let tokens = [];
  let activeTokenIdx = -1;
  let activeCharIdx = 0;
  let lineMistakes = 0;
  let lineReplays = 0;
  let stuckDismissed = false;
  let stuckAnswerShown = false;
  let hintsDismissed = false;
  let lastCompletedSubIdx = -1;
  let lineStartTime = 0;
  let lineTypedChars = 0;
  let sessionMissedWords = new Map(); // hanzi -> { word, pinyin }
  let answerHeld = false;
  let translationHeld = false;
  let dictationChecked = false;

  // Arrange mode state
  let arrangeExpectedOrder = [];
  let arrangePos = 0;

  // Speech recognition & voice recorder (Shadowing PRO · zh-CN)
  let activeRec = null;
  let mediaRecorder = null;
  let recordedChunks = [];
  let lastRecordingUrl = null;
  let shadowStartMs = 0;

  /* ---------------- Tokenization (Hanzi + Pinyin + Optional Tone Digit) ---------------- */
  function buildTokensForLine(sub) {
    const units = window.ChiUtils.alignHanziPinyin(sub.text, sub.pinyin || "");
    const requireTones = window.AppState.requireTones;

    const built = units.map((u) => {
      if (u.isPunct || !u.plain) {
        return {
          hanzi: u.hanzi,
          pinyin: u.pinyin,
          plain: "",
          tone: 5,
          isPunct: true,
          isBlank: false,
          letters: [],
          done: true,
          missed: false,
        };
      }

      const letters = [];
      for (const ch of u.plain) {
        letters.push({ ch, expected: ch.toLowerCase(), typed: false, wrongChar: "", isToneDigit: false });
      }
      if (requireTones) {
        const toneStr = String(u.tone || 5);
        letters.push({ ch: toneStr, expected: toneStr, typed: false, wrongChar: "", isToneDigit: true });
      }

      let isBlank = false;
      if (mode === "every" || mode === "arrange") {
        isBlank = true;
      } else if (mode === "common") {
        isBlank = COMMON_ZH_CHARS.has(u.hanzi) || u.plain.length <= 3;
      }

      return {
        hanzi: u.hanzi,
        pinyin: u.pinyin,
        plain: u.plain,
        tone: u.tone,
        isPunct: false,
        isBlank,
        letters,
        done: !isBlank,
        missed: false,
      };
    });

    // Guarantee at least one blank token in Common words mode
    if (mode === "common" && built.length > 0 && !built.some((t) => t.isBlank)) {
      const candidate = built.find((t) => !t.isPunct && t.letters.length > 0);
      if (candidate) {
        candidate.isBlank = true;
        candidate.done = false;
      }
    }
    return built;
  }

  function findNextCursor(startTok = 0, startChar = 0) {
    for (let ti = startTok; ti < tokens.length; ti++) {
      const tok = tokens[ti];
      if (!tok.isBlank || tok.done) continue;
      const cStart = ti === startTok ? startChar : 0;
      for (let ci = cStart; ci < tok.letters.length; ci++) {
        if (tok.letters[ci].expected !== null && !tok.letters[ci].typed) {
          return { ti, ci };
        }
      }
      tok.done = true;
    }
    return null;
  }

  function recordMissedToken(tok) {
    if (!tok || tok.isPunct || !tok.hanzi) return;
    sessionMissedWords.set(tok.hanzi, { word: tok.hanzi, pinyin: tok.pinyin || "" });
  }

  /* ---------------- Open Video / Lesson ---------------- */
  async function openVideo(videoId, opts = {}) {
    stopPolling();
    pause();
    redoFilterIndices = opts.redoIndices || null;
    if (opts.mode) mode = opts.mode;

    try {
      const data = await window.apiFetch(`/api/videos/${encodeURIComponent(videoId)}`);
      video = data.video;
      subtitles = data.subtitles || [];
      progressMap = data.progress || {};
      notebookMap = data.notebook || {};
      sessionMissedWords = new Map();
      listenThrough = false;
      hasStartedVideo = false;
      clearRepeatTimer();

      document.getElementById("study-video-title").textContent = video.title;
      document.getElementById("study-video-meta").textContent =
        `${video.level} · ${video.category} · ${subtitles.length} frases · ${video.author || ""}`;

      if (!subtitles.length) {
        window.showToast("Esta aula ainda não tem legendas. Use 'Editar legendas' para adicionar.");
      }

      if (redoFilterIndices && redoFilterIndices.length > 0) {
        currentIdx = redoFilterIndices[0];
      } else {
        const firstIncomplete = subtitles.findIndex((s) => !progressMap[s.idx]);
        currentIdx = firstIncomplete >= 0 ? firstIncomplete : 0;
      }

      setupMediaDriver();
      syncModeUI();
      syncChiTogglesUI();
      loadCurrentLine(false);
      updateProgressUI();
      renderInlineNotebook();
    } catch (err) {
      window.showToast("Erro ao abrir aula: " + err.message);
    }
  }

  /* ---------------- Media Drivers ---------------- */
  function setupMediaDriver() {
    const ytHost = document.getElementById("yt-player-host");
    const ytShield = document.getElementById("yt-click-shield");
    const localEl = document.getElementById("local-video-el");
    const ttsEl = document.getElementById("tts-stage");

    ytHost.classList.add("hidden");
    ytShield.classList.add("hidden");
    localEl.classList.add("hidden");
    ttsEl.classList.add("hidden");

    if (ytPlayer && typeof ytPlayer.destroy === "function") {
      try { ytPlayer.destroy(); } catch (_) {}
      ytPlayer = null;
    }
    ytHost.innerHTML = "";
    localEl.pause();
    localEl.removeAttribute("src");
    if (window.speechSynthesis) window.speechSynthesis.cancel();

    if (video.source_type === "youtube" && video.youtube_id) {
      ytHost.classList.remove("hidden");
      ytShield.classList.remove("hidden");
      ytShield.classList.add("paused");
      const div = document.createElement("div");
      div.id = "yt-iframe-target";
      ytHost.appendChild(div);

      const disableYouTubeCaptions = (player) => {
        try {
          if (typeof player.unloadModule === "function") {
            player.unloadModule("captions");
            player.unloadModule("cc");
          }
          if (typeof player.setOption === "function") {
            player.setOption("captions", "track", {});
            player.setOption("cc", "track", {});
          }
        } catch (_) {}
      };

      const createYT = () => {
        ytPlayer = new window.YT.Player("yt-iframe-target", {
          host: "https://www.youtube-nocookie.com",
          videoId: video.youtube_id,
          playerVars: {
            controls: 0,
            disablekb: 1,
            fs: 0,
            rel: 0,
            modestbranding: 1,
            cc_load_policy: 0,
            iv_load_policy: 3,
            playsinline: 1,
            origin: window.location.origin,
          },
          events: {
            onReady: () => {
              disableYouTubeCaptions(ytPlayer);
              ytPlayer.setPlaybackRate(playbackRate);
              const total = ytPlayer.getDuration() || video.duration || 0;
              document.getElementById("time-total").textContent = window.formatTime(total);
              document.getElementById("scrubber").max = total || 100;
              seekToCurrentLine(false);
            },
            onApiChange: () => disableYouTubeCaptions(ytPlayer),
            onStateChange: (ev) => {
              disableYouTubeCaptions(ytPlayer);
              if (ev.data === window.YT.PlayerState.PLAYING) {
                isPlaying = true;
                updatePlayButton();
                startPolling();
              } else if (
                ev.data === window.YT.PlayerState.PAUSED ||
                ev.data === window.YT.PlayerState.ENDED
              ) {
                isPlaying = false;
                updatePlayButton();
              }
            },
          },
        });
      };

      if (ytApiReady && window.YT && window.YT.Player) {
        createYT();
      } else {
        const waitYT = setInterval(() => {
          if (window.YT && window.YT.Player) {
            ytApiReady = true;
            clearInterval(waitYT);
            createYT();
          }
        }, 150);
      }
    } else if (video.source_type === "local" && video.media_path) {
      localEl.classList.remove("hidden");
      localEl.src = `/media/${encodeURIComponent(video.media_path)}`;
      localEl.playbackRate = playbackRate;
      localEl.onloadedmetadata = () => {
        document.getElementById("time-total").textContent = window.formatTime(localEl.duration);
        document.getElementById("scrubber").max = localEl.duration || 100;
        seekToCurrentLine(false);
      };
      localEl.onplay = () => {
        isPlaying = true;
        updatePlayButton();
        startPolling();
      };
      localEl.onpause = () => {
        isPlaying = false;
        updatePlayButton();
      };
    } else {
      ttsEl.classList.remove("hidden");
      document.getElementById("time-total").textContent = window.formatTime(subtitles.length * 5);
      document.getElementById("scrubber").max = Math.max(1, subtitles.length * 5);
    }
  }

  function getCurrentTimeSec() {
    if (!video) return 0;
    if (video.source_type === "youtube" && ytPlayer && typeof ytPlayer.getCurrentTime === "function") {
      return ytPlayer.getCurrentTime() || 0;
    }
    if (video.source_type === "local") {
      return document.getElementById("local-video-el").currentTime || 0;
    }
    return currentIdx * 5;
  }

  function seekToSec(sec) {
    if (!video) return;
    sec = Math.max(0, sec);
    lastSeekAt = performance.now();
    if (video.source_type === "youtube" && ytPlayer && typeof ytPlayer.seekTo === "function") {
      ytPlayer.seekTo(sec, true);
    } else if (video.source_type === "local") {
      document.getElementById("local-video-el").currentTime = sec;
    }
  }

  function trackLineReplay() {
    if (!video || !subtitles.length) return;
    const sub = subtitles[currentIdx];
    if (!sub) return;
    lineReplays++;
    maybeShowStuckHelper();
    const entry = notebookMap[sub.idx] || {
      subtitle_idx: sub.idx,
      user_text: "",
      has_errors: 0,
      highlights_json: "[]",
      note: "",
      replays: 0,
    };
    entry.replays = (entry.replays || 0) + 1;
    notebookMap[sub.idx] = entry;
    renderInlineNotebook();
    window.apiFetch("/api/notebook/entry", {
      method: "POST",
      body: JSON.stringify({
        video_id: video.id,
        subtitle_idx: sub.idx,
        increment_replay: true,
      }),
    }).catch(() => {});
  }

  function maybeShowStuckHelper() {
    const stuckBar = document.getElementById("stuck-helper-bar");
    const hintBar = document.getElementById("shortcut-hint-bar");
    if (!stuckBar) return;
    const shouldShow =
      !stuckDismissed &&
      !listenThrough &&
      (mode === "common" || mode === "every") &&
      (lineReplays >= 2 || lineMistakes >= 3);
    stuckBar.classList.toggle("hidden", !shouldShow);
    if (hintBar && !hintsDismissed) {
      hintBar.classList.toggle("hidden", shouldShow);
    }
  }

  function clearRepeatTimer() {
    if (repeatTimer) {
      clearTimeout(repeatTimer);
      repeatTimer = null;
    }
  }

  function playCurrentLine() {
    if (!video || !subtitles.length) return;
    const sub = subtitles[currentIdx];
    if (!sub) return;
    clearRepeatTimer();
    hasStartedVideo = true;
    document.getElementById("strip-ready-prompt")?.classList.add("hidden");
    if (!listenThrough && mode !== "dictation") {
      document.getElementById("typing-area").classList.remove("hidden");
    }

    if (video.source_type === "tts") {
      trackLineReplay();
      speakTTSLine(sub.text);
      return;
    }

    const startSec = sub.start_ms / 1000;
    const endSec = sub.end_ms / 1000;
    const now = getCurrentTimeSec();
    if (!listenThrough && (now < startSec - 0.15 || now >= endSec - 0.15)) {
      seekToSec(startSec);
      trackLineReplay();
    }

    if (video.source_type === "youtube" && ytPlayer && typeof ytPlayer.playVideo === "function") {
      ytPlayer.setPlaybackRate(playbackRate);
      ytPlayer.playVideo();
    } else if (video.source_type === "local") {
      const el = document.getElementById("local-video-el");
      el.playbackRate = playbackRate;
      el.play().catch(() => {});
    }
  }

  function seekToCurrentLine(autoPlay = false) {
    const sub = subtitles[currentIdx];
    if (!sub) return;
    if (video.source_type === "tts") {
      if (autoPlay) speakTTSLine(sub.text);
      return;
    }
    seekToSec(sub.start_ms / 1000);
    if (autoPlay) playCurrentLine();
  }

  function pause(keepRepeat = false) {
    if (!keepRepeat) clearRepeatTimer();
    if (!video) return;
    isPlaying = false;
    updatePlayButton();
    if (video.source_type === "youtube" && ytPlayer && typeof ytPlayer.pauseVideo === "function") {
      ytPlayer.pauseVideo();
    } else if (video.source_type === "local") {
      document.getElementById("local-video-el").pause();
    } else if (video.source_type === "tts") {
      if (window.stopZhAudio) window.stopZhAudio();
      ttsSpeaking = false;
      document.getElementById("tts-wave")?.classList.remove("speaking");
    }
  }

  function togglePlay() {
    if (isPlaying || ttsSpeaking) {
      pause();
    } else {
      playCurrentLine();
    }
  }

  function speakTTSLine(text, onEndCallback = null) {
    if (!window.speakZhText) return;
    window.speakZhText(text, playbackRate, {
      onStart: () => {
        ttsSpeaking = true;
        isPlaying = true;
        updatePlayButton();
        document.getElementById("tts-wave")?.classList.add("speaking");
        const st = document.getElementById("tts-status-text");
        if (st) st.textContent = "Ouvindo frase em mandarim...";
      },
      onEnd: () => {
        ttsSpeaking = false;
        isPlaying = false;
        updatePlayButton();
        document.getElementById("tts-wave")?.classList.remove("speaking");
        const st = document.getElementById("tts-status-text");
        if (st) st.textContent = "Clique em 'Só ouvir', 'Devagar' ou 'Ouvir e falar'";
        if (onEndCallback) {
          onEndCallback();
        } else if (listenThrough && currentIdx < subtitles.length - 1) {
          currentIdx++;
          loadCurrentLine(true);
        }
      },
    });
  }

  function startPolling() {
    stopPolling();
    pollTimer = setInterval(() => {
      if (!video || !subtitles.length) return;
      const now = getCurrentTimeSec();
      document.getElementById("time-current").textContent = window.formatTime(now);
      document.getElementById("scrubber").value = now;

      const sub = subtitles[currentIdx];
      if (!sub) return;

      if (listenThrough) {
        const found = subtitles.findIndex((s) => now * 1000 >= s.start_ms && now * 1000 < s.end_ms);
        if (found >= 0 && found !== currentIdx) {
          currentIdx = found;
          loadCurrentLine(false);
        }
        return;
      }

      const endSec = sub.end_ms / 1000;
      if (isPlaying && performance.now() - lastSeekAt > 350 && now >= endSec) {
        pause(true);
        seekToSec(sub.start_ms / 1000);
        if (loopEnabled && !repeatTimer) {
          repeatTimer = setTimeout(() => {
            repeatTimer = null;
            if (window.AppState.route === "study" && !listenThrough && !isPlaying) {
              playCurrentLine();
            }
          }, 1300);
        }
      }
    }, 90);
  }

  function stopPolling() {
    if (pollTimer) {
      clearInterval(pollTimer);
      pollTimer = null;
    }
  }

  function updatePlayButton() {
    const btn = document.getElementById("btn-play-pause");
    btn.textContent = isPlaying ? "⏸" : "▶";
    const shield = document.getElementById("yt-click-shield");
    const overlayBtn = document.getElementById("yt-play-overlay-btn");
    if (shield) shield.classList.toggle("paused", !isPlaying);
    if (overlayBtn) overlayBtn.textContent = isPlaying ? "⏸" : "▶";
  }

  /* ---------------- Line Loading & Rendering ---------------- */
  function loadCurrentLine(autoPlay = true) {
    const sub = subtitles[currentIdx];
    if (!sub) return;

    lineMistakes = 0;
    lineReplays = 0;
    stuckDismissed = false;
    stuckAnswerShown = false;
    lineStartTime = 0;
    lineTypedChars = 0;
    answerHeld = false;
    translationHeld = false;
    dictationChecked = false;
    clearRepeatTimer();

    document.getElementById("strip-perfect-badge")?.classList.add("hidden");
    document.getElementById("strip-wpm")?.classList.add("hidden");
    document.getElementById("strip-translation")?.classList.add("hidden");
    const trBox = document.getElementById("strip-translation");
    if (trBox) trBox.textContent = "";
    document.getElementById("dictation-translation")?.classList.add("hidden");
    document.getElementById("stuck-helper-bar")?.classList.add("hidden");
    if (!hintsDismissed) {
      document.getElementById("shortcut-hint-bar")?.classList.remove("hidden");
    }
    const stuckBtn = document.getElementById("btn-stuck-show-answer");
    if (stuckBtn) stuckBtn.classList.remove("active");

    const readyPrompt = document.getElementById("strip-ready-prompt");
    if (readyPrompt) {
      if (mode === "arrange") {
        readyPrompt.innerHTML = 'Pressione <strong>Play</strong> (ou <kbd>Esc</kbd>) e clique nos blocos abaixo na ordem em que ouvir.';
      } else {
        readyPrompt.innerHTML = 'Pressione <strong>Play</strong> (ou <kbd>Esc</kbd>) e digite o <strong>Pinyin</strong> (ex: <code>ni hao</code>).';
      }
      readyPrompt.classList.toggle("hidden", hasStartedVideo || listenThrough || mode === "dictation" || mode === "shadowing");
    }

    // Lazily enrich pinyin if a YouTube subtitle has any CJK character left unromanized
    if (sub.text && window.ChiUtils.hasCJK(sub.text) && (!sub.pinyin || window.ChiUtils.hasCJK(sub.pinyin))) {
      window.apiFetch("/api/pinyin", {
        method: "POST",
        body: JSON.stringify({ text: sub.text, subtitle_id: sub.id }),
      })
        .then((res) => {
          if (res.pinyin && res.pinyin !== sub.pinyin) {
            sub.pinyin = res.pinyin;
            if (subtitles[currentIdx]?.id === sub.id && lineTypedChars === 0) {
              tokens = buildTokensForLine(sub);
              const first = findNextCursor(0, 0);
              activeTokenIdx = first ? first.ti : -1;
              activeCharIdx = first ? first.ci : 0;
              if (mode === "arrange") setupArrangePills();
              renderTypingArea();
            }
          }
        })
        .catch(() => {});
    }

    tokens = buildTokensForLine(sub);
    const first = findNextCursor(0, 0);
    activeTokenIdx = first ? first.ti : -1;
    activeCharIdx = first ? first.ci : 0;

    const subStrip = document.getElementById("subtitle-strip");
    const dictStrip = document.getElementById("inline-dictation-strip");
    const arrangeEl = document.getElementById("arrange-pills");
    const shadowEl = document.getElementById("shadowing-panel");
    const typingEl = document.getElementById("typing-area");
    const ltBanner = document.getElementById("listen-through-banner");

    typingEl?.classList.remove("sentence-complete");

    if (listenThrough) {
      subStrip?.classList.remove("hidden");
      dictStrip?.classList.add("hidden");
      ltBanner?.classList.remove("hidden");
      typingEl?.classList.add("hidden");
      arrangeEl?.classList.add("hidden");
      shadowEl?.classList.add("hidden");
    } else if (mode === "dictation" && dictStrip) {
      subStrip?.classList.add("hidden");
      dictStrip.classList.remove("hidden");
      setupDictationRow(sub);
    } else {
      subStrip?.classList.remove("hidden");
      dictStrip?.classList.add("hidden");
      ltBanner?.classList.add("hidden");
      typingEl?.classList.remove("hidden");
      arrangeEl?.classList.toggle("hidden", mode !== "arrange");
      shadowEl?.classList.toggle("hidden", mode !== "shadowing");

      if (mode === "arrange") {
        setupArrangePills();
      } else if (mode === "shadowing") {
        setupShadowingLine();
      }
      renderTypingArea();
    }

    updateProgressUI();
    renderInlineNotebook();
    seekToCurrentLine(autoPlay);
  }

  function renderTypingArea() {
    const el = document.getElementById("typing-area");
    const { showHanzi, showPinyin } = window.AppState;

    if (mode === "shadowing") {
      const hideSubs = document.getElementById("chk-shadow-hide")?.checked;
      if (hideSubs) {
        el.innerHTML = `<span style="color:#9CA3AF;font-family:var(--font-sans);font-size:15px">🎧 Modo só ouvido — ouça o modelo em mandarim e repita em voz alta!</span>`;
      } else {
        el.innerHTML = tokens
          .map((tok, i) => {
            if (tok.isPunct) return `<span class="zh-punct">${window.escapeHtml(tok.hanzi)}</span>`;
            const pyHtml = showPinyin ? `<span class="zh-pinyin-row tone-${tok.tone}">${window.escapeHtml(tok.pinyin)}</span>` : "";
            const hzHtml = showHanzi ? `<span class="zh-hanzi-row">${window.escapeHtml(tok.hanzi)}</span>` : "";
            return `<span class="zh-token revealed-static shadow-clickable" data-sidx="${i}" title="Clique para ouvir '${window.escapeHtml(tok.hanzi)}' devagar e ver dica do tom">${pyHtml}${hzHtml}</span>`;
          })
          .join("");

        el.querySelectorAll(".shadow-clickable").forEach((tokEl) => {
          tokEl.addEventListener("click", () => {
            const tok = tokens[Number(tokEl.dataset.sidx)];
            if (!tok) return;
            if (window.speakZhText) window.speakZhText(tok.hanzi, 0.72);
            const tipBox = document.getElementById("shadow-word-tip");
            if (tipBox) {
              tipBox.innerHTML = `<div><strong>${window.escapeHtml(tok.hanzi)} (${window.escapeHtml(tok.pinyin)})</strong> — ${window.escapeHtml(pronunciationTipForZh(tok, "good"))}</div>`;
              tipBox.classList.remove("hidden");
            }
          });
        });
      }
      return;
    }

    el.innerHTML = tokens
      .map((tok, ti) => {
        if (tok.isPunct) {
          return `<span class="zh-punct">${window.escapeHtml(tok.hanzi)}</span>`;
        }

        // Revealed (non-blank) or completed blank token
        if (!tok.isBlank || tok.done) {
          const pyHtml = showPinyin
            ? `<span class="zh-pinyin-row tone-${tok.tone}">${window.escapeHtml(tok.pinyin)}</span>`
            : "";
          const hzHtml = showHanzi
            ? `<span class="zh-hanzi-row">${window.escapeHtml(tok.hanzi)}</span>`
            : !showPinyin
            ? `<span class="zh-hanzi-row">${window.escapeHtml(tok.hanzi)}</span>`
            : "";
          const cls = tok.isBlank ? "zh-token blank-word done-word" : "zh-token revealed-static";
          return `<span class="${cls}">${pyHtml}${hzHtml}</span>`;
        }

        // Active or pending blank token
        const isActive = ti === activeTokenIdx;
        const hasWrong = tok.letters.some((l) => Boolean(l.wrongChar));
        const cls = ["zh-token", "blank-word"];
        if (isActive) {
          cls.push("active-word");
          if (hasWrong) cls.push("wrong-flash");
        }

        const charsHtml = tok.letters
          .map((l, ci) => {
            const isCursor = isActive && ci === activeCharIdx && mode !== "arrange";
            let cCls = l.isToneDigit ? "char-slot zh-tone-slot" : "char-slot";
            let display = l.isToneDigit ? "·" : "&nbsp;";
            if (l.typed) {
              cCls += isActive ? " typed-active-ok" : " typed-ok";
              display = window.escapeHtml(l.ch);
            } else if (answerHeld) {
              cCls += " hint-shown";
              display = window.escapeHtml(l.ch);
            } else if (l.wrongChar) {
              cCls += " typed-wrong";
              display = window.escapeHtml(l.wrongChar);
            }
            if (isCursor) cCls += " cursor-here";
            return `<span class="${cCls}">${display}</span>`;
          })
          .join("");

        // Hanzi row below Pinyin slots:
        // - If user turned Pinyin OFF and Hanzi ON -> Hanzi Reading Challenge! Show the Hanzi so they type its Pinyin!
        // - If user holds Tab (answerHeld) -> reveal Hanzi in amber!
        // - Otherwise (listening mode) -> show subtle placeholder square until completed.
        let hzRow = "";
        if (showHanzi) {
          if (answerHeld) {
            hzRow = `<span class="zh-hanzi-row" style="color:#FBBF24">${window.escapeHtml(tok.hanzi)}</span>`;
          } else if (!showPinyin) {
            hzRow = `<span class="zh-hanzi-row">${window.escapeHtml(tok.hanzi)}</span>`;
          } else {
            hzRow = `<span class="zh-hanzi-row zh-hanzi-masked">□</span>`;
          }
        }

        return `<span class="${cls.join(" ")}" data-ti="${ti}" title="Clique para revelar esta sílaba">${`<span class="zh-pinyin-row">${charsHtml}</span>`}${hzRow}</span>`;
      })
      .join("");

    el.querySelectorAll(".blank-word:not(.done-word)").forEach((wEl) => {
      wEl.addEventListener("click", () => {
        const ti = Number(wEl.dataset.ti);
        revealWord(ti);
      });
    });
  }

  function revealWord(ti) {
    const tok = tokens[ti];
    if (!tok || tok.done) return;
    tok.letters.forEach((l) => {
      l.typed = true;
      l.wrongChar = "";
    });
    tok.done = true;
    tok.missed = true;
    lineMistakes++;
    recordMissedToken(tok);

    if (mode === "arrange") {
      const pill = document.querySelector(`.arrange-pill[data-ti="${ti}"]`);
      if (pill) pill.classList.add("used");
      while (arrangePos < arrangeExpectedOrder.length && tokens[arrangeExpectedOrder[arrangePos]].done) {
        arrangePos++;
      }
      if (arrangePos >= arrangeExpectedOrder.length) {
        completeCurrentLine();
        return;
      }
    } else {
      const next = findNextCursor(0, 0);
      if (!next) {
        completeCurrentLine();
        return;
      }
      activeTokenIdx = next.ti;
      activeCharIdx = next.ci;
    }
    renderTypingArea();
  }

  /* ---------------- Mode 1: Tap to Arrange ---------------- */
  function setupArrangePills() {
    arrangeExpectedOrder = tokens.map((t, i) => (t.isBlank ? i : -1)).filter((i) => i >= 0);
    arrangePos = 0;
    const shuffled = [...arrangeExpectedOrder].sort(() => Math.random() - 0.5);
    const box = document.getElementById("arrange-pills");
    const { showHanzi, showPinyin } = window.AppState;

    box.innerHTML = shuffled
      .map((ti) => {
        const tok = tokens[ti];
        const pyHtml = showPinyin ? `<span class="pill-py tone-${tok.tone}">${window.escapeHtml(tok.pinyin)}</span>` : "";
        const hzHtml = showHanzi || !showPinyin ? `<span class="pill-hz">${window.escapeHtml(tok.hanzi)}</span>` : "";
        return `<button class="arrange-pill" data-ti="${ti}">${pyHtml}${hzHtml}</button>`;
      })
      .join("");

    box.querySelectorAll(".arrange-pill").forEach((pill) => {
      pill.addEventListener("click", () => {
        const clickedTi = Number(pill.dataset.ti);
        const expectedTi = arrangeExpectedOrder[arrangePos];
        if (tokens[clickedTi].hanzi === tokens[expectedTi].hanzi) {
          window.SoundFX.tick();
          const targetTok = tokens[expectedTi];
          targetTok.letters.forEach((l) => (l.typed = true));
          targetTok.done = true;
          pill.classList.add("used");
          arrangePos++;
          renderTypingArea();
          if (arrangePos >= arrangeExpectedOrder.length) {
            completeCurrentLine();
          }
        } else {
          window.SoundFX.wrong();
          lineMistakes++;
          pill.classList.add("wrong-shake");
          setTimeout(() => pill.classList.remove("wrong-shake"), 320);
        }
      });
    });
  }

  /* ---------------- Mode 2 & 3: Character-by-Character Pinyin Typing ---------------- */
  function handleTypingKey(key) {
    if (listenThrough || mode === "dictation" || mode === "shadowing" || mode === "arrange") return;
    if (activeTokenIdx < 0) return;

    if (!hasStartedVideo) {
      hasStartedVideo = true;
      document.getElementById("strip-ready-prompt")?.classList.add("hidden");
    }

    if (key === "Backspace") {
      const tok = tokens[activeTokenIdx];
      const slot = tok?.letters[activeCharIdx];
      if (slot && slot.wrongChar) {
        slot.wrongChar = "";
        renderTypingArea();
      }
      return;
    }

    if (key === " ") {
      if (skipSpace) return;
      return;
    }
    if (!/^[a-zA-Z0-9]$/.test(key)) return;

    const tok = tokens[activeTokenIdx];
    const slot = tok.letters[activeCharIdx];
    if (!slot || slot.expected === null) return;

    let isCorrect = false;
    if (slot.isToneDigit) {
      // Accept '0' or '5' for neutral tone (5)
      if (slot.expected === "5" && (key === "5" || key === "0")) {
        isCorrect = true;
      } else {
        isCorrect = key === slot.expected;
      }
    } else {
      isCorrect = window.ChiUtils.matchesChar(key, slot.expected);
    }

    if (isCorrect) {
      window.SoundFX.tick();
      if (!lineStartTime) lineStartTime = performance.now();
      lineTypedChars++;
      const elapsedMin = Math.max(0.02, (performance.now() - lineStartTime) / 60000);
      const wpm = Math.min(180, Math.round((lineTypedChars / 5) / elapsedMin));
      const wpmEl = document.getElementById("strip-wpm");
      wpmEl.textContent = `${wpm} WPM`;
      wpmEl.classList.remove("hidden");

      slot.typed = true;
      slot.wrongChar = "";
      const next = findNextCursor(activeTokenIdx, activeCharIdx + 1);
      if (!next) {
        tok.done = true;
        renderTypingArea();
        completeCurrentLine();
      } else {
        activeTokenIdx = next.ti;
        activeCharIdx = next.ci;
        renderTypingArea();
      }
    } else {
      window.SoundFX.wrong();
      lineMistakes++;
      tok.missed = true;
      recordMissedToken(tok);
      slot.wrongChar = key;
      maybeShowStuckHelper();
      renderTypingArea();
    }
  }

  /* ---------------- Mode 4: Dictation (Red-Pen Diff) ---------------- */
  function setupDictationRow(sub) {
    document.getElementById("dictation-ts").textContent = window.formatTime(sub.start_ms / 1000);
    const input = document.getElementById("dictation-input");
    const resultEl = document.getElementById("dictation-result");
    const feedbackEl = document.getElementById("dictation-feedback-msg");
    const checkBtn = document.getElementById("btn-dictation-check");

    input.value = notebookMap[sub.idx]?.user_text || "";
    input.classList.remove("hidden");
    resultEl.classList.add("hidden");
    feedbackEl.classList.add("hidden");
    checkBtn.textContent = "Corrigir [Enter]";
    setTimeout(() => input.focus(), 50);
  }

  async function submitDictationCheck() {
    const sub = subtitles[currentIdx];
    if (!sub) return;
    const input = document.getElementById("dictation-input");
    const resultEl = document.getElementById("dictation-result");
    const feedbackEl = document.getElementById("dictation-feedback-msg");
    const checkBtn = document.getElementById("btn-dictation-check");

    if (dictationChecked) {
      goNextLine();
      return;
    }

    const userText = input.value.trim();
    if (!userText) {
      playCurrentLine();
      return;
    }

    const diff = window.StudyTools.computeRedPenDiff(sub.text, userText, sub.pinyin || "");
    dictationChecked = true;
    input.classList.add("hidden");
    resultEl.innerHTML = window.StudyTools.renderRedPenHtml(diff.ops, []);
    resultEl.classList.remove("hidden");
    feedbackEl.classList.remove("hidden");

    if (diff.hasErrors) {
      window.SoundFX.wrong();
      feedbackEl.style.color = "#DC2626";
      feedbackEl.textContent = "Veja as marcações em vermelho (Hanzi + Pinyin acima), ouça novamente e aperte Enter para avançar.";
      diff.missedWords.forEach((hz) => sessionMissedWords.set(hz, { word: hz, pinyin: "" }));
    } else {
      window.SoundFX.success();
      feedbackEl.style.color = "#237058";
      feedbackEl.textContent = "太棒了！Perfeito! Nenhum erro nesta linha. Aperte Enter para a próxima.";
    }
    checkBtn.textContent = "Próxima linha [Enter]";

    notebookMap[sub.idx] = {
      subtitle_idx: sub.idx,
      user_text: userText,
      has_errors: diff.hasErrors ? 1 : 0,
      highlights_json: notebookMap[sub.idx]?.highlights_json || "[]",
      note: notebookMap[sub.idx]?.note || "",
      replays: notebookMap[sub.idx]?.replays || 1,
    };

    const syllableCount = tokens.filter((t) => !t.isPunct).length || 1;
    try {
      await window.apiFetch("/api/notebook/entry", {
        method: "POST",
        body: JSON.stringify({
          video_id: video.id,
          subtitle_idx: sub.idx,
          user_text: userText,
          has_errors: diff.hasErrors,
        }),
      });
      await recordProgress(sub.idx, diff.hasErrors ? diff.missedWords.length : 0, syllableCount);
      renderInlineNotebook();
    } catch (_) {}
  }

  /* ---------------- Mode 5: Shadowing PRO (zh-CN + Mandarin Tone Tips) ---------------- */
  function pronunciationTipForZh(tok, status) {
    const py = (tok.plain || "").toLowerCase();
    const toneLabels = {
      1: "1º tom (alto e plano, sem subir nem descer)",
      2: "2º tom (subindo firme, como uma pergunta)",
      3: "3º tom (desce bem grave e sobe suavemente)",
      4: "4º tom (cai rápido e decidido)",
      5: "tom neutro (curto e leve)",
    };
    const toneHint = toneLabels[tok.tone] || "";
    if (/^(zh|ch|sh|r)/.test(py)) {
      return `Som retroflexo "${py.slice(0, 2)}" em ${tok.hanzi} (${tok.pinyin}): enrole a ponta da língua levemente para trás. ${toneHint}.`;
    }
    if (/^[jqx]/.test(py)) {
      return `Som palatal "${py[0]}" em ${tok.hanzi} (${tok.pinyin}): sorriso leve, língua encostada atrás dos dentes de baixo. ${toneHint}.`;
    }
    if (py.includes("v") || (tok.pinyin || "").includes("ü")) {
      return `Vogal "ü" em ${tok.hanzi} (${tok.pinyin}): faça bico de "u" enquanto pronuncia "i". ${toneHint}.`;
    }
    if (status === "bad") {
      return `O reconhecimento não captou "${tok.hanzi}" (${tok.pinyin}). Foque no ${toneHint} e ouça devagar abaixo!`;
    }
    if (status === "mid") {
      return `Quase lá em "${tok.hanzi}" (${tok.pinyin})! Capriche no contorno do ${toneHint}.`;
    }
    return `Ótima pronúncia em "${tok.hanzi}" (${tok.pinyin}) — ${toneHint}!`;
  }

  function setupShadowingLine() {
    document.getElementById("shadow-score-wrap").classList.add("hidden");
    document.getElementById("shadow-bars").classList.add("hidden");
    document.getElementById("shadow-word-tip").classList.add("hidden");
    document.getElementById("btn-shadow-play-mine").classList.add("hidden");
    document.getElementById("shadowing-heard").textContent =
      "Clique em qualquer caractere acima para ouvir isolado, ou use 'Só ouvir', 'Devagar' e 'Ouvir e falar'!";
    updateShadowTranslation();
  }

  async function updateShadowTranslation() {
    const trEl = document.getElementById("shadow-translation-line");
    const chk = document.getElementById("chk-shadow-trans");
    if (!trEl) return;
    if (chk && !chk.checked) {
      trEl.classList.add("hidden");
      return;
    }
    const sub = subtitles[currentIdx];
    if (!sub) return;
    trEl.classList.remove("hidden");
    if (sub.translation_pt) {
      trEl.textContent = sub.translation_pt;
      return;
    }
    trEl.textContent = "Carregando tradução...";
    try {
      const res = await window.apiFetch("/api/translate", {
        method: "POST",
        body: JSON.stringify({ text: sub.text, target_lang: "pt", subtitle_id: sub.id }),
      });
      sub.translation_pt = res.translation || "";
      if (subtitles[currentIdx]?.id === sub.id) {
        trEl.textContent = sub.translation_pt || "";
      }
    } catch (_) {
      trEl.textContent = "";
    }
  }

  let isShadowListening = false;

  async function startMicRecording() {
    try {
      if (!navigator.mediaDevices?.getUserMedia) return false;
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      recordedChunks = [];
      mediaRecorder = new MediaRecorder(stream);
      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) recordedChunks.push(e.data);
      };
      mediaRecorder.onstop = () => {
        stream.getTracks().forEach((t) => t.stop());
        if (recordedChunks.length) {
          if (lastRecordingUrl) URL.revokeObjectURL(lastRecordingUrl);
          lastRecordingUrl = URL.createObjectURL(new Blob(recordedChunks, { type: "audio/webm" }));
          document.getElementById("btn-shadow-play-mine")?.classList.remove("hidden");
        }
      };
      mediaRecorder.start();
      return true;
    } catch (err) {
      return err?.name || "mic-error";
    }
  }

  function stopMicRecording() {
    if (mediaRecorder && mediaRecorder.state !== "inactive") {
      try { mediaRecorder.stop(); } catch (_) {}
    }
  }

  function stopShadowingListening() {
    isShadowListening = false;
    const micBtn = document.getElementById("btn-shadow-record");
    if (micBtn) {
      micBtn.classList.remove("listening");
      micBtn.innerHTML = '🎙 <span data-i18n="shadow_speak">Falar agora</span>';
    }
    if (activeRec) {
      try { activeRec.stop(); } catch (_) {}
      activeRec = null;
    }
    stopMicRecording();
  }

  function friendlyMicError(errCode) {
    if (errCode === "not-allowed" || errCode === "service-not-allowed" || errCode === "NotAllowedError") {
      return "Permissão de microfone bloqueada. Abra http://localhost:8766 no Chrome ou Edge e permita o microfone no ícone de cadeado da barra de endereço.";
    }
    if (errCode === "audio-capture" || errCode === "NotFoundError") {
      return "Nenhum microfone detectado. Verifique se o microfone está conectado e selecionado nas configurações de som do Windows.";
    }
    if (errCode === "network") {
      return "O reconhecimento de voz do navegador precisa de conexão (ou abra no Chrome/Edge). Sua voz gravada pode ser ouvida em '▶ Minha voz'.";
    }
    if (errCode === "no-speech") {
      return "Não captei fala dessa vez — fale um pouco mais perto do microfone logo após clicar em '🎙 Falar agora'.";
    }
    return `Erro no microfone (${errCode}). Dica: para melhor suporte ao microfone, abra http://localhost:8766 direto no Google Chrome ou Microsoft Edge.`;
  }

  async function startShadowingFlow() {
    const sub = subtitles[currentIdx];
    if (!sub) return;

    if (isShadowListening) {
      stopShadowingListening();
      return;
    }

    const micBtn = document.getElementById("btn-shadow-record");
    const heardEl = document.getElementById("shadowing-heard");
    document.getElementById("shadow-word-tip")?.classList.add("hidden");

    // Stop any playing audio immediately and start mic directly inside the click gesture!
    pause();
    if (activeRec) {
      try { activeRec.abort(); } catch (_) {}
      activeRec = null;
    }

    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    isShadowListening = true;
    shadowStartMs = performance.now();
    if (micBtn) {
      micBtn.classList.add("listening");
      micBtn.textContent = "⏹ Parar";
    }

    // Fallback: if browser doesn't support SpeechRecognition, still record voice via MediaRecorder!
    if (!SpeechRec) {
      const recRes = await startMicRecording();
      if (recRes === true) {
        heardEl.textContent = "🎙 Gravando sua voz... Fale em mandarim e clique em '⏹ Parar' para ouvir e comparar!";
      } else {
        stopShadowingListening();
        heardEl.textContent = friendlyMicError(recRes);
      }
      return;
    }

    // Start SpeechRecognition immediately on user gesture (avoids losing user activation & Windows mic lock)
    const rec = new SpeechRec();
    activeRec = rec;
    rec.lang = "zh-CN";
    rec.interimResults = true;
    rec.continuous = false;
    rec.maxAlternatives = 3;

    let finalTranscript = "";

    rec.onstart = () => {
      heardEl.textContent = "🎙 Ouvindo... Fale a frase em mandarim agora!";
      // Start secondary voice recorder non-blocking so it never breaks SpeechRecognition
      startMicRecording().catch(() => {});
    };

    rec.onresult = (event) => {
      let interim = "";
      for (let i = event.resultIndex; i < event.results.length; i++) {
        const res = event.results[i];
        if (res.isFinal) {
          finalTranscript += res[0].transcript || "";
        } else {
          interim += res[0].transcript || "";
        }
      }
      if (interim && !finalTranscript) {
        heardEl.textContent = `🎙 Ouvindo: "${interim}"...`;
      }
      if (finalTranscript) {
        const elapsedSec = Math.max(0.5, (performance.now() - shadowStartMs) / 1000);
        gradeShadowing(finalTranscript, elapsedSec);
      }
    };

    rec.onerror = (ev) => {
      if (ev.error === "aborted") return;
      heardEl.textContent = friendlyMicError(ev.error);
    };

    rec.onend = () => {
      isShadowListening = false;
      activeRec = null;
      if (micBtn) {
        micBtn.classList.remove("listening");
        micBtn.innerHTML = '🎙 <span data-i18n="shadow_speak">Falar agora</span>';
      }
      stopMicRecording();
    };

    try {
      rec.start();
    } catch (err) {
      stopShadowingListening();
      heardEl.textContent = friendlyMicError(err?.name || err?.message || "start-failed");
    }
  }

  function gradeShadowing(spoken, elapsedSec = 2) {
    const spokenChars = new Set([...String(spoken || "")].filter((c) => window.ChiUtils.isCJK(c)));
    const contentTokens = tokens.filter((t) => !t.isPunct);

    let matchedCount = 0;
    const wordResults = contentTokens.map((tok) => {
      const exact = spokenChars.has(tok.hanzi);
      const status = exact ? "good" : "bad";
      if (exact) matchedCount++;
      else recordMissedToken(tok);
      return { tok, status, sim: exact ? 1 : 0 };
    });

    const pronScore = contentTokens.length ? Math.round((matchedCount / contentTokens.length) * 100) : 0;
    const targetSec = Math.max(1, contentTokens.length / 2.2);
    const paceFactor = Math.min(1, targetSec / Math.max(0.8, elapsedSec));
    const completeness = contentTokens.length ? matchedCount / contentTokens.length : 0;
    const fluScore = Math.min(100, Math.round((completeness * 0.72 + paceFactor * 0.28) * 100));
    const overall = Math.round(pronScore * 0.65 + fluScore * 0.35);
    const passed = overall >= 75;

    const typingEl = document.getElementById("typing-area");
    typingEl.innerHTML = wordResults
      .map(
        (wr, idx) =>
          `<span class="shadow-zh-token ${wr.status}" data-swidx="${idx}" title="Clique para dica de pronúncia e tom">
            <span class="zh-pinyin-row tone-${wr.tok.tone}">${window.escapeHtml(wr.tok.pinyin)}</span>
            <span class="zh-hanzi-row">${window.escapeHtml(wr.tok.hanzi)}</span>
          </span>`
      )
      .join("");

    typingEl.querySelectorAll(".shadow-zh-token").forEach((el) => {
      el.addEventListener("click", () => {
        const wr = wordResults[Number(el.dataset.swidx)];
        const tipBox = document.getElementById("shadow-word-tip");
        tipBox.innerHTML = `
          <div><strong>${window.escapeHtml(wr.tok.hanzi)} (${window.escapeHtml(wr.tok.pinyin)})</strong> — ${window.escapeHtml(pronunciationTipForZh(wr.tok, wr.status))}</div>
          <button type="button" class="btn-outline-sm" id="btn-tip-speak-word">🔊 Ouvir "${window.escapeHtml(wr.tok.hanzi)}" devagar</button>
        `;
        tipBox.classList.remove("hidden");
        document.getElementById("btn-tip-speak-word").onclick = () => {
          if (window.speakZhText) window.speakZhText(wr.tok.hanzi, 0.72);
        };
      });
    });

    document.getElementById("shadow-score-wrap").classList.remove("hidden");
    document.getElementById("shadow-bars").classList.remove("hidden");
    const ring = document.getElementById("shadow-score-ring");
    ring.textContent = overall;
    ring.style.borderColor = passed ? "#52B788" : overall >= 50 ? "#FBBF24" : "#F87171";
    ring.style.color = ring.style.borderColor;
    const passLabel = document.getElementById("shadow-pass-status");
    passLabel.textContent = passed ? "Passou!" : "Tente de novo";
    passLabel.style.color = passed ? "#52B788" : "#FBBF24";

    document.getElementById("shadow-pron-val").textContent = pronScore;
    document.getElementById("shadow-pron-fill").style.width = `${pronScore}%`;
    document.getElementById("shadow-flu-val").textContent = fluScore;
    document.getElementById("shadow-flu-fill").style.width = `${fluScore}%`;

    document.getElementById("shadowing-heard").textContent = `O que foi ouvido: "${spoken}" (clique em qualquer caractere para dica de tom e som)`;

    if (passed) {
      window.SoundFX.success();
      recordProgress(subtitles[currentIdx].idx, contentTokens.length - matchedCount, matchedCount);
    } else if (document.getElementById("chk-shadow-repeat")?.checked) {
      window.SoundFX.wrong();
      setTimeout(() => {
        if (window.AppState.route === "study" && mode === "shadowing") {
          startShadowingFlow();
        }
      }, 2400);
    }
  }

  /* ---------------- Voice Input ("Say it" · zh-CN) ---------------- */
  function triggerSayIt(targetInput = null) {
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRec) {
      window.showToast("Reconhecimento de voz disponível no Chrome/Edge.");
      return;
    }
    pause();
    const btn = targetInput ? document.getElementById("btn-dictation-mic") : document.getElementById("btn-say-it");
    const rec = new SpeechRec();
    rec.lang = "zh-CN";
    rec.interimResults = false;
    btn.classList.add("listening");

    rec.onresult = (ev) => {
      const spoken = ev.results[0][0].transcript || "";
      if (targetInput) {
        targetInput.value = spoken;
        targetInput.focus();
      } else {
        const spokenChars = new Set([...spoken]);
        tokens.forEach((tok) => {
          if (tok.isBlank && !tok.done && spokenChars.has(tok.hanzi)) {
            tok.letters.forEach((l) => (l.typed = true));
            tok.done = true;
          }
        });
        const next = findNextCursor(0, 0);
        if (!next) {
          renderTypingArea();
          completeCurrentLine();
        } else {
          activeTokenIdx = next.ti;
          activeCharIdx = next.ci;
          renderTypingArea();
        }
      }
    };
    rec.onend = () => btn.classList.remove("listening");
    rec.start();
  }

  /* ---------------- Completion & Navigation ---------------- */
  async function recordProgress(subIdx, mistakes, wordsCaught) {
    progressMap[subIdx] = { subtitle_idx: subIdx, completed: 1, mistakes, mode };
    updateProgressUI();
    try {
      const res = await window.apiFetch("/api/progress", {
        method: "POST",
        body: JSON.stringify({
          video_id: video.id,
          subtitle_idx: subIdx,
          mistakes,
          words_caught: wordsCaught,
          mode,
        }),
      });
      window.AppState.todayStats = res.stats;
      window.updateStatsDisplay();
    } catch (_) {}
  }

  async function completeCurrentLine() {
    const sub = subtitles[currentIdx];
    if (!sub) return;
    clearRepeatTimer();
    window.SoundFX.success();
    document.getElementById("typing-area").classList.add("sentence-complete");
    if (lineMistakes === 0) {
      document.getElementById("strip-perfect-badge").classList.remove("hidden");
    }
    const wordsCaught = tokens.filter((t) => t.isBlank).length;
    await recordProgress(sub.idx, lineMistakes, wordsCaught);

    const missedAny = tokens.some((t) => t.missed);
    const cleanChars = tokens.filter((t) => !t.isPunct && !t.missed).map((t) => t.hanzi);
    const recordedText = missedAny ? (cleanChars.join("") || " ") : sub.text;
    const hasErr = missedAny || lineMistakes > 0;
    lastCompletedSubIdx = sub.idx;

    notebookMap[sub.idx] = {
      subtitle_idx: sub.idx,
      user_text: recordedText,
      has_errors: hasErr ? 1 : 0,
      highlights_json: notebookMap[sub.idx]?.highlights_json || "[]",
      note: notebookMap[sub.idx]?.note || "",
      replays: Math.max(1, notebookMap[sub.idx]?.replays || 1),
    };
    window.apiFetch("/api/notebook/entry", {
      method: "POST",
      body: JSON.stringify({
        video_id: video.id,
        subtitle_idx: sub.idx,
        user_text: recordedText,
        has_errors: hasErr,
      }),
    }).catch(() => {});
    renderInlineNotebook();

    setTimeout(() => {
      goNextLine();
    }, 780);
  }

  function goNextLine() {
    if (!subtitles.length) return;
    if (redoFilterIndices && redoFilterIndices.length > 0) {
      const pos = redoFilterIndices.indexOf(currentIdx);
      if (pos >= 0 && pos < redoFilterIndices.length - 1) {
        currentIdx = redoFilterIndices[pos + 1];
        loadCurrentLine(true);
      } else {
        pause();
        openSummaryModal();
      }
      return;
    }

    if (currentIdx < subtitles.length - 1) {
      currentIdx++;
      loadCurrentLine(true);
    } else {
      pause();
      openSummaryModal();
    }
  }

  function goPrevLine() {
    if (!subtitles.length) return;
    if (currentIdx > 0) {
      currentIdx--;
      loadCurrentLine(true);
    }
  }

  function jumpToLine(idx) {
    if (idx < 0 || idx >= subtitles.length) return;
    currentIdx = idx;
    loadCurrentLine(true);
  }

  function updateProgressUI() {
    const total = subtitles.length;
    const done = Object.keys(progressMap).length;
    const pct = total ? Math.round((done / total) * 100) : 0;
    document.getElementById("study-progress-fill").style.width = `${pct}%`;
    document.getElementById("study-progress-counter").textContent = `${done} / ${total}`;
  }

  function renderInlineNotebook() {
    const listEl = document.getElementById("lesson-phrases-list");
    const cntEl = document.getElementById("lesson-phrases-count");
    if (!listEl || !video) return;
    if (cntEl) cntEl.textContent = `${subtitles.length} frases`;

    listEl.innerHTML = subtitles
      .map((sub, i) => {
        const isActive = i === currentIdx;
        const isDone = Boolean(progressMap[sub.idx]);
        const pyHtml = sub.pinyin ? window.ChiUtils.renderColoredPinyin(sub.pinyin) : "";
        return `
          <div class="lesson-phrase-row ${isActive ? "active-phrase" : ""} ${isDone ? "done-phrase" : ""}" data-jump="${i}">
            <div class="lesson-phrase-main">
              <div class="lesson-phrase-zh">
                <span class="lesson-phrase-hanzi">${window.escapeHtml(sub.text)}</span>
                <span class="lesson-phrase-py">${pyHtml}</span>
              </div>
              ${sub.translation_pt ? `<div class="lesson-phrase-pt">${window.escapeHtml(sub.translation_pt)}</div>` : ""}
            </div>
            <div class="lesson-phrase-actions">
              <button type="button" class="btn-transport" data-phrase-speak="${i}" title="Ouvir devagar">🔊</button>
              <button type="button" class="btn-outline-sm" data-phrase-save="${i}" title="Salvar no Vocabulário">+ Salvar</button>
            </div>
          </div>
        `;
      })
      .join("");

    listEl.querySelectorAll(".lesson-phrase-row").forEach((row) => {
      row.addEventListener("click", (e) => {
        if (e.target.closest("[data-phrase-speak]") || e.target.closest("[data-phrase-save]")) return;
        jumpToLine(Number(row.dataset.jump));
      });
    });

    listEl.querySelectorAll("[data-phrase-speak]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const sub = subtitles[Number(btn.dataset.phraseSpeak)];
        if (sub && window.speakZhText) window.speakZhText(sub.text, 0.65);
      });
    });

    listEl.querySelectorAll("[data-phrase-save]").forEach((btn) => {
      btn.addEventListener("click", async (e) => {
        e.stopPropagation();
        const sub = subtitles[Number(btn.dataset.phraseSave)];
        if (!sub) return;
        try {
          await window.apiFetch("/api/wordbook", {
            method: "POST",
            body: JSON.stringify({
              word: sub.text,
              pinyin: sub.pinyin || "",
              translation: sub.translation_pt || "",
              video_id: video?.id,
            }),
          });
          btn.textContent = "✓ Salvo";
          window.showToast(`"${sub.text}" salvo no Vocabulário!`);
        } catch (err) {
          window.showToast("Erro: " + err.message);
        }
      });
    });
  }

  /* ---------------- Answer & Translation Aids ---------------- */
  function setAnswerHeld(held) {
    answerHeld = held;
    document.getElementById("btn-hold-answer").classList.toggle("active", held);
    if (held && (mode === "common" || mode === "every")) {
      tokens.forEach((t) => {
        if (t.isBlank && !t.done) {
          t.missed = true;
          recordMissedToken(t);
        }
      });
    }
    if (mode === "arrange") {
      const expectedTi = arrangeExpectedOrder[arrangePos];
      document.querySelectorAll(".arrange-pill").forEach((p) => {
        p.classList.toggle("hint-highlight", held && Number(p.dataset.ti) === expectedTi);
      });
    } else if (mode === "dictation") {
      const sub = subtitles[currentIdx];
      const msg = document.getElementById("dictation-translation");
      if (held && sub) {
        msg.textContent = `Resposta: ${sub.text}  (${sub.pinyin || ""})`;
        msg.classList.remove("hidden");
      } else if (!translationHeld) {
        msg.classList.add("hidden");
      }
    } else {
      renderTypingArea();
    }
  }

  async function setTranslationHeld(held) {
    translationHeld = held;
    document.getElementById("btn-hold-translate").classList.toggle("active", held);
    const box = mode === "dictation"
      ? document.getElementById("dictation-translation")
      : document.getElementById("strip-translation");

    if (!held) {
      box.classList.add("hidden");
      return;
    }

    const sub = subtitles[currentIdx];
    if (!sub) return;
    box.classList.remove("hidden");

    if (sub.translation_pt) {
      box.textContent = sub.translation_pt;
      return;
    }

    box.textContent = "Traduzindo...";
    try {
      const res = await window.apiFetch("/api/translate", {
        method: "POST",
        body: JSON.stringify({ text: sub.text, target_lang: "pt", subtitle_id: sub.id }),
      });
      sub.translation_pt = res.translation || "(Sem tradução)";
      if (translationHeld) box.textContent = sub.translation_pt;
    } catch (_) {
      box.textContent = "Não foi possível traduzir agora.";
    }
  }

  /* ---------------- Mode, Chinese Toggles & Speed Controls ---------------- */
  function syncModeUI() {
    document.querySelectorAll("#mode-pills .mode-pill").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.mode === mode);
    });
    document.getElementById("btn-skip-space").classList.toggle("active", skipSpace);
    document.getElementById("hint-skip-space").classList.toggle("hidden", !skipSpace);
    document.getElementById("btn-listen-through").classList.toggle("active", listenThrough);
  }

  function syncChiTogglesUI() {
    const { showHanzi, showPinyin, toneColors, requireTones } = window.AppState;
    const btnHz = document.getElementById("btn-toggle-hanzi");
    const btnPy = document.getElementById("btn-toggle-pinyin");
    const btnTc = document.getElementById("btn-toggle-tone-colors");
    const btnRt = document.getElementById("btn-toggle-require-tones");

    if (btnHz) {
      btnHz.textContent = `汉 Hanzi: ${showHanzi ? "ON" : "OFF"}`;
      btnHz.classList.toggle("active", showHanzi);
    }
    if (btnPy) {
      btnPy.textContent = `Pīn Pinyin: ${showPinyin ? "ON" : "OFF"}`;
      btnPy.classList.toggle("active", showPinyin);
    }
    if (btnTc) {
      btnTc.textContent = `🎨 Tons coloridos: ${toneColors ? "ON" : "OFF"}`;
      btnTc.classList.toggle("active", toneColors);
    }
    if (btnRt) {
      btnRt.textContent = `1–4 Exigir nº do tom: ${requireTones ? "ON" : "OFF"}`;
      btnRt.classList.toggle("blossom-active", requireTones);
    }

    document.body.classList.toggle("no-tone-colors", !toneColors);
  }

  function setSpeed(rate) {
    playbackRate = rate;
    document.getElementById("btn-speed").textContent = `${rate}x`;
    document.querySelectorAll("#speed-popover button").forEach((b) => {
      b.classList.toggle("active", Number(b.dataset.speed) === rate);
    });
    if (video?.source_type === "youtube" && ytPlayer && typeof ytPlayer.setPlaybackRate === "function") {
      ytPlayer.setPlaybackRate(rate);
    } else if (video?.source_type === "local") {
      document.getElementById("local-video-el").playbackRate = rate;
    }
  }

  /* ---------------- Summary Modal ---------------- */
  function openSummaryModal() {
    const modal = document.getElementById("modal-summary");
    const total = subtitles.length;
    const perfectCount = Object.values(progressMap).filter((p) => p.mistakes === 0).length;
    document.getElementById("summary-stats-line").textContent =
      `Você concluiu ${Object.keys(progressMap).length} de ${total} frases (${perfectCount} perfeitas!) em "${video.title}"`;

    const sqEl = document.getElementById("summary-squares");
    sqEl.innerHTML = subtitles
      .map((s) => {
        const p = progressMap[s.idx];
        const cls = !p ? "missed" : p.mistakes === 0 ? "perfect" : p.mistakes <= 2 ? "ok" : "missed";
        return `<span class="result-sq ${cls}" title="#${s.idx + 1}: ${p ? p.mistakes + " erro(s)" : "pendente"}"></span>`;
      })
      .join("");

    const words = [...sessionMissedWords.values()].slice(0, 20);
    const section = document.getElementById("summary-missed-section");
    const listEl = document.getElementById("summary-words-list");

    if (!words.length) {
      section.classList.add("hidden");
    } else {
      section.classList.remove("hidden");
      listEl.innerHTML = words
        .map(
          (w) =>
            `<label class="summary-word-chip"><input type="checkbox" value="${window.escapeHtml(w.word)}" data-py="${window.escapeHtml(w.pinyin)}" checked /> ${window.escapeHtml(w.word)}${w.pinyin ? " · " + window.escapeHtml(w.pinyin) : ""}</label>`
        )
        .join("");
    }
    modal.classList.remove("hidden");
  }

  /* ---------------- Subtitle Editor Modal (Hanzi + Pinyin) ---------------- */
  function openSubtitleEditor() {
    if (!video) return;
    const list = document.getElementById("sub-editor-list");
    list.innerHTML = "";
    const addRow = (s = { start_ms: 0, end_ms: 3000, text: "", pinyin: "", translation_pt: "" }) => {
      const row = document.createElement("div");
      row.className = "sub-editor-row chi-editor-row";
      row.innerHTML = `
        <input type="number" class="ed-start" value="${(s.start_ms / 1000).toFixed(1)}" step="0.5" title="Início (s)" />
        <input type="number" class="ed-end" value="${(s.end_ms / 1000).toFixed(1)}" step="0.5" title="Fim (s)" />
        <input type="text" class="ed-text" value="${window.escapeHtml(s.text)}" placeholder="Hanzi (ex: 你好！)" />
        <input type="text" class="ed-pinyin" value="${window.escapeHtml(s.pinyin || "")}" placeholder="Pinyin (opcional — gera automático)" />
        <button type="button" class="btn-transport ed-del" title="Remover">×</button>
      `;
      row.querySelector(".ed-del").addEventListener("click", () => row.remove());
      list.appendChild(row);
    };
    subtitles.forEach(addRow);
    document.getElementById("btn-sub-add-row").onclick = () => addRow();
    document.getElementById("modal-sub-editor").classList.remove("hidden");
  }

  async function saveSubtitleEditor() {
    const rows = document.querySelectorAll("#sub-editor-list .sub-editor-row");
    const updated = [];
    rows.forEach((r, idx) => {
      const text = r.querySelector(".ed-text").value.trim();
      if (!text) return;
      const pinyin = r.querySelector(".ed-pinyin").value.trim();
      const start_ms = Math.round(parseFloat(r.querySelector(".ed-start").value || "0") * 1000);
      const end_ms = Math.round(parseFloat(r.querySelector(".ed-end").value || "3") * 1000);
      updated.push({ idx, start_ms, end_ms: Math.max(end_ms, start_ms + 800), text, pinyin });
    });
    try {
      await window.apiFetch(`/api/videos/${encodeURIComponent(video.id)}/subtitles`, {
        method: "POST",
        body: JSON.stringify({ subtitles: updated }),
      });
      document.getElementById("modal-sub-editor").classList.add("hidden");
      window.showToast("Legendas atualizadas!");
      openVideo(video.id);
    } catch (err) {
      window.showToast("Erro: " + err.message);
    }
  }

  /* ---------------- Event Listeners ---------------- */
  function bindEvents() {
    const refocusTyping = () => {
      if (mode !== "dictation") document.getElementById("typing-area")?.focus();
    };
    document.getElementById("yt-click-shield").addEventListener("click", () => { togglePlay(); refocusTyping(); });
    document.getElementById("btn-play-pause").addEventListener("click", () => { togglePlay(); refocusTyping(); });
    document.getElementById("btn-prev-line").addEventListener("click", () => { goPrevLine(); refocusTyping(); });
    document.getElementById("btn-next-line").addEventListener("click", () => { goNextLine(); refocusTyping(); });
    document.getElementById("btn-replay-line").addEventListener("click", () => { seekToCurrentLine(true); refocusTyping(); });
    document.getElementById("btn-back-5s").addEventListener("click", () => { seekToSec(getCurrentTimeSec() - 5); refocusTyping(); });
    document.getElementById("btn-fwd-5s").addEventListener("click", () => { seekToSec(getCurrentTimeSec() + 5); refocusTyping(); });

    document.getElementById("scrubber").addEventListener("input", (e) => seekToSec(parseFloat(e.target.value)));

    document.getElementById("volume-slider").addEventListener("input", (e) => {
      const vol = Number(e.target.value);
      if (video?.source_type === "youtube" && ytPlayer && typeof ytPlayer.setVolume === "function") {
        ytPlayer.setVolume(vol);
      } else if (video?.source_type === "local") {
        document.getElementById("local-video-el").volume = vol / 100;
      }
    });

    document.getElementById("btn-mute").addEventListener("click", () => {
      const btn = document.getElementById("btn-mute");
      if (video?.source_type === "youtube" && ytPlayer && typeof ytPlayer.isMuted === "function") {
        if (ytPlayer.isMuted()) { ytPlayer.unMute(); btn.textContent = "🔊"; }
        else { ytPlayer.mute(); btn.textContent = "🔇"; }
      } else if (video?.source_type === "local") {
        const el = document.getElementById("local-video-el");
        el.muted = !el.muted;
        btn.textContent = el.muted ? "🔇" : "🔊";
      }
    });

    // Chinese Display & Tone Toggles
    document.getElementById("btn-toggle-hanzi").addEventListener("click", () => {
      window.AppState.showHanzi = !window.AppState.showHanzi;
      localStorage.setItem("typechi_show_hanzi", String(window.AppState.showHanzi));
      syncChiTogglesUI();
      if (mode === "arrange") setupArrangePills();
      renderTypingArea();
      refocusTyping();
    });
    document.getElementById("btn-toggle-pinyin").addEventListener("click", () => {
      window.AppState.showPinyin = !window.AppState.showPinyin;
      localStorage.setItem("typechi_show_pinyin", String(window.AppState.showPinyin));
      syncChiTogglesUI();
      if (mode === "arrange") setupArrangePills();
      renderTypingArea();
      refocusTyping();
    });
    document.getElementById("btn-toggle-tone-colors").addEventListener("click", () => {
      window.AppState.toneColors = !window.AppState.toneColors;
      localStorage.setItem("typechi_tone_colors", String(window.AppState.toneColors));
      syncChiTogglesUI();
      refocusTyping();
    });
    document.getElementById("btn-toggle-require-tones").addEventListener("click", () => {
      window.AppState.requireTones = !window.AppState.requireTones;
      localStorage.setItem("typechi_require_tones", String(window.AppState.requireTones));
      syncChiTogglesUI();
      if (subtitles[currentIdx]) loadCurrentLine(false);
      window.showToast(
        window.AppState.requireTones
          ? "Modo Tons ligado: digite o número do tom (1–4) após cada sílaba (ex: ni3 hao3)"
          : "Modo Tons desligado: digite Pinyin livre sem números (ex: ni hao)"
      );
      refocusTyping();
    });

    // Hold or toggle Answer / Translation buttons
    const ansBtn = document.getElementById("btn-hold-answer");
    ansBtn.addEventListener("mousedown", () => setAnswerHeld(true));
    ansBtn.addEventListener("mouseup", () => setAnswerHeld(false));
    ansBtn.addEventListener("mouseleave", () => setAnswerHeld(false));
    ansBtn.addEventListener("touchstart", (e) => { e.preventDefault(); setAnswerHeld(!answerHeld); });

    const trBtn = document.getElementById("btn-hold-translate");
    trBtn.addEventListener("mousedown", () => setTranslationHeld(true));
    trBtn.addEventListener("mouseup", () => setTranslationHeld(false));
    trBtn.addEventListener("mouseleave", () => setTranslationHeld(false));
    trBtn.addEventListener("touchstart", (e) => { e.preventDefault(); setTranslationHeld(!translationHeld); });

    // Speed popover
    const speedBtn = document.getElementById("btn-speed");
    const speedPop = document.getElementById("speed-popover");
    speedBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      speedPop.classList.toggle("hidden");
    });
    speedPop.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-speed]");
      if (!b) return;
      setSpeed(Number(b.dataset.speed));
      speedPop.classList.add("hidden");
    });
    document.addEventListener("click", () => speedPop.classList.add("hidden"));

    document.getElementById("btn-fullscreen").addEventListener("click", () => {
      const stage = document.getElementById("video-stage-card");
      if (!document.fullscreenElement) stage.requestFullscreen?.();
      else document.exitFullscreen?.();
    });

    document.getElementById("btn-loop-toggle").addEventListener("click", (e) => {
      loopEnabled = !loopEnabled;
      e.currentTarget.classList.toggle("active", loopEnabled);
    });

    document.getElementById("btn-listen-through").addEventListener("click", () => {
      listenThrough = !listenThrough;
      syncModeUI();
      loadCurrentLine(listenThrough);
    });
    document.getElementById("btn-stop-listen-through").addEventListener("click", () => {
      listenThrough = false;
      syncModeUI();
      loadCurrentLine(true);
    });

    document.getElementById("mode-pills").addEventListener("click", (e) => {
      const pill = e.target.closest(".mode-pill");
      if (!pill) return;
      mode = pill.dataset.mode;
      if (mode === "common") setSpeed(0.75);
      else if (playbackRate === 0.75 && mode !== "common") setSpeed(1);
      syncModeUI();
      loadCurrentLine(false);
    });

    document.getElementById("btn-skip-space").addEventListener("click", () => {
      skipSpace = !skipSpace;
      syncModeUI();
    });

    document.getElementById("btn-close-hints").addEventListener("click", () => {
      hintsDismissed = true;
      document.getElementById("shortcut-hint-bar").classList.add("hidden");
    });
    document.getElementById("btn-stuck-show-answer")?.addEventListener("click", (e) => {
      stuckAnswerShown = !stuckAnswerShown;
      e.currentTarget.classList.toggle("active", stuckAnswerShown);
      setAnswerHeld(stuckAnswerShown);
      refocusTyping();
    });
    document.getElementById("btn-close-stuck")?.addEventListener("click", () => {
      stuckDismissed = true;
      document.getElementById("stuck-helper-bar")?.classList.add("hidden");
      if (!hintsDismissed) {
        document.getElementById("shortcut-hint-bar")?.classList.remove("hidden");
      }
      refocusTyping();
    });

    document.getElementById("btn-say-it")?.addEventListener("click", () => triggerSayIt(null));
    document.getElementById("btn-dictation-mic")?.addEventListener("click", () =>
      triggerSayIt(document.getElementById("dictation-input"))
    );
    document.getElementById("btn-dictation-check")?.addEventListener("click", submitDictationCheck);
    document.getElementById("btn-shadow-record")?.addEventListener("click", startShadowingFlow);
    document.getElementById("btn-shadow-listen-only")?.addEventListener("click", () => {
      playCurrentLine();
    });
    document.getElementById("btn-shadow-slow")?.addEventListener("click", () => {
      const sub = subtitles[currentIdx];
      if (!sub) return;
      if (video.source_type === "tts") {
        const prevRate = playbackRate;
        playbackRate = 0.55;
        speakTTSLine(sub.text, () => { playbackRate = prevRate; });
      } else {
        setSpeed(0.5);
        seekToCurrentLine(true);
      }
    });
    document.getElementById("btn-shadow-next")?.addEventListener("click", async () => {
      const sub = subtitles[currentIdx];
      if (sub) {
        await recordProgress(sub.idx, 0, tokens.filter((t) => !t.isPunct).length || 1);
      }
      goNextLine();
    });
    document.getElementById("chk-shadow-trans")?.addEventListener("change", updateShadowTranslation);
    document.getElementById("btn-shadow-play-mine")?.addEventListener("click", () => {
      if (lastRecordingUrl) new Audio(lastRecordingUrl).play().catch(() => {});
    });
    document.getElementById("chk-shadow-hide")?.addEventListener("change", () => {
      if (mode === "shadowing") renderTypingArea();
    });

    document.getElementById("btn-open-full-notebook")?.addEventListener("click", () => {
      if (video) window.navigateTo("notebook", video.id);
    });

    document.getElementById("btn-lesson-exercises")?.addEventListener("click", () => {
      if (video && subtitles.length) {
        window.QuizzesStats?.startLessonExercises(video, subtitles);
      }
    });

    document.getElementById("btn-edit-subtitles").addEventListener("click", openSubtitleEditor);
    document.getElementById("btn-close-sub-editor").addEventListener("click", () => {
      document.getElementById("modal-sub-editor").classList.add("hidden");
    });
    document.getElementById("btn-sub-save").addEventListener("click", saveSubtitleEditor);

    // Summary modal
    document.getElementById("btn-close-summary").addEventListener("click", () => {
      document.getElementById("modal-summary").classList.add("hidden");
    });
    document.getElementById("btn-summary-done").addEventListener("click", () => {
      document.getElementById("modal-summary").classList.add("hidden");
      window.navigateTo("explore");
    });
    document.getElementById("btn-summary-retry-missed")?.addEventListener("click", () => {
      const missed = subtitles.filter((s) => !progressMap[s.idx] || progressMap[s.idx].mistakes > 0).map((s) => s.idx);
      document.getElementById("modal-summary").classList.add("hidden");
      if (!missed.length) {
        window.showToast("Você acertou todas sem erros! 太棒了！");
        return;
      }
      redoFilterIndices = missed;
      currentIdx = missed[0];
      loadCurrentLine(true);
    });
    document.getElementById("btn-summary-share")?.addEventListener("click", () => {
      const emojis = subtitles
        .map((s) => {
          const p = progressMap[s.idx];
          if (!p) return "⬜";
          return p.mistakes === 0 ? "🟩" : p.mistakes <= 2 ? "🟨" : "🟥";
        })
        .join("");
      const text = `Kouyu · ${video.title}\n${emojis}`;
      navigator.clipboard?.writeText(text).then(() => window.showToast("Resultado copiado!")).catch(() => {});
    });
    document.getElementById("btn-summary-restart").addEventListener("click", () => {
      document.getElementById("modal-summary").classList.add("hidden");
      redoFilterIndices = null;
      currentIdx = 0;
      loadCurrentLine(true);
    });
    document.getElementById("btn-summary-save-words").addEventListener("click", async () => {
      const checked = [...document.querySelectorAll("#summary-words-list input:checked")];
      for (const inp of checked) {
        await window.apiFetch("/api/wordbook", {
          method: "POST",
          body: JSON.stringify({ word: inp.value, pinyin: inp.dataset.py || "", video_id: video?.id }),
        }).catch(() => {});
      }
      window.showToast(`${checked.length} palavra(s) salvas no Vocabulário!`);
      document.getElementById("modal-summary").classList.add("hidden");
    });

    // Global Keyboard Shortcuts
    window.addEventListener("keydown", (e) => {
      if (window.AppState.route !== "study") return;
      if (!document.getElementById("modal-upload").classList.contains("hidden")) return;
      if (!document.getElementById("modal-sub-editor").classList.contains("hidden")) return;

      const inTextInput =
        document.activeElement &&
        (document.activeElement.tagName === "INPUT" || document.activeElement.tagName === "TEXTAREA");

      if (e.key === "Escape") {
        e.preventDefault();
        togglePlay();
        return;
      }

      if (e.key === "Tab") {
        e.preventDefault();
        if (!answerHeld) setAnswerHeld(true);
        return;
      }

      if (e.key === "Enter") {
        if (mode === "dictation") {
          e.preventDefault();
          submitDictationCheck();
          return;
        }
        if (!inTextInput) {
          e.preventDefault();
          if (!translationHeld) setTranslationHeld(true);
          return;
        }
      }

      if (inTextInput) return;

      if (e.key === "ArrowLeft") {
        e.preventDefault();
        goPrevLine();
        return;
      }
      if (e.key === "ArrowRight") {
        e.preventDefault();
        goNextLine();
        return;
      }

      if (!e.ctrlKey && !e.metaKey && !e.altKey) {
        if (e.key === "Backspace") {
          e.preventDefault();
          handleTypingKey("Backspace");
        } else if (e.key.length === 1) {
          if (e.key === " ") e.preventDefault();
          handleTypingKey(e.key);
        }
      }
    });

    window.addEventListener("keyup", (e) => {
      if (window.AppState.route !== "study") return;
      if (e.key === "Tab") {
        setAnswerHeld(false);
      } else if (e.key === "Enter" && mode !== "dictation") {
        setTranslationHeld(false);
      }
    });

    syncChiTogglesUI();
  }

  document.addEventListener("DOMContentLoaded", bindEvents);

  return {
    openVideo,
    pause,
    jumpToLine,
    getCurrentVideo: () => video,
  };
})();

window.StudyPlayer = StudyPlayer;
