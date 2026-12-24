# 高度情報技術編 第6部（共通）の図版。本文には <Fig> を直接書いてあるので place は使わない
import math
from lib import Fig

G, AM, RD = "ln gr", "ln am", "ln rd"

# ---- 新しい試験の地図 ----
f = Fig("adv-exam-map", 640, 250)
f.box(20, 30, 190, 40, "応用情報技術者試験", "pl", size=13)
f.box(20, 100, 190, 110, "", "pl")
f.text(115, 118, "これまでの高度試験", "b", size=13)
f.text(115, 162, "ITストラテジスト\nプロジェクトマネージャ\nデータベース\nネットワーク など", "s")
f.arrow(214, 50, 268, 100)
f.arrow(214, 155, 268, 135)
f.box(275, 60, 120, 120, "科目A-1\n共通の知識", "wn", cls="b", size=13)
for i, (a, b) in enumerate([("マネジメント（MG）", "変革・サービス・監査"), ("データ・AI（DA）", "データ・分析・AI"), ("システム（SY）", "設計・開発・運用")]):
    y = 18 + i * 74
    f.arrow(398, 120, 438, y + 29)
    f.box(442, y, 184, 58, a, "ac", cls="b", size=13, sub=b)
f.text(320, 235, "情報処理安全確保支援士試験も、科目A-1 が同じ範囲になる", "s")
f.save()

# ---- 5つの力 ----
f = Fig("five-forces", 640, 270)
f.box(240, 105, 160, 60, "業界内の競争", "ac", cls="b", sub="ライバルどうし")
f.box(240, 12, 160, 50, "新規参入の脅威", "bx", sub="新しく入ってくる会社")
f.box(240, 208, 160, 50, "代替品の脅威", "bx", sub="別の手段で用が足りる")
f.box(15, 108, 160, 54, "売り手の交渉力", "wn", sub="仕入先")
f.box(465, 108, 160, 54, "買い手の交渉力", "wn", sub="顧客")
f.arrow(320, 64, 320, 101); f.arrow(320, 206, 320, 169)
f.arrow(178, 135, 236, 135); f.arrow(462, 135, 404, 135)
f.save()

# ---- EA ----
f = Fig("ea-layers", 640, 230)
for i, (a, b, k) in enumerate([("ビジネスアーキテクチャ", "業務の流れ・組織", "wn"), ("データアーキテクチャ", "扱う情報とその関係", "ac"), ("アプリケーションアーキテクチャ", "業務を支えるシステム", "ac"), ("テクノロジアーキテクチャ", "機器・ネットワーク・基盤", "bx")]):
    y = 14 + i * 50
    f.box(120, y, 250, 42, a, k, cls="b", size=13)
    f.text(385, y + 21, b, "s", anchor="start")
f.arrow(70, 20, 70, 200)
f.text(70, 215, "技術", "s"); f.text(40, 26, "業務", "s")
f.box(545, 20, 80, 40, "As-Is", "pl", sub="今の姿"); f.box(545, 150, 80, 40, "To-Be", "ac", sub="あるべき姿")
f.arrow(585, 63, 585, 147)
f.save()

# ---- ダブルダイヤモンド ----
f = Fig("double-diamond", 640, 210)
for ox, k, t in ((40, "bx", "正しい問題を見つける"), (330, "ac", "正しい答えを見つける")):
    f.poly([(ox, 95), (ox + 135, 25), (ox + 270, 95), (ox + 135, 165)], k, closed=True)
    f.line(ox + 135, 25, ox + 135, 165, "ln d")
    f.text(ox + 135, 190, t, "b")
for x, a, b in ((115, "探す", "広げる"), (235, "定義する", "しぼる"), (405, "考え出す", "広げる"), (525, "届ける", "しぼる")):
    f.text(x, 87, a, "b", size=13); f.text(x, 107, b, "s")
f.save()

