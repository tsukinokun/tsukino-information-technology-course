import { isValidElement, type ReactNode } from "react";
import { TeacherFace } from "./Teacher";
import { Parties, Timeline, Flow, Compare } from "./Diagram";
import { Fig } from "./Fig";

// レッスン本文 (MDX) で使える部品。

export function Talk({ who, children }: { who: "tsukino" | "you"; children: ReactNode }) {
  const t = who === "tsukino";
  return (
    <div className={`talk ${t ? "talk-tsukino" : "talk-you"}`}>
      {/* アイコンはつきの。先生だけ。「あなた」は吹き出しのみ */}
      {t && (
        <div className="talk-icon">
          <TeacherFace />
        </div>
      )}
      <div className="talk-bubble">
        <div className="talk-name">{t ? "つきの。先生" : "あなた"}</div>
        <div className="talk-body">{children}</div>
      </div>
    </div>
  );
}

/** 定義・公式の引用。source に出典（JIS・シラバスなど）や分野を書く。 */
export function Def({ title, source, children }: { title: string; source?: string; children: ReactNode }) {
  return (
    <figure className="block article-block">
      <figcaption>
        <span className="block-tag">定義</span> <b>{title}</b>
        {source && <span className="case-meta">{source}</span>}
      </figcaption>
      <blockquote>{children}</blockquote>
    </figure>
  );
}

/** 事例・実例の紹介。実際の出来事は、公的な報告で確認できるものだけを書く。 */
export function Example({ name, source, children }: { name: string; source?: string; children: ReactNode }) {
  return (
    <section className="block case-block">
      <div className="block-head">
        <span className="block-tag">事例</span> <b>{name}</b>
        {source && <span className="case-meta">{source}</span>}
      </div>
      <div>{children}</div>
    </section>
  );
}

/** 公式・解き方の手順 */
export function Formula({ title, children }: { title?: string; children: ReactNode }) {
  return (
    <section className="block rule-block">
      <div className="block-head">
        <span className="block-tag">公式</span> {title && <b>{title}</b>}
      </div>
      <div>{children}</div>
    </section>
  );
}

/** 要素の中の文字だけを取り出す（MDX のコードブロックからコード本文を得るため） */
function textOf(node: ReactNode): string {
  if (node === null || node === undefined || typeof node === "boolean") return "";
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textOf).join("");
  if (isValidElement<{ children?: ReactNode }>(node)) return textOf(node.props.children);
  return "";
}

/**
 * IPA 擬似言語のコード。行番号つき。中身はコードブロック（```）で書く。
 * （属性に書くと MDX が行頭の空白を消してしまい、字下げが崩れるため）
 *   <Pseudo title="合計を求める">
 *
 *   ```
 *   for (i を 1 から n まで 1 ずつ増やす)
 *     x ← x ＋ i
 *   endfor
 *   ```
 *
 *   </Pseudo>
 */
export function Pseudo({ title, children }: { title?: string; children: ReactNode }) {
  const lines = textOf(children).replace(/^\n+|\s+$/g, "").split("\n");
  return (
    <figure className="block pseudo-block">
      {title && (
        <figcaption>
          <span className="block-tag">擬似言語</span> <b>{title}</b>
        </figcaption>
      )}
      <pre className="pseudo">
        {lines.map((line, i) => (
          <span key={i} className="pseudo-line">
            <span className="pseudo-no" aria-hidden="true">
              {i + 1}
            </span>
            {line || " "}
            {"\n"}
          </span>
        ))}
      </pre>
    </figure>
  );
}

/** 変数トレース表。vars="i,x,y"、rows は「行の区切り：/」「列の区切り：,」 */
export function Trace({ title, vars, rows, note }: { title?: string; vars: string; rows: string; note?: string }) {
  const heads = vars.split(",").map((x) => x.trim());
  const body = rows
    .split("/")
    .map((r) => r.split(",").map((x) => x.trim()))
    .filter((r) => r.some(Boolean));
  return (
    <figure className="block trace-block">
      <figcaption>
        <span className="block-tag">トレース</span> {title && <b>{title}</b>}
      </figcaption>
      <table className="trace">
        <thead>
          <tr>
            <th>#</th>
            {heads.map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {body.map((r, i) => (
            <tr key={i}>
              <td className="trace-step">{i + 1}</td>
              {heads.map((_, j) => (
                <td key={j}>{r[j] ?? ""}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      {note && <p className="diagram-note">{note}</p>}
    </figure>
  );
}

/** 途中式つきの計算。steps は「/」区切り。最後の1行が答えとして強調される。 */
export function Calc({ title, steps }: { title?: string; steps: string }) {
  const xs = steps.split("/").map((x) => x.trim()).filter(Boolean);
  return (
    <figure className="block calc-block">
      <figcaption>
        <span className="block-tag">計算</span> {title && <b>{title}</b>}
      </figcaption>
      <ol className="calc">
        {xs.map((x, i) => (
          <li key={i} className={i === xs.length - 1 ? "calc-answer" : undefined}>
            {x}
          </li>
        ))}
      </ol>
    </figure>
  );
}

/** ビット列の図。value="01011010"、weights を付けると各桁の重み（128,64…）を上に表示する。 */
export function Bits({ value, label, weights }: { value: string; label?: string; weights?: string }) {
  const bits = value.replace(/\s/g, "").split("");
  const ws = weights === "auto" ? bits.map((_, i) => String(2 ** (bits.length - 1 - i))) : weights?.split(",");
  return (
    <figure className="bits">
      {ws && (
        <div className="bits-row bits-weights" aria-hidden="true">
          {ws.map((w, i) => (
            <span key={i}>{w}</span>
          ))}
        </div>
      )}
      <div className="bits-row" aria-label={`ビット列 ${value}`}>
        {bits.map((b, i) => (
          <span key={i} className={`bit bit-${b}`}>
            {b}
          </span>
        ))}
      </div>
      {label && <figcaption>{label}</figcaption>}
    </figure>
  );
}

export function Term({ word, reading, children }: { word: string; reading?: string; children: ReactNode }) {
  return (
    <dl className="block term-block">
      <dt>
        <span className="block-tag">用語</span> <b>{word}</b>
        {reading && <span className="reading">（{reading}）</span>}
      </dt>
      <dd>{children}</dd>
    </dl>
  );
}

export function Point({ children }: { children: ReactNode }) {
  return (
    <aside className="block point-block">
      <div className="block-head">
        <span className="block-tag">ここがポイント</span>
      </div>
      {children}
    </aside>
  );
}

export function Caution({ children }: { children: ReactNode }) {
  return (
    <aside className="block caution-block">
      <div className="block-head">
        <span className="block-tag">注意</span>
      </div>
      {children}
    </aside>
  );
}

export function Summary({ children }: { children: ReactNode }) {
  return (
    <section className="summary">
      <p className="summary-eyebrow">RELEASE NOTE</p>
      <h2>今日のまとめ</h2>
      <span className="summary-seal" aria-hidden="true">済</span>
      {children}
    </section>
  );
}

export const mdxComponents = {
  Talk,
  Def,
  Example,
  Formula,
  Pseudo,
  Trace,
  Calc,
  Bits,
  Term,
  Point,
  Caution,
  Summary,
  Parties,
  Timeline,
  Flow,
  Compare,
  Fig,
};
