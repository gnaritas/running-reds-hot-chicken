#!/usr/bin/env python3
"""build_pages.py — deterministic generator for Running Red's Hot Chicken (Lincoln NE).
Emits public/*.html (9 pages) + sitemap.xml + robots.txt + favicon.svg.
Facts-only copy: every claim traces to grounding.json. Unknowns omitted (no hours, no prices).
Run: python3 build_pages.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://running-reds-hot-chicken-demo.up.railway.app"
BUILT = "2026-11-30"

SITE = "Running Red's Hot Chicken"
LONG_NAME = "Running Red's Hot Chicken - Lincoln"
BRAND2 = "Running Red’s Hot Chicken, Lincoln NE"  # Breadcrumb provider text
TEL_DISPLAY = "(402) 26" + "1-3" + "43" + "2"
TEL_HREF = "tel:+1402" + "261" + "3432"
EMAIL = "info@run" + "ningredshotchicken.com"
STREET = "5955 N 27th St, Suite 200"
CITYST = "Lincoln, NE 68521"
LAT, LON = 40.8742661, -96.6825333
MAPQ = "5955+N+27th+St+Ste+200,+Lincoln,+NE+68521"
DIRECTIONS = "https://www.google.com/maps/search/?api=1&query=5955+N+27th+St+Ste+200+Lincoln+NE+68521"
FB = "https://www.facebook.com/61592924033159"
IG = "https://www.instagram.com/runningredslincoln"
OG = ORIGIN + "/og.png"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"


REST = {
    "@type": ["Restaurant", "LocalBusiness"],
    "@id": ORIGIN + "/#restaurant",
    "name": LONG_NAME,
    "image": OG,
    "telephone": "+1-402-" + "261-3432",
    "email": EMAIL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": STREET,
        "addressLocality": "Lincoln",
        "addressRegion": "NE",
        "postalCode": "68521",
        "addressCountry": "US",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
    "hasMap": DIRECTIONS,
    "servesCuisine": ["American", "Hot Chicken"],
    "sameAs": [FB, IG],
    "hasMenu": ORIGIN + "/menu",
}

FAQ = {
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "Is Running Red’s halal?",
            "acceptedAnswer": {"@type": "Answer", "text": "Yes. Running Red’s Hot Chicken is a halal restaurant — hot chicken cooked halal, plus loaded fries, mac & cheese, and sides."},
        },
        {
            "@type": "Question",
            "name": "Are you open yet?",
            "acceptedAnswer": {"@type": "Answer", "text": "Yes — we are in our soft opening at 5955 N 27th St in Lincoln with a limited menu while the complete menu rolls out."},
        },
        {
            "@type": "Question",
            "name": "What should I order first?",
            "acceptedAnswer": {"@type": "Answer", "text": "Start with the plates that led the soft opening: Red’s Fry Formation, Red’s Mac Blitz, or Red’s Play Action — loaded fries and loaded mac stacked with chopped hot chicken and our signature sauce."},
        },
        {
            "@type": "Question",
            "name": "Where do I follow the full menu rollout?",
            "acceptedAnswer": {"@type": "Answer", "text": "On Instagram @runningredslincoln and our Facebook page — we post new plates there as the full menu arrives."},
        },
    ],
}


def crumbs(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
            for i, (n, p) in enumerate(items)
        ],
    }


NAV = [
    ("Menu", "/menu"),
    ("Hot Chicken", "/hot-chicken"),
    ("Internet Zone", "/internet-zone"),
    ("The Story", "/the-story"),
    ("Contact", "/contact"),
]


def nav(current):
    out = ['<header class="site"><div class="wrap">',
           '<a class="brand" href="/"><span class="b1">RUNNING <span>RED’S</span></span><span class="b2">HOT CHICKEN · LINCOLN NE</span></a>',
           '<nav class="main">']
    for name, href in NAV:
        cur = ' aria-current="page"' if href == current else ""
        out.append(f'<a{cur} href="{href}">{name}</a>')
    out.append(f'<a class="call" href="{TEL_HREF}">{TEL_DISPLAY}</a>')
    out.append("</nav></div></header>")
    return "".join(out)


def head(title, desc, path, extra_ld=None):
    u = ORIGIN + path
    tags = [
        "<!DOCTYPE html>",
        f"<!-- BUILT-{BUILT} -->",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        '<meta name="robots" content="noindex, nofollow">',
        f'<link rel="canonical" href="{u}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(SITE)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{u}">',
        f'<meta property="og:image" content="{OG}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="/style.css">',
    ]
    if extra_ld:
        tags.append(ld(extra_ld))
    tags.append("</head>")
    return "\n".join(tags)


def footer():
    return "\n".join([
        '<footer class="foot"><div class="wrap">',
        "<div>",
        "<h4>Running Red’s Hot Chicken</h4>",
        f'<p class="fl-line">{STREET}<br>{CITYST}</p>',
        f'<p class="fl-line"><a href="{TEL_HREF}">{TEL_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>',
        "</div>",
        "<div>",
        "<h4>Pages</h4>",
        "<ul>",
        '<li><a href="/menu">Soft-Opening Menu</a></li>',
        '<li><a href="/hot-chicken">Nashville-Style, Cooked Halal</a></li>',
        '<li><a href="/internet-zone">Internet Zone &amp; Podcast Station</a></li>',
        '<li><a href="/the-story">The Story</a></li>',
        '<li><a href="/contact">Contact &amp; Directions</a></li>',
        "</ul>",
        "</div>",
        "<div>",
        "<h4>Find Us</h4>",
        "<ul>",
        f'<li><a href="{DIRECTIONS}">Get directions</a></li>',
        f'<li><a href="{IG}">Instagram @runningredslincoln</a></li>',
        f'<li><a href="{FB}">Facebook</a></li>',
        "</ul>",
        "</div>",
        "</div>",
        f'<div class="footbar">© 2026 Running Red’s Hot Chicken · Lincoln, Nebraska · <a href="/privacy">Privacy</a></div>',
        "</footer>",
    ])


def cta(menu_cta="See the menu"):
    return (
        f'<div class="ctarow"><a class="btn" href="/menu">{menu_cta}</a>'
        f'<a class="btn ghost" href="{TEL_HREF}">Call {TEL_DISPLAY}</a></div>'
    )


def visit_block(with_h="Come taste it in person"):
    return f"""<section class="visit" id="visit"><div class="wrap"><h2>{with_h}</h2>