# ---- 正規分布 ----
f = Fig("normal-dist", 640, 270)
x0, W, base, H = 60, 520, 170, 145
def nx(z): return x0 + W * (z + 3.25) / 6.5
def ny(z): return base - H * math.exp(-z * z / 2)
pts = [(nx(z / 20), ny(z / 20)) for z in range(-20, 21)]
f.poly([(nx(-1), base)] + pts + [(nx(1), base)], "ac", closed=True)
f.poly([(nx(z / 20), ny(z / 20)) for z in range(-65, 66)], "ln")
f.line(x0, base, x0 + W, base)
for z in range(-3, 4):
    f.line(nx(z), base, nx(z), base + 5)
    f.text(nx(z), base + 16, "平均" if z == 0 else f"{'＋' if z > 0 else '－'}{abs(z)}σ", "s")
f.text(nx(0), 115, "約68%", "b")
for i, (z, t) in enumerate(((2, "約95%"), (3, "約99.7%"))):
    y = 212 + i * 30
    f.arrow(nx(-z), y, nx(z), y, both=True)
    f.rect(nx(0) - 38, y - 10, 76, 20, "pl", 3); f.text(nx(0), y, t, "b", size=12)
f.save()

# ---- 2種類の誤り ----
f = Fig("hypothesis-errors", 640, 200)
f.table(40, 20, [["", "「差がある」と判断", "「差があるとは言えない」と判断"], ["本当は差がない", "第1種の誤り", "正しい"], ["本当は差がある", "正しい（検出力）", "第2種の誤り"]], [140, 190, 230], rh=44, kinds={(1, 1): "ng", (2, 2): "ng", (0, 0): "nf"})
f.text(320, 176, "第1種：ないのに「ある」（あわて者）　　第2種：あるのに見逃す（ぼんやり者）", "s")
f.save()

# ---- 機械学習の3種類 ----
f = Fig("ml-types", 640, 235)
for i, t in enumerate(("教師あり学習", "教師なし学習", "強化学習")):
    f.box(10 + i * 210, 10, 200, 215, "", "nf", rx=10); f.text(110 + i * 210, 30, t, "b")
for j, (a, b) in enumerate((("写真1", "ネコ"), ("写真2", "イヌ"), ("写真3", "ネコ"))):
    f.box(28, 55 + j * 38, 70, 30, a, "pl", size=12); f.arrow(100, 70 + j * 38, 128, 70 + j * 38); f.box(130, 55 + j * 38, 62, 30, b, "ac", size=12)
f.text(110, 188, "正解つきのデータから\n正解の出し方を学ぶ", "s")
for cx, cy, k in ((265, 85, "ac"), (375, 95, "wn"), (320, 145, "bx")):
    f.circle(cx, cy, 30, "", "nf")
    for dx, dy in ((-10, -8), (9, -10), (-6, 11), (11, 9)):
        f.circle(cx + dx, cy + dy, 5, "", k)
f.text(320, 198, "正解なしで\n似たものを集める", "s")
f.box(470, 60, 60, 36, "AI", "ac", cls="b"); f.box(550, 122, 66, 36, "環境", "bx")
f.parrow([(532, 78), (584, 78), (584, 119)], "行動", lpt=(600, 66))
f.parrow([(548, 140), (500, 140), (500, 99)], "報酬", lpt=(478, 126), cls="gr", lcls="g")
f.text(530, 198, "報酬が増える行動を\n試しながら学ぶ", "s")
f.save()

