// 図解カードのデータ。レッスンの frontmatter の `card:` からこの id を参照する。
// algo（アルゴリズム）は擬似言語の短い抜粋を、figure（構成図）は等幅の図を載せる。
// 図や数値は、教科書的に確かな内容だけを書くこと。擬似言語は IPA の擬似言語の記法に合わせる。

export type FigureCardData = {
  id: string;
  name: string; // カードの名前
  category: "algo" | "figure"; // アルゴリズム／構成図
  field: string; // 分野（シラバスの大分類・中分類）
  figure?: string; // 等幅で描く図（半角で揃える）
  code?: string; // 擬似言語の抜粋
  summary: string; // 要点（講座の言葉で短く）
  rarity: 1 | 2 | 3; // ★の数（試験での重要度）
};

export const CARDS: FigureCardData[] = [
  {
    id: "five-units",
    name: "コンピュータの五大装置",
    category: "figure",
    field: "テクノロジ系／コンピュータ構成要素",
    figure: [
      "        +--------------+",
      "        |   制御装置   |",
      "        +------+-------+",
      "               | 指示",
      " +------+  +---v----+  +------+",
      " | 入力 |->| 記憶   |->| 出力 |",
      " +------+  +---^----+  +------+",
      "               |",
      "        +------v-------+",
      "        |   演算装置   |",
      "        +--------------+",
    ].join("\n"),
    summary:
      "コンピュータは入力・記憶・演算・制御・出力の5つの装置でできている。制御装置と演算装置をまとめたものがCPU。プログラムもデータも主記憶に置いて動かす（プログラム内蔵方式）。",
    rarity: 3,
  },
  {
    id: "binary-weights",
    name: "2進数の桁の重み",
    category: "figure",
    field: "テクノロジ系／基礎理論",
    figure: [
      " 重み  128 64 32 16  8  4  2  1",
      " 2進数   0  1  0  0  1  0  1  1",
      "            |        |     |  |",
      "           64   +    8  +  2 +1 = 75",
    ].join("\n"),
    summary:
      "2進数は右の桁から 1, 2, 4, 8 … と、桁が一つ上がるごとに重みが2倍になる。1が立っている桁の重みを足せば10進数になる。nビットで表せるのは 2のn乗 通り。",
    rarity: 3,
  },
];

export function findCard(id?: string): FigureCardData | undefined {
  return id ? CARDS.find((c) => c.id === id) : undefined;
}
