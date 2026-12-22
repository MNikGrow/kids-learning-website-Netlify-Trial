# -*- coding: utf-8 -*-
"""Builds the static, crawlable SEO pages for bodhicubs.com from the game data in index.html
plus the hand-written text in _tools/seo_content.py and _tools/blog_posts.py.

Run from the repo root:   python3 _tools/build_seo_pages.py
It (re)writes: /science-games/**, /brain-games/**, /learning-games/**, /calm-minute/,
/parents-and-teachers/, /about/, /blog/**, /404.html, /assets/site.css and /sitemap.xml.
It never edits index.html or /printables/ (the sitemap keeps every existing /printables/ page).
"""
import html, json, os, random, re, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from seo_content import GRADES, GRADE_INTRO, TOPICS, BRAIN, ARCADE
from blog_posts import POSTS
from christmas_content import STORIES, DAYS, HUB_FAQ

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bodhicubs.com"
TODAY = datetime.date.today().isoformat()
GA = "G-YG3XM6J38Q"
# Contact email shown on Privacy, Terms and About pages. MUST be set before publishing.
CONTACT_EMAIL = "bodhicubs@gmail.com"
LEGAL_UPDATED = "November 29, 2026"
E = html.escape
PAGES = []  # (path, lastmod, priority)


def app_slug(name):
    """Must match slugOf() in index.html's deep-link script."""
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&", "and")))


# ---------------- read game data from index.html ----------------
def load_game_data():
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    adv = {}
    for m in re.finditer(r'mkAdv\("([^"]+)",M\("([^"]*)","([^"]*)","([^"]*)","([^"]*)"[^)]*\),\[(.*?)\]\);', s, re.S):
        name, _rib, _badge, card, desc, body = m.groups()
        qs = []
        for row in re.findall(r'"((?:[^"\\]|\\.)*)"', body):
            p = row.split("|")
            if len(p) >= 7:
                qs.append(dict(q=p[0], a=p[1:5], c=0, tip=p[5], ok=p[6]))
        adv[name] = dict(desc=desc, card=card, qs=qs, facts=[])
    qre = r'\{q:"(.*?)",a:\[(.*?)\],c:(\d)[^}]*?tip:"(.*?)",ok:"(.*?)"'
    for m in re.finditer(r'^"([^"]+)":\{accent:.*?\n((?: \{q:.*\n)+)', s, re.M):
        qs = [dict(q=q.group(1), a=re.findall(r'"(.*?)"', q.group(2)), c=int(q.group(3)), tip=q.group(4), ok=q.group(5))
              for q in re.finditer(qre, m.group(2))]
        adv.setdefault(m.group(1), dict(desc="", card="", qs=[], facts=[]))["qs"] += qs
    ex = re.search(r"const EXTRA=\{(.*?)\n\};", s, re.S)
    if ex:
        for m in re.finditer(r'^"([^"]+)":\[\n((?: \{q:.*\n?)+)', ex.group(1), re.M):
            for q in re.finditer(qre, m.group(2)):
                adv[m.group(1)]["qs"].append(dict(q=q.group(1), a=re.findall(r'"(.*?)"', q.group(2)), c=int(q.group(3)), tip=q.group(4), ok=q.group(5)))
    fa = re.search(r"const FACTS=\{(.*?)\n\};", s, re.S)
    if fa:
        for m in re.finditer(r'^"([^"]+)":\[(.*?)\],?$', fa.group(1), re.M):
            if m.group(1) in adv:
                adv[m.group(1)]["facts"] = re.findall(r'"(.*?)"', m.group(2))
    classes = {}
    for m in re.finditer(r"(\d):\{label:'(?:Class|Grade) \d',age:'[^']*',emoji:'[^']*'[^}]*?adv:(\[[^\]]*\]|CL4\.slice\(\))", s):
        classes[int(m.group(1))] = m.group(2)
    for m in re.finditer(r"CLASSES\[(\d)\]=\{label:'(?:Class|Grade) \d'.*?adv:(\[[^\]]*\])", s):
        classes[int(m.group(1))] = m.group(2)
    for m in re.finditer(r"CLASSES\[(\d)\]\.adv=(\[[^\]]*\])", s):  # later overrides (NGSS lists)
        classes[int(m.group(1))] = m.group(2)
    cl4 = re.findall(r'^"([^"]+)":\{accent:', s, re.M)
    grade_topics = {g: (cl4 if v.startswith("CL4") else re.findall(r'"(.*?)"', v)) for g, v in classes.items()}
    return adv, grade_topics


ADV, GRADE_TOPICS = load_game_data()
TOPIC_GRADE = {t: g for g, ts in GRADE_TOPICS.items() for t in ts}
missing = [t for t in TOPIC_GRADE if t not in TOPICS]
if missing:
    sys.exit("Add text for these topics in _tools/seo_content.py first: %s" % missing)


def us(text):
    """Light US-spelling pass for game text shown on the pages."""
    for a, b in (("Colours", "Colors"), ("colours", "colors"), ("Colour", "Color"), ("colour", "color"),
                 ("favourite", "favorite"), ("centre", "center"), ("metres", "meters"), ("Torches", "Flashlights"),
                 ("torch", "flashlight"), ("fibre", "fiber"), ("grey", "gray")):
        text = text.replace(a, b)
    return text


def grade_name(g):
    return "%s Grade" % GRADES[g]["ord"]


def ngss_note(T, g):
    if T.get("ngss"):
        return "Grade guide: %s (ages %s). Matches NGSS* %s — %s." % (grade_name(g), GRADES[g]["age"], E(T["ngss"]), E(T["ngss_label"]))
    return "Grade guide: %s (ages %s). Health bonus topic (not part of NGSS science standards)." % (grade_name(g), GRADES[g]["age"])


def contact_html():
    if CONTACT_EMAIL:
        return '<a href="mailto:%s">%s</a>' % (E(CONTACT_EMAIL), E(CONTACT_EMAIL))
    return '<mark>[contact email to be added before publishing]</mark>'


def topic_url(t):
    return "/science-games/%s/" % TOPICS[t]["slug"]


def grade_url(g):
    return "/science-games/%s-grade/" % GRADES[g]["ord"]


# ---------------- page template ----------------
NAV = [("/christmas/", "🎄 Christmas"), ("/science-games/", "Science Games"), ("/brain-games/", "Brain Games"), ("/learning-games/", "Learning Games"),
       ("/calm-minute/", "Calm Minute"), ("/printables/", "Printables"), ("/blog/", "Blog"), ("/parents-and-teachers/", "Parents & Teachers")]


def breadcrumb_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (u, n) in enumerate(crumbs)]}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    if not faq:
        return ""
    return '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (E(q), E(a)) for q, a in faq) + "</section>"


