import { cardToLesson, publishedLessons, readLesson } from "@/lib/content";
import { mdxToText } from "@/lib/mdx-text";
import { findCard } from "@/content/cards";
import { GLOSSARY } from "@/content/glossary";
import { SEARCH_WORDS } from "@/content/search-words";
import type { SearchDoc, SearchIndex } from "@/lib/search";

// 検索の索引。ビルドのときに1回だけ作り、検索窓を開いたときに読み込まれる。
export const dynamic = "force-static";

export function GET() {
  const cards = new Map(Object.entries(cardToLesson()).map(([id, l]) => [l.slug, findCard(id)]));
  const docs: SearchDoc[] = publishedLessons().map((l) => {
    const card = cards.get(l.slug);
    return {
      slug: l.slug,
      no: l.number,
      emoji: l.emoji,
      title: l.title,
      sub: l.subtitle ?? "",
      subject: l.subject.title,
      ...mdxToText(readLesson(l.slug).body),
      card: card && `${card.name}：${card.summary}`,
    };
  });
  const words: Record<string, string[]> = { ...SEARCH_WORDS };
  for (const [word, reading] of Object.entries(GLOSSARY)) words[reading] = [...(words[reading] ?? []), word];
  return Response.json({ docs, words } satisfies SearchIndex);
}
