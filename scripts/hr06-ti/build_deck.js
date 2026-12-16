// Build the OmniGrid Talent Intelligence topic deck (sla-ppt rules). Usage: node build_deck.js deck.json out.pptx assets_dir
const fs = require("fs");
const path = require("path");
const PptxGenJS = require(process.env.PPTX_MODULE || "pptxgenjs");
const [,, jsonPath, outPath, assets] = process.argv;
const D = JSON.parse(fs.readFileSync(jsonPath, "utf8"));
const W = 10, H = 5.625, FONT = "Calibri";
const C = { dk: "0B0B0B", dk2: "14290F", lime: "A8E05A", green: "4F9A1E", muted: "2B5A14", card: "F7F8F5", navy: "0B1F36", pale: "EAF6D6", white: "FFFFFF", ink: "1F2A1A" };
const warns = [];

// Title Case: every word starts with a capital; acronyms and mixed-case names stay as written
function tc(s) {
  return String(s).split(" ").map(tok => tok.split("-").map(p => {
    const m = p.match(/[A-Za-z]/); if (!m) return p;
    const i = m.index; const rest = p.slice(i + 1);
    if (/[A-Z]/.test(rest)) return p;              // OKRs, SAP, ELIM5, AI, A1
    return p.slice(0, i) + p[i].toUpperCase() + rest;
  }).join("-")).join(" ");
}
const lines = (txt, wIn, size) => { const cpl = Math.max(8, wIn * 72 / (size * 0.5)); return String(txt).split("\n").reduce((n, p) => n + Math.max(1, Math.ceil(p.length / cpl)), 0); };
const need = (txt, wIn, size) => lines(txt, wIn, size) * size * 1.22 / 72;
function fit(txt, wIn, hIn, sizes, tag) {
  for (const s of sizes) if (need(txt, wIn, s) <= hIn) return s;
  warns.push(`overflow risk: ${tag}: ${String(txt).slice(0, 50)}`); return sizes[sizes.length - 1];
}

const pptx = new PptxGenJS();
pptx.layout = "LAYOUT_16x9";
pptx.title = D.title; pptx.author = "SuccessLabs Academy"; pptx.company = "SuccessLabs Academy";
pptx.theme = { headFontFace: FONT, bodyFontFace: FONT };
const bg = n => path.join(assets, n), logo = path.join(assets, "sla-logo-512.png");
const footer = { text: { text: D.footer, options: { x: 0.5, y: 5.17, w: 8.6, h: 0.42, fontFace: FONT, fontSize: 10, color: "DDF3B8", valign: "top", margin: 0 } } };
pptx.defineSlideMaster({ title: "CONTENT", background: { path: bg("bg_content.jpg") }, objects: [
  { image: { path: logo, x: 9.2, y: 0.2, w: 0.58, h: 0.58 } }, footer,
  { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.56, w: 8.5, h: 0.6, fontFace: FONT, fontSize: 26, bold: true, color: C.white, align: "left", valign: "top", margin: 0 }, text: "" } }],
  slideNumber: { x: 9.2, y: 5.27, w: 0.5, h: 0.25, fontFace: FONT, fontSize: 10, color: "DDF3B8", align: "right" } });
pptx.defineSlideMaster({ title: "DIVIDER", background: { path: bg("bg_divider.jpg") }, objects: [
  { image: { path: logo, x: 9.2, y: 0.2, w: 0.58, h: 0.58 } }, footer,
  { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 1.0, w: 8.2, h: 1.0, fontFace: FONT, fontSize: 40, bold: true, color: C.white, align: "left", valign: "top", margin: 0 }, text: "" } }],
  slideNumber: { x: 9.2, y: 5.27, w: 0.5, h: 0.25, fontFace: FONT, fontSize: 10, color: "DDF3B8", align: "right" } });
pptx.defineSlideMaster({ title: "COVER", background: { path: bg("bg_cover.jpg") }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.5, w: 8.6, h: 0.9, fontFace: FONT, fontSize: 40, bold: true, color: C.white, align: "left", valign: "top", margin: 0 }, text: "" } }] });

