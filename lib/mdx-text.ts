// MDX の本文から、検索に使う文字だけを取り出す。

const KEEP = new Set(["title", "steps", "items", "nodes", "heads", "left", "right", "word", "reading", "label", "note", "name", "source"]);

export function mdxToText(mdx: string): { heads: string; body: string } {
  const heads = [...mdx.matchAll(/^#{2,3}\s+(?:■\s*)?(.+)$/gm)].map((m) => m[1].replace(/[*`]/g, "").trim());
  const body = mdx
    // 部品のタグ。属性の中の読める文字は残す（図の名前 <Fig name> は残さない）
    .replace(/<\/?([A-Za-z]\w*)((?:\s+\w+="[^"]*")*)\s*\/?>/g, (_, tag: string, attrs: string) =>
      [...attrs.matchAll(/(\w+)="([^"]*)"/g)]
        .filter((a) => KEEP.has(a[1]) && !(tag === "Fig" && a[1] === "name"))
        .map((a) => a[2].replace(/[／,]/g, " "))
        .join(" ") + " ",
    )
    .replace(/^#{2,3}\s+(?:■\s*)?.+$/gm, " ") // 見出しは heads にある
    .replace(/^```.*$/gm, " ")
    .replace(/^\|?[\s:|-]+\|?$/gm, " ") // 表の罫線
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/^\s*(?:[-*]|\d+\.)\s+/gm, "")
    .replace(/[*`]/g, "")
    .replace(/\|/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  return { heads: heads.join(" / "), body };
}
