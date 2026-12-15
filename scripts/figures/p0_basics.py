# 第0部・基礎理論・コンピュータ構成要素の図版
import math
from lib import Fig, place

# ---- 情報システム：コンビニのPOS ----
f = Fig("pos-system", 640, 230)
f.box(20, 40, 130, 60, "レジ（POS端末）", "ac", sub="何が・いつ・いくつ")
f.box(255, 40, 130, 60, "本部のサーバ", "bx", sub="売上を集計")
f.box(490, 20, 130, 50, "発注", "bx", sub="足りない商品を")
f.box(490, 100, 130, 50, "分析", "bx", sub="売れ筋・時間帯")
f.box(255, 150, 130, 50, "配送センター", "bx")
f.arrow(150, 70, 255, 70, "売上データ")
f.arrow(385, 60, 490, 45)
f.arrow(385, 80, 490, 125)
f.parrow([(555, 70), (555, 88), (440, 88), (440, 175), (385, 175)], "商品を届ける", lpt=(470, 190))
f.parrow([(255, 175), (85, 175), (85, 100)], "店へ配送", lpt=(170, 190))
f.save()
place("it-work", "情報システムは身の回りにある", "pos-system", "コンビニのPOSシステムのデータの流れ")

# ---- 試験の構成 ----
f = Fig("fe-structure", 620, 250)
f.box(20, 20, 240, 120, "", "bx")
f.text(140, 45, "科目A", "b", size=17)
f.text(140, 78, "90分・60問")
f.text(140, 104, "四肢択一", "s")
f.text(140, 122, "テクノロジ・マネジメント・ストラテジ", "s", size=11)
f.box(20, 160, 240, 70, "", "bx")
f.text(140, 183, "科目B", "b", size=17)
f.text(140, 211, "100分・20問　アルゴリズム・セキュリティ", "s", size=11)
f.box(300, 50, 130, 50, "評価点 600点以上", "ac", size=13)
f.box(300, 170, 130, 50, "評価点 600点以上", "ac", size=13)
f.arrow(260, 80, 300, 75)
f.arrow(260, 195, 300, 195)
f.box(490, 100, 110, 60, "合格", "ac", cls="b", size=18)
f.parrow([(430, 75), (460, 75), (460, 120), (490, 120)])
f.parrow([(430, 195), (460, 195), (460, 140), (490, 140)])
f.text(462, 130, "かつ", "s", anchor="end")
f.save()
place("fe-exam", "合格の基準", "fe-structure", "科目Aと科目Bの両方が600点以上で合格")

# ---- 浮動小数点数の形 ----
f = Fig("float-format", 620, 190)
f.text(20, 30, "単精度（32ビット）", "b", anchor="start")
x0, W = 20, 580
f.box(x0, 45, 30, 40, "符号", "wn", size=11, rx=0)
f.box(x0 + 30, 45, 150, 40, "指数部 8", "ac", rx=0)
f.box(x0 + 180, 45, W - 180, 40, "仮数部 23", "bx", rx=0)
f.text(20, 115, "倍精度（64ビット）", "b", anchor="start")
f.box(x0, 130, 30, 40, "符号", "wn", size=11, rx=0)
f.box(x0 + 30, 130, 170, 40, "指数部 11", "ac", rx=0)
f.box(x0 + 200, 130, W - 200, 40, "仮数部 52", "bx", rx=0)
f.save()
place("floating-point", "コンピュータでの形", "float-format", "IEEE 754 のビットの分け方",
      note="（－1）^符号 × 仮数 × 2^指数。仮数部が長いほど精度が高く、指数部が長いほど範囲が広い")

# ---- 木の用語 ----
def tree(f, nodes, edges, r=19, kinds=None, ecls=None):
    for a, b in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        f.line(x1 + ux * r, y1 + uy * r, x2 - ux * r, y2 - uy * r, (ecls or {}).get((a, b), "ln"))
    for k, (x, y) in nodes.items():
        f.circle(x, y, r, k, (kinds or {}).get(k, "pl"), cls="m b")

