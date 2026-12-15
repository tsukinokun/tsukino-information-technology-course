# マネジメント系・ストラテジ系の図版
import math
from lib import Fig, place

# ---- WBS ----
f = Fig("wbs-tree", 640, 230)
f.box(240, 15, 160, 40, "Webサイト制作", "ac", cls="b")
kids = [("設計", 120, ["画面設計", "DB設計"]), ("開発", 380, ["トップページ", "会員登録機能"]), ("テスト", 570, [])]
f.line(320, 55, 320, 75)
f.line(120, 75, 570, 75)
for t, x, gs in kids:
    f.line(x, 75, x, 90)
    f.box(x - 55, 90, 110, 36, t, "bx" if gs else "wn")
    if gs:
        f.line(x, 126, x, 145)
        f.line(x - 60, 145, x + 60, 145)
        for i, g in enumerate(gs):
            gx = x - 60 + i * 120
            f.line(gx, 145, gx, 160)
            f.box(gx - 55, 160, 110, 34, g, "wn", size=13)
f.text(320, 215, "それ以上分けない作業の単位（色つき）＝ ワークパッケージ", "s")
f.save()
place("wbs", "WBS", "wbs-tree", "Webサイト制作のWBS")

# ---- アローダイアグラム ----
f = Fig("arrow-diagram", 640, 250)
P = {1: (60, 105), 2: (210, 105), 3: (430, 105), 4: (580, 105)}
for n, (x, y) in P.items():
    f.circle(x, y, 20, str(n), "pl", cls="b m")
f.arrow(80, 105, 190, 105, "A（3日）", cls="gr", lcls="g")
f.curve(225, 90, 320, 15, 413, 90, cls="gr", lpt=(320, 40), label="B（4日）", lcls="g")
f.curve(225, 120, 320, 195, 413, 120, lpt=(320, 170), label="C（2日）")
f.arrow(450, 105, 560, 105, "D（3日）", cls="gr", lcls="g")
f.text(320, 225, "A→B→D ＝ 10日（クリティカルパス）　A→C→D ＝ 8日（C に余裕 2日）", "s")
f.save()
place("arrow", "クリティカルパス", "arrow-diagram", "アローダイアグラムとクリティカルパス（緑）")

# ---- EVM ----
f = Fig("evm-chart", 640, 270)
x0, y0 = 60, 230
f.axes(x0, y0, 540, 210, "時間", "金額")
def curve(fn, t1, cls):
    pts = [(x0 + t * 5, y0 - fn(t)) for t in range(0, t1 + 1)]
    f.poly(pts, cls)
    return pts[-1]
pv = lambda t: 190 / (1 + math.exp(-(t - 50) / 12))
ev = lambda t: pv(t) * 0.8
ac = lambda t: pv(t) * 1.05
now = 60
curve(pv, 100, "ln mu d")
p = curve(pv, now, "ln")
e = curve(ev, now, "ln gr")
a = curve(ac, now, "ln rd")
f.line(x0 + now * 5, y0, x0 + now * 5, 20, "ln mu")
f.text(x0 + now * 5, y0 + 14, "現時点", "s")
f.text(p[0] - 6, p[1] + 2, "PV（計画）", "b", anchor="end", size=12)
f.text(a[0] + 8, a[1] - 8, "AC（実コスト）", "r", anchor="start", size=12)
f.text(e[0] + 8, e[1] + 4, "EV（出来高）", "g", anchor="start", size=12)
f.text(80, 40, "SV ＝ EV － PV（マイナスなら遅れ）", "s", anchor="start")
f.text(80, 62, "CV ＝ EV － AC（マイナスなら超過）", "s", anchor="start")
f.save()
place("evm", "進捗を見える化する図", "evm-chart", "EVM の3つの値の推移（遅れていて、費用も超過している例）")