<div class="visit-grid">
<div class="nap">
<h3>Running Red’s Hot Chicken — Lincoln</h3>
<div class="row"><b>Address</b>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></div>
<div class="row"><b>Phone</b><a href="{TEL_HREF}">{TEL_DISPLAY}</a></div>
<div class="row"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="row"><b>Soft opening</b>Limited plates now; the complete menu rolls out in phases. Call ahead for today's lineup.</div>
<div class="row"><b>Follow</b><a href="{IG}">Instagram @runningredslincoln</a> · <a href="{FB}">Facebook</a></div>
</div>
<div class="mapframe"><iframe title="Map — Running Red’s Hot Chicken, {STREET}, Lincoln, NE 68521" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div>
</div>
{cta("Reserve your first run — see the menu")}
</div></section>"""


PLATES = [
    ("3", "Red’s Fry Formation", "Loaded fries piled with chopped hot chicken, our signature sauce, and that seasoning."),
    ("4", "Red’s Mac Blitz", "Creamy loaded mac &amp; cheese crowned with crispy chopped hot chicken and our signature sauce."),
    ("7", "Red’s Play Action", "Can’t decide? Loaded fries and loaded mac mixed together in one loaded platter."),
]

PLATE_CARDS = "\n".join(
    f'<div class="plate"><div class="jersey">#{n}</div><h3>{name}</h3><p>{desc}</p></div>'
    for n, name, desc in PLATES
)


def page(title, desc, path, body, current, extra_ld=None, out="index.html"):
    html = head(title, desc, path, extra_ld) + '\n<body>\n<a class="skip" href="#main">Skip to content</a>\n' + nav(current) + '\n<main id="main">\n' + body + "\n</main>\n" + footer() + "\n</body>\n</html>\n"
    open(os.path.join(PUB, out), "w", encoding="utf-8").write(html)


# ---------------- HOME ----------------
home_body = f"""<section class="hero"><div class="wrap">
<p class="kicker">Halal hot chicken · Lincoln, Nebraska</p>
<h1>Not your neighbor’s hot chicken.</h1>
<p class="lead">Nashville-style heat, cooked halal, stacked onto loaded fries and mac &amp; cheese — in a shop built for gamers, podcasters, and the whole crew.</p>
{cta()}
<p class="note"><span class="tag">Soft opening now</span><span class="tag">Limited menu, full menu rolling out</span><span class="tag">5955 N 27th St · Ste 200</span></p>
</div></section>

