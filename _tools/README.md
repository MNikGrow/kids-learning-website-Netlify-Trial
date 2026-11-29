# BodhiCubs content tools

Used by the monthly BodhiCubs marketing task.

- `printables_lib.py` – shared drawing helpers (fonts, icons, page frame, word search, maze, picture sudoku).
- `example_christmas_packs.py` – how the Christmas packs were built (cover, thank-you page, color + B&W, answer keys).
- `example_pins.py` – how the 1000x1500 Pinterest pins were built from PDF pages.

Each monthly pack lives at `/printables/<slug>/` with `index.html`, PDFs and `img/` previews,
and is linked from `/printables/index.html` and listed in `/sitemap.xml`.

## SEO pages (added 29 Nov 2026)
- `build_seo_pages.py` builds every static SEO page (science topics by grade, brain games, learning games,
  Calm Minute, parents & teachers, about, blog, 404) and rewrites `sitemap.xml` (keeps all /printables/ URLs).
- Text lives in `seo_content.py` (topics, grades, games) and `blog_posts.py` (blog). Game questions are read
  from `index.html`, so new adventures appear automatically once their text is added to `seo_content.py`.
- Run `python3 _tools/build_seo_pages.py` after any change, check the pages, then open a pull request.
- Deep links into the app: `/?grade=3`, `/?adv=<slug>`, `/?brain=<id>`, `/?game=<id>&grade=<n>`, `/?calm=1`, `/?teacher=1`.
- Target audience: USA schools and families (US grades + ages, US spelling, US examples). No Indian curricula (CBSE/NCERT/ICSE).
- `netlify.toml` skips deploys when a push only touches `_tools/` (saves Netlify credits).
- Log every SEO change in `_tools/seo_log.md`.
