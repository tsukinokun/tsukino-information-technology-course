// 講座全体の設計図。「部 → 科目 → 章 → レッスン」の4階層。
// slug を明示したレッスンだけが本文を持てる。本文 (content/lessons/<slug>.mdx) があるものが「公開中」になり、
// それ以外は目次に「準備中」として表示される。
// 公開したレッスンの slug は進捗の保存キーになるので、あとから変えないこと。
// 既存のレッスンはすべて slug を明示して固定してある。新しいレッスンも必ず slug を明示する（位置から作ると、差し込んだときに後ろがずれるため）。

export type LessonEntry = {
  slug: string;
  emoji: string;
  title: string;
  subtitle?: string;
};

export type ChapterEntry = {
  id: string;
  title: string;
  description: string;
  lessons: LessonEntry[];
};

export type SubjectEntry = {
  id: string;
  title: string;
  emoji: string;
  chapters: ChapterEntry[];
};

/** 基本情報編（fe）と高度情報技術編（adv）。進み具合はコースごとに数える。 */
export type CourseId = "fe" | "adv";

export type PartEntry = {
  id: string;
  no: number;
  course: CourseId;
  exam?: string; // どの試験向けか（高度情報技術編だけ）
  title: string;
  description: string;
  subjects: SubjectEntry[];
};

type RawLesson = [emoji: string, title: string, subtitle?: string, slug?: string];
type RawChapter = { title: string; description: string; lessons: RawLesson[] };
type RawSubject = { id: string; title: string; emoji: string; chapters: RawChapter[] };

function subject(raw: RawSubject): SubjectEntry {
  return {
    id: raw.id,
    title: raw.title,
    emoji: raw.emoji,
    chapters: raw.chapters.map((c, ci) => ({
      id: `${raw.id}-${ci + 1}`,
      title: c.title,
      description: c.description,
      lessons: c.lessons.map(([emoji, title, subtitle, slug], li) => ({
        emoji,
        title,
        subtitle,
        slug: slug ?? `${raw.id}-${ci + 1}-${li + 1}`,
      })),
    })),
  };
}