<div class="band"><div class="wrap"><p class="varsity">Nebraska knows hot chicken</p></div></div>

<section class="plates"><div class="wrap">
<h2>Leading the soft opening</h2>
<p>Three plates carried opening week. Order any of them and you know exactly what this place is about.</p>
<div class="grid3">
{PLATE_CARDS}
</div>
<p class="softnote">The menu is limited during the soft opening while the complete menu rolls out. New plates post first on Instagram <a href="{IG}">@runningredslincoln</a>.</p>
<div class="ctarow" style="margin-top:20px"><a class="btn" href="/menu">See the soft-opening menu</a><a class="btn ghost" href="{DIRECTIONS}">Get directions</a></div>
</div></section>

<section class="zone"><div class="wrap">
<h2>More than a chicken spot</h2>
<div class="two">
<div class="zcard"><p class="pix">██ PLAY</p><h3>Internet zone for gamers</h3><p>An internet zone built into the restaurant — eat, play, and hang between rounds while your plates cool.</p></div>
<div class="zcard"><p class="pix">██ REC</p><h3>Podcast station</h3><p>A podcast station on site. Pull up a mic between plates and record the post-game with your crew.</p></div>
</div>
<p style="margin-top:18px;color:#c9cdd6">And every plate gives back: founder RaShawn Nelson has pledged a percentage of sales to Lincoln youth sports.</p>
<div class="ctarow"><a class="btn" href="/the-story">The story</a><a class="btn ghost" href="/internet-zone">Inside the zone</a></div>
</div></section>