# ---- 過学習 ----
f = Fig("overfitting", 640, 230)
P = [(20, 118), (45, 92), (70, 98), (95, 62), (120, 74), (145, 48), (170, 60)]
for i, (t, sub) in enumerate((("学習不足", "単純すぎて傾向をとらえない"), ("ちょうどよい", "未知のデータにも強い"), ("過学習", "訓練データに合わせすぎ"))):
    ox = 15 + i * 210
    f.box(ox, 10, 195, 205, "", "nf", rx=8)
    f.text(ox + 97, 28, t, "g" if i == 1 else "b"); f.text(ox + 97, 198, sub, "s")
    f.line(ox + 12, 178, ox + 183, 178, "ln mu"); f.line(ox + 12, 178, ox + 12, 45, "ln mu")
    if i == 0: f.line(ox + 15, 118, ox + 180, 118, AM)
    if i == 1: f.path(f"M{ox+15},138 Q{ox+80},75 {ox+182},70", G)
    if i == 2: f.poly([(ox + x, y + 18) for x, y in P], RD)
    for x, y in P: f.circle(ox + x, y + 18, 4, "", "ac")
f.save()

# ---- 次のトークン ----
f = Fig("llm-next-token", 640, 190)
f.cells(20, 40, ["昔々", "ある", "ところ", "に"], cw=62, cls="")
f.box(268, 40, 34, 34, "？", "wn", cls="b")
f.text(144, 24, "ここまでの文章（トークンの並び）", "s")
f.arrow(306, 57, 346, 57)
f.text(480, 14, "次に来る確率", "s")
for i, (t, p) in enumerate((("おじいさん", 62), ("、", 21), ("王様", 9), ("サーバ", 1))):
    y = 28 + i * 34
    f.text(440, y + 12, t, "", anchor="end", size=13)
    f.rect(450, y, max(3, p * 2), 24, "ac" if i == 0 else "bx", 3)
    f.text(458 + p * 2, y + 12, f"{p}%", "s", anchor="start")
f.text(320, 176, "1つ選んだら文章の後ろに足し、また次のトークンを予測する（数値は例）", "s")
f.save()

# ---- 責任共有モデル ----
f = Fig("shared-responsibility", 640, 290)
rows = ["データ・アクセス権", "アプリケーション", "ミドルウェア", "OS", "仮想化基盤", "サーバ・建物"]
for c, (t, n) in enumerate((("自社運用", 6), ("IaaS", 4), ("PaaS", 2), ("SaaS", 1))):
    x = 140 + c * 122
    f.text(x + 55, 18, t, "b")
    for r in range(6):
        f.box(x, 32 + r * 36, 112, 32, "利用者" if r < n else "事業者", "ac" if r < n else "pl", size=12)
for r, t in enumerate(rows):
    f.text(130, 48 + r * 36, t, "s", anchor="end")
f.text(320, 266, "いちばん上の「データ・アクセス権」は、どの形でも利用者の責任", "b", size=13)
f.save()

# ---- マルチAZ ----
f = Fig("multi-az", 640, 240)
f.box(15, 30, 400, 195, "", "nf", rx=12); f.text(215, 46, "東京リージョン", "b")
for i, t in enumerate(("AZ-a", "AZ-b")):
    x = 35 + i * 195
    f.box(x, 62, 165, 150, "", "bx", rx=10); f.text(x + 82, 78, t, "b", size=13)
    f.box(x + 20, 95, 125, 34, "Webサーバ", "ac", size=12)
    f.box(x + 20, 155, 125, 40, "データベース", "ac" if i == 0 else "pl", size=12, sub="主" if i == 0 else "待機")
f.arrow(182, 175, 248, 175, "複製", cls="gr")
f.box(470, 30, 155, 195, "", "nf", rx=12); f.text(547, 46, "大阪リージョン", "b")
f.box(490, 155, 115, 40, "バックアップ", "pl", size=12)
f.arrow(378, 185, 487, 185, cls="d"); f.text(442, 150, "遠隔地へ\nコピー", "s")
f.save()

# ---- RIP と OSPF ----
f = Fig("rip-ospf", 640, 220)
N = {"A": (60, 110), "B": (320, 40), "C": (230, 170), "D": (410, 170), "E": (580, 110)}
for a, b, c, lx, ly in (("A", "B", 50, 180, 62), ("B", "E", 50, 460, 62), ("A", "C", 10, 132, 152), ("C", "D", 10, 320, 157), ("D", "E", 10, 508, 152)):
    x1, y1 = N[a]; x2, y2 = N[b]
    f.line(x1, y1, x2, y2, AM if "B" in (a, b) else G); f.text(lx, ly, f"コスト{c}", "s")