# ---- SWOT ----
f = Fig("swot", 640, 260)
cells = [("S 強み", "Strength", "ac"), ("W 弱み", "Weakness", "wn"), ("O 機会", "Opportunity", "ac"), ("T 脅威", "Threat", "wn")]
for i, (t, e, k) in enumerate(cells):
    x, y = 140 + (i % 2) * 220, 40 + (i // 2) * 100
    f.box(x, y, 210, 90, "", k, rx=4)
    f.text(x + 105, y + 35, t, "b", size=17)
    f.text(x + 105, y + 62, e, "s")
f.text(245, 22, "プラスの要因", "s").text(465, 22, "マイナスの要因", "s")
f.text(125, 85, "内部環境\n（自社）", "s", anchor="end")
f.text(125, 185, "外部環境\n（市場・社会）", "s", anchor="end")
f.text(355, 250, "自社でコントロールできるのが内部、できないのが外部", "s")
f.save()
place("business-strategy", "SWOT分析", "swot", "SWOT分析の4つのマス")

# ---- PPM ----
f = Fig("ppm-matrix", 640, 280)
x0, y0, W, H = 120, 240, 420, 210
f.rect(x0, y0 - H, W, H, "pl", 0)
f.line(x0 + W / 2, y0 - H, x0 + W / 2, y0, "ln mu").line(x0, y0 - H / 2, x0 + W, y0 - H / 2, "ln mu")
q = [("花形", "投資も必要", "ac", 0, 0), ("問題児", "育てるか撤退か", "wn", 1, 0), ("金のなる木", "お金を稼ぐ", "ac", 0, 1), ("負け犬", "撤退を検討", "bx", 1, 1)]
for t, s, k, cx, cy in q:
    x, y = x0 + W / 4 + cx * W / 2, y0 - H * 3 / 4 + cy * H / 2
    f.ellipse(x, y, 70, 34, k)
    f.text(x, y - 8, t, "b").text(x, y + 12, s, "s")
f.curve(x0 + W / 4 + 40, y0 - H / 4 - 34, x0 + W / 2, y0 - H / 2, x0 + 3 * W / 4 - 40, y0 - 3 * H / 4 + 34, cls="gr")
f.text(x0 + W / 2 + 10, y0 - H / 2 + 14, "資金を回す", "g", anchor="start", size=12)
f.text(x0 - 10, y0 - H * 3 / 4, "高", "s", anchor="end").text(x0 - 10, y0 - H / 4, "低", "s", anchor="end")
f.text(x0 - 40, y0 - H / 2, "市場\n成長率", "s")
f.text(x0 + W / 4, y0 + 14, "高", "s").text(x0 + 3 * W / 4, y0 + 14, "低", "s")
f.text(x0 + W / 2, y0 + 32, "市場占有率（シェア）", "s")
f.save()
place("ppm", "PPM（プロダクトポートフォリオマネジメント）", "ppm-matrix", "PPM：市場成長率と市場占有率で4つに分ける")

# ---- プロダクトライフサイクル ----
f = Fig("plc", 640, 240)
x0, y0 = 40, 200
f.axes(x0, y0, 580, 180, "時間", "売上")
pts = []
for i in range(0, 551):
    t = i / 550
    L = lambda u: 1 / (1 + math.exp(-(u - 0.32) / 0.06))
    v = 160 * math.exp(-((t - 0.55) / 0.25) ** 2) if t > 0.55 else 160 * L(t) / L(0.55)
    pts.append((x0 + i, y0 - v))
f.poly(pts, "ln gr")
for t, x1, x2 in (("導入期", 0, 120), ("成長期", 120, 250), ("成熟期", 250, 400), ("衰退期", 400, 560)):
    f.line(x0 + x2, y0, x0 + x2, 30, "ln mu d")
    f.text(x0 + (x1 + x2) / 2, 25, t, "b", size=13)
f.text(x0 + 60, y0 - 30, "知ってもらう", "s")
f.text(x0 + 185, y0 - 30, "売上が伸びる", "s")
f.text(x0 + 325, y0 - 30, "競争が激しい", "s")
f.text(x0 + 480, y0 - 30, "撤退も検討", "s")
f.save()
place("ppm", "プロダクトライフサイクル", "plc", "プロダクトライフサイクル", at="start")

# ---- 魔の川・死の谷・ダーウィンの海 ----
f = Fig("death-valley", 640, 200)
st = ["研究", "開発", "事業化", "産業化"]
for i, t in enumerate(st):
    f.box(20 + i * 165, 30, 110, 46, t, "ac" if i == 3 else "bx", cls="b")
walls = ["魔の川", "死の谷", "ダーウィンの海"]
subs = ["研究を製品開発へ", "製品を事業に（資金不足など）", "市場の競争を生き残る"]
for i, (w, s) in enumerate(zip(walls, subs)):
    x = 130 + i * 165 + 27
    f.path(f"M{x-25},90 Q{x},150 {x+25},90", "ln am")
    f.text(x, 145, w, "b", size=12)
    f.text(x, 175, s, "s", size=11)
    f.arrow(x - 25, 53, x + 30, 53)
f.save()
place("tech-strategy", "研究から事業化までの壁", "death-valley", "研究から事業化までの3つの壁")

# ---- ロングテール ----
f = Fig("long-tail", 640, 230)
x0, y0 = 50, 190
f.axes(x0, y0, 570, 170, "商品（売れる順）", "売上")
for i in range(56):
    v = 150 / (1 + i * 0.35)
    k = "ac" if i >= 10 else "bx"
    f.rect(x0 + 5 + i * 10, y0 - v, 8, v, k, 0)
f.text(170, 40, "← よく売れる少数の商品", "s", anchor="start")
f.text(400, 120, "売れる数は少ないが種類が多い\n合計すると大きな売上（ロングテール）", "g", size=12)
f.save()
place("e-business", "電子商取引（EC）", "long-tail", "ロングテール：品ぞろえの多いネット通販で効く")

# ---- 組織の形 ----
f = Fig("org-structures", 640, 250)
def org(ox, title, kids, kind="bx"):
    f.text(ox + 95, 18, title, "b", size=13)
    f.box(ox + 55, 35, 80, 30, "社長", "ac", size=12)
    f.line(ox + 95, 65, ox + 95, 80)
    f.line(ox + 30, 80, ox + 160, 80)
    for i, k in enumerate(kids):
        x = ox + 30 + i * 65
        f.line(x, 80, x, 92)
        f.box(x - 30, 92, 60, 30, k, kind, size=11)
org(10, "職能別組織", ["営業", "製造", "経理"])
org(225, "事業部制組織", ["家電", "車載", "医療"], "wn")
f.text(510, 18, "マトリックス組織", "b", size=13)
for i, t in enumerate(["営業", "製造", "経理"]):
    f.box(460 + i * 55, 35, 50, 28, t, "bx", size=11)
for j, t in enumerate(["家電", "車載"]):
    f.box(410, 75 + j * 45, 45, 30, t, "wn", size=11)
for i in range(3):
    for j in range(2):
        f.line(485 + i * 55, 63, 485 + i * 55, 81 + j * 45, "ln mu")
        f.line(455, 90 + j * 45, 476 + i * 55, 90 + j * 45, "ln mu")
        f.circle(485 + i * 55, 90 + j * 45, 9, "", "pl")
f.text(100, 150, "仕事の種類で分ける", "s")
f.text(320, 150, "製品・地域ごとに\n利益に責任をもつ", "s")
f.text(520, 190, "1人に上司が2人\n（職能と事業）", "s")
f.save()
place("org", "組織の形", "org-structures", "職能別・事業部制・マトリックスの組織")

# ---- 貸借対照表 ----
f = Fig("bs-chart", 640, 240)
f.box(120, 30, 200, 180, "", "ac", rx=0)
f.text(220, 105, "資産", "b", size=18)
f.text(220, 135, "現金・売掛金・商品\n建物・機械", "s")
f.box(320, 30, 200, 100, "", "wn", rx=0)
f.text(420, 70, "負債", "b", size=17)
f.text(420, 98, "借入金・買掛金（返す）", "s")
f.box(320, 130, 200, 80, "", "bx", rx=0)
f.text(420, 160, "純資産", "b", size=17)
f.text(420, 186, "資本金など（返さない）", "s")
f.text(220, 18, "資金の使いみち", "s").text(420, 18, "資金の集め方", "s")
f.text(320, 228, "資産 ＝ 負債 ＋ 純資産（左右の合計は一致する）", "s")
f.save()
place("accounting", "貸借対照表（B/S）", "bs-chart", "貸借対照表（ある時点の財産の状態）")

# ---- 損益分岐点 ----
f = Fig("break-even-chart", 640, 290)
x0, y0, sx, sy = 70, 250, 0.6, 0.3   # 1万円＝sx px（横）・sy px（縦）
f.axes(x0, y0, 540, 230, "売上高（万円）", "金額（万円）")
X = lambda v: x0 + v * sx
Y = lambda v: y0 - v * sy
f.line(X(0), Y(0), X(800), Y(800), "ln gr")
f.line(X(0), Y(300), X(800), Y(300), "ln mu d")
f.line(X(0), Y(300), X(800), Y(300 + 0.4 * 800), "ln rd")
f.circle(X(500), Y(500), 6, "", "ac")
f.line(X(500), Y(500), X(500), y0, "ln mu d")
f.text(X(500), y0 + 14, "500", "s m")
f.text(X(800) + 4, Y(800) + 4, "売上高", "g", anchor="end", size=12)
f.text(X(800) - 4, Y(620) + 18, "総費用", "r", anchor="end", size=12)
f.text(X(800) - 4, Y(300) + 12, "固定費 300", "s", anchor="end")
f.text(X(500) - 10, Y(500) - 14, "損益分岐点", "b", anchor="end", size=13)
f.text(X(700), Y(640), "利益", "g", size=12)
f.text(X(230), Y(330), "損失", "r", size=12)
f.save()
place("break-even", "損益分岐点の計算", "break-even-chart", "固定費 300万円・変動費率 0.4 の損益分岐点図")

# ---- 派遣と請負 ----
f = Fig("dispatch-contract", 640, 240)
def tri(ox, title, a, b, c, ab, ac, bc, warn=None):
    f.text(ox + 150, 18, title, "b", size=14)
    f.box(ox + 20, 40, 110, 40, a, "bx", size=13)
    f.box(ox + 170, 40, 110, 40, b, "bx", size=13)
    f.box(ox + 95, 160, 110, 40, c, "pl", size=13)
    f.arrow(ox + 130, 60, ox + 170, 60, both=True)
    f.text(ox + 150, 96, ab, "s")
    return f
tri(0, "労働者派遣", "派遣元", "派遣先", "労働者", "派遣契約", "", "")
f.line(75, 80, 130, 160, "ln").text(70, 125, "雇用関係", "s")
f.arrow(225, 80, 170, 160, cls="gr")
f.text(240, 125, "指揮命令", "g", anchor="start")
tri(330, "請負（仕事の完成を約束）", "請負業者", "発注者", "労働者", "請負契約", "", "")
f.line(405, 80, 460, 160, "ln").text(375, 125, "雇用・指揮命令", "s")
f.line(555, 80, 500, 160, "ln rd d")
f.text(555, 125, "直接の指示は×", "r", anchor="start", size=12)
f.text(480, 225, "（偽装請負になる）", "s")
f.save()
place("labor-law", "派遣と請負", "dispatch-contract", "労働者派遣と請負：誰が指揮命令するか")
