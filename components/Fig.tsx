// 図版。本文に <Fig name="cpu-inside" title="CPUの中" /> と書くと、
// content/figures/<name>.svg を埋め込む（scripts/figures.py が生成する。テーマの色に追従する）。
// 写真などの画像は <Fig src="/figures/xxx.jpg" title="…" credit="出典" /> で載せる。
import fs from "node:fs";
import path from "node:path";

export function Fig({
  name,
  src,
  title,
  note,
  credit,
}: {
  name?: string;
  src?: string;
  title?: string;
  note?: string;
  credit?: string;
}) {
  let svg = "";
  if (name) {
    const file = path.join(process.cwd(), "content/figures", `${name}.svg`);
    svg = fs.existsSync(file) ? fs.readFileSync(file, "utf8") : "";
  }
  return (
    <figure className="diagram fig">
      {title && (
        <figcaption className="diagram-title">
          <span className="block-tag">図</span> {title}
        </figcaption>
      )}
      {name &&
        (svg ? (
          <div className="fig-svg" role="img" aria-label={title} dangerouslySetInnerHTML={{ __html: svg }} />
        ) : (
          <p className="diagram-note">図 {name} が見つかりません</p>
        ))}
      {src && (
        // eslint-disable-next-line @next/next/no-img-element
        <img className="fig-img" src={src} alt={title ?? ""} loading="lazy" />
      )}
      {note && <p className="diagram-note">{note}</p>}
      {credit && <p className="diagram-note fig-credit">出典：{credit}</p>}
    </figure>
  );
}