def page(path, title, meta, h1, body, crumbs, lead="", cta=None, ld=(), priority="0.6", og_type="website", head_extra="", body_extra="", og_image="/landing-1280.webp"):
    assert len(title) <= 65, (path, len(title), title)
    assert len(meta) <= 160, (path, len(meta), meta)
    lds = [breadcrumb_ld(crumbs)] + [x for x in ld if x]
    nav = "".join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if path.startswith(u) else "", E(n)) for u, n in NAV)
    bc = " <span>›</span> ".join(('<a href="%s">%s</a>' % (u, E(n)) if i < len(crumbs) - 1 else '<span aria-current="page">%s</span>' % E(n))
                                 for i, (u, n) in enumerate(crumbs))
    cta_html = '<p class="ctaRow"><a class="cta" href="%s">%s</a></p>' % (E(cta[0]), E(cta[1])) if cta else ""
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(meta)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="{og_type}"><meta property="og:url" content="{SITE}{path}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(meta)}"><meta property="og:image" content="{SITE}{og_image}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/icon-192.png"><meta name="theme-color" content="#684bff">
<link rel="stylesheet" href="/assets/site.css">{head_extra}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}',{{allow_google_signals:false,allow_ad_personalization_signals:false}});</script>
{"".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in lds)}
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/">Bodhi<span>Cubs</span> <b aria-hidden="true">🐘</b></a><nav aria-label="Main">{nav}</nav></div></header>
<main class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{bc}</nav>
<h1>{E(h1)}</h1>
{('<p class="lead">%s</p>' % lead) if lead else ""}
{cta_html}
{body}
</main>
<footer class="foot"><div class="wrap">
<p><b>BodhiCubs</b> — free, ad-free science games, brain games and mindful breathing for kids ages 6–12. No sign-up, no ads, no chat. Progress stays on your own device.</p>
<p><a href="/science-games/">Science games</a> · <a href="/brain-games/">Brain games</a> · <a href="/learning-games/">Learning games</a> · <a href="/calm-minute/">Calm Minute</a> · <a href="/printables/">Free printables</a> · <a href="/blog/">Blog</a> · <a href="/parents-and-teachers/">Parents &amp; teachers</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy Policy</a> · <a href="/terms/">Terms of Use</a></p>
<p class="small">* NGSS* and Next Generation Science Standards* are registered trademarks of WestEd. Neither WestEd nor the lead states and partners that developed the Next Generation Science Standards were involved in the production of this website, and do not endorse it.</p>
<p class="small">© 2026 BodhiCubs</p></div></footer>{body_extra}
</body></html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)
    if path != "/404.html":
        PAGES.append((path, TODAY, priority))


def cards(items):
    """items: (url, emoji, title, text)"""
    return '<div class="cards">' + "".join(
        '<a class="card" href="%s"><span class="em" aria-hidden="true">%s</span><b>%s</b><small>%s</small></a>' % (u, e, E(t), E(x))
        for u, e, t, x in items) + "</div>"


# ---------------- science topic pages ----------------
def topic_pages():
    for t, g in TOPIC_GRADE.items():
        T, G, A = TOPICS[t], GRADES[g], ADV[t]
        qs = A["qs"]
        learn = "".join("<li>%s</li>" % E(us(q["ok"])) for q in qs[:6])
        rnd = random.Random(t)
        qhtml = []
        for i, q in enumerate(qs, 1):
            opts = list(range(len(q["a"])))
            rnd.shuffle(opts)
            letters = "ABCD"
            ans_letter = letters[opts.index(q["c"])]
            qhtml.append('<li><p class="q"><b>%d.</b> %s</p><ol class="opts" type="A">%s</ol><details><summary>Show answer</summary><p><b>%s) %s</b> — %s</p><p class="hint">💡 Hint: %s</p></details></li>' % (
                i, E(us(q["q"])), "".join("<li>%s</li>" % E(us(q["a"][k])) for k in opts), ans_letter, E(us(q["a"][q["c"]])), E(us(q["ok"])), E(us(q["tip"]))))
        facts = "".join("<li>%s</li>" % E(us(f)) for f in A["facts"])
        sibs = [x for x in GRADE_TOPICS[g] if x != t]
        body = f"""
<p>{E(T['intro'])}</p>
{('<section><h2>How to play</h2><ol>%s</ol></section>' % ''.join('<li>%s</li>' % E(h) for h in T['how'])) if T.get('how') else ''}
<section><h2>What your child will learn</h2><ul class="ticks">{learn}</ul></section>
<section><h2>Practice questions ({len(qs)})</h2><p>Try these with your child, then <a href="/?adv={app_slug(t)}">play the full game</a> for pictures, hints, stars and stickers.</p><ol class="quiz">{''.join(qhtml)}</ol></section>
{('<section><h2>Did you know?</h2><ul>%s</ul></section>' % facts) if facts else ''}
{('<section><h2>Tip for parents</h2><p>%s</p></section>' % E(T['tip'])) if T.get('tip') else ''}
<section><h2>Try it at home</h2><ul>{''.join('<li>%s</li>' % E(h) for h in T['home'])}</ul></section>
<section><h2>More {grade_name(g).lower()} science games</h2>{cards([(topic_url(x), ADV[x]['card'] or '🔬', TOPICS[x]['kw'], us(ADV[x]['desc'])) for x in sibs])}
<p><a href="{grade_url(g)}">See all {grade_name(g).lower()} science games →</a> · <a href="/brain-games/">Brain games</a> · <a href="/printables/">Free printables</a></p></section>
<p class="small">{ngss_note(T, g)}</p>"""
        ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": T["kw"], "description": T["meta"],
              "url": SITE + topic_url(t), "learningResourceType": ["Game", "Quiz"], "educationalLevel": "%s (ages %s)" % (grade_name(g), G["age"]),
              "isAccessibleForFree": True, "inLanguage": "en", "teaches": us(A["desc"]) or T["kw"],
              "audience": {"@type": "EducationalAudience", "educationalRole": "student"},
              "provider": {"@type": "Organization", "name": "BodhiCubs", "url": SITE + "/"}}
        if T.get("ngss"):
            ld["educationalAlignment"] = [{"@type": "AlignmentObject", "alignmentType": "teaches", "educationalFramework": "Next Generation Science Standards",
                                           "targetName": c.strip(), "targetDescription": T["ngss_label"]} for c in T["ngss"].split(",")]
        page(topic_url(t), "%s (Free) | BodhiCubs" % T["kw"] if len(T["kw"]) < 44 else "%s | BodhiCubs" % T["kw"], T["meta"], T["kw"], body,
             [("/", "Home"), ("/science-games/", "Science Games"), (grade_url(g), grade_name(g)), (topic_url(t), T["kw"])],
             lead="Free · %s (ages %s) · %d questions · No ads, no sign-up" % (grade_name(g), G["age"], len(qs)),
             cta=("/?adv=%s" % app_slug(t), "▶ Play %s now — free" % us(t)), ld=[ld], priority="0.7")


def grade_pages():
    for g, G in GRADES.items():
        ts = GRADE_TOPICS[g]
        special = [a for a in ARCADE.values() if a.get("grade") == g]
        body = f"""
<p>{E(GRADE_INTRO[g])}</p>
<h2>{grade_name(g)} science topics</h2>
{cards([(topic_url(t), ADV[t]['card'] or '🔬', TOPICS[t]['kw'], us(ADV[t]['desc'])) for t in ts])}
<h2>Arcade games for {grade_name(g).lower()}</h2>
<p>Every grade turns its science questions into arcade games: Answer Catch, Memory Match, True or False and Balloon Pop{(', plus a special game — <a href="/learning-games/%s/">%s</a>' % (special[0]['slug'], E(special[0]['name']))) if special else ''}.</p>
<h2>Other grades</h2>
<p>{' · '.join('<a href="%s">%s science games</a>' % (grade_url(x), grade_name(x)) for x in GRADES if x != g)}</p>
<p class="small">Topics follow the {grade_name(g).lower()} units of the Next Generation Science Standards* (NGSS*) used by most US states{', plus a health bonus topic' if any(not TOPICS[t].get('ngss') for t in ts) else ''}.</p>"""
        title = "%s Science Games (Ages %s) – Free | BodhiCubs" % (grade_name(g), G["age"])
        meta = "Free %s science games for kids ages %s: %s. Picture quizzes with hints. No ads, no sign-up." % (
            grade_name(g).lower(), G["age"], ", ".join(us(t).lower() for t in ts[:4]))
        if len(meta) > 160:
            meta = "Free %s science games for kids ages %s. Picture quizzes with hints and fun facts. No ads, no sign-up." % (grade_name(g).lower(), G["age"])
        ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "%s science games" % grade_name(g),
              "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + topic_url(t), "name": TOPICS[t]["kw"]} for i, t in enumerate(ts)]}
        page(grade_url(g), title, meta, "%s Science Games for Kids (Ages %s)" % (grade_name(g), G["age"]), body,
             [("/", "Home"), ("/science-games/", "Science Games"), (grade_url(g), grade_name(g))],
             lead="%d free topics · picture quizzes · arcade games · no ads" % len(ts),
             cta=("/?grade=%d" % g, "▶ Play %s science — free" % grade_name(g).lower()), ld=[ld], priority="0.8")


