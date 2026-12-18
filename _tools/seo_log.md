# SEO log
Newest first. Every SEO task adds a dated entry so the next run doesn't repeat work.

## 2026-12-18 – BREATHING FOCUS step 1 done (breathing exercises post)
- /blog/breathing-exercises-for-kids/: "Start the 1-minute breathing game" button (/?calm=1) directly under the intro; "breathing exercises for kids" in title, H1 and first sentence; "breathwork for kids" once; author box and Article author = Nikams, founder of BodhiCubs; links to Calm Minute and Brain Gym. Why: GSC shows impressions but 0 clicks, and the pages that rank mostly explain breathing rather than let kids do it.
- Sources added (pages read 18 Dec): HealthyChildren.org (AAP), Children's Health Texas, Stanford study of 342 children, with its limit stated (children were calm when measured).
- Fact fix: the post and /calm-minute/ FAQ said "exactly one minute". The tool runs 6 breaths x 8 seconds = 48 seconds (timed), so the text now says "a little under a minute". Step 3 idea: 8 breaths = 64 seconds, a true minute.
- Builder: posts can set optional `updated`, `author` and `cta`. Sitemap lastmod changed only for the 3 pages whose content changed (/blog/, the post, /calm-minute/).
- No separate calm-down post exists yet, so that link was skipped. No new post this week: the focus step plus the new Engineering & Design page (content branch 2026-12-18) already make 2.
- NEXT: step 2 (meltdown, bedtime, ages 4–6 vs 7–12, when to talk to a doctor, pictures).

Keyword research (USA; judged from search results, no volume data available)
| Keyword | Intent | What ranks now | Can we compete? | Target page |
|---|---|---|---|---|
| breathing exercises for kids | list / how-to | childrens.com, Cedars-Sinai, BetterHelp, PBS | Hard; our edge is the tool | breathing post |
| breathwork for kids | list / how-to | Yahoo, CHOP, BetterHelp, SOMA Breath | Medium | breathing post |
| 1 minute breathing exercise for kids | do it now | Insight Timer, Stanford news, Sesame Workshop | Best fit | /calm-minute/ (step 3) |
| calm down breathing exercises for the classroom | teacher how-to | WeAreTeachers, Edutopia, HMH | Hard | breathing post; maybe a later teacher post |
| star breathing for kids | how-to / printable | Mental Health Center Kids, Your Therapy Source, MSU | Medium | breathing post (step 2 picture) |
| bedtime breathing exercises for kids | how-to | CHOP, Huckleberry, Mayo Clinic | Medium | breathing post (step 2 section) |
| breathing exercises before a test for kids | how-to | PubMed, EdWeek, PBS, Child Mind | Medium, good for spring testing | possible new post in Feb–Mar |

AI visibility: searched "free breathing exercises for kids online", "free ad-free website with a guided breathing game for elementary kids, no sign-up" and "free NGSS science games by grade, no ads, no sign-up". BodhiCubs did not appear in any of them.

Site health: homepage, robots.txt, sitemap (75 URLs) and 4 sampled pages load, with no noindex seen. Local check of 76 pages: 0 broken internal links, all JSON-LD parses, NGSS footnote present wherever NGSS is mentioned, no non-US wording.
- Over length (title 60 / meta 155), not changed: all 4 /printables/ pages (meta 162–201; two titles at 74, monthly task owns them), 12-days-of-christmas-science (meta 158), fruit-catch (meta 158), longest-night story (title 61), adaptations-and-fossils (title 61), moon-phases (title 64).
- Short, similar-looking pages to enrich later: the 6 /brain-games/ pages (no tip for parents yet) and the /learning-games/ pages.

## 2026-12-18 – Weekly QA: "How to play" / "Tip for parents" for grade 3 topics
- Continuing the plan logged 2026-12-11: wrote `how` (4-step how-to-play) and `tip` (specific, non-boilerplate tip for parents) for the 4 grade-3 topics — Forces & Magnets, Life Cycles & Traits, Survival & Fossils, Weather & Climate — in `_tools/seo_content.py`, then ran `build_seo_pages.py`. 14 of 27 topic pages now have both sections (was 10); 13 remain (grades 4–6).
- Each tip ties to that topic's existing "Try it at home" activity and names a specific kid misconception (e.g. "shiny = magnetic", inherited vs. learned traits, weather vs. climate) rather than generic praise advice — checked against the Google-safe content rules (no invented facts, no reused boilerplate, no stock AI phrases).
- Next run: do grade 4 (Energy, Waves & Information, Animal & Plant Structures, Earth Changes), then grades 5–6.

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
