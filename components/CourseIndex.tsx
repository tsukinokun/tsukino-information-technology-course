"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import type { CourseId } from "@/content/curriculum";
import { useProgress } from "@/lib/progress";
import { authEnabled, useUser } from "@/lib/supabase";

export type IndexLesson = { slug: string; emoji: string; title: string; subtitle?: string; number: number; published: boolean };
export type IndexChapter = { id: string; no: number; title: string; description: string; lessons: IndexLesson[] };
export type IndexSubject = { id: string; title: string; emoji: string; chapters: IndexChapter[] };
export type IndexPart = { id: string; no: number; exam?: string; title: string; description: string; subjects: IndexSubject[] };
export type IndexCourse = { id: CourseId; name: string; lead: string; parts: IndexPart[]; cardIds: string[] };

const COURSE_KEY = "tsukino-info-course";

export function CourseIndex({ courses }: { courses: IndexCourse[] }) {
  const user = useUser();
  const [active, setActive] = useState<CourseId>("fe");
  // 前に見ていたコースを開く
  useEffect(() => {
    if (localStorage.getItem(COURSE_KEY) === "adv") setActive("adv");
  }, []);
  const choose = (id: CourseId) => {
    setActive(id);
    localStorage.setItem(COURSE_KEY, id);
  };

  return (
    <>
      <div className="course-tabs" role="group" aria-label="コースを選ぶ">
        {courses.map((c) => (
          <button key={c.id} type="button" aria-pressed={c.id === active} onClick={() => choose(c.id)}>
            <b>{c.name}</b>
            <span>全{lessonsOf(c).length}回</span>
          </button>
        ))}
      </div>
      {courses.map((c) => (
        <div key={c.id} hidden={c.id !== active}>
          <p className="course-lead">{c.lead}</p>
          <Course course={c} />
          {authEnabled && user === null && (
            <p className="save-hint">
              記録はこの端末に保存されています。<Link href="/login">ログイン</Link>すると、別の端末でも続きから学べます。
            </p>
          )}
          <h2 className="section-title">講座一覧</h2>
          {c.parts.map((part) => (
            <Part key={part.id} part={part} />
          ))}
        </div>
      ))}
    </>
  );
}

const lessonsOf = (c: IndexCourse) => c.parts.flatMap((p) => p.subjects.flatMap((s) => s.chapters.flatMap((ch) => ch.lessons)));

/** コースごとの進み具合 */
function Course({ course }: { course: IndexCourse }) {
  const progress = useProgress();
  const lessons = lessonsOf(course);
  const total = lessons.length;
  const passed = progress ? lessons.filter((l) => progress.passed[l.slug]).length : null;
  const cards = progress ? course.cardIds.filter((id) => progress.cards.includes(id)).length : null;
  const pct = passed === null ? null : Math.round((passed / total) * 1000) / 10;
  return (
    <section className="stats">
      <div className="stat">
        <div className="stat-label">合格した回</div>
        <div className="stat-value">
          {passed ?? "--"} <small>/ 公開中 {lessons.filter((l) => l.published).length}</small>
        </div>
      </div>
      <div className="stat">
        <div className="stat-label">図解カード</div>
        <div className="stat-value">
          {cards ?? "--"} <small>/ {course.cardIds.length}</small>
        </div>
      </div>
      <div className="stat">
        <div className="stat-label">合格までの道のり</div>
        <div className="stat-value">
          {pct ?? "--"}
          <small>%（全{total}回）</small>
        </div>
        <div className="bar">
          <div className="bar-fill" style={{ width: `${pct ?? 0}%` }} />
        </div>
      </div>
    </section>
  );
}

function Part({ part }: { part: IndexPart }) {
  const progress = useProgress();
  return (
    <section className="part">
      <div className="part-head">
        <span className="part-no">PART {part.no}</span>
        {part.exam && <span className="part-exam">{part.exam}</span>}
        <h3>
          第{part.no}部　{part.title}
        </h3>
        <p>{part.description}</p>
      </div>
      {part.subjects.map((s) => {
        const lessons = s.chapters.flatMap((c) => c.lessons);
        const pub = lessons.filter((l) => l.published).length;
        const done = progress ? lessons.filter((l) => progress.passed[l.slug]).length : 0;
        return (
          <details key={s.id} className="subject" open={pub > 0}>
            <summary>
              <span className="subject-title">
                {s.emoji} {s.title}
              </span>
              <span className="subject-meta">{pub > 0 ? `合格 ${done} / ${lessons.length}回` : `全${lessons.length}回・準備中`}</span>
            </summary>
            {s.chapters.map((c) => (
              <div key={c.id} className="chapter">
                <div className="chapter-head">
                  <b>
                    第{c.no}章　{c.title}
                  </b>
                  <span>{c.description}</span>
                </div>
                <ul className="lesson-list">
                  {c.lessons.map((l) => {
                    const ok = !!progress?.passed[l.slug];
                    const inner = (
                      <>
                        <span className="lesson-no">第{l.number}回</span>
                        <span className="lesson-emoji">{l.emoji}</span>
                        <span className="lesson-text">
                          <span className="lesson-title">{l.title}</span>
                          {l.subtitle && <span className="lesson-sub">{l.subtitle}</span>}
                        </span>
                        <span className="lesson-state">{!l.published ? "準備中" : ok ? "✓ 合格" : ""}</span>
                      </>
                    );
                    return (
                      <li key={l.slug} className={`${l.published ? "" : "is-draft"} ${ok ? "is-passed" : ""}`}>
                        {l.published ? <Link href={`/lessons/${l.slug}`}>{inner}</Link> : <div>{inner}</div>}
                      </li>
                    );
                  })}
                </ul>
              </div>
            ))}
          </details>
        );
      })}
    </section>
  );
}
