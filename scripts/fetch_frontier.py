#!/usr/bin/env python3
"""
Unmask Frontier Academic Ingestion Script
Author: 9thpreacher | Repository: https://github.com/9thpreacher/Unmask
License: CC BY-NC-SA 4.0
"""

import json
import os
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

TOPICS = [
    "logical fallacy detection",
    "presupposition triggers",
    "rhetorical structure theory",
    "deontic logic",
    "signaling and screening",
    "framing analysis",
]

ARXIV_CATS = ["cs.CL", "cs.GT", "cs.LO"]
OUTPUT_PATH = os.path.join("research_inbox", "evolution_log.md")


def fetch_arxiv(topic: str, max_results: int = 3) -> list[dict]:
    cat_query = " OR ".join(f"cat:{c}" for c in ARXIV_CATS)
    query = f'all:"{topic}" AND ({cat_query})'
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "Unmask-Frontier/2.1.0"})
    papers = []
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns):
            title_el = entry.find("atom:title", ns)
            summary_el = entry.find("atom:summary", ns)
            id_el = entry.find("atom:id", ns)
            pub_el = entry.find("atom:published", ns)
            if title_el is not None and summary_el is not None:
                title = " ".join((title_el.text or "").split())
                summary = " ".join((summary_el.text or "").split())
                paper_id = (id_el.text or "").strip() if id_el is not None else ""
                published = (pub_el.text or "")[:10] if pub_el is not None else ""
                papers.append(
                    {
                        "source": "arXiv",
                        "topic": topic,
                        "id": paper_id,
                        "title": title,
                        "published": published,
                        "abstract": summary[:450] + ("..." if len(summary) > 450 else ""),
                    }
                )
    except Exception as exc:
        print(f"[WARN] arXiv fetch failed for '{topic}': {exc}")
    return papers


def fetch_semantic_scholar(topic: str, limit: int = 3) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "query": topic,
            "limit": limit,
            "fields": "title,abstract,year,url,paperId",
        }
    )
    url = f"https://api.semanticscholar.org/graph/v1/paper/search?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "Unmask-Frontier/2.1.0"})
    papers = []
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for item in data.get("data", []):
            title = (item.get("title") or "").strip()
            abstract = (item.get("abstract") or "").strip()
            if not title:
                continue
            papers.append(
                {
                    "source": "Semantic Scholar",
                    "topic": topic,
                    "id": item.get("url") or item.get("paperId") or "",
                    "title": title,
                    "published": str(item.get("year") or ""),
                    "abstract": (abstract[:450] + ("..." if len(abstract) > 450 else ""))
                    if abstract
                    else "No abstract available.",
                }
            )
    except Exception as exc:
        print(f"[WARN] Semantic Scholar fetch failed for '{topic}': {exc}")
    return papers


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    seen_titles = set()
    collected = []

    for topic in TOPICS:
        for paper in fetch_arxiv(topic, max_results=2) + fetch_semantic_scholar(topic, limit=2):
            norm_title = paper["title"].lower()
            if norm_title not in seen_titles:
                seen_titles.add(norm_title)
                collected.append(paper)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Unmask Frontier Evolution Log",
        "",
        f"- **Updated**: {now}",
        "- **Author**: 9thpreacher | **License**: CC BY-NC-SA 4.0",
        f"- **Total Unique Papers**: {len(collected)}",
        "",
    ]

    if not collected:
        lines.append("> Network unavailable or no papers returned in this run. Fallback to local scientific frameworks.")
    else:
        for idx, p in enumerate(collected, 1):
            lines.extend(
                [
                    f"## {idx}. {p['title']}",
                    f"- **Source**: {p['source']} | **Topic**: `{p['topic']}` | **Date**: {p['published']}",
                    f"- **Link**: {p['id']}",
                    f"- **Abstract**: {p['abstract']}",
                    "",
                ]
            )

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[OK] Wrote {len(collected)} unique papers to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
