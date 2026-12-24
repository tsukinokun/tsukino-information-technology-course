// サイト全体の基本情報（SEO・OGP・sitemap で使う）
export const SITE_URL = "https://tsukino-info-course.vercel.app";
export const SITE_NAME = "つきの。情報講座";
export const SITE_DESCRIPTION =
  "ITを学んだことのない人が、基本情報技術者試験に合格できる力をつけるための無料講座。エンジニアのつきの。先生との会話で、2進数からアルゴリズム、セキュリティまで一歩ずつ。基本情報編150回と、その先の高度情報技術編80回。動作テストに合格すると図解カードが集まります。";

// SNS共有用の画像（1200×630）。各ページの openGraph で明示して、ページごとの設定でも消えないようにする
export const OG_IMAGE = { url: "/images/og.png", width: 1200, height: 630, alt: "つきの。情報講座：ゼロから、基本情報技術者試験合格まで。" };
