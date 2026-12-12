import type { FigureCardData } from "@/content/cards";

// 図解カード。アルゴリズム（algo）は擬似言語の抜粋、構成図（figure）は等幅の図を載せる。
export function FigureCard({ c, serial }: { c: FigureCardData; serial?: number }) {
  return (
    <article className={`case-card figure-card figure-card-${c.category}`}>
      <div className="case-card-top">
        <span className="case-card-no">{serial ? `No.${String(serial).padStart(3, "0")}` : "FIGURE CARD"}</span>
        <span className="case-card-stars" aria-label={`重要度 ${c.rarity}`}>
          {"★".repeat(c.rarity)}
          {"☆".repeat(3 - c.rarity)}
        </span>
      </div>
      <h3 className="case-card-name">{c.name}</h3>
      <div className="case-card-field">{c.field}</div>
      {c.figure && (
        <pre className="figure-card-art" aria-label={`${c.name}の図`}>
          {c.figure}
        </pre>
      )}
      {c.code && <pre className="figure-card-code">{c.code}</pre>}
      <p className="case-card-holding">{c.summary}</p>
      <div className="case-card-seal" aria-hidden>
        {c.category === "algo" ? "算" : "図"}
      </div>
    </article>
  );
}
