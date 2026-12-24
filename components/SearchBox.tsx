"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useDeferredValue, useEffect, useMemo, useRef, useState } from "react";
import { useProgress } from "@/lib/progress";
import { mark, parseQuery, search, type Piece, type SearchIndex } from "@/lib/search";

let loading: Promise<SearchIndex> | null = null;
/** 索引は最初に開いたときだけ読む。失敗したら次に開いたときにやり直す。 */
function loadIndex(): Promise<SearchIndex> {
  loading ??= fetch("/search-index.json")
    .then((r) => {
      if (!r.ok) throw new Error(String(r.status));
      return r.json() as Promise<SearchIndex>;
    })
    .catch((e) => {
      loading = null;
      throw e;
    });
  return loading;
}

const EXAMPLES = ["稼働率", "正規化", "公開鍵", "二分探索", "生成AI"];

function Marked({ pieces }: { pieces: Piece[] }) {
  return pieces.map((p, i) => (p.hit ? <mark key={i}>{p.t}</mark> : <span key={i}>{p.t}</span>));
}

export function SearchBox() {
  const dialog = useRef<HTMLDialogElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const list = useRef<HTMLUListElement>(null);
  const router = useRouter();
  const progress = useProgress();
  const [index, setIndex] = useState<SearchIndex | null>(null);
  const [failed, setFailed] = useState(false);
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const query = useDeferredValue(q);

  const open = () => {
    if (dialog.current?.open) return;
    dialog.current?.showModal();
    input.current?.select();
    setFailed(false);
    loadIndex().then(setIndex, () => setFailed(true));
  };
  const close = () => dialog.current?.close();

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const el = e.target as HTMLElement;
      const typing = el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName);
      if ((e.key.toLowerCase() === "k" && (e.ctrlKey || e.metaKey)) || (e.key === "/" && !typing && !e.ctrlKey && !e.metaKey && !e.altKey)) {
        e.preventDefault();
        open();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  const { hits, total } = useMemo(() => (index ? search(index, query) : { hits: [], total: 0 }), [index, query]);
  const alts = useMemo(() => (index ? parseQuery(query, index.words).flat() : []), [index, query]);
  const current = Math.min(sel, Math.max(0, hits.length - 1));

  useEffect(() => {
    list.current?.children[current]?.scrollIntoView({ block: "nearest" });
  }, [current, hits]);

  const onKeyDown = (e: React.KeyboardEvent) => {
    // 日本語の変換を確定する Enter では動かさない
    if (e.nativeEvent.isComposing) return;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (hits.length) setSel((current + (e.key === "ArrowDown" ? 1 : hits.length - 1)) % hits.length);
    } else if (e.key === "Enter" && hits[current]) {
      e.preventDefault();
      close();
      router.push(`/lessons/${hits[current].doc.slug}`);
    }
  };

  return (
    <>
      <button type="button" className="search-open" onClick={open} aria-label="講座を検索する" aria-haspopup="dialog">
        <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2">
          <circle cx="8.5" cy="8.5" r="5.5" />
          <path d="M13 13l5 5" strokeLinecap="round" />
        </svg>
        <span className="search-open-text">講座を検索</span>
        <kbd>/</kbd>
      </button>
      <dialog
        ref={dialog}
        className="search-dialog"
        aria-label="講座を検索"
        onClick={(e) => e.target === e.currentTarget && close()}
      >
        <div className="search-panel">
          <div className="search-row">
            <input
              ref={input}
              type="search"
              value={q}
              placeholder="用語・回の名前・第N回"
              aria-label="検索する言葉"
              role="combobox"
              aria-expanded={hits.length > 0}
              aria-controls="search-results"
              aria-activedescendant={hits.length ? `search-hit-${current}` : undefined}
              autoComplete="off"
              enterKeyHint="search"
              onChange={(e) => {
                setQ(e.target.value);
                setSel(0);
              }}
              onKeyDown={onKeyDown}
            />
            <button type="button" className="search-close" onClick={close}>
              閉じる
            </button>
          </div>
          <p className="search-status" role="status">
            {failed
              ? "検索の準備に失敗しました。通信を確かめて、もう一度開いてください。"
              : !index
                ? "検索の準備中です…"
                : !query.trim()
                  ? "言葉を入れてください。空白で区切ると、両方をふくむ回を探します。"
                  : total
                    ? `${total}回分が見つかりました${total > hits.length ? `（上位${hits.length}件を表示）` : ""}`
                    : `「${query.trim()}」は見つかりませんでした。短い言葉や、別の言い方でためしてください。`}
          </p>
          {index && !query.trim() && (
            <div className="search-examples">
              {EXAMPLES.map((x) => (
                <button
                  key={x}
                  type="button"
                  onClick={() => {
                    setQ(x);
                    setSel(0);
                    input.current?.focus();
                  }}
                >
                  {x}
                </button>
              ))}
            </div>
          )}
          <ul id="search-results" ref={list} role="listbox" aria-label="検索結果" className="search-results">
            {hits.map(({ doc, snippet }, i) => (
              <li key={doc.slug} id={`search-hit-${i}`} role="option" aria-selected={i === current} onMouseMove={() => i !== current && setSel(i)}>
                <Link href={`/lessons/${doc.slug}`} onClick={close} tabIndex={-1} prefetch={false}>
                  <span className="search-hit-meta">
                    第{doc.no}回　{doc.subject}
                    {progress?.passed[doc.slug] && <b>✓ 合格</b>}
                  </span>
                  <span className="search-hit-title">
                    {doc.emoji} <Marked pieces={mark(doc.title, alts)} />
                  </span>
                  <span className="search-hit-text">
                    <Marked pieces={snippet} />
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </dialog>
    </>
  );
}