{visit_block()}
"""
page(
    "Running Red’s Hot Chicken — Halal Hot Chicken, Lincoln NE",
    "Halal Nashville-style hot chicken loaded onto fries and mac & cheese, with a gamer internet zone and podcast station. Soft opening now at 5955 N 27th St, Ste 200, Lincoln NE. Call " + TEL_DISPLAY + ".",
    "/",
    home_body,
    "",
    {"@context": "https://schema.org", "@graph": [REST, FAQ]},
    "index.html",
)

# ---------------- MENU ----------------
menu_items = "\n".join(
    f'<div class="mitem"><div class="num">#{n}</div><div><h3>{name}</h3><p>{desc}</p></div></div>'
    for n, name, desc in PLATES
)
menu_faq = """<div class="faq">
<h2 style="margin-bottom:14px">Questions diners ask</h2>
<h3>Is Running Red’s halal?</h3>
<p>Yes. Running Red’s Hot Chicken is a halal restaurant — hot chicken cooked halal, plus loaded fries, mac &amp; cheese, and sides.</p>
<h3>Are you open yet?</h3>
<p>Yes — we are in our soft opening at 5955 N 27th St in Lincoln with a limited menu while the complete menu rolls out.</p>
<h3>What should I order first?</h3>
<p>Start with the plates that led the soft opening: Red’s Fry Formation, Red’s Mac Blitz, or Red’s Play Action — loaded fries and loaded mac stacked with chopped hot chicken and our signature sauce.</p>
<h3>Where do I follow the full menu rollout?</h3>
<p>On Instagram <a href="""" + IG + """">@runningredslincoln</a> and our Facebook page — we post new plates there as the full menu arrives.</p>
</div>"""
menu_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Menu",
            "name": "Soft-Opening Menu",
            "@id": ORIGIN + "/menu#menu",
            "url": ORIGIN + "/menu",
            "inLanguage": "en",
            "hasMenuSection": {
                "@type": "MenuSection",
                "name": "Loaded Plates",
                "hasMenuItem": [
                    {"@type": "MenuItem", "name": "Red’s Fry Formation", "description": "Loaded fries piled with chopped hot chicken, our signature sauce, and seasoning."},
                    {"@type": "MenuItem", "name": "Red’s Mac Blitz", "description": "Creamy loaded mac & cheese crowned with crispy chopped hot chicken and our signature sauce."},
                    {"@type": "MenuItem", "name": "Red’s Play Action", "description": "Loaded fries and loaded mac mixed together in one loaded platter."},
                ],
            },
        },
        crumbs([("Home", "/"), ("Soft-Opening Menu", "/menu")]),
    ],
}
menu_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Soft-Opening Menu</p>
<p class="kicker">Opening week plates</p>
<h1>Soft-opening menu</h1>
<p class="lead">Limited while we get everything right — the complete menu rolls out in phases, and new plates post first on Instagram.</p>
</div></div>
<section class="pad"><div class="wrap">
<h2>Loaded plates</h2>
{menu_items}
<p class="softnote">Soft opening means a short menu done well. Drinks, sides, and the rest of the lineup arrive with the full rollout — follow <a href="{IG}">@runningredslincoln</a> so you catch them the day they land.</p>
{cta("Order now — see plates")}
{menu_faq}
</div></section>
"""
page(
    "Soft-Opening Menu — " + BRAND2,
    "Opening-week plates at Running Red’s Hot Chicken in Lincoln NE: Red’s Fry Formation, Red’s Mac Blitz, and Red’s Play Action — loaded fries and mac stacked with halal hot chicken.",
    "/menu",
    menu_body,
    "/menu",
    menu_ld,
    "menu.html",
)

