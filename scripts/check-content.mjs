// 本文・テスト・図解カードの対応を点検する。`npm run check` で実行。
import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";

const root = process.cwd();
const lessonDir = path.join(root, "content/lessons");
const quizDir = path.join(root, "content/quizzes");
const { ALL_LESSONS } = await import(new URL("../content/curriculum.ts", import.meta.url).href);
const slugs = new Set(ALL_LESSONS.map((l) => l.slug));
const cards = fs
  .readdirSync(path.join(root, "content"))
  .filter((f) => /^cards.*\.ts$/.test(f))
  .map((f) => fs.readFileSync(path.join(root, "content", f), "utf8"))
  .join("\n");
const cardIds = new Set([...cards.matchAll(/(?:id: |\bcard\()"([^"]+)"/g)].map((m) => m[1]));

let errors = 0;
const err = (m) => {
  errors++;
  console.error("✗ " + m);
};
const usedCards = new Map();

// slug は進捗の保存キー兼URL。重複は不可
{
  const seen = new Set();
  for (const l of ALL_LESSONS) {
    if (seen.has(l.slug)) err(`slug ${l.slug} が重複している`);
    seen.add(l.slug);
    // slug を書き忘れると、位置から作った名前（科目-章-回）になる
    if (l.slug === `${l.subject.id}-${l.chapterNo}-${l.lessonNo}`) err(`${l.title}: slug が書かれていない`);
  }
}

for (const file of fs.readdirSync(lessonDir).filter((f) => f.endsWith(".mdx"))) {
  const slug = file.replace(/\.mdx$/, "");
  if (!slugs.has(slug)) err(`${slug}: curriculum.ts に slug がない`);
  const { data, content } = matter(fs.readFileSync(path.join(lessonDir, file), "utf8"));
  for (const m of content.matchAll(/<Fig name="([^"]+)"/g))
    if (!fs.existsSync(path.join(root, "content/figures", `${m[1]}.svg`))) err(`${slug}: 図 ${m[1]}.svg が content/figures にない`);
  for (const m of content.matchAll(/\]\(\/lessons\/([^)#]+)/g))
    if (!slugs.has(m[1])) err(`${slug}: リンク先の回 ${m[1]} が curriculum.ts にない`);
  if (!data.syllabus) err(`${slug}: frontmatter に syllabus（シラバスの版）がない`);
  if (data.card) {
    if (!cardIds.has(data.card)) err(`${slug}: 図解カード ${data.card} が cards.ts にない`);
    if (usedCards.has(data.card)) err(`${slug}: 図解カード ${data.card} は ${usedCards.get(data.card)} でも使われている`);
    usedCards.set(data.card, slug);
  }
  const qf = path.join(quizDir, `${slug}.json`);
  if (!fs.existsSync(qf)) {
    err(`${slug}: テスト ${slug}.json がない`);
    continue;
  }
  const { questions } = JSON.parse(fs.readFileSync(qf, "utf8"));
  if (questions.length !== 5) err(`${slug}: テストが${questions.length}問（5問にする）`);
  questions.forEach((q, i) => {
    if (!q.q || !q.explanation) err(`${slug} 第${i + 1}問: 問題文か解説がない`);
    if (!Array.isArray(q.choices) || q.choices.length !== 4) err(`${slug} 第${i + 1}問: 選択肢が4つではない`);
    if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer >= q.choices.length)
      err(`${slug} 第${i + 1}問: answer が選択肢の範囲外`);
  });
}

// 振り仮名の辞書：読みはひらがなだけ、空の語は不可
{
  const { GLOSSARY } = await import(new URL("../content/glossary.ts", import.meta.url).href);
  for (const [word, reading] of Object.entries(GLOSSARY)) {
    if (!word.trim()) err(`glossary.ts: 空の用語がある`);
    if (!/^[ぁ-ゖー・]+$/.test(reading)) err(`glossary.ts: 「${word}」の読み「${reading}」がひらがなだけになっていない`);
  }
}

for (const id of cardIds) if (!usedCards.has(id)) console.warn(`△ 図解カード ${id} はどのレッスンでも使われていない`);

console.log(errors ? `\n${errors}件の問題があります` : `✓ ${fs.readdirSync(lessonDir).length}回分すべて問題なし`);
process.exit(errors ? 1 : 0);