N = {"50": (200, 40), "30": (120, 110), "70": (280, 110), "20": (75, 180), "40": (165, 180), "60": (235, 180), "80": (325, 180)}
E = [("50", "30"), ("50", "70"), ("30", "20"), ("30", "40"), ("70", "60"), ("70", "80")]
f = Fig("tree-terms", 620, 230)
tree(f, N, E, kinds={"50": "ac", "20": "wn", "40": "wn", "60": "wn", "80": "wn"})
f.arrow(270, 30, 222, 36, None)
f.text(276, 30, "根（ルート）", "s", anchor="start")
f.text(200, 215, "葉（リーフ）：子がない", "s")
f.text(140, 75, "枝", "s")
for d, y in ((0, 40), (1, 110), (2, 180)):
    f.line(380, y, 395, y, "ln mu")
    f.text(402, y, f"深さ {d}", "s", anchor="start")
f.box(470, 85, 140, 50, "30 は 20 と 40 の親", "pl", size=12, sub="20 と 40 は 30 の子")
f.save()
place("tree", "木の用語", "tree-terms", "木の用語（2分探索木の例）")

f = Fig("tree-search", 620, 230)
tree(f, N, E, kinds={"50": "ac", "30": "ac", "40": "ac"}, ecls={("50", "30"): "ln gr", ("30", "40"): "ln gr"})
f.text(105, 72, "40 ＜ 50 → 左", "g", anchor="end")
f.text(165, 212, "40 ＞ 30 → 右", "g")
f.box(420, 60, 190, 100, "", "pl")
f.text(515, 85, "比べるたびに", "s")
f.text(515, 108, "探す範囲が半分になる")
f.text(515, 135, "7個なら最大3回で見つかる", "s")
f.save()
place("tree", "2分木", "tree-search", "2分探索木で 40 を探す")

# ---- 集合（ベン図） ----
f = Fig("set-venn", 640, 200)
titles = ["A ∪ B（和集合）", "A ∩ B（積集合）", "Ā（補集合）", "A － B（差集合）"]
for i, t in enumerate(titles):
    ox = 10 + i * 158
    cx1, cx2, cy, R = ox + 55, ox + 95, 95, 38
    f.rect(ox, 40, 150, 110, "pl", 0)
    cid = f"set-venn-{i}"
    if i == 0:
        f.circle(cx1, cy, R, "", "ac").circle(cx2, cy, R, "", "ac")
    elif i == 1:
        f.raw(f'<clipPath id="{cid}"><circle cx="{cx2}" cy="{cy}" r="{R}"/></clipPath>')
        f.raw(f'<circle cx="{cx1}" cy="{cy}" r="{R}" class="ac" clip-path="url(#{cid})"/>')
    elif i == 2:
        f.rect(ox, 40, 150, 110, "ac", 0)
        f.circle(cx1, cy, R, "", "pl")
    else:
        f.circle(cx1, cy, R, "", "ac")
        f.raw(f'<clipPath id="{cid}"><circle cx="{cx1}" cy="{cy}" r="{R}"/></clipPath>')
        f.raw(f'<circle cx="{cx2}" cy="{cy}" r="{R}" class="pl" clip-path="url(#{cid})"/>')
    f.circle(cx1, cy, R, "", "nf").circle(cx2, cy, R, "", "nf")
    f.text(cx1 - 14, cy, "A", "b").text(cx2 + 14, cy, "B", "b")
    f.text(ox + 75, 22, t, "b", size=13)
    f.text(ox + 75, 170, ["OR", "AND", "NOT", "A AND (NOT B)"][i], "s m")
f.save()
place("set", "集合の基本", "set-venn", "ベン図で見る集合（塗った部分）")

# ---- オートマトン ----
f = Fig("automaton-even", 600, 210)
ex, ox_, cy = 200, 400, 115
f.arrow(95, cy, 160, cy, "開始", loff=(0, -12))
f.circle(ex, cy, 40, "偶", "ac", cls="b", size=18)
f.circle(ex, cy, 33, "", "nf")
f.circle(ox_, cy, 40, "奇", "pl", cls="b", size=18)
f.curve(236, 98, 300, 60, 364, 98, cls="", lpt=(300, 68), label="1")
f.curve(364, 132, 300, 170, 236, 132, cls="", lpt=(300, 162), label="1")
f.curve(185, 78, 200, 20, 215, 78, lpt=(200, 35), label="0")
f.curve(385, 78, 400, 20, 415, 78, lpt=(400, 35), label="0")
f.text(200, 180, "初期状態・受理状態（二重丸）", "s")
f.text(470, cy, "1を読むと入れ替わる\n0では変わらない", "s", anchor="start")
f.save()
place("automaton", "文字列を受け付けるオートマトン", "automaton-even", "1の個数が偶数の文字列を受け付ける状態遷移図", at="start")