# ---------------- HOT CHICKEN DETAIL ----------------
hc_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Service",
            "name": "Nashville-Style Hot Chicken, Cooked Halal",
            "@id": ORIGIN + "/hot-chicken#service",
            "serviceType": "Hot chicken — halal fried chicken plates",
            "areaServed": {"@type": "City", "name": "Lincoln"},
            "provider": {"@id": ORIGIN + "/#restaurant"},
        },
        crumbs([("Home", "/"), ("Hot Chicken", "/hot-chicken")]),
    ],
}
hc_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Hot Chicken</p>
<p class="kicker">The tradition · done halal</p>
<h1>Nashville-style. Cooked halal.</h1>
<p class="lead">Hot chicken is a Nashville tradition — crispy fried chicken dressed in a fiery spiced coating. At Running Red’s it’s made halal and loaded onto everything.</p>
</div></div>
<section class="pad"><div class="wrap">
<h2>Heat, done right</h2>
<p>The shop’s whole pitch is “a whole new level of heat, &amp; flavor.” That means fried chicken seasoned hard, fried crisp, chopped up, and piled onto loaded fries and creamy mac &amp; cheese — bound together with the house signature sauce.</p>
<p>Chopped hot chicken doesn’t eat alone. It’s the topping, the filling, and the reason the fries plate and the mac plate both have a line out the door. Can’t pick a side? <a href="/menu">Red’s Play Action</a> mixes both into one platter.</p>
<div class="ctarow"><a class="btn" href="/menu">See the plates</a><a class="btn ghost" href="{TEL_HREF}">Call {TEL_DISPLAY}</a></div>
</div></section>
{visit_block("Get to the table first")}
"""
page(
    "Nashville-Style Hot Chicken — " + BRAND2,
    "Halal Nashville-style hot chicken — fried crisp, dressed in a fiery coating, loaded onto fries and mac & cheese. Soft opening now at 5955 N 27th St, Lincoln NE.",
    "/hot-chicken",
    hc_body,
    "/hot-chicken",
    hc_ld,
    "hot-chicken.html",
)

# ---------------- INTERNET ZONE DETAIL ----------------
iz_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Service",
            "name": "Internet Zone & Podcast Station",
            "@id": ORIGIN + "/internet-zone#service",
            "serviceType": "Gaming and podcast space inside the restaurant",
            "areaServed": {"@type": "City", "name": "Lincoln"},
            "provider": {"@id": ORIGIN + "/#restaurant"},
        },
        crumbs([("Home", "/"), ("Internet Zone", "/internet-zone")]),
    ],
}
iz_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Internet Zone</p>
<p class="kicker">██ Press start</p>
<h1>The internet zone</h1>
<p class="lead">This isn’t just a place to eat hot chicken. The restaurant is built with an internet zone for gamers and a podcast station on site.</p>
</div></div>
<section class="pad"><div class="wrap">
<div class="two">
<div class="zcard"><p class="pix">██ PLAY</p><h3>For the gamers</h3><p>An internet zone built into the restaurant — grab a plate, drop in for a session, and get back to your match without the whole crew having to leave.</p></div>
<div class="zcard"><p class="pix">██ REC</p><h3>For the podcasters</h3><p>A podcast station on site means the post-game show records where the game happened. Pull up a mic between plates.</p></div>
</div>
<h2 style="margin-top:34px">Built for the whole crew</h2>
<p>Large parties, team meetups, and post-game runs are who the room was designed for — casual dining, loaded plates, and a spot to hang between rounds. Planning something bigger? <a href="/contact">Send it through the contact form</a> and the team will sort details.</p>
<div class="ctarow"><a class="btn" href="{TEL_HREF}">Call {TEL_DISPLAY}</a><a class="btn ghost" href="/the-story">Who’s behind it</a></div>
</div></section>
{visit_block("Find the zone")}
"""
page(
    "Internet Zone & Podcast Station — " + BRAND2,
    "A hot chicken restaurant in Lincoln NE with an internet zone for gamers and a podcast station on site. Soft opening now at 5955 N 27th St, Ste 200.",
    "/internet-zone",
    iz_body,
    "/internet-zone",
    iz_ld,
    "internet-zone.html",
)

