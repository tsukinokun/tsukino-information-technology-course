// サイト内検索の照合。画面から切り離してあるので、node だけでも試せる。

export type SearchDoc = {
  slug: string;
  no: number; // 第N回
  emoji: string;
  title: string;
  sub: string;
  subject: string;
  heads: string; // 見出し（「 / 」区切り）
  body: string;
  card?: string; // 図解カードの「名前：要点」
};
export type SearchIndex = { docs: SearchDoc[]; words: Record<string, string[]> };
export type Hit = { doc: SearchDoc; score: number; where: "title" | "sub" | "heads" | "body" | "card"; snippet: Piece[] };
export type Piece = { t: string; hit: boolean };

const isHiragana = (c: string | undefined) => !!c && c >= "ぁ" && c <= "ゖ";
const isKatakana = (c: string | undefined) => !!c && c >= "ァ" && c <= "ヶ";

/** 表記のゆれをそろえる。map[i] は、そろえた後の i 文字目が元の何文字目か。 */
export function fold(text: string): { s: string; map: number[] } {
  let s = "";
  const map: number[] = [];
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    // 語尾の長音は無視する（サーバー＝サーバ）。「そーと」のように、ひらがなの語の途中なら残す
    if (c === "ー" && !isKatakana(text[i + 1]) && !(isHiragana(text[i - 1]) && isHiragana(text[i + 1]))) continue;
    for (const n of c.normalize("NFKC").toLowerCase()) {
      const k = n >= "ァ" && n <= "ヶ" ? String.fromCharCode(n.charCodeAt(0) - 0x60) : n;
      s += k;
      map.push(i);
    }
  }
  return { s, map };
}
const foldQuery = (q: string) => fold(q.normalize("NFKC")).s;

/** 入力を語に分け、語ごとに「どれか1つ当たればよい言い方」の一覧にする */
export function parseQuery(q: string, words: Record<string, string[]>): string[][] {
  const terms = q.normalize("NFKC").split(/\s+/).map(foldQuery).filter(Boolean);
  return terms.map((t) => {
    const alts = new Set([t]);
    for (const [k, vs] of Object.entries(words)) {
      const fk = foldQuery(k);
      const reading = /^[ぁ-ゖー]+$/.test(k);
      if (fk === t || (reading && t.length >= 3 && fk.startsWith(t))) vs.forEach((v) => alts.add(foldQuery(v)));
    }
    return [...alts];
  });
}

type Folded = Record<"title" | "sub" | "heads" | "body" | "card", { s: string; map: number[] }>;
const cache = new WeakMap<SearchDoc, Folded>();
function folded(d: SearchDoc): Folded {
  let f = cache.get(d);
  if (!f) {
    f = { title: fold(d.title), sub: fold(`${d.sub} ${d.subject}`), heads: fold(d.heads), body: fold(d.body), card: fold(d.card ?? "") };
    cache.set(d, f);
  }
  return f;
}

const WEIGHT = { title: 100, heads: 30, sub: 20, card: 12, body: 5 } as const;
const FIELDS = ["title", "heads", "sub", "card", "body"] as const;

export function search(index: SearchIndex, q: string, limit = 30): { hits: Hit[]; total: number } {
  const terms = parseQuery(q, index.words);
  if (!terms.length) return { hits: [], total: 0 };
  const num = /^第?(\d+)回?$/.exec(q.normalize("NFKC").trim());
  const hits: Hit[] = [];
  for (const doc of index.docs) {
    const f = folded(doc);
    let score = 0;
    let ok = true;
    let where: Hit["where"] = "title";
    let weakest = Infinity;
    for (const alts of terms) {
      let best = 0;
      let bestField: Hit["where"] | null = null;
      for (const field of FIELDS) {
        const s = f[field].s;
        const found = alts.find((a) => s.includes(a));
        if (!found) continue;
        let w: number = WEIGHT[field];
        if (field === "title" && s === found) w += 100;
        else if (field === "title" && s.startsWith(found)) w += 20;
        // 本文は、たくさん出てくる回ほど上にする（上限つき）
        if (field === "body") w += Math.min(6, s.split(found).length - 2);
        if (!bestField) bestField = field;
        best += w;
      }
      if (!bestField) {
        ok = false;
        break;
      }
      if (best < weakest) {
        weakest = best;
        where = bestField;
      }
      score += best;
    }
    if (num && Number(num[1]) === doc.no) {
      ok = true;
      score += 1000;
      where = "title";
    }
    if (ok) hits.push({ doc, score, where, snippet: [] });
  }
  hits.sort((a, b) => b.score - a.score || a.doc.no - b.doc.no);
  const top = hits.slice(0, limit);
  for (const h of top) h.snippet = snippet(h.doc, terms.flat());
  return { hits: top, total: hits.length };
}

/** 文字列の中の、当たった部分に印をつける */
export function mark(text: string, alts: string[]): Piece[] {
  const { s, map } = fold(text);
  const on = new Array<boolean>(text.length).fill(false);
  for (const a of alts) {
    for (let i = s.indexOf(a); i >= 0; i = s.indexOf(a, i + a.length)) {
      for (let k = map[i]; k <= map[i + a.length - 1]; k++) on[k] = true;
    }
  }
  const out: Piece[] = [];
  for (let i = 0; i < text.length; i++) {
    const last = out[out.length - 1];
    if (last && last.hit === on[i]) last.t += text[i];
    else out.push({ t: text[i], hit: on[i] });
  }
  return out;
}

function snippet(d: SearchDoc, alts: string[]): Piece[] {
  const f = folded(d);
  for (const field of ["body", "heads", "card"] as const) {
    const text = field === "card" ? d.card : d[field];
    if (!text) continue;
    const at = alts.map((a) => f[field].s.indexOf(a)).filter((i) => i >= 0).sort((a, b) => a - b)[0];
    if (at === undefined) continue;
    const pos = f[field].map[at];
    const from = Math.max(0, pos - 24);
    const to = Math.min(text.length, from + 96);
    const p = mark(text.slice(from, to), alts);
    if (from > 0) p.unshift({ t: "…", hit: false });
    if (to < text.length) p.push({ t: "…", hit: false });
    if (field === "card") p.unshift({ t: "図解カード　", hit: false });
    return p;
  }
  return [{ t: d.sub, hit: false }];
}