def science_hub():
    faq = [("Are these science games free?", "Yes. Every science game on BodhiCubs is free, with no ads and no sign-up."),
           ("What grades are covered?", "1st to 6th grade (ages 6–12). Each grade has 4–5 science topics plus arcade games."),
           ("Do the games work on phones and tablets?", "Yes. They run in any modern browser on phones, tablets, Chromebooks and computers."),
           ("Is it safe for my child?", "Yes. There are no ads, no chat and no accounts. Progress is saved only on your own device.")]
    body = "".join(f"""<h2><a href="{grade_url(g)}">{grade_name(g)} science games</a> <small>(ages {G['age']})</small></h2>
{cards([(topic_url(t), ADV[t]['card'] or '🔬', TOPICS[t]['kw'], us(ADV[t]['desc'])) for t in GRADE_TOPICS[g]])}""" for g, G in GRADES.items())
    body = '<p>BodhiCubs has %d free science topics for 1st to 6th grade. Each one is a short picture quiz with hints, “Did you know?” facts, stars and stickers — wrong answers turn into clues, so kids learn by trying again.</p>' % len(TOPIC_GRADE) + body + faq_html(faq)
    page("/science-games/", "Free Science Games for Kids (Grades 1–6) | BodhiCubs",
         "Free online science games for kids in 1st to 6th grade: plants, animals, the body, magnets, light, water and more. No ads, no sign-up.",
         "Free Science Games for Kids (Grades 1–6)", body, [("/", "Home"), ("/science-games/", "Science Games")],
         lead="%d topics · ages 6–12 · works on any device · no ads" % len(TOPIC_GRADE), cta=("/", "▶ Start playing — free"), ld=[faq_ld(faq)], priority="0.9")


def brain_pages():
    items = [("/brain-games/%s/" % B["slug"], e, B["kw"], B["intro"].split(".")[0] + ".") for (bid, B), e in zip(BRAIN.items(), "💡🚂🔍🔢👀🌗")]
    for (bid, B), e in zip(BRAIN.items(), "💡🚂🔍🔢👀🌗"):
        others = [x for x in items if x[0] != "/brain-games/%s/" % B["slug"]]
        body = f"""<p>{E(B['intro'])}</p>
<h2>How to play</h2><ol>{''.join('<li>%s</li>' % E(h) for h in B['how'])}</ol>
<h2>Why it helps</h2><p>{E(B['name'])} trains <b>{E(B['skill'])}</b>. The game adapts to your child: it gets harder after three right answers in a row and easier after a mistake, so kids stay challenged but not frustrated. One to three minutes a day is enough.</p>
<h2>More brain games</h2>{cards(others)}
<p><a href="/blog/brain-games-for-kids/">Parent guide: which brain games actually help →</a></p>"""
        ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": B["name"], "description": B["intro"], "learningResourceType": "Game",
              "isAccessibleForFree": True, "teaches": B["skill"], "educationalLevel": "Ages 6–12", "url": SITE + "/brain-games/%s/" % B["slug"]}
        page("/brain-games/%s/" % B["slug"], "%s – %s, Free | BodhiCubs" % (B["kw"], B["name"]) if len(B["kw"]) + len(B["name"]) < 38 else "%s (Free) | BodhiCubs" % B["kw"],
             ("Free %s game for kids ages 6–12: %s. Adapts to your child's level. No ads, no sign-up." % (B["skill"], B["name"]))[:158],
             (B["kw"] if B["name"].lower() in B["kw"].lower() else "%s: %s" % (B["kw"], B["name"])), body, [("/", "Home"), ("/brain-games/", "Brain Games"), ("/brain-games/%s/" % B["slug"], B["name"])],
             lead="Free · ages 6–12 · trains %s · 1–3 minutes" % E(B["skill"]), cta=("/?brain=%s" % bid, "▶ Play %s — free" % B["name"]), ld=[ld])
    faq = [("Are these brain games free?", "Yes. All six Brain Gym games are free, ad-free and need no sign-up."),
           ("What ages are they for?", "Ages 6–12. The games adapt, so younger and older kids both stay at the right level."),
           ("How long should my child play?", "One to three minutes per game, or about five minutes a day in total, is plenty.")]
    body = """<p>The BodhiCubs Brain Gym has six short brain-training games for kids. Each one practices a different thinking skill — memory, logic, reasoning, speed, focus and spatial thinking — and adapts to your child's level. A skills chart shows parents how their child is growing.</p>""" + cards(items) + \
        """<h2>A simple daily routine</h2><p>Try “three minutes, three games”: one memory game, one logic game and one focus game, then stop. Short, regular practice works better than long sessions.</p><p><a href="/blog/brain-games-for-kids/">Read the parent guide to brain games →</a></p>""" + faq_html(faq)
    page("/brain-games/", "Free Brain Games for Kids (Ages 6–12) | BodhiCubs",
         "Free brain games for kids ages 6–12: memory, logic, focus, quick math and spatial puzzles that adapt to your child. No ads, no sign-up.",
         "Free Brain Games for Kids (Ages 6–12)", body, [("/", "Home"), ("/brain-games/", "Brain Games")],
         lead="6 games · memory, logic, focus, speed, spatial · adapts to your child", cta=("/?brain=1", "▶ Open the Brain Gym — free"), ld=[faq_ld(faq)], priority="0.9")


def arcade_pages():
    items = [("/learning-games/%s/" % A["slug"], "🎮", A["name"], A["intro"].split(".")[0] + ".") for A in ARCADE.values()]
    for gid, A in ARCADE.items():
        if gid == "fc":
            play = ("/?play=fruit-catch", "▶ Play Fruit Catch — free")
            practice = "<p>%s A round lasts 5 minutes.</p>" % E(A["practice"])
        elif A.get("grade"):
            g = A["grade"]
            play = ("/?game=%s&grade=%d" % (gid, g), "▶ Play %s — free" % A["name"])
            practice = '<p>%s uses the <a href="%s">%s science questions</a>, so kids review real topics while they play.</p>' % (E(A["name"]), grade_url(g), grade_name(g).lower())
        else:
            play = ("/?game=%s&grade=3" % gid, "▶ Play %s — free" % A["name"])
            practice = ("<p>Choose your grade to play with that grade's science questions: " + " · ".join(
                '<a href="/?game=%s&amp;grade=%d">%s</a>' % (gid, g, grade_name(g)) for g in GRADES) + "</p>"
                + "<p>%s</p>" % E(A["practice"]))
        how_steps = "<ol>%s</ol>" % "".join("<li>%s</li>" % E(s) for s in A["how"])
        body = "<p>%s</p><h2>How to play</h2>%s<h2>What your child practices</h2>%s<h2>Tip for parents</h2><p>%s</p><h2>More learning games</h2>%s" % (
            E(A["intro"]), how_steps, practice, E(A["tip"]), cards([x for x in items if x[2] != A["name"]]))
        page("/learning-games/%s/" % A["slug"], "%s: Free Science Game for Kids | BodhiCubs" % A["name"] if gid != "fc" else "Fruit Catch: Healthy Food Game for Kids | BodhiCubs",
             ("%s: free %s for kids ages 6–12. %s No ads." % (A["name"], "healthy eating game" if gid == "fc" else "science review game", A["intro"].split(".")[0] + "."))[:158],
             ("Fruit Catch: a Healthy Food Game for Kids" if gid == "fc" else "%s: a Science Review Game for Kids" % A["name"]), body,
             [("/", "Home"), ("/learning-games/", "Learning Games"), ("/learning-games/%s/" % A["slug"], A["name"])],
             lead="Free · ages 6–12 · no ads, no sign-up", cta=play, priority="0.5")
    body = "<p>BodhiCubs turns science questions into arcade games, so practice feels like play. Each grade unlocks its own special game, and Fruit Catch teaches healthy eating in five minutes.</p>" + cards(items)
    page("/learning-games/", "Fun Learning Games for Kids (Free, No Ads) | BodhiCubs",
         "Free fun learning games for kids ages 6–12: catch, match, pop and race to the right science answer. Ad-free arcade games that teach.",
         "Fun Learning Games for Kids", body, [("/", "Home"), ("/learning-games/", "Learning Games")],
         lead="%d arcade games · science review · ages 6–12" % len(ARCADE), cta=("/", "▶ Start playing — free"), priority="0.8")