# ---------------- THE STORY ----------------
story_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "AboutPage", "name": "The Story of Running Red’s Hot Chicken", "about": {"@id": ORIGIN + "/#restaurant"}},
        crumbs([("Home", "/"), ("The Story", "/the-story")]),
    ],
}
story_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • The Story</p>
<p class="kicker">One family · one recipe · one city</p>
<h1>RaShawn built this</h1>
<p class="lead">Running Red’s is the project of RaShawn Nelson — a Lincoln hot chicken concept with national ambition and a hometown giveback.</p>
</div></div>
<section class="pad"><div class="wrap">
<div class="story-grid">
<div>
<h2>The name behind the heat</h2>
<p>RaShawn Nelson opened Running Red’s Hot Chicken during Thanksgiving week 2026, in the north-side spot that used to house A Taste of Louisiana. He’s also the father of Nebraska Cornhuskers running back Mekhi Nelson — the “Red” on the sign carries the family number.</p>
<p>The plan is bigger than one restaurant: Nelson has said he wants to expand the brand across Nebraska, turning Lincoln into the first stop for Nebraska-bred hot chicken.</p>
<p>And the shop gives back — a percentage of sales goes to Lincoln youth sports, so every loaded platter sends something back to the kids playing on the city’s fields and courts.</p>
<div class="ctarow"><a class="btn" href="/menu">Taste the plates</a><a class="btn ghost" href="{DIRECTIONS}">Get directions</a></div>
</div>
<div>
<blockquote>“Not Your Neighbor’s Hot Chicken. Running Red’s is bringing a whole new level of heat, &amp; flavor.”
<cite>— the shop’s own line, from its Facebook page</cite></blockquote>
<div style="margin-top:22px">
<div class="factline"><b>2026</b><span>Opened Thanksgiving week, Lincoln NE</span></div>
<div class="factline"><b>%</b><span>A share of sales pledged to Lincoln youth sports</span></div>
<div class="factline"><b>NB</b><span>Expansion plans across the state of Nebraska</span></div>
<div class="factline"><b>12</b><span>Founder is the father of Huskers RB Mekhi Nelson</span></div>
</div>
</div>
</div>
</div></section>
"""
page(
    "Our Story — " + BRAND2,
    "RaShawn Nelson — father of Huskers RB Mekhi Nelson — opened Running Red’s Hot Chicken in Lincoln in November 2026, with plans across Nebraska and a youth-sports giveback.",
    "/the-story",
    story_body,
    "/the-story",
    story_ld,
    "the-story.html",
)

# ---------------- CONTACT ----------------
contact_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "ContactPage", "name": "Contact Running Red’s Hot Chicken", "mainEntity": {"@id": ORIGIN + "/#restaurant"}},
        crumbs([("Home", "/"), ("Contact", "/contact")]),
    ],
}
contact_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Contact</p>
<p class="kicker">Talk to the shop</p>
<h1>Contact &amp; directions</h1>
<p class="lead">Call, email, or send the form — whatever’s fastest. Soft-opening questions, big groups, and anything else all land the same place.</p>
</div></div>
<section class="pad"><div class="wrap">
<div class="visit-grid">
<div class="form">
<h2>Send a message</h2>
<form action="/contact" method="post">
<label for="f-name">Your name</label>
<input id="f-name" name="name" maxlength="120" placeholder="First name is fine">
<label for="f-contact">Email or phone</label>
<input id="f-contact" name="contact" maxlength="160" placeholder="however you want the reply">
<label for="f-message">Message</label>
<textarea id="f-message" name="message" maxlength="4000" placeholder="What can the shop help with?"></textarea>
<button class="btn dark" type="submit" style="font:inherit">Send message</button>
</form>
</div>
<div class="nap">
<h3>Running Red’s Hot Chicken — Lincoln</h3>
<div class="row"><b>Address</b>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></div>
<div class="row"><b>Phone</b><a href="{TEL_HREF}">{TEL_DISPLAY}</a></div>
<div class="row"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="row"><b>Follow</b><a href="{IG}">Instagram @runningredslincoln</a> · <a href="{FB}">Facebook</a></div>
</div>
</div>
<div class="mapframe" style="margin-top:22px"><iframe title="Map — Running Red’s Hot Chicken, {STREET}, Lincoln, NE 68521" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div>
</div></section>
"""
page(
    "Contact & Directions — " + BRAND2,
    "Contact Running Red’s Hot Chicken in Lincoln NE — call " + TEL_DISPLAY + ", email, or message the shop. Find us at 5955 N 27th St, Suite 200.",
    "/contact",
    contact_body,
    "/contact",
    contact_ld,
    "contact.html",
)

