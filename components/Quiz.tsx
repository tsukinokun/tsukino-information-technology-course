"use client";

import { useState } from "react";
import Link from "next/link";
import type { FigureCardData } from "@/content/cards";
import { recordPass, useProgress } from "@/lib/progress";
import { FigureCard } from "./FigureCard";
import { Rich } from "./Rich";

type Q = { q: string; choices: string[]; answer: number; explanation: string };

const PASS = 4;

/** 選択肢の表示順をランダムにする（元データでは正解が先頭にあることが多いため）。返り値は「表示位置→元の番号」 */
function shuffledOrder(n: number): number[] {
  const a = Array.from({ length: n }, (_, k) => k);
  for (let k = n - 1; k > 0; k--) {
    const j = Math.floor(Math.random() * (k + 1));
    [a[k], a[j]] = [a[j], a[k]];
  }
  return a;
}

export function Quiz({ slug, questions, card }: { slug: string; questions: Q[]; card?: FigureCardData }) {
  const progress = useProgress();
  const [stage, setStage] = useState<"intro" | "run" | "done">("intro");
  const [i, setI] = useState(0);
  const [picked, setPicked] = useState<number | null>(null);
  const [correct, setCorrect] = useState(0);
  const [gotNewCard, setGotNewCard] = useState(false);
  // 問題ごとの選択肢の表示順。テストを始めるたびに並べ替える（クリック後に作るので、サーバー描画との食い違いは起きない）
  const [orders, setOrders] = useState<number[][]>([]);

  const passedBefore = !!progress?.passed[slug];
  const need = Math.min(PASS, questions.length);

  const start = () => {
    setStage("run");
    setI(0);
    setPicked(null);
    setCorrect(0);
    setGotNewCard(false);
    setOrders(questions.map((q) => shuffledOrder(q.choices.length)));
  };

  const choose = (k: number) => {
    if (picked !== null) return;
    setPicked(k);
    if (k === questions[i].answer) setCorrect((c) => c + 1);
  };

  const next = () => {
    if (i + 1 < questions.length) {
      setI(i + 1);
      setPicked(null);
      return;
    }
    if (correct >= need) setGotNewCard(recordPass(slug, correct, card?.id));
    setStage("done");
  };

  if (questions.length === 0) return null;

  return (
    <section id="quiz" className="quiz">
      <p className="quiz-eyebrow">TEST RUN</p>
      <h2>動作テスト</h2>
      {stage === "intro" && (
        <div className="quiz-intro">
          <p>
            全{questions.length}問。{need}問正解で合格です。
            {card && <>合格すると図解カード「{card.name}」が手に入ります。</>}
          </p>
          {passedBefore && <p className="quiz-passed">✓ この回は合格済みです（何度でも挑戦できます）</p>}
          <button className="btn btn-primary" onClick={start}>
            テストを始める
          </button>
        </div>
      )}

      {stage === "run" && (
        <div className="quiz-run">
          <div className="quiz-count">
            第{i + 1}問 / {questions.length}
          </div>
          <div className="quiz-q"><Rich text={questions[i].q} /></div>
          <ol className="quiz-choices">
            {(orders[i] ?? questions[i].choices.map((_, k) => k)).map((k, pos) => {
              const c = questions[i].choices[k];
              const state =
                picked === null ? "" : k === questions[i].answer ? "is-correct" : k === picked ? "is-wrong" : "is-dim";
              return (
                <li key={k}>
                  <button className={`quiz-choice ${state}`} onClick={() => choose(k)} disabled={picked !== null}>
                    <span className="quiz-choice-mark">{"ABCDE"[pos]}</span>
                    <Rich text={c} inline />
                  </button>
                </li>
              );
            })}
          </ol>
          {picked !== null && (
            <div className={`quiz-feedback ${picked === questions[i].answer ? "ok" : "ng"}`}>
              <b>{picked === questions[i].answer ? "正解！" : "残念…"}</b> <Rich text={questions[i].explanation} inline />
              <div>
                <button className="btn btn-primary" onClick={next}>
                  {i + 1 < questions.length ? "次の問題へ" : "結果を見る"}
                </button>
              </div>
            </div>
          )}
        </div>
      )}

      {stage === "done" && (
        <div className="quiz-done">
          <p className="quiz-score">
            {questions.length}問中 <b>{correct}</b> 問正解
          </p>
          {correct >= need ? (
            <>
              <div className="verdict ok">
                <span className="verdict-label">判定</span>
                <p>全テストを通過。<b>本番リリース可</b>です。</p>
                <span className="verdict-seal" aria-hidden="true">PASS</span>
              </div>
              {card && (
                <div className="quiz-reward">
                  <p>{gotNewCard ? "図解カードを手に入れました！" : "この図解カードは入手済みです。"}</p>
                  <FigureCard c={card} />
                  <p>
                    <Link href="/collection">構成図ラックを見る ▶</Link>
                  </p>
                </div>
              )}
            </>
          ) : (
            <div className="verdict ng">
              <span className="verdict-label">判定</span>
              <p>テスト失敗。<b>差し戻し</b>です。</p>
              <p className="verdict-reason">あと少し！本文を読み返して、もう一度テストを流しましょう。</p>
            </div>
          )}
          <button className="btn" onClick={start}>
            もう一度テストする
          </button>
        </div>
      )}
    </section>
  );
}
