/* =========================================================
   TypeChi — Printable A4 Flashcards PDF Studio
   ========================================================= */

const FlashcardPDF = (() => {
  let vocabCache = [];
  let srsCache = [];

  async function initStudio() {
    if (!vocabCache.length) {
      try {
        const data = await window.apiFetch("/api/hsk1/data");
        vocabCache = data.vocab || [];
      } catch (_) {}
    }
    try {
      const wRes = await window.apiFetch("/api/wordbook");
      srsCache = (wRes.words || []).map((w) => ({
        hz: w.word,
        py: w.pinyin || "",
        pt: w.translation || "",
        cat: "Meu SRS",
      }));
    } catch (_) {}

    const catSel = document.getElementById("pdf-cat-select");
    if (catSel && !catSel.options.length && vocabCache.length) {
      const cats = [...new Set(vocabCache.map((w) => w.cat))];
      catSel.innerHTML = cats
        .map((c) => {
          const n = vocabCache.filter((w) => w.cat === c).length;
          return `<option value="${window.escapeHtml(c)}">${window.escapeHtml(c)} (${n} palavras)</option>`;
        })
        .join("");
    }
    updatePreviewAndCount();
  }

  function getSelectedCards() {
    const src = document.getElementById("pdf-source-select")?.value || "hsk1-cat";
    if (src === "hsk1-all") return vocabCache;
    if (src === "srs") return srsCache;
    if (src === "custom") {
      const raw = (document.getElementById("pdf-custom-input")?.value || "").trim();
      return raw
        .split(/\r?\n/)
        .map((ln) => ln.trim())
        .filter(Boolean)
        .map((ln) => {
          const p = ln.split("|").map((s) => s.trim());
          return { hz: p[0] || "", py: p[1] || "", pt: p[2] || "", cat: "Personalizado" };
        })
        .filter((x) => x.hz);
    }
    const cat = document.getElementById("pdf-cat-select")?.value;
    return vocabCache.filter((w) => w.cat === cat);
  }

  function getConfig() {
    return {
      faHz: document.getElementById("pdf-fa-hz")?.checked ?? true,
      faPy: document.getElementById("pdf-fa-py")?.checked ?? false,
      faPt: document.getElementById("pdf-fa-pt")?.checked ?? false,
      fbHz: document.getElementById("pdf-fb-hz")?.checked ?? false,
      fbPy: document.getElementById("pdf-fb-py")?.checked ?? true,
      fbPt: document.getElementById("pdf-fb-pt")?.checked ?? true,
      colorHz: document.getElementById("pdf-color-hz")?.value || "#1a1a2e",
      colorPy: document.getElementById("pdf-color-py")?.value || "#9e3324",
      hzSize: Number(document.getElementById("pdf-hz-size")?.value || 44),
      toneColors: document.getElementById("pdf-opt-tone-colors")?.checked ?? true,
      showBadge: document.getElementById("pdf-opt-badge")?.checked ?? true,
      cutLines: document.getElementById("pdf-opt-cutlines")?.checked ?? true,
      layoutMode: document.getElementById("pdf-layout-mode")?.value || "fold",
    };
  }

  function renderPinyinForPrint(py, cfg) {
    if (!py) return "";
    if (!cfg.toneColors) {
      return `<span style="color:${cfg.colorPy}">${window.escapeHtml(py)}</span>`;
    }
    const toneHex = { 1: "#b93326", 2: "#2d7a4f", 3: "#2d5f9a", 4: "#7b4299", 5: "#6e685f" };
    return py
      .split(/\s+/)
      .filter(Boolean)
      .map((s) => {
        const t = window.ChiUtils.getToneNumber(s);
        return `<span style="color:${toneHex[t] || cfg.colorPy}">${window.escapeHtml(s)}</span>`;
      })
      .join(" ");
  }

  function buildFaceHtml(card, isFront, cfg, previewScale = 1) {
    const showHz = isFront ? cfg.faHz : cfg.fbHz;
    const showPy = isFront ? cfg.faPy : cfg.fbPy;
    const showPt = isFront ? cfg.faPt : cfg.fbPt;
    const parts = [];
    if (showHz) {
      const sz = Math.round(cfg.hzSize * previewScale);
      parts.push(`<div style="font-family:'Noto Sans SC','Microsoft YaHei',sans-serif;font-size:${sz}px;font-weight:700;color:${cfg.colorHz};line-height:1.15">${window.escapeHtml(card.hz)}</div>`);
    }
    if (showPt) {
      const sz = Math.round(16 * previewScale);
      parts.push(`<div style="font-family:Georgia,serif;font-size:${sz}px;font-weight:700;color:#1a1a2e;margin-top:4px">${window.escapeHtml(card.pt)}</div>`);
    }
    if (showPy) {
      const sz = Math.round(15 * previewScale);
      parts.push(`<div style="font-family:'JetBrains Mono',Consolas,monospace;font-size:${sz}px;font-weight:600;margin-top:3px">${renderPinyinForPrint(card.py, cfg)}</div>`);
    }
    if (cfg.showBadge) {
      parts.push(`<div style="font-family:monospace;font-size:${Math.round(10 * previewScale)}px;letter-spacing:0.14em;color:#8b857a;margin-top:6px">HSK 1</div>`);
    }
    return parts.join("") || `<span style="color:#aaa;font-size:12px">(vazio)</span>`;
  }

  function updatePreviewAndCount() {
    const cards = getSelectedCards();
    const cfg = getConfig();
    const sample = cards[0] || { hz: "学", py: "xué", pt: "estudar" };

    const frontBody = document.getElementById("pdf-preview-front-body");
    const backBody = document.getElementById("pdf-preview-back-body");
    if (frontBody) frontBody.innerHTML = buildFaceHtml(sample, true, cfg, 0.72);
    if (backBody) backBody.innerHTML = buildFaceHtml(sample, false, cfg, 0.72);

    const cntEl = document.getElementById("pdf-card-count-note");
    if (cntEl) cntEl.textContent = `${cards.length} ${cards.length === 1 ? "cartão selecionado" : "cartões selecionados"} para o PDF A4`;
  }

  function openPrintablePDF() {
    const cards = getSelectedCards();
    if (!cards.length) {
      window.showToast("Selecione ou digite pelo menos 1 palavra para gerar o PDF!");
      return;
    }
    const cfg = getConfig();
    const borderCss = cfg.cutLines ? "1.5px dashed #b8b2a5" : "1px solid #ddd8cc";

    let pagesHtml = "";
    if (cfg.layoutMode === "fold") {
      // 4 foldable front+back strips per A4 page (easy to print, cut, and fold in half!)
      for (let i = 0; i < cards.length; i += 4) {
        const chunk = cards.slice(i, i + 4);
        pagesHtml += `
          <div class="a4-page fold-page">
            ${chunk
              .map(
                (c) => `
              <div class="fold-strip">
                <div class="fc-cell">${buildFaceHtml(c, true, cfg, 1)}</div>
                <div class="fc-cell fc-back">${buildFaceHtml(c, false, cfg, 1)}</div>
              </div>
            `
              )
              .join("")}
          </div>
        `;
      }
    } else {
      // Duplex: 8 cards per A4 page (Front page, then mirrored Back page)
      for (let i = 0; i < cards.length; i += 8) {
        const chunk = cards.slice(i, i + 8);
        while (chunk.length < 8) chunk.push(null);
        // Mirror each row of 2 columns on the back page for duplex alignment
        const mirrored = [];
        for (let r = 0; r < 8; r += 2) {
          mirrored.push(chunk[r + 1], chunk[r]);
        }
        pagesHtml += `
          <div class="a4-page duplex-page">
            ${chunk.map((c) => `<div class="fc-cell">${c ? buildFaceHtml(c, true, cfg, 1) : ""}</div>`).join("")}
          </div>
          <div class="a4-page duplex-page">
            ${mirrored.map((c) => `<div class="fc-cell">${c ? buildFaceHtml(c, false, cfg, 1) : ""}</div>`).join("")}
          </div>
        `;
      }
    }

    const win = window.open("", "_blank");
    if (!win) {
      window.showToast("Permita pop-ups para abrir a folha A4 de impressão!");
      return;
    }
    win.document.write(`<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>TypeChi — Flashcards HSK 1 (${cards.length} cartões)</title>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600&family=Noto+Sans+SC:wght@600;700&display=swap" rel="stylesheet" />
  <style>
    @page { size: A4 portrait; margin: 10mm; }
    * { box-sizing: border-box; }
    body { margin: 0; background: #f5f0e8; font-family: Georgia, serif; color: #1a1a2e; }
    .print-bar { padding: 12px 20px; background: #1a1a2e; color: #f5f0e8; display: flex; justify-content: space-between; align-items: center; font-family: sans-serif; font-size: 14px; }
    .print-bar button { background: #9e3324; color: #fff; border: none; border-radius: 999px; padding: 8px 18px; font-weight: 700; cursor: pointer; }
    .a4-page { width: 190mm; min-height: 272mm; margin: 12px auto; background: #fffdf8; padding: 4mm; page-break-after: always; }
    .fold-page { display: flex; flex-direction: column; gap: 4mm; }
    .fold-strip { display: grid; grid-template-columns: 1fr 1fr; height: 63mm; border: ${borderCss}; }
    .fold-strip .fc-back { border-left: 1px dotted #9e3324; }
    .duplex-page { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 64mm); gap: 3mm; }
    .duplex-page .fc-cell { border: ${borderCss}; }
    .fc-cell { display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 10px; }
    @media print {
      body { background: #fff; }
      .print-bar { display: none !important; }
      .a4-page { margin: 0; width: 100%; min-height: 270mm; box-shadow: none; }
    }
  </style>
</head>
<body>
  <div class="print-bar">
    <span><strong>TypeChi · Flashcards HSK 1</strong> (${cards.length} cartões prontos para imprimir ou salvar como PDF)</span>
    <button onclick="window.print()">🖨 Imprimir / Salvar PDF</button>
  </div>
  ${pagesHtml}
</body>
</html>`);
    win.document.close();
  }

  document.addEventListener("DOMContentLoaded", () => {
    const tabHsk1 = document.getElementById("btn-wb-tab-hsk1");
    const tabMine = document.getElementById("btn-wb-tab-mine");
    const tabPdf = document.getElementById("btn-wb-tab-pdf");
    const panelHsk1 = document.getElementById("wb-panel-hsk1");
    const panelMine = document.getElementById("wb-panel-mine");
    const panelPdf = document.getElementById("wb-panel-pdf");

    tabPdf?.addEventListener("click", () => {
      tabHsk1?.classList.remove("active-subtab");
      tabMine?.classList.remove("active-subtab");
      tabPdf.classList.add("active-subtab");
      panelHsk1?.classList.add("hidden");
      panelMine?.classList.add("hidden");
      panelPdf?.classList.remove("hidden");
      initStudio();
    });

    const hidePdfOnOther = () => {
      tabPdf?.classList.remove("active-subtab");
      panelPdf?.classList.add("hidden");
    };
    tabHsk1?.addEventListener("click", hidePdfOnOther);
    tabMine?.addEventListener("click", hidePdfOnOther);

    document.getElementById("pdf-source-select")?.addEventListener("change", (e) => {
      const val = e.target.value;
      document.getElementById("pdf-cat-wrap")?.classList.toggle("hidden", val !== "hsk1-cat");
      document.getElementById("pdf-custom-wrap")?.classList.toggle("hidden", val !== "custom");
      updatePreviewAndCount();
    });

    [
      "pdf-cat-select", "pdf-custom-input",
      "pdf-fa-hz", "pdf-fa-py", "pdf-fa-pt",
      "pdf-fb-hz", "pdf-fb-py", "pdf-fb-pt",
      "pdf-color-hz", "pdf-color-py", "pdf-hz-size",
      "pdf-opt-tone-colors", "pdf-opt-badge", "pdf-opt-cutlines", "pdf-layout-mode",
    ].forEach((id) => {
      const el = document.getElementById(id);
      if (!el) return;
      el.addEventListener("input", updatePreviewAndCount);
      el.addEventListener("change", updatePreviewAndCount);
    });

    document.getElementById("btn-generate-pdf")?.addEventListener("click", openPrintablePDF);
  });

  return { initStudio };
})();
window.FlashcardPDF = FlashcardPDF;
