import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";
import { ALL_LESSONS, FlatLesson } from "@/content/curriculum";

const LESSON_DIR = path.join(process.cwd(), "content", "lessons");
const QUIZ_DIR = path.join(process.cwd(), "content", "quizzes");

export type LessonMeta = {
  syllabus: string; // この回が前提にしている IPA シラバスの版（例：Ver.9.2）
  card?: string; // 合格でもらえる図解カードの id
};

export type QuizQuestion = {
  q: string;
  choices: string[];
  answer: number;
  explanation: string;
};

export function isPublished(slug: string): boolean {
  return fs.existsSync(path.join(LESSON_DIR, `${slug}.mdx`));
}

export function publishedLessons(): FlatLesson[] {
  return ALL_LESSONS.filter((l) => isPublished(l.slug));
}

export function readLesson(slug: string): { meta: LessonMeta; body: string } {
  const raw = fs.readFileSync(path.join(LESSON_DIR, `${slug}.mdx`), "utf8");
  const { data, content } = matter(raw);
  return { meta: { syllabus: String(data.syllabus ?? ""), card: data.card ? String(data.card) : undefined }, body: content };
}

export function readQuiz(slug: string): QuizQuestion[] {
  const file = path.join(QUIZ_DIR, `${slug}.json`);
  if (!fs.existsSync(file)) return [];
  return JSON.parse(fs.readFileSync(file, "utf8")).questions as QuizQuestion[];
}

/** 図解カードの id → それがもらえるレッスン */
export function cardToLesson(): Record<string, { slug: string; number: number; title: string }> {
  const out: Record<string, { slug: string; number: number; title: string }> = {};
  for (const l of publishedLessons()) {
    const { meta } = readLesson(l.slug);
    if (meta.card) out[meta.card] = { slug: l.slug, number: l.number, title: l.title };
  }
  return out;
}