const rr = (s, x, y, w, h, fill, extra = {}) => s.addShape(pptx.ShapeType.roundRect, Object.assign({ x, y, w, h, fill: { color: fill }, line: { color: fill, width: 0 }, rectRadius: 0.08 }, extra));
const pill = (s, text, x, y, h, fill, color, size, bold = true) => { const w = Math.min(8.6, text.length * size * 0.0072 + 0.34); rr(s, x, y, w, h, fill, { rectRadius: h / 2 }); s.addText(text, { x, y, w, h, fontFace: FONT, fontSize: size, bold, color, align: "center", valign: "middle", margin: 0 }); return w; };
const arrow = (s, x, y, w = 0.2, h = 0.26, rot = 90) => s.addShape(pptx.ShapeType.triangle, { x, y, w, h, fill: { color: C.lime }, line: { color: C.lime, width: 0 }, rotate: rot });
const callout = (s, text) => { if (!text) return; const sz = fit(text, 8.4, 0.46, [14, 13], "callout"); rr(s, 0.5, 4.5, 8.9, 0.55, C.lime); s.addText(text, { x: 0.65, y: 4.5, w: 8.6, h: 0.55, fontFace: FONT, fontSize: sz, bold: true, color: C.dk, valign: "middle", margin: 0 }); };
const areaBottom = d => d.callout ? 4.4 : 5.05;
const notes = (s, d) => s.addNotes(d.notes || "");

function header(s, d, size) {
  if (d.chip) pill(s, tc(d.chip), 0.5, 0.25, 0.24, C.dk, C.lime, 10);
  const t = tc(d.title); const sz = size || (t.length > 50 ? 22 : t.length > 42 ? 24 : 26);
  s.addText(t, { placeholder: "title", fontSize: sz });
}

