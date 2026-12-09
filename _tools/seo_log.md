# SEO log
Newest first. Every SEO task adds a dated entry so the next run doesn't repeat work.

## 2026-12-09 – Christmas Special (/christmas/, 8 new crawlable pages)
- Competitor check: Topmarks and Busy Things (UK, Busy Things paid), Twinkl (sign-up), ABCya (ads) for Christmas games; Christmas audio stories are mostly paid (Audible); "12 days of Christmas science" results are ad-heavy blog lists (Science Sparks, Little Bins); sleigh-physics resources are UK worksheets (IET). Gap filled: free, ad-free, no sign-up, US grades, read-along audio + play-together game.
- New pages: /christmas/ (hub + Snow Day Kit + teacher send-home note), 5 read-along audio science stories, /christmas/santa-sleigh-push-game/ (new forces & friction game, 1–2 players, NGSS K-PS2-1, 3-PS2-1), /christmas/12-days-of-christmas-science/ (experiment + 2-min game + talk question per day, printable checklist).
- Each page: own title/meta/canonical, breadcrumb + LearningResource/VideoGame/ItemList/FAQ schema, OG image /img/christmas-special-og.jpg, in sitemap.xml, linked from homepage (glowing top bar + SEO section + nav) and the main nav on every static page.
- Stories use the recorded kid voice when /audio/en/<vhash>.mp3 exists (list in _tools/christmas_voice_lines.txt, all TODO), otherwise the browser voice (en-US).
- Site-wide: contrast fixes for current nav link and footer small text (WCAG AA). Homepage bar switches back to printables after 6 Jan 2027.
- Next: request indexing for /christmas/ pages in Search Console; pins for the new pages once live; record kid voice for story lines.

## 2026-11-29 (later) – NGSS + USA-only + legal pages
- All 26 topic pages now target "[topic] game for [N]th grade" keywords and show their NGSS code; LearningResource schema has educationalAlignment (NGSS).
- Removed all CBSE/NCERT references; US units/spelling; app labels "Grade"; Spanish "coming soon" instead of Hindi/Marathi.
- Added /privacy/ and /terms/ (linked from every page footer, homepage and printables). CONTACT_EMAIL in build_seo_pages.py must be set before publishing.
- Google Analytics: google signals + ad personalization disabled on all pages.

## 2026-11-29 – Site rebuild for Google (USA focus)
- Added 61 crawlable pages: /science-games/ (hub, 6 grade pages, 28 topic pages), /brain-games/ (hub + 6),
  /learning-games/ (hub + 11), /calm-minute/, /parents-and-teachers/, /about/, /blog/ (index + 3 posts), /404.html.
- Homepage: new title/meta (US, grades + ages), real H1, hero alt text, removed meta keywords, Organization +
  WebSite schema, USD offer, FAQ updated, internal links to all new pages, app labels "Class" -> "Grade" (English).
- Deep links from static pages into the game app. Sitemap now 66 URLs.
- Blog posts live: breathing-exercises-for-kids, brain-games-for-kids, easy-science-experiments-at-home.
- Next: submit sitemap in Google Search Console; 2 new blog posts per week; outreach for links.
