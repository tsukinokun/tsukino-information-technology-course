import type { Metadata } from "next";
import { OG_IMAGE, SITE_NAME } from "@/lib/site";
import { CARDS } from "@/content/cards";
import { cardToLesson } from "@/lib/content";
import { CollectionGrid } from "@/components/CollectionGrid";

export const metadata: Metadata = {
  title: "構成図ラック",
  description: "動作テストに合格して集めた図解カード。アルゴリズムの手順や、しくみの構成図をまとめて見返せます。",
  alternates: { canonical: "/collection" },
  openGraph: { type: "website", locale: "ja_JP", siteName: SITE_NAME, url: "/collection", title: `構成図ラック｜${SITE_NAME}`, images: [OG_IMAGE] },
};

export default function CollectionPage() {
  const map = cardToLesson();
  const items = CARDS.filter((c) => map[c.id])
    .map((c) => ({ card: c, lesson: map[c.id] }))
    .sort((a, b) => a.lesson.number - b.lesson.number);
  return (
    <>
      <p className="lesson-label">FIGURE CARD RACK</p>
      <h1 className="lesson-h1">構成図ラック</h1>
      <p className="lesson-lead">動作テストに合格すると、その回の図解カードがここのラックに収まります。</p>
      <CollectionGrid items={items} />
    </>
  );
}