def calm_page():
    faq = [("How long is the Calm Minute?", "A little under a minute — six slow breaths."),
           ("What age is it for?", "Ages 4–12. Younger children can follow the circle with an adult."),
           ("Is it free?", "Yes. It is free, ad-free and needs no sign-up.")]
    body = """<p>The Calm Minute is a free, one-minute guided breathing exercise for kids. A circle grows while your child breathes in and shrinks while they breathe out, and Bodhi the baby elephant breathes along. It is a simple way to settle down before homework, after recess or at bedtime.</p>
<h2>How to use it</h2><ol><li>Sit comfortably and put one hand on your tummy.</li><li>Breathe in through your nose while the circle grows.</li><li>Breathe out slowly while the circle shrinks.</li><li>Repeat until the minute is over, then notice how your body feels.</li></ol>
<h2>When it helps</h2><ul><li>Before tests or homework, to focus</li><li>After active play, to slow down</li><li>When feelings get big, as a calm-down tool</li><li>At bedtime, as part of a wind-down routine</li></ul>
<p>Breathing exercises are an everyday calming tool, not a treatment. If you are worried about your child's anxiety, talk with your pediatrician or school counselor.</p>
<p><a href="/blog/breathing-exercises-for-kids/">7 more breathing exercises for kids →</a></p>""" + faq_html(faq)
    page("/calm-minute/", "1-Minute Breathing Exercise for Kids (Free) | BodhiCubs",
         "Free 1-minute guided breathing exercise for kids: breathe with Bodhi the elephant as the circle grows and shrinks. Calm down, focus, sleep. No ads.",
         "Calm Minute: a 1-Minute Breathing Exercise for Kids", body, [("/", "Home"), ("/calm-minute/", "Calm Minute")],
         lead="Free · 1 minute · ages 4–12 · no ads", cta=("/?calm=1", "🧘 Start the Calm Minute"), ld=[faq_ld(faq)], priority="0.8")


def parents_page():
    faq = [("Do kids need an account?", "No. There are no accounts. A first name (or nickname) and progress are stored only on your own device."),
           ("Can teachers assign homework?", "Yes. Pick a grade and topic, set the number of questions and share the link. Students send back a short result code that you paste into the results page."),
           ("Is there a school plan?", "School plans are coming soon. Everything shown here is free today.")]
    body = """<p>BodhiCubs is built for busy parents and teachers who want screen time to be short, useful and safe. Everything here is free and works on any device without an app download.</p>
<h2>For parents</h2><ul class="ticks"><li><b>Progress report</b> — stars, accuracy, strong and weak topics, and a brain-skills chart.</li><li><b>Screen-time limit</b> — set a daily limit; Bodhi gently suggests a break when time is up.</li><li><b>No ads, no chat, no accounts</b> — progress stays on your device.</li><li><b>Free printables</b> — <a href="/printables/">screen-free puzzle and activity packs</a> to print at home.</li></ul>
<h2>For teachers</h2><ul class="ticks"><li><b>Homework links</b> — choose a grade, topic and number of questions, then share the link with your class or by message.</li><li><b>Result codes</b> — students send back a code; paste codes to see a class results table.</li><li><b>Printable worksheets</b> — print any grade's science questions with an answer key.</li><li><b>Quick warm-ups</b> — the <a href="/brain-games/">Brain Gym</a> and <a href="/calm-minute/">Calm Minute</a> work as 1–3 minute class starters.</li></ul>
<h2>Browse by grade</h2><p>""" + " · ".join('<a href="%s">%s</a>' % (grade_url(g), grade_name(g)) for g in GRADES) + "</p>" + faq_html(faq)
    page("/parents-and-teachers/", "Free Science Games for Classroom & Home | BodhiCubs",
         "Free science and brain games for teachers and parents: homework links, result codes, progress reports, worksheets and screen-time limits. No ads.",
         "For Parents and Teachers", body, [("/", "Home"), ("/parents-and-teachers/", "Parents & Teachers")],
         lead="Homework links · progress reports · printable worksheets · screen-time limits", cta=("/?teacher=1", "Open the Parent & Teacher Corner"), ld=[faq_ld(faq)], priority="0.7")


def about_page():
    body = """<p><b>BodhiCubs</b> is a free, ad-free learning website for children aged 6–12. Kids learn science through picture quizzes and arcade games, train their thinking in the Brain Gym and take a one-minute breathing break in the Calm Minute.</p>
<h2>Our promise</h2><ul class="ticks"><li>Free to play, with no ads.</li><li>No accounts, no chat and no personal data collected from children. Progress stays on your device.</li><li>Short sessions and gentle screen-time limits — we want kids learning, not hooked.</li><li>Mistakes become hints, so children learn by trying again.</li></ul>
<h2>Why “Bodhi”?</h2><p><i>Bodhi</i> means “awakening” — a mind that is curious, calm and kind. Our guide, Bodhi, is a friendly baby elephant who shares a short thought about kindness, patience or noticing the world each day.</p>
<h2>Contact</h2><p>Questions or ideas from parents and teachers are always welcome: """ + contact_html() + """. See our <a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms of Use</a>.</p>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "BodhiCubs", "url": SITE + "/", "logo": SITE + "/icon-512.png"}
    page("/about/", "About BodhiCubs – Free, Ad-Free Learning for Kids", "BodhiCubs is a free, ad-free learning website for kids ages 6–12: science games, brain games and mindful breathing. No accounts, no chat, no ads.",
         "About BodhiCubs", body, [("/", "Home"), ("/about/", "About")], ld=[org], priority="0.4")


def blog_pages():
    for p in POSTS:
        url = "/blog/%s/" % p["slug"]
        art = {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"][:110], "description": p["meta"], "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
               "author": {"@type": "Person", "name": p["author"], "jobTitle": "Founder of BodhiCubs", "url": SITE + "/about/"} if p.get("author") else {"@type": "Organization", "name": "BodhiCubs"}, "publisher": {"@type": "Organization", "name": "BodhiCubs", "logo": {"@type": "ImageObject", "url": SITE + "/icon-512.png"}},
               "mainEntityOfPage": SITE + url, "image": SITE + "/landing-1280.webp"}
        others = [x for x in POSTS if x is not p]
        byline = "By %s, founder of BodhiCubs" % E(p["author"]) if p.get("author") else "BodhiCubs team"
        box = '<aside class="author"><p><b>By %s, founder of BodhiCubs</b></p><p>BodhiCubs is a free, ad-free learning website for kids ages 6–12. <a href="/about/">About BodhiCubs</a></p></aside>' % E(p["author"]) if p.get("author") else ""
        body = '<p class="small">Updated %s · %s</p><article class="post">%s</article>%s%s<h2>More from the blog</h2>%s' % (
            p.get("updated", p["date"]), byline, p["body"], faq_html(p.get("faq")), box, cards([("/blog/%s/" % x["slug"], "📝", x["title"], x["summary"][:110] + "…") for x in others]))
        page(url, p["title"] + " | BodhiCubs" if len(p["title"]) <= 52 else p["title"], p["meta"], p["h1"], body,
             [("/", "Home"), ("/blog/", "Blog"), (url, p["title"])], lead=E(p["summary"]), cta=p.get("cta"), ld=[art, faq_ld(p["faq"]) if p.get("faq") else None], priority="0.6", og_type="article")
    body = cards([("/blog/%s/" % x["slug"], "📝", x["title"], x["summary"]) for x in POSTS])
    page("/blog/", "BodhiCubs Blog: Science, Brain Games & Calm for Kids",
         "Practical ideas for parents and teachers: easy science experiments, brain games, breathing exercises and screen-time tips for kids ages 6–12.",
         "The BodhiCubs Blog", body, [("/", "Home"), ("/blog/", "Blog")], lead="Short, practical ideas for parents and teachers of kids ages 6–12.", priority="0.7")


def legal_pages():
    c = contact_html()
    priv = f"""<p class="small">Last updated: {LEGAL_UPDATED}</p>
