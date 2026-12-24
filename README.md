# つきの。情報講座

ITを学んだことのない人が、基本情報技術者試験に合格できる力をつけるための講座サイト（Next.js + MDX）。
基本情報編（第1〜150回）と、2027年秋以降に始まる予定の高度情報技術試験に向けた高度情報技術編（第151〜230回）の2コースがある。
仕組みは「つきの。法律講座」をコピーして改造したもの。世界観はサーバールーム（法廷→サーバールーム、判例カード→図解カード）。

```
npm install
npm run dev     # http://localhost:3001（.claude/launch.json）
npm run check   # 本文・テスト・図解カードの対応を点検
npm run build
```

## レッスンを追加するとき

1. `content/curriculum.ts` で、そのレッスンに `slug` をつける（4つ目の要素）。公開後は slug を変えない（進捗の保存キーになる）
2. `content/lessons/<slug>.mdx` に本文を書く。frontmatter に `syllabus`（前提にしたIPAシラバスの版。例：`Ver.9.1`。正式版が出ていないものは `案 Ver.2.0.3` のように書く）と、あれば `card`（図解カードの id）
3. `content/quizzes/<slug>.json` に5問（各4択、4問正解で合格）。問題文などでは `` `コード` `` と ```` ``` ```` のコードブロックが使える
4. 図解カードを使うなら `content/cards.ts` に追加。`algo` は擬似言語の抜粋、`figure` は等幅の図
5. 読み方に迷う漢字のIT用語が出てきたら、`content/glossary.ts` に読みを足す（各回で最初に出たところに振り仮名がつく）
6. `npm run check` と `npm run build`

本文で使える部品：

- 会話と囲み：`<Talk who="tsukino|you">`、`<Term word reading>`、`<Def title source>`（定義）、`<Example name source>`（事例）、`<Formula title>`（公式）、`<Point>`、`<Caution>`、`<Summary>`
- IT向け：`<Pseudo title>`（中身は ``` のコードブロックで書く。属性に書くと字下げが消える）、`<Trace vars="i,x" rows="1,1/2,3">`、`<Calc steps="式/式/答え">`、`<Bits value="1011" weights="auto">`
- 図解：`<Flow>`、`<Compare>`、`<Parties>`、`<Timeline>`（書き方は `components/Diagram.tsx` の冒頭）

## コース・検索・図版

- コースは `content/curriculum.ts` の `course`（`fe`／`adv`）で分ける。回は末尾に足す（途中に入れると、後ろの回の番号がずれる）
- 高度情報技術編とシラバス案の対応は `docs/topic-maps/adv.md`。正式なシラバスが出たら、本文と `syllabus` を見直す
- 検索の索引は `app/search-index.json/route.ts` がビルド時に作る。別の言い方や読みで探せるようにする言葉は `content/search-words.ts` に足す
- 図版は `python scripts/figures/build.py` で `content/figures/*.svg` を作り、本文に `<Fig name title>` を書く

## 正確さのルール

- 試験制度・出題範囲は、IPA の公表資料（試験要綱・シラバス）で確認できる内容だけを書く。基準にしたシラバスの版を `syllabus` に記す
- 実際の事件・事故を事例にするときは、公的な報告などで確認できるものに限る
- 過去問は IPA が公開している問題だけを使い、出典（年度・問番号）を明記する
- IPA はシラバスを見直すことがある。新しい版が出たら、`syllabus` の表記と本文を見直す

## 先生の画像

`public/images/tsukino.png` に置くと自動で使われる。ないときは仮の絵（`tsukino-placeholder.svg`）になる。

## ログインと学習記録の保存（Supabase）

ログインすると、合格記録と図解カードを Supabase に保存し、別の端末でも続きから学べる。環境変数がなければログインは表示されず、記録はブラウザ（localStorage）にだけ保存される。

1. [Supabase](https://supabase.com) は法律講座と同じプロジェクト（TsukinoLegalCourse）を共用する。ログインのアカウントは共通で、記録は情報講座専用の `info_progress` 表に保存する
2. SQL Editor で `supabase/schema.sql` を実行する（`info_progress` テーブルと、自分の行だけ読み書きできる設定）
3. Authentication → URL Configuration
   - Site URL：法律講座のまま（`https://tsukino-legal-course.vercel.app`）。変えない
   - Redirect URLs：`https://tsukino-info-course.vercel.app/**` と `http://localhost:3001/**`
4. Authentication → Sign In / Providers
   - Email：有効（パスワード・メールのリンクの両方で使う）
   - Google：有効にして、Google Cloud で作った OAuth クライアントの ID とシークレットを入れる（Google 側の「承認済みのリダイレクト URI」には Supabase の画面に出る callback URL を登録）
5. `.env.example` を `.env.local` にコピーして、プロジェクトの URL と、Project Settings → API Keys の Publishable key（`sb_publishable_` で始まる）を入れる。古い anon key は2027年に廃止予定なので使わない。Vercel の Environment Variables にも同じ2つを入れて再デプロイ

メールの送信は、Supabase 標準のままだと1時間に数通までしか送れない。利用者が増えたら Authentication → Emails で独自の SMTP を設定する。