const KINDS = {
  cover(s, d) {
    s.addImage({ path: logo, x: 0.7, y: 0.55, w: 1.7, h: 1.7 });
    s.addText(tc(d.title), { placeholder: "title" });
    s.addText(tc(d.sub), { x: 0.7, y: 3.4, w: 8.4, h: 0.75, fontFace: FONT, fontSize: 18, color: C.white, valign: "top", margin: 0 });
    pill(s, tc(d.line), 0.7, 4.2, 0.3, C.dk, C.lime, 12);
    rr(s, 0.5, 4.78, 9.0, 0.5, C.dk, { rectRadius: 0.25 });
    s.addText(D.footer, { x: 0.7, y: 4.78, w: 8.6, h: 0.5, fontFace: FONT, fontSize: 10, color: C.lime, align: "center", valign: "middle", margin: 0 });
  },
  closing(s, d) {
    s.addImage({ path: logo, x: 3.9, y: 0.6, w: 2.2, h: 2.2 });
    s.addText(tc(d.title), { x: 0.7, y: 2.95, w: 8.6, h: 0.7, fontFace: FONT, fontSize: 36, bold: true, color: C.white, align: "center", margin: 0 });
    s.addText(d.sub, { x: 1.0, y: 3.65, w: 8.0, h: 0.55, fontFace: FONT, fontSize: 16, color: C.white, align: "center", valign: "top", margin: 0 });
    rr(s, 0.5, 4.32, 9.0, 0.38, C.dk, { rectRadius: 0.19 });
    s.addText(d.line, { x: 0.7, y: 4.32, w: 8.6, h: 0.38, fontFace: FONT, fontSize: 10, color: C.lime, align: "center", valign: "middle", margin: 0 });
    rr(s, 0.5, 4.82, 9.0, 0.45, C.dk, { rectRadius: 0.22 });
    s.addText(D.footer, { x: 0.7, y: 4.82, w: 8.6, h: 0.45, fontFace: FONT, fontSize: 10, color: C.lime, align: "center", valign: "middle", margin: 0 });
  },
  divider(s, d) {
    pill(s, tc(d.chip), 0.7, 0.55, 0.3, C.dk, C.lime, 12);
    s.addText(tc(d.title), { placeholder: "title", fontSize: tc(d.title).length > 26 ? 34 : 40 });
    s.addText("You Will Learn", { x: 0.7, y: 2.3, w: 6, h: 0.35, fontFace: FONT, fontSize: 16, bold: true, color: C.lime, margin: 0 });
    d.learn.forEach((t, i) => { const y = 2.75 + i * 0.7; rr(s, 0.7, y, 8.2, 0.58, C.white);
      s.addShape(pptx.ShapeType.ellipse, { x: 0.82, y: y + 0.09, w: 0.4, h: 0.4, fill: { color: C.dk }, line: { color: C.dk, width: 0 } });
      s.addText(String(i + 1), { x: 0.82, y: y + 0.09, w: 0.4, h: 0.4, fontFace: FONT, fontSize: 14, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      s.addText(t, { x: 1.4, y, w: 7.4, h: 0.58, fontFace: FONT, fontSize: 16, color: C.ink, valign: "middle", margin: 0 }); });
  },
  cards(s, d) {
    header(s, d);
    const n = d.cards.length, cols = d.cols || 2, rows = Math.ceil(n / cols), gap = 0.15, top = 1.3, bottom = areaBottom(d);
    const cw = (8.9 - gap * (cols - 1)) / cols, ch = (bottom - top - gap * (rows - 1)) / rows;
    d.cards.forEach((c, i) => {
      const r = Math.floor(i / cols), k = i % cols; const inRow = (r === rows - 1) ? n - r * cols : cols;
      const x = 0.5 + k * (cw + gap), y = top + r * (ch + gap); rr(s, x, y, cw, ch, C.card);
      const h = tc(c[0]); const hs = fit(h, cw - 0.3, 0.5, [16, 14], "card head");
      const ts = fit(c[1], cw - 0.3, ch - 0.2 - need(h, cw - 0.3, hs) - 0.08, [16, 14, 13], "card text");
      s.addText([{ text: h, options: { bold: true, fontSize: hs, color: C.muted, breakLine: true } }, { text: c[1], options: { fontSize: ts, color: C.ink } }],
        { x: x + 0.05, y: y + 0.02, w: cw - 0.1, h: ch - 0.04, fontFace: FONT, valign: "top", margin: 8, paraSpaceAfter: 3 });
    });
    callout(s, d.callout);
  },
  stats(s, d) {
    header(s, d);
    const n = d.stats.length, gap = 0.2, w = (8.9 - gap * (n - 1)) / n;
    d.stats.forEach((st, i) => { const x = 0.5 + i * (w + gap); rr(s, x, 1.5, w, 2.5, C.dk);
      s.addText(st[0], { x, y: 1.8, w, h: 1.0, fontFace: FONT, fontSize: st[0].length > 6 ? 28 : 40, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      s.addText(st[1], { x: x + 0.1, y: 2.9, w: w - 0.2, h: 0.9, fontFace: FONT, fontSize: 15, color: C.white, align: "center", valign: "top", margin: 0 }); });
    callout(s, d.callout);
  },
  split(s, d) {
    header(s, d);
    const bottom = areaBottom(d), h = bottom - 1.3;
    rr(s, 0.5, 1.3, 4.5, h, C.card);
    const lt = d.left.join("\n"); const ls = fit(lt, 4.1, h - 0.2, [17, 16, 15, 14], "split left");
    s.addText(d.left.map(t => ({ text: t, options: { breakLine: true, paraSpaceAfter: 8 } })), { x: 0.6, y: 1.35, w: 4.3, h: h - 0.1, fontFace: FONT, fontSize: ls, color: C.ink, valign: "top", margin: 8 });
    rr(s, 5.15, 1.3, 4.25, h, C.dk);
    s.addText(tc(d.right_title), { x: 5.3, y: 1.4, w: 3.95, h: 0.4, fontFace: FONT, fontSize: 17, bold: true, color: C.lime, margin: 0 });
    const rt = d.right.join("\n"); const rs = fit(rt, 3.7, h - 0.7, [16, 15, 14, 13], "split right");
    s.addText(d.right.map(t => ({ text: t, options: { bullet: true, breakLine: true, paraSpaceAfter: 6 } })), { x: 5.3, y: 1.85, w: 3.95, h: h - 0.6, fontFace: FONT, fontSize: rs, color: C.white, valign: "top", margin: 0 });
    callout(s, d.callout);
  },
  flow(s, d) {
    header(s, d);
    const n = d.steps.length, ag = 0.3, w = (8.9 - ag * (n - 1)) / n, top = 1.45, h = (d.callout ? 4.3 : 4.9) - top;
    d.steps.forEach((st, i) => { const x = 0.5 + i * (w + ag); rr(s, x, top, w, h, C.card);
      s.addShape(pptx.ShapeType.ellipse, { x: x + 0.1, y: top + 0.1, w: 0.36, h: 0.36, fill: { color: C.dk }, line: { color: C.dk, width: 0 } });
      s.addText(String(i + 1), { x: x + 0.1, y: top + 0.1, w: 0.36, h: 0.36, fontFace: FONT, fontSize: 13, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      const hd = tc(st[0]); const hs = fit(hd, w - 0.25, 0.7, [15, 14], "flow head"); const hh = need(hd, w - 0.25, hs);
      const ts = fit(st[1], w - 0.25, h - 0.75 - hh - 0.1, [14, 13], "flow text");
      s.addText([{ text: hd, options: { bold: true, fontSize: hs, color: C.muted, breakLine: true } }, { text: st[1], options: { fontSize: ts, color: C.ink } }],
        { x: x + 0.05, y: top + 0.55, w: w - 0.1, h: h - 0.6, fontFace: FONT, valign: "top", margin: 6, paraSpaceAfter: 4 });
      if (i < n - 1) arrow(s, x + w + (ag - 0.2) / 2, top + h / 2 - 0.13); });
    callout(s, d.callout);
  },
  process(s, d) {
    header(s, d);
    const n = d.steps.length, per = 4, ag = 0.3, w = (8.9 - ag * (per - 1)) / per, rowsN = Math.ceil(n / per), h = 1.3, gy = 0.3, top = 1.4;
    d.steps.forEach((st, i) => { const r = Math.floor(i / per), k = i % per; const x = 0.5 + k * (w + ag), y = top + r * (h + gy); rr(s, x, y, w, h, C.card);
      s.addShape(pptx.ShapeType.ellipse, { x: x + 0.1, y: y + 0.1, w: 0.4, h: 0.4, fill: { color: C.dk }, line: { color: C.dk, width: 0 } });
      s.addText(String(i + 1), { x: x + 0.1, y: y + 0.1, w: 0.4, h: 0.4, fontFace: FONT, fontSize: 14, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      s.addText(tc(st), { x: x + 0.1, y: y + 0.55, w: w - 0.2, h: h - 0.6, fontFace: FONT, fontSize: fit(tc(st), w - 0.3, h - 0.65, [16, 15, 14], "process"), bold: true, color: C.muted, valign: "top", margin: 0 });
      if (k < per - 1 && i < n - 1) arrow(s, x + w + (ag - 0.2) / 2, y + h / 2 - 0.13); });
    callout(s, d.callout);
  },
  table(s, d) {
    header(s, d);
    const avail = areaBottom(d) - 1.3, cw = d.widths, tw = cw.reduce((a, b) => a + b, 0);
    const calc = fs => { const hh = Math.max(...d.head.map((h, i) => need(tc(h), cw[i] - 0.2, fs))) + 0.12;
      const rh = d.rows.map(r => Math.max(...r.map((c, i) => need(c, cw[i] - 0.2, fs))) + 0.12); return [hh, rh, hh + rh.reduce((a, b) => a + b, 0)]; };
    let fs = 14, res = calc(14); if (res[2] > avail) { fs = 13; res = calc(13); }
    if (res[2] > avail) warns.push(`table too tall (${res[2].toFixed(2)} > ${avail.toFixed(2)}): ${d.title}`);
    const bd = { type: "solid", color: "D5E4C4", pt: 0.75 };
    const rows = [d.head.map(h => ({ text: tc(h), options: { bold: true, color: C.lime, fill: { color: C.dk }, border: [bd, bd, bd, bd] } }))]
      .concat(d.rows.map((r, ri) => r.map(c => ({ text: c, options: { color: C.ink, fill: { color: ri % 2 ? C.card : C.white }, border: [bd, bd, bd, bd] } }))));
    s.addTable(rows, { x: 0.5, y: 1.3, w: tw, colW: cw, rowH: [res[0]].concat(res[1]), fontFace: FONT, fontSize: fs, valign: "middle", margin: [0.04, 0.08, 0.04, 0.08] });
    callout(s, d.callout);
  },
  layers(s, d) {
    header(s, d);
    const n = d.layers.length, rh = 0.62, gap = 0.17, top = 1.3;
    d.layers.forEach((L, i) => { const y = top + i * (rh + gap); const dark = d.darkRow === i;
      rr(s, 0.5, y, 2.0, rh, C.dk, { rectRadius: 0.1 });
      s.addText(tc(L[0]), { x: 0.5, y, w: 2.0, h: rh, fontFace: FONT, fontSize: fit(tc(L[0]), 1.8, rh - 0.1, [14, 13], "layer"), bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      rr(s, 2.6, y, 6.8, rh, C.white);
      const bn = L[1].length, bw = (6.8 - 0.2 - 0.1 * (bn - 1)) / bn;
      L[1].forEach((b, k) => { const bx = 2.7 + k * (bw + 0.1); rr(s, bx, y + 0.08, bw, rh - 0.16, dark ? C.dk2 : C.pale, { rectRadius: 0.06 });
        s.addText(b, { x: bx, y: y + 0.08, w: bw, h: rh - 0.16, fontFace: FONT, fontSize: fit(b, bw - 0.1, rh - 0.18, [14, 13], "layer box"), color: dark ? C.white : C.dk, align: "center", valign: "middle", margin: 2 }); });
      if (d.arrows && i < n - 1) arrow(s, 5.4, y + rh + 0.005, 0.2, 0.15, d.arrows === "up" ? 0 : 180);
    });
    callout(s, d.callout);
  },
  quiz(s, d) {
    header(s, d, 24);
    rr(s, 0.5, 1.15, 8.9, 1.2, C.card);
    s.addText(d.q, { x: 0.6, y: 1.15, w: 8.7, h: 1.2, fontFace: FONT, fontSize: fit(d.q, 8.4, 1.0, [16, 15, 14], "quiz q"), color: C.ink, valign: "middle", margin: 6 });
    d.opts.forEach((o, i) => { const y = 2.45 + i * 0.63; rr(s, 0.5, y, 8.9, 0.56, C.white);
      s.addShape(pptx.ShapeType.ellipse, { x: 0.58, y: y + 0.08, w: 0.4, h: 0.4, fill: { color: C.dk }, line: { color: C.dk, width: 0 } });
      s.addText("ABCD"[i], { x: 0.58, y: y + 0.08, w: 0.4, h: 0.4, fontFace: FONT, fontSize: 14, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
      s.addText(o, { x: 1.1, y, w: 8.2, h: 0.56, fontFace: FONT, fontSize: fit(o, 8.0, 0.5, [14, 13], "quiz opt"), color: C.ink, valign: "middle", margin: 0 }); });
  },
  answer(s, d) {
    header(s, d, 24);
    s.addShape(pptx.ShapeType.ellipse, { x: 0.5, y: 1.3, w: 1.3, h: 1.3, fill: { color: C.dk }, line: { color: C.lime, width: 3 } });
    s.addText(d.letter, { x: 0.5, y: 1.3, w: 1.3, h: 1.3, fontFace: FONT, fontSize: 60, bold: true, color: C.lime, align: "center", valign: "middle", margin: 0 });
    rr(s, 2.0, 1.3, 7.4, 1.3, C.white);
    s.addText([{ text: "Why It Is Right", options: { bold: true, fontSize: 15, color: C.muted, breakLine: true } }, { text: d.why, options: { fontSize: fit(d.why, 7.0, 0.85, [16, 15, 14], "answer why"), color: C.ink } }],
      { x: 2.1, y: 1.3, w: 7.2, h: 1.3, fontFace: FONT, valign: "middle", margin: 6, paraSpaceAfter: 3 });
    rr(s, 0.5, 2.75, 8.9, 1.5, C.card);
    const ft = d.fails.join("\n");
    s.addText([{ text: "Why The Others Fail", options: { bold: true, fontSize: 15, color: C.muted, breakLine: true } }].concat(d.fails.map(f => ({ text: f, options: { bullet: true, fontSize: fit(ft, 8.3, 1.0, [14, 13], "answer fails"), color: C.ink, breakLine: true } }))),
      { x: 0.6, y: 2.75, w: 8.7, h: 1.5, fontFace: FONT, valign: "top", margin: 6, paraSpaceAfter: 3 });
    rr(s, 0.5, 4.4, 8.9, 0.55, C.lime);
    s.addText("Remember: " + d.remember, { x: 0.65, y: 4.4, w: 8.6, h: 0.55, fontFace: FONT, fontSize: 16, bold: true, color: C.dk, valign: "middle", margin: 0 });
  },
};

const sections = [];
D.slides.forEach(d => {
  if (d.k === "divider") { const t = tc(d.chip) + ": " + tc(d.title); sections.push(t); pptx.addSection({ title: t }); }
  else if (!sections.length) { sections.push("Introduction"); pptx.addSection({ title: "Introduction" }); }
  else if (d.k === "cards" && d.chip === "End To End") { }
  const master = d.k === "cover" || d.k === "closing" ? "COVER" : d.k === "divider" ? "DIVIDER" : "CONTENT";
  if (d.k === "process" && !sections.includes("Wrap Up")) { sections.push("Wrap Up"); pptx.addSection({ title: "Wrap Up" }); }
  const s = pptx.addSlide({ masterName: master, sectionTitle: sections[sections.length - 1] });
  KINDS[d.k](s, d); notes(s, d);
});
pptx.writeFile({ fileName: outPath }).then(() => {
  console.log("slides:", D.slides.length, "sections:", sections.length);
  warns.forEach(w => console.log("WARN", w));
});
