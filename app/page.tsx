import Link from "next/link";
import { PARTS, ALL_LESSONS } from "@/content/curriculum";
import { isPublished, publishedLessons, cardToLesson } from "@/lib/content";
import { CourseIndex, type IndexPart } from "@/components/CourseIndex";
import { TeacherFigure } from "@/components/Teacher";

export default function Home() {
  const published = publishedLessons();
  const first = published[0];
  const totalCards = Object.keys(cardToLesson()).length;

  const index: IndexPart[] = PARTS.map((p) => ({
    id: p.id,
    no: p.no,
    title: p.title,
    description: p.description,
    subjects: p.subjects.map((s) => ({
      id: s.id,
      title: s.title,
      emoji: s.emoji,
      chapters: s.chapters.map((c, ci) => ({
        id: c.id,
        no: ci + 1,
        title: c.title,
        description: c.description,
        lessons: c.lessons.map((l) => ({
          slug: l.slug,
          emoji: l.emoji,
          title: l.title,
          subtitle: l.subtitle,
          number: ALL_LESSONS.find((x) => x.slug === l.slug)!.number,
          published: isPublished(l.slug),
        })),
      })),
    })),
  }));

  return (
    <>
      <section className="hero">
        <div className="hero-text">
          <div className="court-plaque">
            <span className="court-lamp" aria-hidden="true" />
            <span className="court-plaque-room">第1サーバールーム</span>
            <span className="court-plaque-status">稼働中</span>
          </div>
          <h1>
            ゼロから、
            <br />
            基本情報、合格まで。
          </h1>
          <p>
            ITを一度も学んだことがない人のための、基本情報技術者試験の講座です。エンジニアのつきの。先生といっしょに、
            0と1のしくみから始めて、テクノロジ・マネジメント・ストラテジ、そして科目Bのアルゴリズムまで、一歩ずつ進みます。
          </p>
          <p>各回の最後の動作テストに合格すると、その回のアルゴリズムや構成図をまとめた「図解カード」が手に入ります。</p>
          {first && (
            <Link href={`/lessons/${first.slug}`} className="btn btn-primary btn-large">
              第1回から始める ▶
            </Link>
          )}
        </div>
        <div className="hero-figure court-stage" aria-label="サーバーラックの前に立つつきの。先生">
          <TeacherFigure height={300} />
          <div className="court-desk" aria-hidden="true">
            <span className="court-nameplate">インフラエンジニア　つきの。</span>
          </div>
        </div>
      </section>

      <CourseIndex parts={index} totalLessons={ALL_LESSONS.length} publishedCount={published.length} totalCards={totalCards} />
    </>
  );
}