export const PARTS: PartEntry[] = [
  {
    id: "intro",
    no: 0,
    course: "fe",
    title: "ITのきほん",
    description: "パソコンに詳しくなくても大丈夫。0と1のしくみ、ネットとプログラム、そして試験の全体像から始めます。",
    subjects: [
      subject({
        id: "intro",
        title: "ITのきほん",
        emoji: "🌱",
        chapters: [
          {
            title: "コンピュータのきほん",
            description: "コンピュータは何でできていて、なぜ0と1で動くのか。",
            lessons: [
              ["💻", "コンピュータとは何か", "スマホもゲーム機も、中身は同じ5つの装置。", "computer"],
              ["0️⃣", "0と1で表す", "電気のオン・オフだけで、文字も画像も表せる。", "binary"],
              ["📦", "データの大きさ", "ビット・バイト・キロ・メガ。量の単位を押さえる。", "data-size"],
            ],
          },
          {
            title: "ネットとプログラム",
            description: "コンピュータどうしがつながるしくみと、コンピュータに仕事をさせる方法。",
            lessons: [
              ["🌐", "インターネットとWeb", "URLを打ってからページが出るまでに起きていること。", "internet"],
              ["📝", "プログラムとは", "コンピュータへの指示書。順番どおりにしか動かない。", "program"],
              ["🧭", "アルゴリズムとは", "カレーの作り方も、立派なアルゴリズム。", "algorithm"],
              ["🏢", "情報システムと仕事", "ITエンジニアは何をしている人なのか。", "it-work"],
            ],
          },
          {
            title: "試験と講座の地図",
            description: "基本情報技術者試験はどんな試験か。この講座をどう歩けばいいか。",
            lessons: [
              ["🎓", "基本情報技術者試験とは", "科目Aと科目B。いつでも受けられるCBT方式。", "fe-exam"],
              ["🗺️", "シラバスの地図", "テクノロジ・マネジメント・ストラテジの3分野。", "syllabus-map"],
              ["🚶", "この講座の歩き方", "150回の道のりを、迷わず進むために。", "how-to-study"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "tech",
    no: 1,
    course: "fe",
    title: "テクノロジ系",
    description: "科目Aの中心。数の表し方からコンピュータ、データベース、ネットワーク、セキュリティ、開発まで。",
    subjects: [
      subject({
        id: "theory",
        title: "基礎理論",
        emoji: "🔢",
        chapters: [
          {
            title: "数の表現",
            description: "2進数・16進数、負の数、小数。コンピュータの数の扱い方。",
            lessons: [
              ["🔢", "基数変換", "2進数・10進数・16進数を行き来する。", "radix"],
              ["➕", "2進数の計算", "足し算と掛け算を2進数で。", "binary-arith"],
              ["➖", "2の補数", "コンピュータは引き算を足し算でする。", "twos-complement"],
              ["🌊", "浮動小数点数", "とても大きい数と小さい数を、限られたビットで。", "floating-point"],
              ["🎯", "誤差", "桁落ち・情報落ち・丸め誤差。", "error"],
              ["↔️", "シフト演算", "ずらすだけで2倍、4倍、半分。", "shift"],
            ],
          },
          {
            title: "論理と数学",
            description: "論理演算、集合、確率。計算問題の土台。",
            lessons: [
              ["🔀", "論理演算", "AND・OR・NOT・XOR と真理値表。", "logic"],
              ["⭕", "集合とベン図", "和集合・積集合を図で考える。", "set"],
              ["🎲", "確率と統計", "場合の数、確率、平均と分散。", "probability"],
              ["📡", "情報量と符号化", "何ビットあれば区別できるか。", "information"],
              ["🤖", "オートマトン", "状態遷移図で、機械の動きを描く。", "automaton"],
            ],
          },
          {
            title: "データ構造の入口",
            description: "データをどう並べてしまっておくか。科目Bにも直結する。",
            lessons: [
              ["📚", "配列とリスト", "番号で並べるか、つないで並べるか。", "array-list"],
              ["🥞", "スタックとキュー", "後入れ先出しと先入れ先出し。", "stack-queue"],
              ["🌳", "木構造", "2分木・ヒープ・探索木。", "tree"],
            ],
          },
        ],
      }),
      subject({
        id: "hw",
        title: "コンピュータ構成要素",
        emoji: "🖥️",
        chapters: [
          {
            title: "CPU",
            description: "コンピュータの頭脳はどう動き、どう速くするのか。",
            lessons: [
              ["🧠", "CPUのしくみ", "制御装置と演算装置、レジスタ。", "cpu"],
              ["📜", "命令の実行とアドレス指定", "命令は取り出し・解読・実行のくり返し。", "instruction"],
              ["⏱️", "CPUの性能計算", "クロック・CPI・MIPS を計算する。", "cpu-perf"],
              ["🚿", "パイプラインと高速化", "流れ作業で、同時に進める。", "pipeline"],
            ],
          },
          {
            title: "記憶と入出力",
            description: "速いけれど高いメモリ、遅いけれど大きいストレージ。",
            lessons: [
              ["🧮", "メモリの種類", "RAMとROM、DRAMとSRAM。", "memory"],
              ["⚡", "キャッシュメモリ", "よく使うものを手元に置く。実効アクセス時間。", "cache"],
              ["💽", "補助記憶装置", "HDDとSSD、容量とアクセス時間。", "storage"],
              ["🔌", "入出力インタフェース", "USB・HDMI・Bluetooth。", "io"],
            ],
          },
        ],
      }),
      subject({
        id: "sys",
        title: "システム構成要素",
        emoji: "🗄️",
        chapters: [
          {
            title: "システムの形と信頼性",
            description: "コンピュータをどう組み合わせ、止まらないようにするか。",
            lessons: [
              ["🏗️", "システムの構成方式", "デュプレックスとデュアル、集中と分散。", "system-config"],
              ["🤝", "クライアントサーバとWebシステム", "頼む側と応える側、3層構造。", "client-server"],
              ["☁️", "クラウドと仮想化", "IaaS・PaaS・SaaS、仮想マシンとコンテナ。", "cloud"],
              ["📈", "稼働率", "MTBF と MTTR。直列と並列の計算。", "availability"],
              ["🧱", "RAIDと信頼性設計", "フェールセーフ・フォールトトレランス。", "raid"],
              ["📊", "性能評価", "スループット・レスポンスタイム・ベンチマーク。", "performance"],
            ],
          },
        ],
      }),
      subject({
        id: "sw",
        title: "ソフトウェア",
        emoji: "💿",
        chapters: [
          {
            title: "OSとソフトウェア",
            description: "コンピュータを動かす土台のソフトと、その周りの道具。",
            lessons: [
              ["🪟", "OSの役割", "ハードウェアとアプリの間に立つ管理人。", "os"],
              ["🔄", "タスク管理とスケジューリング", "たくさんの仕事を順番に、すばやく切り替える。", "task"],
              ["🧩", "仮想記憶", "ページングとページ置換え。", "virtual-memory"],
              ["📁", "ファイルシステム", "ディレクトリとパス、バックアップ。", "file-system"],
              ["🛠️", "言語処理系と開発ツール", "コンパイラとインタプリタ。", "dev-tools"],
              ["🐧", "オープンソースソフトウェア", "ライセンスの考え方。", "oss"],
            ],
          },
        ],
      }),
      subject({
        id: "media",
        title: "ハードウェアとマルチメディア",
        emoji: "🎨",
        chapters: [
          {
            title: "回路と人と表現",
            description: "論理回路から、使いやすい画面づくり、画像と音まで。",
            lessons: [
              ["🔋", "論理回路", "半加算器と全加算器、フリップフロップ。", "logic-circuit"],
              ["🖱️", "ヒューマンインタフェース", "使いやすさとアクセシビリティ。", "hci"],
              ["🎞️", "マルチメディア", "画像・音声・動画の形式と圧縮。", "multimedia"],
              ["🖼️", "画像と音のデータ量", "解像度・色数・サンプリングの計算。", "media-size"],
            ],
          },
        ],
      }),
      subject({
        id: "db",
        title: "データベース",
        emoji: "🗃️",
        chapters: [
          {
            title: "データベースの設計",
            description: "データをどう整理して、表にするか。",
            lessons: [
              ["🗃️", "データベースとは", "表で管理する関係データベース。", "db-basics"],
              ["🔗", "E-R図", "実体と関連を図にする。", "er"],
              ["🧹", "正規化", "第1〜第3正規形。重複をなくす。", "normalization"],
            ],
          },
          {
            title: "SQLと運用",
            description: "データを取り出し、守り、障害から立ち直る。",
            lessons: [
              ["🔍", "SQL① SELECT", "欲しいデータを取り出す。", "sql-select"],
              ["🤝", "SQL② 結合と集計", "JOIN・GROUP BY・副問合せ。", "sql-join"],
              ["✏️", "SQL③ 更新と定義", "INSERT・UPDATE・DELETE・CREATE。", "sql-ddl"],
              ["🔒", "トランザクションとACID", "排他制御とデッドロック。", "transaction"],
              ["♻️", "障害回復", "ロールバックとロールフォワード。", "recovery"],
              ["🏭", "データベースの応用", "データウェアハウス・NoSQL・ビッグデータ。", "db-applied"],
            ],
          },
        ],
      }),
      subject({
        id: "net",
        title: "ネットワーク",
        emoji: "🌐",
        chapters: [
          {
            title: "ネットワークのしくみ",
            description: "データはどうやって相手に届くのか。",
            lessons: [
              ["🌐", "ネットワークの基本", "LANとWAN、伝送速度の計算。", "network-basics"],
              ["🍰", "OSI参照モデル", "7つの層で通信を分けて考える。", "osi"],
              ["📨", "TCP/IP", "インターネットの共通言語。TCPとUDP。", "tcpip"],
              ["🏠", "IPアドレス", "ネットワークの住所。IPv4とIPv6。", "ip-address"],
              ["✂️", "サブネットマスク", "ネットワーク部とホスト部を切り分ける。", "subnet"],
            ],
          },
          {
            title: "つなぐ機器とサービス",
            description: "ルータ、DNS、Webとメールのしくみ。",
            lessons: [
              ["🛣️", "ルーティング", "ルータが道を選ぶ。NATとDHCP。", "routing"],
              ["🔌", "LANと中継機器", "ハブ・スイッチ・ルータの違い。", "lan"],
              ["📖", "DNS", "名前からIPアドレスを引く電話帳。", "dns"],
              ["📬", "HTTPとメールのプロトコル", "HTTP・SMTP・POP・IMAP。", "web-protocol"],
              ["📶", "無線LANとモバイル", "Wi-Fi・5G・IoTの通信。", "wireless"],
            ],
          },
        ],
      }),
      subject({
        id: "sec",
        title: "情報セキュリティ",
        emoji: "🔐",
        chapters: [
          {
            title: "脅威と攻撃",
            description: "何から、何を守るのか。",
            lessons: [
              ["🔐", "情報セキュリティとは", "機密性・完全性・可用性。", "security-cia"],
              ["👾", "脅威とマルウェア", "ウイルス・ランサムウェア・ボット。", "threats"],
              ["🎣", "攻撃手法① 人をねらう", "フィッシング・ソーシャルエンジニアリング。", "attacks-human"],
              ["💣", "攻撃手法② 技術をねらう", "SQLインジェクション・XSS・DoS。", "attacks-tech"],
            ],
          },
          {
            title: "守る技術",
            description: "暗号・認証・ネットワークの守り方。",
            lessons: [
              ["🔑", "共通鍵暗号と公開鍵暗号", "鍵の数と配り方の違い。", "crypto"],
              ["#️⃣", "ハッシュ関数", "改ざんを見抜く指紋。", "hash"],
              ["✒️", "デジタル署名とPKI", "本人が送ったことを証明する。", "signature"],
              ["🪪", "認証技術", "パスワード・多要素認証・生体認証。", "auth"],
              ["🧱", "ファイアウォールとネットワーク対策", "DMZ・VPN・WAF。", "network-security"],
              ["🛡️", "セキュアプログラミング", "脆弱性をつくらない書き方。", "secure-dev"],
            ],
          },
          {
            title: "管理と法律",
            description: "組織で守るしくみと、関係する法律。",
            lessons: [
              ["📋", "セキュリティ管理とISMS", "リスクアセスメントとPDCA。", "isms"],
              ["⚖️", "セキュリティ関連法規", "不正アクセス禁止法・個人情報保護法など。", "security-law"],
            ],
          },
        ],
      }),
      subject({
        id: "dev",
        title: "開発技術",
        emoji: "🧑‍💻",
        chapters: [
          {
            title: "システム開発の進め方",
            description: "作るものを決め、設計し、確かめる。",
            lessons: [
              ["🌊", "開発プロセス", "ウォーターフォールと共通フレーム。", "dev-process"],
              ["📝", "要件定義", "何を作るかを決める。", "requirements"],
              ["📐", "設計とモジュール", "結合度と強度。", "design"],
              ["🧸", "オブジェクト指向とUML", "クラス・継承・図の読み方。", "oop"],
              ["🧪", "テスト技法", "ブラックボックスとホワイトボックス。", "testing"],
              ["🏃", "アジャイルとDevOps", "スクラムと継続的インテグレーション。", "agile"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "mgmt",
    no: 2,
    course: "fe",
    title: "マネジメント系",
    description: "システムを期限どおりに作り、止めずに運用し、きちんと点検するための考え方。",
    subjects: [
      subject({
        id: "pm",
        title: "プロジェクトマネジメント",
        emoji: "📅",
        chapters: [
          {
            title: "計画と進捗",
            description: "仕事を分けて、日程を組み、進み具合を測る。",
            lessons: [
              ["📅", "プロジェクトマネジメントとは", "PMBOKと10の知識エリア。", "pm-basics"],
              ["🌲", "WBSとスコープ", "仕事を細かく分ける。", "wbs"],
              ["➡️", "アローダイアグラム", "クリティカルパスを求める。", "arrow"],
              ["📉", "進捗管理とEVM", "予定と実績をお金で比べる。", "evm"],
              ["🧮", "見積り手法", "ファンクションポイント法など。", "estimate"],
            ],
          },
        ],
      }),
      subject({
        id: "service",
        title: "サービスマネジメント",
        emoji: "🛎️",
        chapters: [
          {
            title: "ITサービスの運用",
            description: "システムを止めずに、約束どおりのサービスを届ける。",
            lessons: [
              ["🛎️", "ITサービスマネジメント", "ITILとサービスの考え方。", "itil"],
              ["🤝", "SLA", "サービスの品質を約束する。", "sla"],
              ["🚨", "インシデント管理と問題管理", "まず復旧、それから根本原因。", "incident"],
              ["🔁", "変更管理とリリース管理", "安全に変えて、安全に出す。", "change"],
              ["🏢", "サービスの運用とファシリティ", "バックアップ・UPS・データセンタ。", "facility"],
            ],
          },
        ],
      }),
      subject({
        id: "audit",
        title: "システム監査",
        emoji: "🔍",
        chapters: [
          {
            title: "点検と統制",
            description: "第三者の目で確かめ、組織のしくみで守る。",
            lessons: [
              ["🔍", "システム監査", "監査人の独立性と監査の流れ。", "audit"],
              ["🧾", "内部統制", "ITガバナンスと内部統制。", "internal-control"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "strategy",
    no: 3,
    course: "fe",
    title: "ストラテジ系",
    description: "ITを経営にどう生かすか。戦略・会計・法律。計算問題と用語問題が中心です。",
    subjects: [
      subject({
        id: "sysstrat",
        title: "システム戦略",
        emoji: "🧭",
        chapters: [
          {
            title: "ITで仕事を変える",
            description: "業務とシステムをどう結びつけるか。",
            lessons: [
              ["🧭", "情報システム戦略", "全体最適とエンタープライズアーキテクチャ。", "it-strategy"],
              ["🔄", "業務プロセスとBPR", "業務の流れを描き、見直す。", "business-process"],
              ["💡", "ソリューションビジネス", "クラウドサービスとアウトソーシング。", "solution"],
              ["📋", "システム企画と調達", "RFIとRFP、要件の合意。", "system-planning"],
              ["🚀", "DXとデータ活用", "AI・データサイエンスの基礎。", "dx"],
            ],
          },
        ],
      }),
      subject({
        id: "bizstrat",
        title: "経営戦略",
        emoji: "📈",
        chapters: [
          {
            title: "戦略の道具",
            description: "会社の立ち位置を分析し、打ち手を考える。",
            lessons: [
              ["♟️", "経営戦略とSWOT分析", "強み・弱み・機会・脅威。", "business-strategy"],
              ["📊", "PPMと競争戦略", "花形・金のなる木・問題児・負け犬。", "ppm"],
              ["📣", "マーケティング", "4PとSTP、価格の決め方。", "marketing"],
              ["🔬", "技術戦略", "技術ロードマップとイノベーション。", "tech-strategy"],
              ["🛒", "ビジネスインダストリ", "電子商取引・IoT・組込みシステム。", "e-business"],
              ["👥", "経営組織", "職能別・事業部制・マトリックス。", "org"],
            ],
          },
        ],
      }),
      subject({
        id: "corp",
        title: "企業と法務",
        emoji: "⚖️",
        chapters: [
          {
            title: "会計",
            description: "お金の流れを数字で読む。",
            lessons: [
              ["💴", "会計と財務諸表", "貸借対照表と損益計算書。", "accounting"],
              ["📈", "損益分岐点", "いくら売れば赤字にならないか。", "break-even"],
              ["🧮", "財務指標と在庫評価", "ROE・流動比率・先入先出法。", "financial-ratio"],
            ],
          },
          {
            title: "法務と標準化",
            description: "ITの仕事にかかわる法律と、ルールの共通化。",
            lessons: [
              ["©️", "知的財産権", "著作権・特許権・ライセンス。", "ip-law"],
              ["📄", "労働関連法と取引関連法", "派遣と請負、下請法。", "labor-law"],
              ["🏛️", "その他の法律とコンプライアンス", "電子署名法・プロバイダ責任制限法など。", "compliance"],
              ["📏", "標準化", "JIS・ISO・バーコードとQRコード。", "standards"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "kamokub",
    no: 4,
    course: "fe",
    title: "科目B",
    description: "合否を分ける科目B。擬似言語の読み方とトレースから、定番アルゴリズム、セキュリティの事例問題まで。",
    subjects: [
      subject({
        id: "pseudo",
        title: "擬似言語とトレース",
        emoji: "📝",
        chapters: [
          {
            title: "擬似言語の読み方",
            description: "試験で使う擬似言語の記法を、一つずつ読めるようにする。",
            lessons: [
              ["📝", "擬似言語の読み方", "変数・代入・配列の書き方。", "pseudo-intro"],
              ["🔀", "条件分岐", "if・elseif・else。", "pseudo-branch"],
              ["🔁", "繰返し", "while・do〜while・for。", "pseudo-loop"],
              ["📦", "関数と手続", "引数と戻り値、呼び出しの流れ。", "pseudo-function"],
            ],
          },
          {
            title: "トレースの技術",
            description: "変数の値を表に書いて、プログラムを手で動かす。",
            lessons: [
              ["👣", "トレースの基本", "トレース表の書き方。", "trace-basics"],
              ["📊", "配列のトレース", "添字と中身を取り違えない。", "trace-array"],
              ["⚡", "速く正確にトレースする", "全部追わずに、規則を見つける。", "trace-tips"],
            ],
          },
        ],
      }),
      subject({
        id: "algo",
        title: "基本アルゴリズム",
        emoji: "🧮",
        chapters: [
          {
            title: "探索と集計",
            description: "データの中から探す、数える、選ぶ。",
            lessons: [
              ["🔦", "線形探索", "先頭から順に調べる。番兵法。", "linear-search"],
              ["🎯", "二分探索", "半分ずつ絞り込む。", "binary-search"],
              ["🏔️", "最大値・最小値と合計", "集計の基本パターン。", "max-min"],
            ],
          },
          {
            title: "整列",
            description: "データを順番に並べる、定番の方法たち。",
            lessons: [
              ["🫧", "バブルソート", "隣どうしを比べて交換する。", "bubble-sort"],
              ["🃏", "選択ソートと挿入ソート", "選んで置く、差し込んで置く。", "selection-insertion"],
              ["⚡", "クイックソートとマージソート", "分けて片づける、速い整列。", "quick-merge"],
            ],
          },
          {
            title: "データ構造と応用",
            description: "再帰、リスト、木、文字列。科目Bの定番テーマ。",
            lessons: [
              ["🪆", "再帰", "自分自身を呼び出す関数。", "recursion"],
              ["🥞", "スタックとキューの実装", "配列で作ってみる。", "stack-impl"],
              ["🔗", "連結リスト", "ポインタでつなぐ、挿入と削除。", "linked-list"],
              ["🌳", "二分探索木", "木をたどって探す。", "bst"],
              ["🔤", "文字列処理", "文字列の探索と置換え。", "string-proc"],
              ["#️⃣", "ハッシュ表と2次元配列", "計算で置き場所を決める。", "hash-table"],
            ],
          },
        ],
      }),
      subject({
        id: "secb",
        title: "情報セキュリティの事例",
        emoji: "🛡️",
        chapters: [
          {
            title: "事例問題の解き方",
            description: "長い事例文から、何が起きて何をすべきかを読み取る。",
            lessons: [
              ["🛡️", "科目Bセキュリティの解き方", "問題文の読み方と考え方。", "secb-intro"],
              ["👾", "マルウェア感染への対応", "まず切り離す、それから調べる。", "secb-malware"],
              ["🪪", "アクセス管理と認証", "誰に、何を、どこまで許すか。", "secb-access"],
              ["📧", "メールと標的型攻撃", "添付ファイルとリンクの見分け方。", "secb-email"],
              ["🌐", "Webアプリの脆弱性", "入力値のチェックと対策。", "secb-web"],
              ["🚨", "インシデント対応の流れ", "検知・封じ込め・復旧・再発防止。", "secb-incident"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "final",
    no: 5,
    course: "fe",
    title: "過去問と総仕上げ",
    description: "IPAが公開している問題で総復習。本番で力を出し切るために。",
    subjects: [
      subject({
        id: "final",
        title: "総仕上げ",
        emoji: "🏁",
        chapters: [
          {
            title: "科目Aの演習",
            description: "分野ごとに公開問題を解いて、知識を点に変える。",
            lessons: [
              ["🖥️", "科目A演習 テクノロジ系", "頻出テーマを総ざらい。", "kamokua-tech"],
              ["📅", "科目A演習 マネジメント系", "計算と用語を確実に。", "kamokua-mgmt"],
              ["📈", "科目A演習 ストラテジ系", "用語の取りこぼしをなくす。", "kamokua-strategy"],
              ["🧮", "計算問題の総まとめ", "公式を一枚にまとめる。", "kamokua-calc"],
            ],
          },
          {
            title: "科目Bの演習",
            description: "時間内に解き切る練習。",
            lessons: [
              ["🧮", "科目B演習 アルゴリズム", "公開問題をトレースで解く。", "kamokub-algo"],
              ["🛡️", "科目B演習 セキュリティ", "事例問題を時間内に。", "kamokub-sec"],
              ["⏱️", "時間配分と解く順番", "100分で20問を解き切る。", "time-management"],
            ],
          },
          {
            title: "合格への最終調整",
            description: "復習のしかたと、本番の過ごし方。",
            lessons: [
              ["🔁", "総復習のしかた", "図解カードで弱点を見つける。", "final-review"],
              ["🏁", "CBT受験の当日", "会場での流れと注意点。", "exam-day"],
              ["🎓", "合格のその先", "高度情報技術試験へ、そして現場へ。", "next-step"],
            ],
          },
        ],
      }),
    ],
  },
  // ================ 高度情報技術編（第151回〜） ================
  // シラバスとの対応は docs/topic-maps/adv.md
  {
    id: "adv-common",
    no: 6,
    course: "adv",
    exam: "共通",
    title: "共通（科目A-1）",
    description: "3つの試験と情報処理安全確保支援士試験に共通の知識。基本情報で学んだことの「その先」だけを進みます。",
    subjects: [
      subject({
        id: "adv-start",
        title: "高度試験の入口",
        emoji: "🚪",
        chapters: [
          {
            title: "新しい試験を知る",
            description: "2027年度に始まる試験の形と、学び方。",
            lessons: [
              ["🏷️", "高度情報技術試験とは", "応用情報と高度試験が、3つの試験に生まれ変わる。", "adv-exam"],
              ["🧳", "高度編の歩き方", "共通20回のあと、自分の専門へ進む。", "adv-howto"],
            ],
          },
        ],
      }),
      subject({
        id: "adv-biz",
        title: "経営とデジタル戦略",
        emoji: "🧭",
        chapters: [
          {
            title: "戦略を立てる",
            description: "業界を見て、強みを見つけ、システムにつなげる。",
            lessons: [
              ["♟️", "競争戦略の分析", "ファイブフォース・VRIO・成長マトリクス。", "adv-strategy"],
              ["🗺️", "デジタル戦略とシステム化計画", "DX推進とエンタープライズアーキテクチャ。", "adv-digital-strategy"],
              ["🎨", "デザイン思考とサービスデザイン", "利用者を観察し、試作で確かめる。", "adv-design"],
            ],
          },
        ],
      }),
      subject({
        id: "adv-data",
        title: "データとAIの基本",
        emoji: "📊",
        chapters: [
          {
            title: "データを使う",
            description: "そろえて、読んで、確かめる。",
            lessons: [
              ["🗂️", "データマネジメントの基本", "データを会社の資産として扱う。", "adv-data-mgmt"],
              ["📐", "統計と仮説検定の入口", "正規分布と、2種類の誤り。", "adv-stats"],
            ],
          },
          {
            title: "AIを知る",
            description: "学習のしくみと、生成AIの得意・不得意。",
            lessons: [
              ["🤖", "機械学習の基本", "教師あり・教師なし・強化学習。", "adv-ml"],
              ["💬", "生成AIの基本", "大規模言語モデルとプロンプト。", "adv-genai"],
            ],
          },
        ],
      }),
      subject({
        id: "adv-tech",
        title: "デジタル技術の応用",
        emoji: "⚙️",
        chapters: [
          {
            title: "システムを組み立てる",
            description: "クラウド、ネットワーク、データベース、性能。",
            lessons: [
              ["☁️", "クラウドの設計", "責任共有モデルとアベイラビリティゾーン。", "adv-cloud"],
              ["🌐", "ネットワークの応用", "経路の選び方と、届くまでの時間。", "adv-network"],
              ["🔒", "データベースの応用", "隔離性水準とCAP定理。", "adv-db"],
              ["📈", "システム構成と性能", "アムダールの法則とキャパシティ。", "adv-system"],
            ],
          },
        ],
      }),
      subject({
        id: "adv-dev",
        title: "開発の応用",
        emoji: "🛠️",
        chapters: [
          {
            title: "作り方を選ぶ",
            description: "品質、開発手法、計算量。",
            lessons: [
              ["🔄", "ライフサイクルと品質", "品質特性とテストの網羅率。", "adv-lifecycle"],
              ["🏃", "開発手法とDevOps", "XP・スクラムから継続的デリバリーへ。", "adv-methods"],
              ["⏳", "計算量とグラフ", "O(n log n) と、幅優先探索。", "adv-complexity"],
            ],
          },
        ],
      }),
      subject({
        id: "adv-sec",
        title: "セキュリティと倫理",
        emoji: "🛡️",
        chapters: [
          {
            title: "守りを固める",
            description: "攻める側の手順を知り、守りを重ねる。",
            lessons: [
              ["🎯", "攻撃のライフサイクル", "サイバーキルチェーンとMITRE ATT&CK。", "adv-threats"],
              ["🔑", "認証・検知・暗号の応用", "FIDO2、EDR、メールの送信元の確認。", "adv-sec-tech"],
              ["📋", "リスクと管理策", "リスク対応と、インシデントへの備え。", "adv-sec-mgmt"],
              ["⚖️", "法とAI倫理", "個人情報、AIガイドライン、公平性。", "adv-ethics"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "adv-mg",
    no: 7,
    course: "adv",
    exam: "MG",
    title: "マネジメント（MG）",
    description: "組織を変え、サービスとプロジェクトを動かし、監査で確かめる。高度情報技術マネジメント試験の専門知識です。",
    subjects: [
      subject({
        id: "mg-dx",
        title: "変革とデジタル戦略",
        emoji: "🚀",
        chapters: [
          {
            title: "事業を変える",
            description: "新しい価値を生み、組織に根づかせる。",
            lessons: [
              ["💡", "イノベーションマネジメント", "両利きの経営とPoC。", "mg-innovation"],
              ["🦋", "チェンジマネジメント", "ADKARとコッターの8段階。", "mg-change"],
              ["🧩", "ビジネスモデルとプロダクト", "キャンバス、PMF、優先順位の付け方。", "mg-bizmodel"],
              ["📣", "マーケティングと指標", "CVR・CPA・ROAS・LTVを計算する。", "mg-marketing"],
              ["💰", "投資の評価と契約", "NPV・回収期間・契約の種類。", "mg-investment"],
            ],
          },
        ],
      }),
      subject({
        id: "mg-service",
        title: "サービスマネジメント",
        emoji: "🛎️",
        chapters: [
          {
            title: "サービスを保つ",
            description: "約束し、変え、直し、続ける。",
            lessons: [
              ["🤝", "サービスレベルの設計", "SLI・SLO・SLAと供給者管理。", "mg-service-design"],
              ["🔁", "変更・構成・リリースの管理", "CMDBと、緊急変更の扱い。", "mg-service-change"],
              ["🚨", "インシデントと問題の管理", "まず復旧、次に根本原因。", "mg-service-ops"],
              ["🏗️", "容量とサービス継続", "需要予測・BIA・RTOとRPO。", "mg-continuity"],
            ],
          },
        ],
      }),
      subject({
        id: "mg-pm",
        title: "プロジェクトマネジメント",
        emoji: "📅",
        chapters: [
          {
            title: "価値を届ける",
            description: "立上げから終結まで。",
            lessons: [
              ["🧭", "プロジェクトの立上げとガバナンス", "ビジネスケースと便益。", "mg-pm-gov"],
              ["👥", "チームとステークホルダ", "タックマンの成長モデルとRACI。", "mg-pm-team"],
              ["⏱️", "スケジュールの応用", "PERTの三点見積りとクラッシング。", "mg-pm-schedule"],
              ["📉", "コストとEVMの応用", "完成時の費用を予測する。", "mg-pm-cost"],
              ["🎲", "リスクと品質", "期待金額価値と、脅威・好機への戦略。", "mg-pm-risk"],
            ],
          },
        ],
      }),
      subject({
        id: "mg-gov",
        title: "ガバナンスと監査",
        emoji: "🔍",
        chapters: [
          {
            title: "組織を見張る",
            description: "統制のしくみと、独立した目。",
            lessons: [
              ["🏛️", "ガバナンスと内部統制", "COSOと3つのラインモデル。", "mg-governance"],
              ["🧾", "システム監査の進め方", "監査証拠・監査調書・フォローアップ。", "mg-audit"],
              ["📜", "ビジネス関連法規の応用", "知的財産・労働・取引の法律。", "mg-law"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "adv-da",
    no: 8,
    course: "adv",
    exam: "DA",
    title: "データ・AI（DA）",
    description: "データを整え、分析し、AIで活かし、支える基盤をつくる。高度情報技術データ・AI試験の専門知識です。",
    subjects: [
      subject({
        id: "da-dm",
        title: "データマネジメント",
        emoji: "🗃️",
        chapters: [
          {
            title: "データを整える",
            description: "戦略、役割、品質、意味、保護。",
            lessons: [
              ["🧭", "データ戦略と成熟度", "今の水準を測り、目標との差を埋める。", "da-strategy"],
              ["🏛️", "データガバナンスと役割", "オーナー・スチュワード・データメッシュ。", "da-governance"],
              ["✨", "データ品質の管理", "品質を測り、悪くなる前に止める。", "da-quality"],
              ["🏷️", "メタデータとマスターデータ", "データリネージとゴールデンレコード。", "da-metadata"],
              ["🕶️", "データ流通とプライバシー保護", "k-匿名性と差分プライバシー。", "da-privacy"],
            ],
          },
        ],
      }),
      subject({
        id: "da-ai",
        title: "データ分析とAI",
        emoji: "🧠",
        chapters: [
          {
            title: "分析する",
            description: "目的を決め、数字の意味を読む。",
            lessons: [
              ["🔎", "分析の進め方と可視化", "CRISP-DMと、グラフの選び方。", "da-analysis"],
              ["🎲", "推定と検定", "p値・有意水準・検出力。", "da-statistics"],
              ["📈", "回帰と因果推論", "相関から、原因にせまる。", "da-regression"],
            ],
          },
          {
            title: "AIをつくる・使う",
            description: "評価し、しくみを知り、業務に組み込む。",
            lessons: [
              ["🎯", "機械学習モデルの評価", "適合率・再現率・交差検証。", "da-ml-eval"],
              ["🕸️", "ディープラーニング", "CNN・RNN・Transformer。", "da-deep"],
              ["🔗", "RAGとAIエージェント", "社内の情報で答えさせ、道具を使わせる。", "da-rag"],
            ],
          },
        ],
      }),
      subject({
        id: "da-base",
        title: "データ基盤",
        emoji: "🏗️",
        chapters: [
          {
            title: "ためて流す",
            description: "置き場所、流し方、形、広げ方。",
            lessons: [
              ["🏞️", "データウェアハウスとデータレイク", "スタースキーマとレイクハウス。", "da-platform"],
              ["🚰", "データパイプライン", "ETLとELT、冪等性、CDC。", "da-pipeline"],
              ["📐", "データモデリング", "概念・論理・物理の3段階。", "da-modeling"],
              ["🧱", "索引と分散データベース", "B木・シャーディング・結果整合性。", "da-distributed"],
            ],
          },
        ],
      }),
      subject({
        id: "da-prog",
        title: "データ処理とアルゴリズム",
        emoji: "💻",
        chapters: [
          {
            title: "手を動かす",
            description: "SQLと擬似言語で解く。",
            lessons: [
              ["🪟", "ウィンドウ関数と再帰SQL", "順位・累計・階層をたどる。", "da-sql"],
              ["🗺️", "グラフと最短経路", "幅優先探索とダイクストラ法。", "da-graph"],
              ["🧮", "動的計画法と文字列照合", "小さな答えを使い回す。", "da-dp"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "adv-sy",
    no: 9,
    course: "adv",
    exam: "SY",
    title: "システム（SY）",
    description: "要件を決め、設計し、作って、動かし続ける。高度情報技術システム試験の専門知識です。",
    subjects: [
      subject({
        id: "sy-arch",
        title: "要件とアーキテクチャ",
        emoji: "🏛️",
        chapters: [
          {
            title: "形を決める",
            description: "何を作り、どう分けるか。",
            lessons: [
              ["📝", "要件定義の応用", "非機能要件とCRUDマトリクス。", "sy-requirements"],
              ["🧱", "アーキテクチャパターン", "マイクロサービス・CQRS・Saga。", "sy-architecture"],
              ["🧸", "ドメイン駆動設計とSOLID", "業務の言葉で設計する。", "sy-ddd"],
              ["☸️", "クラウドとコンテナ", "Kubernetes・IaC・移行の6つの道。", "sy-cloud"],
              ["🔋", "信頼性と性能の設計", "冗長化の計算とスケールアウト。", "sy-reliability"],
            ],
          },
        ],
      }),
      subject({
        id: "sy-net",
        title: "ネットワーク設計",
        emoji: "🌐",
        chapters: [
          {
            title: "つなぐ",
            description: "止まらない道をつくり、見張る。",
            lessons: [
              ["🔌", "LANの設計", "VLAN・リンクアグリゲーション・VRRP。", "sy-net-lan"],
              ["🛣️", "ルーティングとIPv6", "最長一致とOSPF。", "sy-net-routing"],
              ["📡", "WAN・モバイル・QUIC", "VPNの選び方と5G。", "sy-net-wan"],
              ["🩺", "ネットワークの運用と障害対応", "SNMPと、切り分けの順番。", "sy-net-ops"],
            ],
          },
        ],
      }),
      subject({
        id: "sy-phys",
        title: "フィジカルコンピューティング",
        emoji: "🤖",
        chapters: [
          {
            title: "現実を動かす",
            description: "センサーで測り、考え、動かす。",
            lessons: [
              ["⏰", "組込みシステムとリアルタイムOS", "締切を守るタスク管理。", "sy-embedded"],
              ["🌡️", "センサーと制御", "A/D変換・PWM・フィードバック。", "sy-control"],
              ["🦾", "ハードウェアの選定と安全", "省電力、FTAとFMEA、フィジカルAI。", "sy-physical"],
            ],
          },
        ],
      }),
      subject({
        id: "sy-devops",
        title: "開発と運用",
        emoji: "🔧",
        chapters: [
          {
            title: "作って動かす",
            description: "確かめ、届け、見守る。",
            lessons: [
              ["🧪", "テスト設計の応用", "判定条件網羅とミューテーションテスト。", "sy-testing"],
              ["🚚", "CI/CDとリリース", "ブルーグリーンとカナリア。", "sy-cicd"],
              ["📟", "SREとオブザーバビリティ", "エラーバジェットとFour Keys。", "sy-sre"],
              ["🕸️", "Webアプリケーションの設計", "REST・GraphQL・SPA。", "sy-web"],
              ["🪄", "AI駆動開発とMLOps", "AIに書かせ、人が確かめる。", "sy-ai-dev"],
            ],
          },
        ],
      }),
      subject({
        id: "sy-sec",
        title: "セキュリティの実装",
        emoji: "🔐",
        chapters: [
          {
            title: "組み込んで守る",
            description: "アプリと、その土台。",
            lessons: [
              ["🛡️", "Webアプリのセキュリティ実装", "CORS・CSP・SameSite。", "sy-sec-web"],
              ["🪪", "認可とインフラのセキュリティ", "OAuth 2.0・OpenID Connect・CVSS。", "sy-sec-infra"],
            ],
          },
        ],
      }),
    ],
  },
  {
    id: "adv-final",
    no: 10,
    course: "adv",
    exam: "共通",
    title: "高度編の総仕上げ",
    description: "共通知識の総ざらいと、事例を読んで選ぶ練習。最後に、受ける試験を決めます。",
    subjects: [
      subject({
        id: "adv-final",
        title: "総仕上げ",
        emoji: "🏁",
        chapters: [
          {
            title: "事例で練習する",
            description: "読んで、根拠を見つけて、選ぶ。",
            lessons: [
              ["🖥️", "科目A-1の総ざらい", "つまずきやすい違いを一気に。", "adv-a1-drill"],
              ["📅", "事例演習 マネジメント", "遅れたプロジェクトと、止まったサービス。", "mg-case"],
              ["📊", "事例演習 データ・AI", "数字の合わない売上レポート。", "da-case"],
              ["🔧", "事例演習 システム", "アクセスが集中する予約サイト。", "sy-case"],
            ],
          },
          {
            title: "決めて、進む",
            description: "試験を選び、その先へ。",
            lessons: [
              ["🧭", "試験の選び方と時間配分", "3つのどれを受けるか。", "adv-choose"],
              ["🎓", "高度編のその先", "学んだことを、仕事につなげる。", "adv-next"],
            ],
          },
        ],
      }),
    ],
  },
];

export type FlatLesson = LessonEntry & {
  number: number; // 講座全体での通し番号（第N回）
  part: PartEntry;
  subject: SubjectEntry;
  chapter: ChapterEntry;
  chapterNo: number; // 科目の中での章番号
  lessonNo: number; // 章の中での番号
};

export const ALL_LESSONS: FlatLesson[] = (() => {
  const out: FlatLesson[] = [];
  let n = 0;
  for (const part of PARTS) {
    for (const subject of part.subjects) {
      subject.chapters.forEach((chapter, ci) => {
        chapter.lessons.forEach((lesson, li) => {
          n += 1;
          out.push({ ...lesson, number: n, part, subject, chapter, chapterNo: ci + 1, lessonNo: li + 1 });
        });
      });
    }
  }
  return out;
})();

export function findLesson(slug: string): FlatLesson | undefined {
  return ALL_LESSONS.find((l) => l.slug === slug);
}

export const COURSES: { id: CourseId; name: string; exam: string }[] = [
  { id: "fe", name: "基本情報編", exam: "基本情報技術者試験" },
  { id: "adv", name: "高度情報技術編", exam: "高度情報技術試験" },
];
