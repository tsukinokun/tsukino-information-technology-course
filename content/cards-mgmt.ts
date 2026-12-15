// 図解カード：第2部 マネジメント系
import type { FigureCardData } from "./cards";

export const CARDS_MGMT: FigureCardData[] = [
  {
    id: "critical-path",
    name: "クリティカルパス",
    category: "figure",
    field: "マネジメント系／プロジェクトマネジメント",
    figure: [
      "        B(4)",
      "  A(3) ┌──┐ D(3)",
      " ○──○    ○──○",
      "       └──┘",
      "        C(2)",
      "",
      " A→B→D = 10日 ← 最長",
      " A→C→D =  8日 (C の余裕 2日)",
    ].join("\n"),
    summary:
      "全体の日数はいちばん長い経路（クリティカルパス）で決まる。クリティカルパス上の作業の余裕は0。短縮はクラッシング（資源追加）かファストトラッキング（並行化）で行う。",
    rarity: 3,
  },
  {
    id: "evm",
    name: "EVM",
    category: "figure",
    field: "マネジメント系／プロジェクトマネジメント",
    figure: [
      " PV 予定の価値  EV 出来高",
      " AC 実コスト",
      "",
      " SV = EV - PV  (−なら遅れ)",
      " CV = EV - AC  (−なら超過)",
      " SPI = EV / PV  CPI = EV / AC",
      "",
      " EVが主役",
    ].join("\n"),
    summary:
      "EVMは進捗と費用をお金で比べる。PVは予定、EVは実際に終わった作業の価値、ACは実際の費用。SVとCVはEVから引き、SPIとCPIはEVを割る。1より小さいと悪い。",
    rarity: 3,
  },
];