<p><b>The short version:</b> BodhiCubs is a free learning website for children. We do not show ads, we do not have accounts, and we do not ask children for personal information. Game progress stays in your own browser. We use Google Analytics only to count visits and improve the site, with advertising features turned off.</p>
<h2>Who we are</h2><p>BodhiCubs (“we”, “us”) runs the website bodhicubs.com. Questions about this policy: {c}.</p>
<h2>Information stored only on your device</h2><p>To make the games work, your browser saves a few things in its own local storage: a first name or nickname that your child may type, a buddy picture, stars, stickers, levels, streaks and settings such as sound and screen-time limits. <b>This information never leaves your device and is not sent to us.</b> You can delete it at any time with the Reset option in the Parent &amp; Teacher Corner or by clearing your browser data for bodhicubs.com.</p>
<h2>Homework links and result codes</h2><p>Teachers and parents can create homework links, and children can create a short result code (which contains the nickname and score). These are made on your device and are shared only if you choose to share them, for example by copying or sending them in a message app. We do not receive them.</p>
<h2>Website analytics</h2><p>We use Google Analytics 4 to understand how many people visit, which pages are used and what kind of device and browser they use, so we can improve the site. Google Analytics uses cookies and processes information such as your IP address, approximate location (country or city), pages viewed and the website that referred you. We have turned off Google signals and advertising personalization, we do not use the data for advertising, and we do not try to identify individual visitors. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout">Google Analytics opt-out browser add-on</a>. Learn more in <a href="https://policies.google.com/privacy">Google’s Privacy Policy</a>.</p>
<h2>Hosting and other services</h2><p>The site is hosted by Netlify, which processes technical information such as IP addresses in server logs to deliver and protect the website. Some printable pages load fonts from Google Fonts, which receives your IP address when the font is downloaded. If you share a result using your device’s share menu or a message app, that app’s own privacy policy applies.</p>
<h2>Children’s privacy</h2><p>BodhiCubs is made for children ages 6–12 and their parents and teachers. We do not knowingly collect personal information from children: there are no accounts, no chat, no forms and no ads. If you believe a child has sent us personal information, contact us at {c} and we will delete it.</p>
<h2>Your choices</h2><ul><li>Clear your browser data or use Reset to delete all game progress.</li><li>Block cookies or use the Google Analytics opt-out add-on to stop analytics.</li><li>We do not track visitors across other websites and we do not sell or share personal information. Our site does not respond differently to “Do Not Track” browser signals.</li></ul>
<h2>Security</h2><p>The site uses HTTPS. Because we keep game data only on your device, the safety of that data also depends on the security of your device.</p>
<h2>Changes</h2><p>If we change this policy, we will update the date at the top of this page. Important changes will be noted on the home page.</p>
<h2>Contact</h2><p>{c}</p>"""
    page("/privacy/", "Privacy Policy | BodhiCubs", "How BodhiCubs protects privacy: no ads, no accounts, no personal information from children. Game progress stays on your device.",
         "Privacy Policy", priv, [("/", "Home"), ("/privacy/", "Privacy Policy")], priority="0.3")
    terms = f"""<p class="small">Last updated: {LEGAL_UPDATED}</p>
<p>Welcome to BodhiCubs. By using bodhicubs.com you agree to these Terms of Use. If you are a child, please use BodhiCubs with the permission of a parent, guardian or teacher.</p>
<h2>1. Free educational service</h2><p>BodhiCubs provides free science games, brain games, a breathing exercise, articles and printables for learning at home and in classrooms. We may add, change or remove features at any time.</p>
<h2>2. Personal and classroom use</h2><p>You may use the games and printables for personal, family, homeschool and classroom use, including printing copies for your students. You may not sell, resell, re-publish or redistribute our content, printables, images or code, or present them as your own, without our written permission. Linking to our pages is welcome.</p>
<h2>3. Ownership</h2><p>The BodhiCubs name, the Bodhi character, the games, text, images and printables are owned by BodhiCubs and protected by copyright and other laws.</p>
<h2>4. Acceptable use</h2><p>Please do not try to disrupt the website, copy it in bulk, break its security, or use it for any unlawful purpose.</p>
<h2>5. Educational information and safety</h2><p>Our content is for general education and is written for children ages 6–12. We work to keep it accurate, but we cannot promise it is complete or error-free. Home activities and science experiments should always be done with adult supervision. Our breathing exercise and articles are not medical or professional advice; talk to a doctor or school counselor about health concerns.</p>
<h2>6. Links to other websites</h2><p>We may link to other websites. We are not responsible for their content or privacy practices.</p>
<h2>7. No warranty</h2><p>BodhiCubs is provided “as is” and “as available”, without warranties of any kind. We do not guarantee the site will always be available or free of errors.</p>
<h2>8. Limitation of liability</h2><p>To the fullest extent permitted by law, BodhiCubs is not liable for any indirect, incidental or consequential damages arising from your use of the website. Some places do not allow these limits, so they may not apply to you.</p>
<h2>9. Privacy</h2><p>Please read our <a href="/privacy/">Privacy Policy</a> to learn how we handle information.</p>
<h2>10. Changes</h2><p>We may update these Terms. The date at the top shows the latest version. Continuing to use the site means you accept the updated Terms.</p>
<h2>11. Contact</h2><p>{c}</p>"""
    page("/terms/", "Terms of Use | BodhiCubs", "Terms of Use for BodhiCubs, the free learning website for kids: personal and classroom use, printables, safety and contact.",
         "Terms of Use", terms, [("/", "Home"), ("/terms/", "Terms of Use")], priority="0.3")


# ---------------- Christmas Special (/christmas/) ----------------
def vhash(s):
    """Same as vhash() in index.html: names the recorded voice clip /audio/en/<vhash>.mp3 for a line."""
    import unicodedata
    s = str(s).lower()
    s = "".join(c for c in s if c == " " or unicodedata.category(c)[0] in "LMN")
    s = re.sub(r" +", " ", s).strip()
    h = 5381
    for c in s:
        h = ((h << 5) + h + ord(c)) & 0xFFFFFFFF
    d, out = "0123456789abcdefghijklmnopqrstuvwxyz", ""
    while True:
        h, r = divmod(h, 36); out = d[r] + out
        if not h:
            return out


XM_HEAD = '<link rel="stylesheet" href="/assets/christmas.css?v=1">'
XM_JS = '<script src="/assets/christmas.js?v=1" defer></script>'
XM_OG = "/img/christmas-special-og.jpg"
XM_CRUMB = ("/christmas/", "Christmas Special")


def story_minutes(st):
    words = sum(len(l.split()) for l in st["lines"])
    return max(2, round(words / 120))


def learning_ld(url, name, desc, kind, ages, minutes=None, extra=None):
    d = {"@context": "https://schema.org", "@type": ["CreativeWork", "LearningResource"], "name": name, "description": desc,
         "url": SITE + url, "inLanguage": "en-US", "isAccessibleForFree": True, "learningResourceType": kind,
         "audience": {"@type": "EducationalAudience", "educationalRole": "student", "audienceType": ages},
         "publisher": {"@type": "Organization", "name": "BodhiCubs", "url": SITE + "/"}}
    if minutes:
        d["timeRequired"] = "PT%dM" % minutes
    if extra:
        d.update(extra)
    return d


def christmas_pages():
    clips = set(os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "audio", "en"))) if os.path.isdir(os.path.join(ROOT, "audio", "en")) else set()
    voice_lines = []
    # ---- story pages ----
    for st in STORIES:
        url = "/christmas/%s/" % st["slug"]
        paras, cur = [], []
        for ln in st["lines"] + [""]:
            if ln == "":
                if cur:
                    paras.append(cur); cur = []
                continue
            h = vhash(ln); voice_lines.append((h, ln, h in clips))
            cur.append('<span class="ln" data-h="%s" data-clip="%d">%s</span>' % (h, 1 if h in clips else 0, E(ln)))
        text = "".join("<p>%s</p>" % " ".join(p) for p in paras)
        mins = story_minutes(st)
        others = [s for s in STORIES if s is not st]
        body = f"""<div class="story" data-slug="{st['slug']}">