# ---- 配列とリストの挿入 ----
f = Fig("array-insert", 640, 250)
f.text(20, 20, "配列：15 を入れるには、20 以降を1つずつ後ろへずらす", "b", anchor="start", size=13)
f.cells(20, 45, ["10", "20", "30", "40", ""], cw=56, kinds={1: "wn", 2: "wn", 3: "wn"})
for i in (3, 2, 1):
    f.curve(20 + i * 56 + 28, 82, 20 + i * 56 + 56, 100, 20 + (i + 1) * 56 + 28, 82, cls="am")
f.text(320, 62, "→ 空いた所に 15", "s", anchor="start")
f.text(20, 140, "リスト：ポインタ（次）をつなぎ替えるだけ", "b", anchor="start", size=13)
for x, v in ((20, "10"), (330, "20"), (500, "30")):
    f.box(x, 165, 46, 36, v, "pl", cls="m", rx=0).box(x + 46, 165, 30, 36, "", "bx", rx=0)
f.box(170, 205, 46, 36, "15", "ac", cls="m", rx=0).box(216, 205, 30, 36, "", "ac", rx=0)
f.arrow(81, 180, 330, 180, cls="d")
f.text(205, 168, "×", "r")
f.parrow([(81, 192), (130, 223), (170, 223)], cls="gr")
f.parrow([(231, 223), (290, 223), (345, 201)], cls="gr")
f.arrow(391, 183, 500, 183)
f.text(600, 183, "…", "s")
f.save()
place("array-list", "得意なことが違う", "array-insert", "途中に 15 を入れるとき（10 と 20 の間）")

# ---- CPU の中 ----
f = Fig("cpu-inside", 640, 260)
f.box(20, 20, 380, 220, "", "nf", rx=10)
f.text(40, 40, "CPU", "b", anchor="start", size=16)
f.box(40, 60, 160, 60, "制御装置", "ac", sub="取り出し・解読・指示")
f.box(220, 60, 160, 60, "演算装置（ALU）", "bx", sub="計算・比較")
f.box(40, 140, 340, 80, "", "pl")
f.text(210, 155, "レジスタ（とても速く小さい記憶）", "s")
for i, (t, sub) in enumerate([("PC", "次の命令の番地"), ("命令レジスタ", "いまの命令"), ("汎用レジスタ", "データ・結果")]):
    f.box(52 + i * 110, 170, 100, 40, t, "wn" if i == 0 else "bx", size=12)
    f.text(102 + i * 110, 228, sub, "s", size=10)
f.box(480, 50, 140, 180, "", "bx")
f.text(550, 70, "主記憶", "b")
for i, t in enumerate(["100: 命令", "101: 命令", "102: 命令", "200: データ", "201: データ"]):
    f.box(495, 85 + i * 27, 110, 25, t, "pl", cls="m", size=11, rx=0)
f.arrow(400, 90, 480, 90, "命令を取り出す", loff=(0, -10))
f.arrow(480, 190, 400, 190, both=True, label="データの読み書き", loff=(0, -10))
f.save()
place("cpu", "CPUの中身", "cpu-inside", "CPUの中と主記憶")

# ---- パイプライン ----
f = Fig("pipeline-gantt", 640, 250)
stages = ["取出", "解読", "実行", "書込"]
kinds = ["ac", "bx", "wn", "pl"]
cw = 40
f.text(20, 18, "パイプラインなし（12クロック）", "b", anchor="start", size=13)
for n in range(3):
    for s in range(4):
        f.box(110 + (n * 4 + s) * cw, 32 + n * 26, cw, 24, stages[s], kinds[s], size=11, rx=0)
    f.text(100, 44 + n * 26, f"命令{n + 1}", "s", anchor="end")
f.text(20, 128, "パイプラインあり（6クロック）", "b", anchor="start", size=13)
for n in range(3):
    for s in range(4):
        f.box(110 + (n + s) * cw, 142 + n * 26, cw, 24, stages[s], kinds[s], size=11, rx=0)
    f.text(100, 154 + n * 26, f"命令{n + 1}", "s", anchor="end")