for k, (x, y) in N.items(): f.circle(x, y, 20, k, "ac" if k in "AE" else "pl", "b")
f.text(320, 92, "RIP：ホップ数が少ない A→B→E（コスト合計100）", "s")
f.text(320, 116, "OSPF：コストが小さい A→C→D→E（合計30）", "g", size=13)
f.save()

# ---- 隔離性 ----
f = Fig("isolation-anomalies", 640, 220)
f.text(150, 20, "トランザクションA", "b"); f.text(490, 20, "トランザクションB", "b")
f.arrow(40, 35, 40, 205); f.text(24, 120, "時\n間", "s")
f.box(60, 38, 190, 34, "残高を読む → 1,000", "ac", size=13)
f.box(395, 80, 190, 34, "残高を 400 に更新", "wn", size=13)
f.box(395, 122, 190, 34, "コミット", "wn", size=13)
f.box(60, 164, 190, 34, "もう一度読む → 400", "ng", size=13)
f.arrow(392, 139, 255, 178, cls="rd"); f.text(320, 186, "同じ行なのに\n値が変わった", "r", size=12)
f.save()

# ---- CAP ----
f = Fig("cap-theorem", 640, 220)
f.box(60, 50, 150, 56, "サーバ1", "ac", cls="b", sub="残高 400（最新）"); f.box(430, 50, 150, 56, "サーバ2", "bx", cls="b", sub="残高 1,000（古い）")
f.line(212, 78, 428, 78, "ln rd d"); f.text(320, 62, "✕ 通信の分断", "r")
f.box(405, 5, 200, 28, "利用者「残高を教えて」", "pl", size=12); f.arrow(505, 34, 505, 47)
f.box(40, 140, 265, 60, "一貫性を優先（CP）", "wn", cls="b", sub="古いかもしれないので、返事をしない")
f.box(335, 140, 265, 60, "可用性を優先（AP）", "ac", cls="b", sub="古いかもしれない値を、返事する")
f.save()

# ---- アムダール ----
f = Fig("amdahl", 640, 260)
x0, y0, W, H = 70, 215, 420, 185
f.axes(x0, y0, W + 15, H + 15)
f.text(x0 + W / 2, 246, "プロセッサの数", "s"); f.text(x0 + 6, 12, "速度向上率", "s", anchor="start")
X = lambda n: x0 + W * (n - 1) / 19
Y = lambda s: y0 - H * s / 11
for n in (1, 5, 10, 15, 20): f.text(X(n), y0 + 14, n, "s")
for s in (0, 5, 10): f.text(x0 - 10, Y(s), s, "s", anchor="end")
for p, c in ((0.95, G), (0.8, "ln"), (0.5, AM)):
    S = lambda n: 1 / ((1 - p) + p / n)
    f.poly([(X(n / 4), Y(S(n / 4))) for n in range(4, 81)], c)
    f.text(X(20) + 12, Y(S(20)), f"並列化できる割合 {int(p*100)}%", "s", anchor="start")
f.line(x0, Y(5), X(20), Y(5), "ln d"); f.text(X(15), Y(5) - 10, "80%のときの限界は5倍", "s")
f.save()

