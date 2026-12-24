import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { MDXRemote } from "next-mdx-remote/rsc";
import remarkGfm from "remark-gfm";
import remarkCjkFriendly from "remark-cjk-friendly";
import remarkFurigana from "@/lib/remark-furigana";
import { COURSES, findLesson } from "@/content/curriculum";
import { findCard } from "@/content/cards";
import { publishedLessons, readLesson, readQuiz } from "@/lib/content";
import { mdxComponents } from "@/components/mdx";
import { OG_IMAGE, SITE_NAME } from "@/lib/site";
import { Quiz } from "@/components/Quiz";

type Props = { params: Promise<{ slug: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return publishedLessons().map((l) => ({ slug: l.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const l = findLesson(slug);
  if (!l) return {};
  const title = `${l.title}（${l.subject.title} 第${l.chapterNo}章 ${l.chapter.title}）`;
  const description = `第${l.number}回「${l.title}${l.subtitle ? `：${l.subtitle}` : ""}」。${l.subject.title}を、エンジニアのつきの。先生との会話でやさしく学びます。図解と動作テストつきの${COURSES.find((c) => c.id === l.part.course)!.exam}対策。`;
  const url = `/lessons/${slug}`;
  return {
    title,
    description,
    alternates: { canonical: url },
    openGraph: { type: "article", locale: "ja_JP", siteName: SITE_NAME, url, title, description, images: [OG_IMAGE] },
    twitter: { card: "summary_large_image", title, description, images: [OG_IMAGE.url] },
  };
}

export default async function LessonPage({ params }: Props) {
  const { slug } = await params;
  const lesson = findLesson(slug);
  const list = publishedLessons();
  const idx = list.findIndex((l) => l.slug === slug);
  if (!lesson || idx < 0) notFound();

  const { meta, body } = readLesson(slug);
  const questions = readQuiz(slug);
  const card = findCard(meta.card);
  const prev = list[idx - 1];
  const next = list[idx + 1];

  return (
    <article className="lesson">
      <nav className="breadcrumb">
        <Link href="/">講座一覧</Link> ＞ 第{lesson.part.no}部 {lesson.part.title} ＞ {lesson.subject.title} ＞ 第{lesson.chapterNo}章{" "}
        {lesson.chapter.title}
      </nav>
      <div className="docket">
        <span className="docket-no">チケット #{String(lesson.number).padStart(3, "0")}</span>
        <span className="docket-court">{lesson.subject.title}案件</span>
      </div>
      <div className="lesson-label">
        PART {lesson.part.no} / {lesson.subject.title} / CHAPTER {lesson.chapterNo} / LESSON{" "}
        {String(lesson.lessonNo).padStart(2, "0")}　·　第{lesson.number}回
      </div>
      <h1 className="lesson-h1">
        <span className="lesson-h1-emoji">{lesson.emoji}</span>
        {lesson.title}
      </h1>
      {lesson.subtitle && <p className="lesson-lead">{lesson.subtitle}</p>}
      <div className="lesson-toolbar">
        {questions.length > 0 && <a href="#quiz">動作テストへ移動 ↓</a>}
        {meta.syllabus && (
          <span className="as-of">
            {/* 正式版がまだ出ていない版は、frontmatter に「案 Ver.x.x.x」と書く */}
            {meta.syllabus.startsWith("案") ? `シラバス${meta.syllabus} をもとに作成` : `シラバス ${meta.syllabus} 準拠`}
          </span>
        )}
      </div>

      <div className="prose">
        <MDXRemote
          source={body}
          components={mdxComponents}
          options={{ mdxOptions: { remarkPlugins: [remarkGfm, remarkCjkFriendly, remarkFurigana] } }}
        />
      </div>

      <Quiz slug={slug} questions={questions} card={card} />

      <nav className="pager">
        {prev ? (
          <Link href={`/lessons/${prev.slug}`} className="pager-prev">
            ◀ 前回のデプロイ
            <span>{prev.title}</span>
          </Link>
        ) : (
          <span />
        )}
        {next ? (
          <Link href={`/lessons/${next.slug}`} className="pager-next">
            次回のデプロイ ▶<span>{next.title}</span>
          </Link>
        ) : (
          <Link href="/" className="pager-next">
            講座一覧へ ▶<span>続きは準備中です</span>
          </Link>
        )}
      </nav>
    </article>
  );
}