<div class="stCtl"><button class="stPlay" type="button" aria-pressed="false">▶ Listen to the story</button><button class="stRestart" type="button">↺ Start over</button><span class="stBar" aria-hidden="true"><i></i></span><p class="stStatus" aria-live="polite"></p></div>
<div class="stText">{text}</div>
</div>
<section class="talk" id="talk"><h2>💬 Talk about it together</h2><ol>{"".join("<li>%s</li>" % E(q) for q in st["questions"])}</ol>
<p class="small">There are no wrong answers. Ask “How do you know?” and let your child explain.</p></section>
<section class="tryit"><h2>🔬 Try it at home</h2><p>{E(st["tryit"])}</p></section>
<h2>The science behind the story (for grown-ups)</h2><p>{E(st["science"])}</p>
<p><b>Play next:</b> <a href="{st['game'][0]}">{E(st['game'][1])} →</a></p>
<h2>More Christmas audio stories</h2>{cards([("/christmas/%s/" % s["slug"], s["emoji"], s["h1"].split(":")[0], s["short"]) for s in others])}
<p><a href="/christmas/">← All Christmas games &amp; stories</a></p>"""
        page(url, st["title"], st["meta"], st["h1"], body, [("/", "Home"), XM_CRUMB, (url, st["h1"].split(":")[0])],
             lead="🎧 Free read-along audio story · about %d minutes · %s · %s" % (mins, st["ages"], st["topic"]),
             ld=[learning_ld(url, st["h1"], st["meta"], "Audio story", st["ages"], mins,
                             {"genre": "Children's Christmas story", "educationalUse": "Read-along listening and discussion",
                              "accessMode": ["auditory", "textual"], "accessibilityFeature": ["readingOrder", "highContrastDisplay"]})],
             priority="0.8", og_type="article", head_extra=XM_HEAD, body_extra=XM_JS, og_image=XM_OG)

    # ---- Santa's Sleigh Push game ----
    gurl = "/christmas/santa-sleigh-push-game/"
    gfaq = [("What does the Sleigh Push game teach?", "Pushes and friction: a bigger push makes the sleigh go farther, a heavier sleigh needs a bigger push, and rough surfaces stop it sooner than smooth ice. It matches NGSS K-PS2-1 and 3-PS2-1."),
            ("Can two people play?", "Yes. Choose “2 players” and a kid and a grown-up take turns for 10 rounds. Whoever earns more stars wins."),
            ("Does it work on phones?", "Yes. It works in any browser on phones, tablets and computers, with no app and no sign-up.")]
    gbody = """<section id="sleighGame" aria-label="Santa's Sleigh Push game">
