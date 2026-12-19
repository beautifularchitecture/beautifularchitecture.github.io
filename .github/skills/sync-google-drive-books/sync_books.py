#!/usr/bin/env python3
"""Generate content/english/books.md from a Markdown book list or rclone lsjson output.

No credentials are required for --markdown mode.
For rclone mode, authenticate with `rclone config` (browser OAuth) outside this repo.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def parse_markdown(raw: str) -> list[dict]:
    books: list[dict] = []
    current = "Other"
    for line in raw.splitlines():
        line = line.rstrip()
        m = re.match(r"^## (.+)$", line)
        if m:
            current = m.group(1).strip()
            continue
        m = re.match(r"^### (.+)$", line)
        if m:
            current = m.group(1).strip()
            continue
        if not line.startswith("- "):
            continue
        links = re.findall(r"\[([^\]]+)\]\((https://drive\.google\.com[^)]+)\)", line)
        if not links:
            continue
        title, url = links[0]
        rest = line[len("- "):].replace(f"[{title}]({url})", "", 1).strip()
        extras = []
        for label, extra_url in links[1:]:
            if re.match(r"^copy\s*\d*$", label.strip(), re.I):
                continue
            extras.append({"label": label.strip(), "url": extra_url.strip()})
        note = rest
        for label, extra_url in links[1:]:
            note = note.replace(f"[{label}]({extra_url})", "").strip()
        note = note.strip(" ·").strip()
        if note.startswith("—"):
            note = note[1:].strip()
        if note.startswith("-"):
            note = note[1:].strip()
        books.append(
            {
                "title": title.strip(),
                "url": url.strip(),
                "note": note.strip(),
                "category": current,
                "extras": extras,
            }
        )
    return books


def parse_rclone_json(raw: str) -> list[dict]:
    items = json.loads(raw)
    books = []
    for item in items:
        if item.get("IsDir"):
            continue
        name = item.get("Name") or Path(item.get("Path", "")).name
        title = re.sub(r"\.(pdf|epub|mobi|azw3?)$", "", name, flags=re.I).strip()
        path = item.get("Path", "")
        category = str(Path(path).parent).replace("_", " ").replace("-", " ").strip(".") or "Other"
        url = item.get("WebViewLink") or item.get("Link") or ""
        books.append({"title": title, "url": url, "note": "", "category": category, "extras": []})
    return [b for b in books if b["title"]]


def render_page(books: list[dict]) -> str:
    data = json.dumps(books, ensure_ascii=False)
    return """+++
title = "Books"
meta_title = "Books"
description = "A library view of books and references, grouped by topic."
draft = false
layout = "single"
+++

<div class="books-library">
  <p class="books-intro">A library view of books and references from my Google Drive collection. Each card links to the file in Google Drive.</p>
  <div class="books-controls">
    <input id="book-search" class="books-search" type="search" placeholder="Search by title, author or topic..." aria-label="Search books">
    <div class="books-count" id="books-count"></div>
  </div>
  <div id="books-grid" class="books-grid" aria-live="polite"></div>
</div>