# ---- 待ち時間 ----
f = Fig("queue-wait", 640, 240)
x0, y0, W, H = 80, 200, 440, 170
f.axes(x0, y0, W + 15, H + 15)
f.text(x0 + W / 2, 230, "利用率", "s"); f.text(x0 + 8, 12, "待ち時間（平均処理時間の何倍か）", "s", anchor="start")
X = lambda r: x0 + W * r; Y = lambda v: y0 - H * v / 10
f.poly([(X(i / 200), Y((i / 200) / (1 - i / 200))) for i in range(0, 182)], "ln")
for r, v in ((0.5, 1), (0.8, 4), (0.9, 9)):
    f.line(X(r), y0, X(r), Y(v), "ln mu d"); f.circle(X(r), Y(v), 5, "", "ac")
    f.text(X(r), y0 + 13, f"{int(r*100)}%", "s"); f.text(X(r) - 12, Y(v) - 8, f"{v}倍", "b", anchor="end")
f.save()

# ---- 網羅 ----
f = Fig("test-coverage", 640, 250)
f.poly([(140, 30), (220, 70), (140, 110), (60, 70)], "wn", closed=True); f.text(140, 70, "a＞0 または b＞0", "", size=11)
f.box(95, 160, 90, 34, "x ← 1", "ac", cls="m")
f.arrow(140, 112, 140, 157, "真", loff=(-16, 0)); f.parrow([(222, 70), (262, 70), (262, 215), (143, 215)], "偽", lpt=(246, 58))
f.arrow(140, 196, 140, 236)
f.table(310, 22, [["a", "b", "命令", "判定", "条件", "複数"], ["1", "0", "○", "○", "○", "○"], ["0", "0", "", "○", "", "○"], ["0", "1", "", "", "○", "○"], ["1", "1", "", "", "", "○"]], [36, 36, 58, 58, 58, 58], rh=36)
f.text(462, 222, "○：その基準を満たすために使うテスト（一例）", "s")
f.save()

# ---- TDD ----
f = Fig("tdd-cycle", 640, 210)
f.box(240, 15, 160, 48, "失敗するテストを書く", "ng", size=13, sub="Red")
f.box(430, 135, 170, 48, "通る最小のコード", "ac", size=13, sub="Green")
f.box(40, 135, 170, 48, "作りを整える", "wn", size=13, sub="Refactor")
f.curve(403, 40, 500, 45, 515, 131); f.arrow(427, 160, 214, 160); f.curve(125, 132, 140, 45, 236, 40)
f.text(320, 108, "小さく、短い時間でくり返す", "s")
f.save()

# ---- DevOps ----
f = Fig("devops-loop", 640, 220)
f.ellipse(190, 110, 145, 85, "nf"); f.ellipse(450, 110, 145, 85, "nf")
f.text(190, 110, "Dev（開発）", "b"); f.text(450, 110, "Ops（運用）", "b")
for x, y, t in ((190, 25, "計画"), (62, 80, "コード"), (110, 178, "ビルド"), (250, 188, "テスト")): f.cbox(x, y, 66, 28, t, "ac", size=12)
for x, y, t in ((390, 32, "リリース"), (510, 32, "デプロイ"), (578, 130, "運用"), (440, 194, "監視")): f.cbox(x, y, 70, 28, t, "wn", size=12)
f.arrow(285, 172, 352, 52, cls="gr"); f.arrow(402, 188, 226, 40, cls="gr")
f.save()

# ---- 計算量 ----
f = Fig("bigo-curves", 640, 270)
x0, y0, W, H = 70, 235, 420, 205
f.axes(x0, y0, W + 15, H + 15)
f.text(x0 + W / 2, 255, "データの数 n", "s"); f.text(x0 + 8, 12, "手間", "s", anchor="start")
X = lambda n: x0 + W * n / 20; Y = lambda v: y0 - H * v / 100
for fn, c, t, at in ((lambda n: n * n, RD, "O(n²)", None), (lambda n: n * math.log2(max(n, 1)), AM, "O(n log n)", 20), (lambda n: n, "ln", "O(n)", 20), (lambda n: math.log2(max(n, 1)), G, "O(log n)", 20)):
    ps = [(X(i / 5), Y(fn(i / 5))) for i in range(5, 101) if fn(i / 5) <= 100]
    f.poly(ps, c); f.text(ps[-1][0] + 10, ps[-1][1], t, "b", anchor="start")