<fieldset class="spMode"><legend>Who's playing?</legend><label><input type="radio" name="spMode" value="1" checked> 1 player</label><label><input type="radio" name="spMode" value="2"> 2 players (kid vs grown-up)</label></fieldset>
<canvas width="800" height="360" role="img" aria-label="A sleigh on a snowy, icy or grassy path with a house to deliver presents to. The orange arrow shows how hard you will push."></canvas>
<p class="spInfo" id="spInfo" aria-live="polite"></p>
<div class="spRow"><label for="spPush">Push strength:</label><button class="spBtn" id="spMinus" type="button" aria-label="Push gentler">−</button><input type="range" id="spPush" min="1" max="10" step="1" value="5"><button class="spBtn" id="spPlus" type="button" aria-label="Push harder">+</button><output id="spPushOut" for="spPush"></output></div>
<div class="spRow"><button class="spGo" id="spGo" type="button">🛷 Push!</button><button class="btn2" id="spAgain" type="button" hidden>🔁 Play again</button></div>
<p class="spMsg" id="spMsg" aria-live="polite"></p><p class="spScore" id="spScore"></p>
<noscript><p>This game needs JavaScript turned on.</p></noscript>
</section>
<h2>How to play</h2><ol><li>Look at the path: snow, ice or grass, and how many sacks of presents are on the sleigh.</li><li>Choose how hard to push (1 is gentle, 10 is super strong). The orange arrow shows your push.</li><li>Press <b>Push!</b> and watch the sleigh slide. Stop it in the glowing spot at the house for 3 stars, or close by for 1 star.</li><li>Use what happened to plan your next push. In 2-player mode, take turns and see who earns more stars.</li></ol>
<h2>What your child learns</h2><ul class="ticks"><li><b>Pushes change motion:</b> a stronger push makes the sleigh go faster and farther (NGSS K-PS2-1).</li><li><b>Mass matters:</b> sacks of presents make the sleigh heavier, so the same push moves it less.</li><li><b>Friction:</b> smooth ice barely slows the sleigh, snow slows it some, rough grass and mud stop it fast. Unbalanced forces change motion (NGSS 3-PS2-1).</li><li><b>Predict, test, adjust:</b> every round is a tiny experiment, which is exactly how scientists work.</li></ul>
<h2>Tip for parents</h2><p>Before each push, ask your child to <b>predict</b>: “Will it reach the house, stop short or slide past?” After a miss, ask “Should we push harder or gentler, and why?” Then try it for real: slide a toy car across a rug and a smooth floor with the same push.</p>
<p><b>Listen first:</b> <a href="/christmas/santa-sleigh-friction-story/">Santa's Sleigh and the Slippery Hill (audio story) →</a> · <b>More forces:</b> <a href="/science-games/forces-and-magnets-game-3rd-grade/">Forces &amp; Magnets game (3rd grade)</a> · <a href="/science-games/forces-and-motion-game-6th-grade/">Forces &amp; Motion game (6th grade)</a></p>""" + faq_html(gfaq)
    page(gurl, "Santa's Sleigh Push: Free Forces & Motion Game for Kids", "Free Christmas physics game for kids: push Santa's sleigh across snow, ice and grass to the house. Learn pushes and friction. 1 or 2 players, no ads.",
         "Santa's Sleigh Push: a Christmas Forces & Motion Game", gbody, [("/", "Home"), XM_CRUMB, (gurl, "Santa's Sleigh Push")],
         lead="🎮 Free · ages 5–9 (K–3rd grade) · 1 or 2 players · no ads, no sign-up",
         ld=[learning_ld(gurl, "Santa's Sleigh Push", "Christmas forces and motion game: push a sleigh across snow, ice and grass and learn about friction.", "Game", "Ages 5–9",
                         5, {"@type": ["VideoGame", "LearningResource"], "genre": "Educational game", "gamePlatform": "Web browser", "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 2},
                             "educationalAlignment": [{"@type": "AlignmentObject", "alignmentType": "teaches", "educationalFramework": "NGSS", "targetName": n} for n in ("K-PS2-1", "3-PS2-1")]}),
             faq_ld(gfaq)],
         priority="0.8", head_extra=XM_HEAD, body_extra=XM_JS, og_image=XM_OG)

    # ---- 12 Days of Christmas Science ----
    durl = "/christmas/12-days-of-christmas-science/"
    items = []
    for i, (em, t, how, why, g, q) in enumerate(DAYS, 1):
        items.append(f"""<li class="day"><h3><span aria-hidden="true">{em}</span>Day {i}: {E(t)}</h3><p>{E(how)}</p><p class="why"><b>What's happening?</b> {E(why)}</p>
<p>🎮 <b>2-minute game:</b> <a href="{g[0]}">{E(g[1])}</a></p><p>💬 <b>Talk:</b> {E(q)}</p>
<label class="ck"><input type="checkbox" class="dayCk" value="{i}"> We did Day {i}!</label></li>""")
    dfaq = [("When should we do the 12 days?", "Any 12 days you like. Many families start on December 14 and finish on Christmas Day, or do them during winter break from December 22 to January 2."),
            ("What supplies do we need?", "Kitchen basics: baking soda, vinegar, salt, sugar, ice cubes, candy canes, a balloon, paper and scissors, a metal can, a bell, a sock, a bowl of water, a flashlight and pine cones if you can find them."),
            ("Is it safe for young kids?", "Yes, with a grown-up helping. Keep vinegar away from eyes, check that the metal can has no sharp edges, and don't let little ones eat the candy canes after the experiment.")]
    dbody = f"""<div class="xmHero"><p><b>One tiny experiment + one 2-minute game + one question to talk about, every day.</b> Do it with your kids during the 12 days before Christmas or over winter break. Everything uses things you already have at home.</p></div>
<div class="dayTop"><span id="dayProg" aria-live="polite"></span><button class="btn2" id="printDays" type="button">🖨️ Print the checklist</button></div>
<p class="small">⚠️ A grown-up should help with every experiment, especially Day 1 (vinegar) and Day 8 (metal can). Your ticks are saved only on this device.</p>
<ol class="days">{"".join(items)}</ol>
<p id="dayFinish" class="talk" hidden>🎉 <b>You finished all 12 days of Christmas science!</b> You are official BodhiCubs Christmas Scientists. Do the <a href="/?calm=1">Calm Minute</a> together and tell each other your favorite day.</p>
<h2>Why do science together at Christmas?</h2><p>Short, hands-on experiments give kids something to do during the long winter break that isn't another hour of screens, and doing them together turns them into family memories. Each day pairs a 10-minute kitchen experiment with a 2-minute BodhiCubs game on the same idea, plus one question to talk about at dinner. Many days also connect to our <a href="/christmas/">free Christmas audio stories</a>.</p>
<p><b>More for winter break:</b> <a href="/printables/holiday-break-brain-games/">Holiday Break Brain Games printable pack</a> · <a href="/blog/easy-science-experiments-at-home/">10 easy science experiments at home</a> · <a href="/christmas/santa-sleigh-push-game/">Santa's Sleigh Push game</a></p>""" + faq_html(dfaq)
    page(durl, "12 Days of Christmas Science Experiments for Kids (Free)", "12 easy Christmas science experiments for kids with kitchen supplies, each paired with a 2-minute game and a question to talk about. Free printable checklist.",
         "12 Days of Christmas Science: Experiments + Games for Kids", dbody, [("/", "Home"), XM_CRUMB, (durl, "12 Days of Christmas Science")],
         lead="🔬 Free · ages 5–10 · 10 minutes a day · kitchen supplies only · printable",
         ld=[learning_ld(durl, "12 Days of Christmas Science", "12 easy Christmas science experiments for kids, each with a 2-minute game and a talk question.", "Activity", "Ages 5–10", 15),
             {"@context": "https://schema.org", "@type": "ItemList", "name": "12 Days of Christmas Science", "numberOfItems": len(DAYS),
              "itemListElement": [{"@type": "ListItem", "position": i, "name": "Day %d: %s" % (i, d[1])} for i, d in enumerate(DAYS, 1)]},
             faq_ld(dfaq)],
         priority="0.8", head_extra=XM_HEAD, body_extra=XM_JS, og_image=XM_OG)

    # ---- hub ----
    note = ("Dear families,\n\nWinter break is almost here! If your child would like something fun and educational to do at home, "
            "BodhiCubs has a free Christmas Special with read-along audio science stories, a two-player sleigh game about forces, "
            "and a 12 Days of Christmas Science challenge that uses simple kitchen supplies.\n\n"
            "It is free, ad-free and needs no sign-up or app: bodhicubs.com/christmas\n\nHappy holidays!")
    story_cards = cards([("/christmas/%s/" % s["slug"], s["emoji"], s["h1"].split(":")[0], "🎧 %d min · %s" % (story_minutes(s), s["short"])) for s in STORIES])
    hbody = f"""<div class="xmHero"><p><b>🎄 Our Christmas gift to families:</b> cozy read-along audio stories with real science inside, a two-player sleigh game to play together, and a 12-day experiment challenge for winter break.</p>
<p>All free. No ads, no sign-up, no app. Works on phones, tablets and computers.</p>
<div class="chips"><a href="#stories">🎧 Audio stories</a><a href="{gurl}">🛷 Sleigh game</a><a href="{durl}">🔬 12 Days of Science</a><a href="#snowday">❄️ Snow Day Kit</a></div></div>
<h2 id="stories">🎧 Christmas audio stories for kids <small>(read-along, 2–3 minutes)</small></h2>
<p>Press play and the story is read aloud while each line lights up, so early readers can follow along. Every story ends with two questions to talk about together and a tiny experiment to try.</p>
<div class="xmCards">{story_cards}</div>
<h2>🛷 Play together: Santa's Sleigh Push</h2>
<p>A new forces-and-motion game: push Santa's sleigh across snow, ice and grass and stop it at the house. Choose <b>2 players</b> for a kid-vs-grown-up match. Kids learn that bigger pushes move things farther and that friction slows them down.</p>
<p class="ctaRow"><a class="cta" href="{gurl}">🛷 Play Sleigh Push</a></p>
<h2>🔬 12 Days of Christmas Science</h2>
<p>One kitchen experiment, one 2-minute game and one dinner-table question for each of 12 days: fizzy snowmen, candy cane races, frost in a can, static snowstorms and more. Tick off each day and print the checklist.</p>
<p class="ctaRow"><a class="cta" href="{durl}">🔬 See the 12 days</a></p>
<h2 id="snowday">❄️ Snow Day Kit: no-school days sorted</h2>
<p>Kids home for winter break or a snow day? Here is a ready plan mixing screen time and screen-free time:</p>
{cards([("/printables/holiday-break-brain-games/", "🧩", "Holiday Break Brain Games", "Free printable: logic puzzles, sudoku, mazes, bingo"),
        ("/printables/", "🖨️", "Christmas printables", "Free PDFs: math, word search, mazes, routine charts"),
        ("/printables/new-year-fun/", "🎆", "New Year Fun pack", "Goals, countdown math, mazes"),
        ("/brain-games/", "🧠", "Brain Gym", "3-minute brain games"),
        ("/science-games/", "🔬", "Science games", "1st–6th grade, NGSS topics"),
        ("/calm-minute/", "🧘", "Calm Minute", "1-minute breathing to wind down")])}
<h2>For teachers: a note to send home before break</h2>
<p>Copy this into your class newsletter, email or app message:</p>
<div class="note" id="noteText">{E(note)}</div>
<p><button class="btn2" id="copyNote" type="button">📋 Copy the note</button></p>""" + faq_html(HUB_FAQ)
    page("/christmas/", "Free Christmas Games & Audio Stories for Kids | BodhiCubs", "Free Christmas games and read-along audio stories for kids ages 5–10: science stories, a 2-player sleigh game and 12 days of experiments. No ads.",
         "Christmas Special: Free Games & Audio Stories for Kids", hbody, [("/", "Home"), XM_CRUMB],
         lead="🎁 Free · ages 5–10 · no ads · no sign-up · made for playing and learning together",
         ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "BodhiCubs Christmas Special", "url": SITE + "/christmas/", "inLanguage": "en-US",
              "hasPart": [{"@type": "CreativeWork", "name": s["h1"], "url": "%s/christmas/%s/" % (SITE, s["slug"])} for s in STORIES] +
                         [{"@type": "VideoGame", "name": "Santa's Sleigh Push", "url": SITE + gurl}, {"@type": "CreativeWork", "name": "12 Days of Christmas Science", "url": SITE + durl}]},
             faq_ld(HUB_FAQ)],
         priority="0.9", head_extra=XM_HEAD, body_extra=XM_JS, og_image=XM_OG)

    # list of story lines for recording the kid voice later (same naming as /audio/en/)
    with open(os.path.join(ROOT, "_tools", "christmas_voice_lines.txt"), "w", encoding="utf-8") as f:
        f.write("# Christmas story lines -> record as /audio/en/<hash>.mp3 (same voice as the app), then re-run build_seo_pages.py\n")
        for h, ln, has in voice_lines:
            f.write("%s\t%s\t%s\n" % (h, "recorded" if has else "TODO", ln))


