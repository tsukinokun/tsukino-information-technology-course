// 図解カードのデータ。レッスンの frontmatter の `card:` からこの id を参照する。
// algo（アルゴリズム）は擬似言語の短い抜粋を、figure（構成図）は等幅の図を載せる。
// 図や数値は、教科書的に確かな内容だけを書くこと。擬似言語は IPA の擬似言語の記法に合わせる。

import { CARDS_INTRO } from "./cards-intro";
import { CARDS_THEORY } from "./cards-theory";
import { CARDS_HW } from "./cards-hw";
import { CARDS_DBNET } from "./cards-dbnet";
import { CARDS_SECDEV } from "./cards-secdev";
import { CARDS_MGMT } from "./cards-mgmt";
import { CARDS_STRATEGY } from "./cards-strategy";
import { CARDS_KAMOKUB } from "./cards-kamokub";
import { CARDS_FINAL } from "./cards-final";
import { CARDS_ADV } from "./cards-adv";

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

// 科目ごとのカードは cards-<科目>.ts に分けて置き、ここでまとめる
export const CARDS: FigureCardData[] = [...CARDS_INTRO, ...CARDS_THEORY, ...CARDS_HW, ...CARDS_DBNET, ...CARDS_SECDEV, ...CARDS_MGMT, ...CARDS_STRATEGY, ...CARDS_KAMOKUB, ...CARDS_FINAL, ...CARDS_ADV];

export function findCard(id?: string): FigureCardData | undefined {
  return id ? CARDS.find((c) => c.id === id) : undefined;
}
