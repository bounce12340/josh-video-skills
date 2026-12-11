#!/usr/bin/env python3
"""merge_hits: combine x-scout and threads-scout hit lists into one topic list for the Scout.

Usage:
  python3 merge_hits.py x_hits.json threads_hits.json [more.json ...] [--out topics.json] [--md topics.md]

Input: the --out files of x_scout.py and threads_scout.py (lists of hits with url, author, created_at, text,
topic_type, ...). Output: one entry per story, with every post about it, the platforms it appeared on, and one
suggested skill / style taken from x-scout's shared table.

Two hits count as the same story when:
  - they are the same post (same URL), or
  - they link to the same external page (a URL in the text, or in x-scout's expanded "links" since X shortens
    links to t.co; tracking parameters ignored), or
  - their texts overlap enough: character-bigram Jaccard >= --similarity (default 0.45).
Bigrams work for Chinese and English alike but not across them: an English X post and a Chinese Threads post
about the same news stay separate unless they share a link. The Scout reviews the list either way.

Order: stories seen on both platforms first, then by number of posts, then newest first. Read-only and offline:
no network calls. Engagement numbers are kept as the platforms gave them (Threads search returns none).
"""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_scout import ORDER, SUGGEST  # noqa: E402  shared topic table

URL = re.compile(r"(?:https?://|www\.)[^\s)」』>\]]+", re.I)
POST_HOSTS = ("x.com", "twitter.com", "t.co", "threads.com", "threads.net")
TRACKING = re.compile(r"^(utm_|igsh|si$|ref$|s$|t$|fbclid|gclid)")


def platform_of(url):
    host = urlparse(url or "").netloc.lower()
    return "threads" if "threads." in host else "x" if host.endswith(("x.com", "twitter.com")) else "other"


def norm_link(u):
    p = urlparse(u if "://" in u else "https://" + u)
    host = p.netloc.lower().removeprefix("www.")
    q = "&".join(kv for kv in p.query.split("&") if kv and not TRACKING.match(kv.split("=")[0].lower()))
    return f"{host}{p.path.rstrip('/')}" + (f"?{q}" if q else "")


def external_links(text):
    out = set()
    for u in URL.findall(text or ""):
        n = norm_link(u.rstrip(".,;:!?"))
        if not n.split("/")[0].endswith(POST_HOSTS):
            out.add(n)
    return out


def bigrams(text):
    t = URL.sub(" ", (text or "").lower())
    t = re.sub(r"[^\w㐀-鿿]+", "", t)
    return {t[i:i + 2] for i in range(len(t) - 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hits", nargs="+", help="hits JSON files from x_scout.py / threads_scout.py --out")
    ap.add_argument("--similarity", type=float, default=0.45, help="bigram Jaccard to call two texts one story")
    ap.add_argument("--out")
    ap.add_argument("--md", help="also write a Markdown list for the Scout's proposal")
    a = ap.parse_args()

    hits, seen = [], set()
    for path in a.hits:
        for h in json.loads(Path(path).read_text(encoding="utf-8")):
            key = h.get("url") or f"{path}#{h.get('id')}"
            if key in seen:
                continue
            seen.add(key)
            h["platform"] = platform_of(h.get("url"))
            links = external_links(h.get("text")) | external_links(" ".join(h.get("links") or []))
            h["_links"], h["_grams"] = links, bigrams(h.get("text"))
            hits.append(h)
    if not hits:
        sys.exit("no hits in the inputs")

    parent = list(range(len(hits)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(len(hits)):
        for j in range(i + 1, len(hits)):
            x, y = hits[i], hits[j]
            same_link = bool(x["_links"] & y["_links"])
            g = len(x["_grams"] | y["_grams"])
            if same_link or (g and len(x["_grams"] & y["_grams"]) / g >= a.similarity):
                parent[find(i)] = find(j)

    groups = {}
    for i, h in enumerate(hits):
        groups.setdefault(find(i), []).append(h)

    topics = []
    for members in groups.values():
        members.sort(key=lambda h: h.get("created_at") or "", reverse=True)
        counts = Counter(h.get("topic_type", "ai_news") for h in members)
        # most common type wins; ties go to the type x-scout checks first (more specific)
        typ = min(counts, key=lambda t: (-counts[t], ORDER.index(t) if t in ORDER else len(ORDER)))
        skill, style, reason = SUGGEST.get(typ, SUGGEST["ai_news"])
        platforms = sorted({h["platform"] for h in members})
        topics.append({
            "headline": members[0].get("text", "")[:120],
            "topic_type": typ, "suggested_skill": skill, "suggested_style": style, "reason": reason,
            "platforms": platforms, "posts": len(members),
            "latest": members[0].get("created_at"),
            "links": sorted(set().union(*(h["_links"] for h in members))),
            "sources": [{k: h.get(k) for k in ("platform", "url", "author", "created_at", "metrics", "text")}
                        for h in members],
        })
    topics.sort(key=lambda t: t["latest"] or "", reverse=True)          # newest first ...
    topics.sort(key=lambda t: (-len(t["platforms"]), -t["posts"]))       # ... within cross-platform / post count

    for n, t in enumerate(topics, 1):
        print(f"{n:>2}. [{t['topic_type']}] {'+'.join(t['platforms'])} x{t['posts']} | {t['suggested_skill']} | "
              f"{t['suggested_style']}\n    {t['headline'][:90]!r}")
        for s in t["sources"]:
            print(f"      {s['platform']:<7} {s['url']}")
    print(f"{len(hits)} hits -> {len(topics)} topics", file=sys.stderr)

    if a.out:
        Path(a.out).write_text(json.dumps(topics, ensure_ascii=False, indent=2), encoding="utf-8")
    if a.md:
        out = ["# Topic candidates (merged x-scout + threads-scout)", "",
               "Keyword classification will misfire: review each before proposing. A post is a lead, not a source.", ""]
        for n, t in enumerate(topics, 1):
            out.append(f"## {n}. {t['headline'][:80]}")
            out.append(f"- Type: {t['topic_type']} · Platforms: {', '.join(t['platforms'])} · Posts: {t['posts']}")
            out.append(f"- Suggested: {t['suggested_skill']} · {t['suggested_style']} ({t['reason']})")
            if t["links"]:
                out.append("- Shared links: " + ", ".join(t["links"]))
            out += [f"- {s['platform']}: {s['url']} (@{s['author']}, {s['created_at']})" for s in t["sources"]]
            out.append("")
        Path(a.md).write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
