// 図解カード：第5部 総仕上げ
import type { FigureCardData } from "./cards";

export const CARDS_FINAL: FigureCardData[] = [
  {
    id: "formula-sheet",
    name: "計算公式の一覧",
    category: "figure",
    field: "総仕上げ／計算",
    figure: [
      " 実効 = h×C + (1-h)×M",
      " 稼働率 = MTBF/(MTBF+MTTR)",
      " 並列 = 1-(1-A)(1-B)",
      " 画像 = 横×縦×bit/8",
      " ホスト数 = 2^h - 2",
      " SV = EV-PV  CV = EV-AC",
      " 三点 = (楽+4最+悲)/6",
      " 分岐点 = 固定費/(1-変動費率)",
    ].join("\n"),
    summary:
      "試験に出る主な計算の公式。電卓は使えないので、単位をそろえ、途中に単位を書きながら手で計算する。計算が重いときは選択肢から逆算する。",
    rarity: 3,
  },
];
