import Link from "next/link";
import { ALL_LESSONS, COURSES, PARTS, findLesson, type CourseId } from "@/content/curriculum";
import { isPublished, publishedLessons, cardToLesson } from "@/lib/content";
import { CourseIndex, type IndexCourse, type IndexPart } from "@/components/CourseIndex";
import { TeacherFigure } from "@/components/Teacher";

const LEAD: Record<CourseId, string> = {
  fe: "ITを一度も学んだことがない人のための、基本情報技術者試験の全範囲です。",
  adv: "2027年秋以降に始まる予定の「高度情報技術試験」（マネジメント／データ・AI／システム）の対策です。応用情報技術者試験と高度試験を引き継ぐ試験で、第6部の共通知識のあと、受ける試験の部へ進みます。IPAのシラバス案をもとに作っています。",
};

export default function Home() {
  const first = publishedLessons()[0];
  const cards = Object.entries(cardToLesson());

  const parts = (course: CourseId): IndexPart[] => PARTS.filter((p) => p.course === course).map((p) => ({
    id: p.id,
    no: p.no,
    exam: p.exam,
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
  const courses: IndexCourse[] = COURSES.map((c) => ({
    id: c.id,
    name: c.name,
    lead: LEAD[c.id],
    parts: parts(c.id),
    cardIds: cards.filter(([, l]) => findLesson(l.slug)?.part.course === c.id).map(([id]) => id),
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
            0と1のしくみから始めて、テクノロジ・マネジメント・ストラテジ、そして科目Bのアルゴリズムまで、一歩ずつ進みます。合格したら、その先の「高度情報技術試験」まで続けて学べます。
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
            <span className="court-nameplate">エンジニア　つきの。</span>
          </div>
        </div>
      </section>

      <CourseIndex courses={courses} />
    </>
  );
}
