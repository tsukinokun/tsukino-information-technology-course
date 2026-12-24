import type { Metadata, Viewport } from "next";
import Link from "next/link";
import { DotGothic16, Noto_Sans_JP } from "next/font/google";
import { ThemeToggle, themeInitScript } from "@/components/ThemeToggle";
import { AccountButton } from "@/components/AccountButton";
import { SearchBox } from "@/components/SearchBox";
import { Ticker } from "@/components/Ticker";
import { RackEmblem } from "@/components/Emblem";
import { OG_IMAGE, SITE_DESCRIPTION, SITE_NAME, SITE_URL } from "@/lib/site";
import "./globals.css";

const dot = DotGothic16({ weight: "400", subsets: ["latin"], variable: "--font-dot", display: "swap" });
// 見出しは端正なゴシック体にする（変数名は法律講座の CSS と揃えて --font-serif-jp のまま）
const serif = Noto_Sans_JP({ weight: ["700", "900"], subsets: ["latin"], variable: "--font-serif-jp", display: "swap", preload: false });

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: `${SITE_NAME}｜ゼロから基本情報技術者試験合格まで`, template: `%s｜${SITE_NAME}` },
  description: SITE_DESCRIPTION,
  applicationName: SITE_NAME,
  keywords: ["基本情報技術者試験", "基本情報", "FE", "IPA", "情報処理技術者試験", "独学", "初心者", "アルゴリズム", "擬似言語", "情報セキュリティ", "科目A", "科目B", "応用情報", "高度情報技術試験", "無料講座"],
  authors: [{ name: "つきの。" }],
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    locale: "ja_JP",
    siteName: SITE_NAME,
    url: "/",
    title: `${SITE_NAME}｜ゼロから基本情報技術者試験合格まで`,
    description: SITE_DESCRIPTION,
    images: [OG_IMAGE],
  },
  twitter: {
    card: "summary_large_image",
    title: `${SITE_NAME}｜ゼロから基本情報技術者試験合格まで`,
    description: SITE_DESCRIPTION,
    images: [OG_IMAGE.url],
  },
  formatDetection: { telephone: false },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#14202e" },
    { media: "(prefers-color-scheme: dark)", color: "#0a1018" },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ja" className={`${dot.variable} ${serif.variable}`} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeInitScript }} />
      </head>
      <body>
        <header className="site-header">
          <div className="container header-inner">
            <Link href="/" className="site-title">
              <RackEmblem />
              <span className="site-title-text">
                <span className="site-title-ja">つきの。情報講座</span>
                <span className="site-title-en">TSUKINO IT SCHOOL</span>
              </span>
            </Link>
            <nav className="site-nav">
              <SearchBox />
              <Link href="/">講座一覧</Link>
              <Link href="/collection">構成図ラック</Link>
              <AccountButton />
              <ThemeToggle />
            </nav>
          </div>
        </header>
        <Ticker />
        <main className="container main">{children}</main>
        <footer className="site-footer">
          <div className="container">
            <p>
              この講座は基本情報技術者試験と高度情報技術試験の学習を目的とした個人の講座で、IPA（独立行政法人情報処理推進機構）とは関係ありません。
              出題範囲・用語は各回に記したシラバスの版に基づいています。試験制度・シラバスの最新情報は IPA の発表で確認してください。
            </p>
            <p className="footer-close">
              <RackEmblem size={18} /> 本日の作業は以上です。おつかれさまでした <RackEmblem size={18} />
            </p>
            <p>© つきの。</p>
          </div>
        </footer>
      </body>
    </html>
  );
}