<style>
.books-controls{display:flex;gap:1rem;align-items:center;flex-wrap:wrap;margin:1rem 0 1.25rem;}
.books-search{flex:1;min-width:220px;padding:.75rem 1rem;border:1px solid #d8d8d8;border-radius:.6rem;background:transparent;color:inherit;font-size:1rem;}
.books-count{font-size:.95rem;opacity:.8;}
.books-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:1rem;max-height:75vh;overflow:auto;padding:.25rem .25rem 1rem;}
.book-card{display:flex;flex-direction:column;border:1px solid rgba(0,0,0,.08);border-radius:.8rem;background:rgba(255,255,255,.7);color:inherit;overflow:hidden;min-height:320px;transition:transform .12s ease, box-shadow .12s ease;}
.dark .book-card{background:rgba(255,255,255,.04);border-color:rgba(255,255,255,.12);}
.book-card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(0,0,0,.08);}
.book-main-link{display:flex;flex-direction:column;text-decoration:none;color:inherit;flex:1;}
.book-cover{height:220px;display:flex;align-items:center;justify-content:center;background:linear-gradient(180deg,#f3f4f6,#e8eaee);overflow:hidden;}
.dark .book-cover{background:linear-gradient(180deg,#2a2f3a,#1f2430);}
.book-cover img{width:100%;height:100%;object-fit:cover;display:block;}
.book-fallback{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.5rem;padding:1rem;color:#6b7280;height:100%;width:100%;}
.book-fallback svg{width:56px;height:56px;opacity:.75;}
.book-fallback span{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;text-align:center;}
.book-body{padding:.75rem .75rem .9rem;display:flex;flex-direction:column;gap:.35rem;}
.book-title{font-size:.95rem;line-height:1.35;font-weight:600;}
.book-note{font-size:.78rem;line-height:1.35;opacity:.78;}
.book-cat{font-size:.68rem;text-transform:uppercase;letter-spacing:.05em;opacity:.65;}
.book-extras{font-size:.75rem;padding:0 .75rem .9rem;margin-top:-.25rem;}
.book-extras a{margin-right:.5rem;text-decoration:underline;}
</style>

<script>
(function(){
  const BOOKS = """ + data + """;
  const grid = document.getElementById('books-grid');
  const search = document.getElementById('book-search');
  const count = document.getElementById('books-count');
  const fallbackSvg = '<div class="book-fallback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg><span>Book</span></div>';

  function esc(s){return String(s||'').replace(/[&<>"']/g, m=>({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[m]));}

  function card(b){
    const extras = (b.extras||[]).map(x=>`<a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.label)}</a>`).join('');
    const main = b.url ? `<a class="book-main-link" href="${esc(b.url)}" target="_blank" rel="noopener" data-title="${esc(b.title)}">` : `<div class="book-main-link" data-title="${esc(b.title)}">`;
    const mainEnd = b.url ? '</a>' : '</div>';
    return `<div class="book-card-wrap">
      <div class="book-card">
        ${main}
          <div class="book-cover">${fallbackSvg}</div>
          <div class="book-body">
            <div class="book-cat">${esc(b.category)}</div>
            <div class="book-title">${esc(b.title)}</div>
            ${b.note ? `<div class="book-note">${esc(b.note)}</div>` : ''}
          </div>
        ${mainEnd}
        ${extras ? `<div class="book-extras">${extras}</div>` : ''}
      </div>
    </div>`;
  }

  function render(list){
    grid.innerHTML = list.map(card).join('');
    count.textContent = list.length + ' item' + (list.length===1?'':'s');
    observeCovers();
  }

  const coverCache = new Map();
  async function findCover(title){
    if(coverCache.has(title)) return coverCache.get(title);
    const q = encodeURIComponent(title.replace(/\\([^)]*\\)/g,'').replace(/,?\\s*(2nd|3rd|4th|5th|6th|7th|8th|9th|1st)\\s+Edition/ig,'').trim());
    const url = `https://openlibrary.org/search.json?title=${q}&limit=1&fields=cover_i,title`;
    try{
      const r = await fetch(url, {headers:{'Accept':'application/json'}});
      if(!r.ok) throw 0;
      const j = await r.json();
      const doc = j.docs && j.docs.find(d=>d.cover_i);
      const cover = doc ? `https://covers.openlibrary.org/b/id/${doc.cover_i}-M.jpg` : null;
      coverCache.set(title, cover);
      return cover;
    }catch(e){
      coverCache.set(title, null);
      return null;
    }
  }

  let io;
  function observeCovers(){
    if(io) io.disconnect();
    const cards = grid.querySelectorAll('[data-title]');
    io = new IntersectionObserver((entries)=>{
      entries.forEach(async (entry)=>{
        if(!entry.isIntersecting) return;
        const el = entry.target;
        io.unobserve(el);
        const title = el.getAttribute('data-title');
        const cover = await findCover(title);
        if(!cover) return;
        const box = el.querySelector('.book-cover');
        const img = new Image();
        img.loading = 'lazy';
        img.alt = title + ' cover';
        img.onload = ()=>{ box.innerHTML=''; box.appendChild(img); };
        img.src = cover;
      });
    }, {root: grid, rootMargin: '200px'});
    cards.forEach(c=>io.observe(c));
  }

  function apply(){
    const q = search.value.trim().toLowerCase();
    const filtered = !q ? BOOKS : BOOKS.filter(b =>
      (b.title||'').toLowerCase().includes(q) ||
      (b.note||'').toLowerCase().includes(q) ||
      (b.category||'').toLowerCase().includes(q)
    );
    render(filtered);
  }

  search.addEventListener('input', apply);
  apply();
})();
</script>
"""


def load_env(path: str) -> dict[str, str]:
    env: dict[str, str] = {}
    p = Path(path)
    if not p.exists():
        return env
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def fetch_drive_books(folder_id: str, client_id: str, client_secret: str) -> list[dict]:
    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except Exception as e:
        raise SystemExit(
            "Missing Google Drive dependencies. Install with:\n"
            "  python3 -m pip install --user google-api-python-client google-auth-oauthlib\n"
            f"Original import error: {e}"
        )

    config = {
        "installed": {
            "client_id": client_id,
            "client_secret": client_secret,
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost"],
        }
    }
    scopes = ["https://www.googleapis.com/auth/drive.readonly"]
    flow = InstalledAppFlow.from_client_config(config, scopes=scopes)
    creds = flow.run_local_server(port=0, open_browser=True, prompt="consent")
    service = build("drive", "v3", credentials=creds, cache_discovery=False)

    books: list[dict] = []

    def list_children(parent: str) -> list[dict]:
        items: list[dict] = []
        page_token = None
        while True:
            resp = (
                service.files()
                .list(
                    q=f"'{parent}' in parents and trashed=false",
                    fields="nextPageToken, files(id,name,mimeType,webViewLink)",
                    pageToken=page_token,
                    pageSize=1000,
                    supportsAllDrives=True,
                    includeItemsFromAllDrives=True,
                )
                .execute()
            )
            items.extend(resp.get("files", []))
            page_token = resp.get("nextPageToken")
            if not page_token:
                break
        return items

    def walk(folder: str, category: str) -> None:
        for item in list_children(folder):
            mime = item.get("mimeType", "")
            name = item.get("name", "")
            if mime == "application/vnd.google-apps.folder":
                walk(item["id"], name or category)
                continue
            title = re.sub(r"\.(pdf|epub|mobi|azw3?)$", "", name, flags=re.I).strip()
            if not title:
                continue
            books.append(
                {
                    "title": title,
                    "url": item.get("webViewLink") or f"https://drive.google.com/file/d/{item['id']}/view",
                    "note": "",
                    "category": category,
                    "extras": [],
                }
            )

    root = service.files().get(fileId=folder_id, fields="id,name,mimeType", supportsAllDrives=True).execute()
    root_name = root.get("name") or "Books"
    walk(folder_id, root_name)
    return books


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--markdown", help="Path to a Markdown book list")
    parser.add_argument("--rclone-json", help="Path to rclone lsjson output")
    parser.add_argument("--drive", action="store_true", help="Sync from Google Drive using .env credentials (browser OAuth)")
    parser.add_argument("--env", default=".env", help="Path to .env file (default: .env)")
    parser.add_argument("--output", default="content/english/books.md", help="Output Hugo page path")
    args = parser.parse_args()

    chosen = sum([bool(args.markdown), bool(args.rclone_json), bool(args.drive)])
    if chosen != 1:
        raise SystemExit("Provide exactly one source: --markdown, --rclone-json, or --drive")

    if args.markdown:
        books = parse_markdown(Path(args.markdown).read_text(encoding="utf-8"))
    elif args.rclone_json:
        books = parse_rclone_json(Path(args.rclone_json).read_text(encoding="utf-8"))
    else:
        env = load_env(args.env)
        client_id = env.get("GOOGLE_CLIENT_ID", "")
        client_secret = env.get("GOOGLE_CLIENT_SECRET", "")
        folder_id = env.get("GOOGLE_DRIVE_FOLDER_ID", "")
        missing = [k for k, v in [("GOOGLE_CLIENT_ID", client_id), ("GOOGLE_CLIENT_SECRET", client_secret), ("GOOGLE_DRIVE_FOLDER_ID", folder_id)] if not v]
        if missing:
            raise SystemExit(f"Missing required .env values: {', '.join(missing)}. See .env.example.")
        books = fetch_drive_books(folder_id=folder_id, client_id=client_id, client_secret=client_secret)

    Path(args.output).write_text(render_page(books), encoding="utf-8")
    print(f"wrote {len(books)} items to {args.output}")


if __name__ == "__main__":
    main()