def not_found():
    body = '<p>Sorry, we couldn’t find that page. Try one of these:</p>' + cards([("/", "🏠", "Home", "Start playing"), ("/science-games/", "🔬", "Science games", "Grades 1–6"),
                                                                                    ("/brain-games/", "🧠", "Brain games", "Memory, logic, focus"), ("/printables/", "🖨️", "Printables", "Free PDFs")])
    page("/404.html", "Page not found | BodhiCubs", "This page doesn't exist. Find free science games, brain games and printables for kids on BodhiCubs.", "Page not found", body, [("/", "Home"), ("/404.html", "Not found")])


def sitemap():
    old = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    keep = [(u.replace(SITE, ""), lm, pr) for u, lm, pr in re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>.*?<priority>([^<]+)</priority>", old)
            if "/printables/" in u or u.rstrip("/") == SITE]
    if not any(u == "/" for u, _, _ in keep):
        keep.insert(0, ("/", TODAY, "1.0"))
    keep = [("/", TODAY, "1.0") if u == "/" else (u, lm, pr) for u, lm, pr in keep]
    seen, rows = set(), []
    for u, lm, pr in keep + PAGES:
        if u in seen:
            continue
        seen.add(u)
        rows.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (SITE, u, lm, pr))
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % "\n".join(rows))
    return len(rows)


CSS = """:root{--ink:#173b60;--accent:#0f7a3d;--purple:#684bff;--orange:#d9660c;--bg:#f4fbef;--card:#fff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:"Trebuchet MS",system-ui,-apple-system,Segoe UI,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;font-size:17px}
a{color:#1f5fbf}a:hover{color:var(--purple)}
.wrap{max-width:1040px;margin:0 auto;padding:0 18px}
.top{background:#fff;box-shadow:0 2px 10px #173b6014;position:sticky;top:0;z-index:5}
.top .wrap{display:flex;align-items:center;gap:16px;flex-wrap:wrap;padding-top:10px;padding-bottom:10px}
.logo{font-weight:900;font-size:24px;color:var(--purple);text-decoration:none}.logo span{color:var(--orange)}
.top nav{display:flex;gap:6px;flex-wrap:wrap}.top nav a{text-decoration:none;color:var(--ink);font-weight:700;font-size:14px;padding:6px 10px;border-radius:99px}
.top nav a:hover,.top nav a[aria-current]{background:#efe9ff;color:#4b2bd6}
main{padding-top:18px;padding-bottom:48px}
.crumbs{font-size:13px;color:#5a7085;margin-bottom:6px}.crumbs a{color:#5a7085}.crumbs span{margin:0 2px}
h1{font-size:clamp(28px,4.6vw,42px);line-height:1.15;margin:8px 0 10px}
h2{font-size:clamp(21px,3vw,28px);line-height:1.25;margin:34px 0 10px}h2 small{font-size:15px;color:#5a7085;font-weight:400}h2 a{color:inherit;text-decoration:none}
.lead{font-size:18px;color:#36556f;font-weight:700;margin:0 0 14px}
.ctaRow{margin:18px 0 22px}.cta{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:900;font-size:19px;padding:14px 26px;border-radius:16px;box-shadow:0 6px 0 #0a5a2c}
.cta:hover{color:#fff;transform:translateY(-2px)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:12px 0}
.card{display:flex;flex-direction:column;gap:2px;background:var(--card);border-radius:18px;padding:16px;text-decoration:none;color:var(--ink);box-shadow:0 4px 14px #173b6012;border:2px solid transparent}
.card:hover{border-color:#b9a8ff;color:var(--ink)}.card .em{font-size:30px}.card b{font-size:17px}.card small{color:#4f6a80;font-size:14px}
.ticks{list-style:none;padding:0}.ticks li{padding-left:28px;position:relative;margin:6px 0}.ticks li:before{content:"✅";position:absolute;left:0}
.quiz{padding-left:0;list-style:none}.quiz>li{background:#fff;border-radius:16px;padding:14px 16px;margin:12px 0;box-shadow:0 3px 10px #173b600f}
.quiz .q{margin:0 0 6px;font-size:18px}.opts{margin:0 0 8px;padding-left:28px}
details summary{cursor:pointer;font-weight:700;color:var(--accent)}.hint{color:#5a7085;font-size:15px;margin:4px 0 0}
.faq details{background:#fff;border-radius:14px;padding:12px 16px;margin:8px 0}.faq summary{color:var(--ink)}
.author{background:#fff;border-left:5px solid var(--purple);border-radius:14px;padding:10px 16px;margin:26px 0}.author p{margin:4px 0}
.post h2{margin-top:30px}.post h3{margin:22px 0 6px}
.small{font-size:14px;color:#5a7085}
.foot{background:#173b60;color:#dfe9f2;padding:26px 0;font-size:15px}.foot a{color:#fff}.foot .small{color:#c5d3e0}
@media (max-width:640px){body{font-size:16px}.top{position:static}.top nav{flex-wrap:nowrap;overflow-x:auto;width:100%;padding-bottom:4px}.top nav a{font-size:13px;padding:5px 8px;white-space:nowrap}}
"""


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "site.css"), "w", encoding="utf-8").write(CSS)
    topic_pages(); grade_pages(); science_hub(); brain_pages(); arcade_pages(); calm_page(); parents_page(); about_page(); legal_pages(); blog_pages(); christmas_pages(); not_found()
    n = sitemap()
    print("pages built:", len(PAGES), "| sitemap URLs:", n)


if __name__ == "__main__":
    main()
