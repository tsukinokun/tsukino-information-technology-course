import { Fragment, type ReactNode } from "react";

// テストの問題文・選択肢・解説で使う、ごく小さな書式。
//   ```〜``` で囲んだ部分 → 等幅のコードブロック（科目B形式の擬似言語など）
//   `〜` で囲んだ部分   → 等幅の短いコード
//   改行                → そのまま改行（inline のときは使わない）
function inlineCode(text: string): ReactNode[] {
  return text.split(/(`[^`]+`)/).map((part, k) =>
    part.startsWith("`") && part.endsWith("`") && part.length > 1 ? (
      <code key={k}>{part.slice(1, -1)}</code>
    ) : (
      <Fragment key={k}>{part}</Fragment>
    ),
  );
}

export function Rich({ text, inline = false }: { text: string; inline?: boolean }) {
  if (inline) return <>{inlineCode(text)}</>;
  const blocks = text.split(/```\n?/);
  return (
    <>
      {blocks.map((b, i) =>
        i % 2 === 1 ? (
          <pre key={i} className="pseudo pseudo-inline">
            {b.replace(/\n$/, "")}
          </pre>
        ) : (
          b
            .split("\n")
            .filter((line, j, arr) => line || (j > 0 && j < arr.length - 1))
            .map((line, j) => <p key={`${i}-${j}`}>{inlineCode(line)}</p>)
        ),
      )}
    </>
  );
}