f.save()

# ---- BFS / DFS ----
f = Fig("bfs-dfs", 640, 220)
T = [(150, 30), (80, 100), (220, 100), (45, 170), (115, 170), (185, 170), (255, 170)]
for ox, t, o in ((0, "幅優先探索（キュー）", [1, 2, 3, 4, 5, 6, 7]), (330, "深さ優先探索（スタック）", [1, 2, 5, 3, 4, 6, 7])):
    for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)): f.line(ox + T[a][0], T[a][1], ox + T[b][0], T[b][1])
    for (x, y), n in zip(T, o): f.circle(ox + x, y, 18, n, "ac" if n <= 3 else "pl", "b")
    f.text(ox + 150, 207, t, "b", size=13)
f.save()

# ---- キルチェーン ----
f = Fig("kill-chain", 640, 160)
S = ["偵察", "武器化", "配送", "攻撃", "インス\nトール", "遠隔\n操作", "目的の\n実行"]
D = {2: "メールの\n検査", 3: "修正プロ\nグラム", 4: "EDR", 5: "出口対策", 6: "バックアップ"}
for i, t in enumerate(S):
    x = 10 + i * 90
    f.box(x, 20, 76, 48, t, "ng" if i == 6 else "wn", size=12)
    if i < 6: f.arrow(x + 77, 44, x + 89, 44)
    if i in D: f.arrow(x + 38, 100, x + 38, 72, cls="gr"); f.text(x + 38, 120, D[i], "g", size=11)
f.text(100, 120, "どこか1か所で\n止めればよい", "s")
f.save()

# ---- FIDO2 ----
f = Fig("fido2", 640, 230)
f.box(20, 20, 220, 190, "", "nf", rx=10); f.text(130, 38, "利用者の端末", "b")
f.box(45, 60, 170, 40, "指紋・顔・PIN で確認", "wn", size=12); f.box(45, 135, 170, 48, "秘密鍵", "ac", cls="b", sub="端末の外に出ない")
f.arrow(130, 102, 130, 132, "使える", loff=(26, 0))
f.box(450, 20, 170, 190, "", "nf", rx=10); f.text(535, 38, "サーバ", "b"); f.box(470, 100, 130, 48, "公開鍵", "bx", cls="b", sub="署名を検証する")
f.arrow(447, 75, 243, 75, "① チャレンジ（毎回違う値）"); f.arrow(243, 160, 447, 160, "② 秘密鍵で作った署名", cls="gr", lcls="s")
f.save()

# ---- リスク対応 ----
f = Fig("risk-response", 640, 240)
f.arrow(90, 205, 590, 205); f.arrow(90, 205, 90, 12)
f.text(340, 226, "影響の大きさ →", "s"); f.text(48, 105, "起きやすさ\n↑", "s")
for x, y, t, s, k in ((100, 20, "低減", "対策で回数を減らす", "wn"), (340, 20, "回避", "その活動をやめる", "ng"), (100, 112, "受容", "承認して受け入れる", "pl"), (340, 112, "移転・共有", "保険や委託で分け合う", "ac")):
    f.box(x, y, 232, 86, t, k, cls="b", sub=s)
f.save()

# ---- AI倫理 ----
f = Fig("ai-ethics", 640, 215)
f.box(245, 80, 150, 54, "AIの利用", "ac", cls="b", sub="最終的に責任を持つのは人")
for x, y, t, s in ((20, 15, "公平性", "不利になる人はいないか"), (430, 15, "透明性", "理由を説明できるか"), (20, 150, "安全性", "人に害を与えないか"), (430, 150, "アカウンタビリティ", "だれが責任を持つか")):
    f.box(x, y, 190, 50, t, "bx", cls="b", size=13, sub=s)
    f.line(x + 190 if x < 200 else x, y + 25, 262 if x < 200 else 378, 80 if y < 80 else 134, "ln mu")
f.save()
