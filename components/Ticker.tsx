// ヘッダー下を流れる「今日のログ」。ターミナル風に、基本情報で必ず使う定義・事実を1行ずつ流す。
// 内容は定義として確かなものだけを書く（規格名・数値は出典で確認できるもの）。
const LOGS: [string, string][] = [
  ["INFO", "1バイト ＝ 8ビット。8ビットで 256 通りを表せる"],
  ["INFO", "2進数の 1010 は 10進数の 10"],
  ["INFO", "負の数は「2の補数」で表す：ビットを反転して 1 を足す"],
  ["INFO", "稼働率 ＝ MTBF ÷（MTBF ＋ MTTR）"],
  ["INFO", "OSI参照モデルは 7 層。IPはネットワーク層、TCPはトランスポート層"],
  ["INFO", "IPv4アドレスは 32 ビット、IPv6アドレスは 128 ビット"],
  ["INFO", "情報セキュリティの3要素：機密性・完全性・可用性（CIA）"],
  ["INFO", "スタックは後入れ先出し（LIFO）、キューは先入れ先出し（FIFO）"],
  ["INFO", "二分探索の比較回数は、およそ log₂N 回"],
  ["INFO", "トランザクションのACID特性：原子性・一貫性・独立性・耐久性"],
];

export function Ticker() {
  const items = [...LOGS, ...LOGS];
  return (
    <div className="ticker" aria-label="今日のログ">
      <div className="ticker-label">今日のログ</div>
      <div className="ticker-window">
        <div className="ticker-track">
          {items.map(([level, text], i) => (
            <span key={i} className="ticker-item" aria-hidden={i >= LOGS.length}>
              <b>[{level}]</b> {text}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}