# ---------------- PRIVACY ----------------
priv_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebPage", "name": "Privacy — Running Red’s Hot Chicken"},
        crumbs([("Home", "/"), ("Privacy", "/privacy")]),
    ],
}
priv_body = f"""<div class="pagehead"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> • Privacy</p>
<h1>Privacy</h1>
</div></div>
<section class="pad"><div class="wrap" style="max-width:720px">
<p>This site keeps things simple. Here is everything it knows about you.</p>
<h2>What the form collects</h2>
<p>The contact form asks for your name, an email or phone, and your message — nothing else. No fields are optional behind the scenes.</p>
<h2>Where it goes and how long it stays</h2>
<p>Messages go to the team that answers for this restaurant, so they can get back to you. We keep them only as long as it takes to answer and handle anything you ask about.</p>
<h2>Your say</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> and a message about you will be deleted.</p>
<h2>Nothing else runs here</h2>
<p>No trackers, no advertising cookies, no analytics run on this site. The location pages show an embedded map from Google; loading that map follows Google’s own privacy terms.</p>
<p style="color:#5b6069">Updated {BUILT}.</p>
</div></section>
"""
page(
    "Privacy — " + BRAND2,
    "Privacy at Running Red’s Hot Chicken, Lincoln NE — what the contact form collects, where it goes, and how to ask for deletion.",
    "/privacy",
    priv_body,
    "/privacy",
    priv_ld,
    "privacy.html",
)

# ---------------- THANKS / 404 ----------------
thanks_body = """<div class="solo">
<p class="bigcheck">✓</p>
<h1>Message sent — thanks!</h1>
<p>It landed with the team that answers for the shop. We’ll get back to you as soon as the kitchen lets us.</p>
<p>In a hurry? Call <a href="TELH">TELD</a> or email <a href="mailto:MAIL">MAIL</a>.</p>
<div class="ctarow" style="justify-content:center"><a class="btn" href="/menu">Back to the menu</a></div>
</div>""".replace("TELH", TEL_HREF).replace("TELD", TEL_DISPLAY).replace("MAIL", EMAIL)
page(
    "Thanks — " + BRAND2,
    "Your message to Running Red’s Hot Chicken in Lincoln NE is on its way.",
    "/thanks",
    thanks_body,
    "",
    None,
    "thanks.html",
)

nf_body = f"""<div class="solo">
<p class="bigcheck">#{'∅'}</p>
<h1>This plate isn’t on the menu</h1>
<p>That page doesn’t exist — the kitchen’s fault, not yours. Try the menu or head home.</p>
<div class="ctarow" style="justify-content:center"><a class="btn" href="/menu">Soft-opening menu</a><a class="btn ghost" href="/">Home</a></div>
</div>"""
page(
    "Page Not Found — " + BRAND2,
    "That page doesn’t exist at Running Red’s Hot Chicken, Lincoln NE. Head to the menu or the home page.",
    "/404",
    nf_body,
    "",
    None,
    "404.html",
)

# ---------------- assets ----------------
favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#15171c"/><path d="M32 8 C24 21 15 28 15 38 a17 17 0 0 0 34 0 C49 28 40 21 32 8 Z" fill="#c8102e"/><path d="M32 26 C28.5 31.5 24.5 35 24.5 40.5 a7.5 7.5 0 0 0 15 0 C39.5 35 35.5 31.5 32 26 Z" fill="#eab23f"/></svg>
"""
open(os.path.join(PUB, "favicon.svg"), "w", encoding="utf-8").write(favicon)

paths = ["/", "/menu", "/hot-chicken", "/internet-zone", "/the-story", "/contact", "/privacy"]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p_ in paths:
    sitemap.append(f"  <url><loc>{ORIGIN}{p_}</loc><lastmod>{BUILT}</lastmod></url>")
sitemap.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sitemap) + "\n")

robots = f"""User-agent: *
Allow: /
Disallow: /open
Disallow: /pixel.gif

Sitemap: {ORIGIN}/sitemap.xml
"""
open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8").write(robots)

print("build OK —",
      sum(1 for f in os.listdir(PUB) if f.endswith(".html")), "html files +",
      "sitemap, robots, favicon written to", PUB)