f.arrow(110, 232, 110 + 12 * cw, 232, None)
f.text(110 + 12 * cw, 244, "時間", "s", anchor="end")
f.save()
place("pipeline", "パイプライン処理", "pipeline-gantt", "段階をずらして重ねると、全体が短くなる")

# ---- キャッシュ ----
f = Fig("cache-hit", 640, 210)
f.box(20, 70, 110, 70, "CPU", "bx", cls="b")
f.box(250, 70, 130, 70, "キャッシュ", "ac", sub="小さく速い")
f.box(500, 70, 120, 70, "主記憶", "bx", sub="大きく遅い")
f.arrow(130, 95, 250, 95, "読みたい", loff=(0, -12))
f.arrow(250, 118, 130, 118, "ヒット：すぐ返す", cls="gr", loff=(0, 14), lcls="g")
f.arrow(380, 95, 500, 95, "ミス：取りに行く", cls="am", loff=(0, -12))
f.arrow(500, 118, 380, 118, "コピーして残す", cls="am", loff=(0, 14))
f.text(320, 185, "実効アクセス時間 ＝ ヒット率 × キャッシュ ＋（1 － ヒット率）× 主記憶", "s")
f.save()
place("cache", "ヒットとミス", "cache-hit", "キャッシュのヒットとミス")

# ---- HDD ----
f = Fig("hdd", 640, 280)
cx, cy = 150, 140
f.circle(cx, cy, 120, "", "bx")
for r in (100, 80, 60, 40):
    f.circle(cx, cy, r, "", "nf")
a1, a2 = math.radians(-40), math.radians(-5)
p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
(x1, y1), (x2, y2), (x3, y3), (x4, y4) = p(100, a1), p(100, a2), p(80, a2), p(80, a1)
f.path(f"M{x1:.1f},{y1:.1f} A100,100 0 0 1 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} A80,80 0 0 0 {x4:.1f},{y4:.1f} Z", "ac")
f.circle(cx, cy, 14, "", "pl")
hx, hy = p(90, math.radians(-22))
f.line(330, 40, hx, hy, "ln am")
f.circle(330, 40, 8, "", "wn")
f.circle(hx, hy, 4, "", "wn")
f.curve(40, 230, 20, 140, 50, 60, lpt=(14, 150), label="回転")
f.text(400, 30, "ヘッド（アーム）", "s", anchor="start")
f.arrow(395, 30, 340, 38)
f.text(400, 75, "セクタ：読み書きの最小単位", "s", anchor="start")
f.arrow(395, 75, 236, 96)
f.text(400, 120, "トラック：同心円の記録の道", "s", anchor="start")
f.arrow(395, 120, 248, 152)
f.box(380, 160, 240, 100, "", "pl")
f.text(500, 180, "平均アクセス時間", "b", size=13)
f.text(500, 205, "シーク時間（ヘッドを動かす）", "s")
f.text(500, 225, "＋ 平均回転待ち時間（半回転）", "s")
f.text(500, 245, "＋ データ転送時間", "s")
f.save()
place("storage", "HDD のしくみ", "hdd", "磁気ディスク（HDD）を上から見た図")

# ---- シリアルとパラレル ----
f = Fig("serial-parallel", 640, 250)
f.text(20, 20, "シリアル伝送：1本の線で1ビットずつ順に", "b", anchor="start", size=13)
f.box(20, 40, 70, 40, "送信", "bx").box(550, 40, 70, 40, "受信", "bx")
f.arrow(90, 60, 550, 60)
for i, b in enumerate("10110010"):
    f.box(150 + i * 42, 47, 30, 26, b, "ac", cls="m", rx=3)
f.text(20, 110, "パラレル伝送：複数の線で同時に", "b", anchor="start", size=13)
f.box(20, 125, 70, 95, "送信", "bx").box(550, 125, 70, 95, "受信", "bx")
for i, b in enumerate("1011"):
    y = 137 + i * 23
    f.arrow(90, y, 550, y)
    f.box(300, y - 10, 30, 20, b, "ac", cls="m", rx=3)
f.text(320, 238, "高速にすると、線ごとの信号のずれが問題になる", "s")
f.save()
place("io", "シリアルとパラレル", "serial-parallel", "シリアル伝送とパラレル伝送")
