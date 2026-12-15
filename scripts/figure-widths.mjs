// 図解カードの等幅図とコード抜粋がカードに収まるかを点検する。
// `node scripts/figure-widths.mjs [id]` で、id を指定すると各行の幅を表示する。
// 図（figure）は DotGothic16 12px：半角＝6px、全角＝12px。罫線・矢印・○●などもこのフォントでは全角幅。
// コード（code）は等幅フォント 11px：半角≒6.45px、全角＝11px（矢印は半角幅）。
// どちらも使える幅は約203〜204px（カードの内側）。
import fs from "node:fs";
const dir = new URL("../content/", import.meta.url);
const CARDS = [];
for (const f of fs.readdirSync(dir).filter((f) => /^cards-.*\.ts$/.test(f))) {
  const m = await import(new URL(f, dir).href);
  for (const v of Object.values(m)) if (Array.isArray(v)) CARDS.push(...v);
}
const only = process.argv[2];
const WIDE = /[ᄀ-ᅟ⺀-꓏가-힣豈-﫿︰-﹏＀-｠￠-￦]/;
const DOT_WIDE = /[←-⇿─-╿■-◿]/; // 矢印・罫線・図形（DotGothic16 では全角幅）
const LIMIT = 204;
const artW = (s) => [...s].reduce((a, c) => a + (WIDE.test(c) || DOT_WIDE.test(c) ? 12 : 6), 0);
const codeW = (s) => [...s].reduce((a, c) => a + (WIDE.test(c) ? 11 : 6.45), 0);
for (const c of CARDS) {
  if (only && c.id !== only) continue;
  for (const [kind, text, w] of [
    ["figure", c.figure, artW],
    ["code", c.code, codeW],
  ]) {
    if (!text) continue;
    const lines = text.split("\n");
    const max = Math.max(...lines.map(w));
    if (max > LIMIT) console.log(`△ ${c.id} (${kind}): 最大${Math.round(max)}px（${LIMIT}pxを超えるとはみ出す）`);
    if (only) for (const l of lines) console.log(String(Math.round(w(l))).padStart(4), l);
  }
}
console.log("done");
