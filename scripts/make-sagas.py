#!/usr/bin/env python3
"""Build the "movies in order" pages: one hub and one page per saga, in English, French and Spanish.

The films (years, running times, titles) live in scripts/sagas/films.py, the text in scripts/sagas/{en,fr,es}.py.
This script writes the pages, adds them to sitemap.xml and llms.txt, and adds the hub to the Guides list in the
footer of every other page. Run it again after any change; it rewrites what it made. Run from anywhere:

    python3 scripts/make-sagas.py
"""
import html
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent / "sagas"))
from films import SAGAS, TODAY  # noqa: E402

SITE = "https://porcom.app"
LANGS = ["en", "fr", "es"]
LOCALE = {"en": "en_CA", "fr": "fr_CA", "es": "es_ES"}
LANG_NAME = {"en": "English", "fr": "Français", "es": "Español"}
STORE = "https://apps.apple.com/app/id6825954523"
T = {l: importlib.import_module(l) for l in LANGS}

# The footer's first row, per language: (path from the root, label).
FOOT = {
    "en": [("support/", "Support"), ("privacy/", "Privacy"), ("whats-new/", "What’s new")],
    "fr": [("fr/assistance/", "Assistance"), ("fr/confidentialite/", "Confidentialité"), ("fr/nouveautes/", "Nouveautés")],
    "es": [("es/soporte/", "Soporte"), ("es/privacidad/", "Privacidad"), ("es/novedades/", "Novedades")],
}
BLOG = {"en": "The blog ↗", "fr": "Le blogue ↗", "es": "El blog ↗"}
# Guides, as in the footer of the other pages, with the hub after "Where to watch".
GUIDES = {
    "en": [("tv-show-tracker/", "TV show tracker"), ("movie-diary/", "Movie diary"), ("watchlist-app/", "Watchlist"),
           ("year-in-review/", "Year in review"), ("where-to-watch/", "Where to watch"), ("watch-order/", "Movies in order")]
          + [(f"{k}-alternative/", f"{n} alternative") for k, n in [
              ("tv-time", "TV Time"), ("letterboxd", "Letterboxd"), ("trakt", "Trakt"), ("serializd", "Serializd"),
              ("simkl", "Simkl"), ("justwatch", "JustWatch"), ("imdb", "IMDb"), ("betaseries", "BetaSeries"),
              ("sequel", "Sequel"), ("sofa-time", "Sofa Time")]],
    "fr": [("fr/suivi-de-series/", "Suivi de séries"), ("fr/journal-de-films/", "Journal de films"),
           ("fr/liste-a-voir/", "Liste à voir"), ("fr/bilan-annuel/", "Bilan de l’année"), ("fr/ou-regarder/", "Où regarder"),
           ("fr/films-dans-l-ordre/", "Films dans l’ordre")]
          + [(f"fr/alternative-{k}/", f"Alternative à {n}") for k, n in [
              ("tv-time", "TV Time"), ("letterboxd", "Letterboxd"), ("trakt", "Trakt"), ("serializd", "Serializd"),
              ("simkl", "Simkl"), ("justwatch", "JustWatch"), ("imdb", "IMDb"), ("betaseries", "BetaSeries"),
              ("sequel", "Sequel"), ("sofa-time", "Sofa Time")]],
    "es": [("es/seguimiento-de-series/", "Seguimiento de series"), ("es/diario-de-peliculas/", "Diario de películas"),
           ("es/lista-para-ver/", "Lista para ver"), ("es/resumen-anual/", "Resumen del año"), ("es/donde-ver/", "Dónde ver"),
           ("es/peliculas-en-orden/", "Películas en orden")]
          + [(f"es/alternativa-{k}/", f"Alternativa a {n}") for k, n in [
              ("tv-time", "TV Time"), ("letterboxd", "Letterboxd"), ("trakt", "Trakt"), ("serializd", "Serializd"),
              ("simkl", "Simkl"), ("justwatch", "JustWatch"), ("imdb", "IMDb"), ("betaseries", "BetaSeries"),
              ("sequel", "Sequel"), ("sofa-time", "Sofa Time")]],
}
# The path of the app's own guides, per language (for the links in the text: {up}movie-diary/ and so on).
APP_LINKS = {
    "en": {},
    "fr": {"watchlist-app/": "fr/liste-a-voir/", "movie-diary/": "fr/journal-de-films/", "year-in-review/": "fr/bilan-annuel/"},
    "es": {"watchlist-app/": "es/lista-para-ver/", "movie-diary/": "es/diario-de-peliculas/", "year-in-review/": "es/resumen-anual/"},
}
HEART = ('<svg class="heart" viewBox="0 0 24 22" role="img" aria-label="{label}"><path d="M12 21.6 10.3 20C4.2 14.5 0 '
         '10.8 0 6.3 0 2.7 2.8 0 6.3 0c2 0 4 .9 5.7 2.5C13.7.9 15.7 0 17.7 0 21.2 0 24 2.7 24 6.3c0 4.5-4.2 8.2-10.3 '
         '13.7Z"/></svg>')
APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1ZM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.2 1.1.1 2.3-.6 3-1.5Z"/></svg>')

e = html.escape


def nb(lang, s):
    """French typography: a no-break space before ? ! : ; and inside « »."""
    if lang != "fr":
        return s
    s = re.sub(r" ([?!:;»])", " \\1", s)
    return s.replace("« ", "« ")


def hub_path(lang):
    return T[lang].HUB_SLUG + "/" if lang == "en" else f"{lang}/{T[lang].HUB_SLUG}/"


def saga_path(lang, sid):
    return hub_path(lang) + SAGAS[sid]["slug"] + "/"


def home_path(lang):
    return "" if lang == "en" else f"{lang}/"


def film_title(lang, f):
    """The film's title in this language: French for Québec, Spanish for Spain, else the English one."""
    i = {"en": 3, "fr": 4, "es": 5}[lang]
    return f[i] or f[3]


def duration(lang, minutes):
    ui = T[lang].UI
    h, m = divmod(minutes, 60)
    # No-break spaces, so "1 h 58" never splits across two lines.
    return (ui["min"].format(h=h, m=m) if h else ui["min_only"].format(m=m)).replace(" ", "\u00a0")


def stats(sid):
    films = SAGAS[sid]["films"]
    total = sum(f[2] for f in films)
    return {"n": len(films), "minutes": total, "first": min(f[1] for f in films), "last": max(f[1] for f in films)}


def fill(lang, sid, s):
    st = stats(sid)
    ui, t = T[lang].UI, T[lang].SAGAS[sid]
    days = round(st["minutes"] / 1440, 1)
    days_s = (f"{days:g}" if lang == "en" else f"{days:g}".replace(".", ","))
    singular = days < 2 if lang == "fr" else days == 1
    days_txt = (ui["day"] if singular else ui["days"]).format(d=days_s)
    # Under a day, the total in hours says it all.
    days_txt = ui["days_clause"].format(d=days_txt) if st["minutes"] >= 1440 else ""
    return s.format(n=st["n"], total=duration(lang, st["minutes"]), first=st["first"], last=st["last"], name=t["name"],
                    days=days_txt, count_note=t["count_note"])


def ld_json(graph):
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")


def head(lang, here, title, description, ld, alternates):
    up = "../" * here.count("/")
    url = f"{SITE}/{here}"
    alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}/{alternates[l]}">' for l in LANGS)
    alt += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}/{alternates["en"]}">'
    og_alt = "\n".join(f'  <meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url}">
{alt}
  <meta name="apple-itunes-app" content="app-id=6825954523">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0a0a0b">
  <link rel="icon" href="{up}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{up}assets/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="{up}assets/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{up}assets/apple-touch-icon.png">
  <link rel="manifest" href="{up}site.webmanifest">
  <link rel="preload" href="{up}assets/fonts/headland-one-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{up}assets/style.min.css">
  <script type="application/ld+json">{ld_json(ld)}</script>
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Porcom">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:locale" content="{LOCALE[lang]}">
{og_alt}
  <meta property="og:image" content="{SITE}/assets/og-{lang}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(T[lang].UI['og_alt'])}">
  <meta name="twitter:card" content="summary_large_image">
  <script>document.documentElement.classList.add("js")</script>
</head>

<body>
  <a class="skip" href="#main">{e(T[lang].UI['skip'])}</a>
  <main id="main">
    <article class="legal">
"""


def breadcrumb(lang, up, crumbs):
    """crumbs: (label, path or None for the current page) after Porcom."""
    ui = T[lang].UI
    items = [f'          <li><a href="{up}{home_path(lang)}"><img src="{up}assets/logo-blog.png" width="20" height="20" alt="">Porcom</a></li>']
    for label, path in crumbs:
        items.append(f'          <li><a href="{up}{path}">{e(label)}</a></li>' if path
                     else f'          <li aria-current="page">{e(label)}</li>')
    return (f'      <nav class="breadcrumb" aria-label="{e(ui["crumb_label"])}">\n        <ol>\n' + "\n".join(items)
            + "\n        </ol>\n      </nav>\n")


def breadcrumb_ld(lang, crumbs):
    """crumbs: (name, path) from Porcom to the current page."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{p}"} for i, (n, p) in enumerate(crumbs)]}


def foot(lang, up, alternates, current):
    ui = T[lang].UI
    first = [f'      <a href="{STORE}">App Store ↗</a>']
    first += [f'      <a href="{up}{p}">{e(n)}</a>' for p, n in FOOT[lang]]
    first.append(f'      <a href="https://porcom.tumblr.com">{BLOG[lang]}</a>')
    first += [f'      <a href="{up}{alternates[l]}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a>' for l in LANGS if l != lang]
    guides = []
    for p, n in GUIDES[lang]:
        cur = ' aria-current="page"' if p == current else ""
        guides.append(f'      <a href="{up}{p}"{cur}>{e(n)}</a>')
    made = ui["made"].format(heart=HEART.format(label=ui["love"]))
    return f"""    </article>
  </main>

  <footer>
    <nav aria-label="{e(ui['footer_label'])}">
{chr(10).join(first)}
    </nav>
    <nav class="guides" aria-label="{e(ui['guides_label'])}">
{chr(10).join(guides)}
    </nav>
    <p>{made}</p>
  </footer>

  <script src="{up}assets/main.js" defer></script>
</body>
</html>
"""


def store_button(lang):
    # The Spanish pages say the app itself is in English and French, as the rest of /es/ does.
    note = f'<span class="soon">{e(T[lang].UI["app_lang"])}</span>' if T[lang].UI.get("app_lang") else ""
    return f'      <div class="get"><a class="store" href="{STORE}">{APPLE}{e(T[lang].UI["store"])}</a>{note}</div>\n'


def film_li(lang, f):
    title = film_title(lang, f)
    orig = f' <span lang="en">({e(f[3])})</span>' if lang != "en" and title != f[3] else ""
    return f"        <li><strong>{e(nb(lang, title))}</strong>{orig} · {f[1]} · {e(duration(lang, f[2]))}</li>"


def film_list(lang, keys, films):
    by = {f[0]: f for f in films}
    return "      <ol>\n" + "\n".join(film_li(lang, by[k]) for k in keys) + "\n      </ol>\n"


def link_app(lang, text, up):
    for en, local in APP_LINKS[lang].items():
        text = text.replace(f'{{up}}{en}', f'{{up}}{local}')
    return text.replace("{up}", up)


def saga_page(lang, sid):
    saga, ui, t = SAGAS[sid], T[lang].UI, T[lang].SAGAS[sid]
    here = saga_path(lang, sid)
    up = "../" * here.count("/")
    alternates = {l: saga_path(l, sid) for l in LANGS}
    st = stats(sid)
    films = saga["films"]
    by = {f[0]: f for f in films}
    name = t["name"]

    title = fill(lang, sid, ui["title"])
    if len(title) > 60:
        title = fill(lang, sid, ui["title_short"])
    description = nb(lang, fill(lang, sid, ui["description"] if saga["chrono"] else ui["description_flat"]))
    h1 = nb(lang, fill(lang, sid, ui["h1"]))
    faq = [(fill(lang, sid, ui["q_count"]), fill(lang, sid, ui["a_count"]).strip()),
           (fill(lang, sid, ui["q_time"]), fill(lang, sid, ui["a_time"]))] + list(t["faq"])
    faq = [(nb(lang, q), nb(lang, a)) for q, a in faq]
    total = duration(lang, st["minutes"])

    ld = [
        {"@type": "WebPage", "@id": f"{SITE}/{here}", "url": f"{SITE}/{here}", "name": title, "description": description,
         "inLanguage": lang, "dateModified": TODAY, "isPartOf": {"@id": f"{SITE}/#website"},
         "isBasedOn": saga["source"], "about": {"@type": "CreativeWorkSeries", "name": t["long"]}},
        breadcrumb_ld(lang, [("Porcom", home_path(lang)), (ui["hub_name"], hub_path(lang)), (name, here)]),
        {"@type": "ItemList", "name": nb(lang, fill(lang, sid, ui["list_release_name"])),
         "itemListOrder": "https://schema.org/ItemListOrderAscending", "numberOfItems": st["n"],
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
             "@type": "Movie", "name": film_title(lang, f), "alternateName": f[3] if film_title(lang, f) != f[3] else None,
             "datePublished": str(f[1]), "duration": f"PT{f[2] // 60}H{f[2] % 60}M"}} for i, f in enumerate(films)]},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    for item in ld[2]["itemListElement"]:
        if item["item"]["alternateName"] is None:
            del item["item"]["alternateName"]

    out = head(lang, here, title, description, ld, alternates)
    out += breadcrumb(lang, up, [(ui["hub_name"], hub_path(lang)), (name, None)])
    out += f"      <h1>{e(h1)}</h1>\n"
    out += f'      <p class="updated">{e(nb(lang, ui["updated"]))}</p>\n\n'
    out += f'      <p class="lede">{e(nb(lang, fill(lang, sid, t["lede"])))}</p>\n'
    out += store_button(lang)

    start = by[saga["start"]]
    out += f"\n      <h2>{e(ui['facts'])}</h2>\n"
    out += '      <div class="table-scroll">\n        <table class="compare">\n          <tbody>\n'
    rows = [(ui["f_movies"], str(st["n"])), (ui["f_total"], total),
            (ui["f_years"], f"{st['first']}–{st['last']}"), (ui["f_start"], nb(lang, film_title(lang, start)))]
    out += "\n".join(f'            <tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in rows)
    out += "\n          </tbody>\n        </table>\n      </div>\n"

    out += f"\n      <h2>{e(ui['release'])}</h2>\n"
    if saga["chrono"] is None:
        out += f"      <p>{e(nb(lang, t['order_note']))}</p>\n"
    out += film_list(lang, [f[0] for f in films], films)
    if saga["chrono"]:
        out += f"\n      <h2>{e(ui['chrono'])}</h2>\n"
        out += f"      <p>{e(nb(lang, t['chrono_note']))}</p>\n"
        out += film_list(lang, saga["chrono"], films)
    if saga.get("eras"):
        out += f"\n      <h2>{e(ui['eras'])}</h2>\n      <ul>\n"
        sep = "\u00a0: " if lang == "fr" else ": "
        for actor, keys in saga["eras"]:
            names = ", ".join(nb(lang, film_title(lang, by[k])) for k in keys)
            out += f"        <li><strong>{e(actor)}</strong>{sep}{e(names)}</li>\n"
        out += "      </ul>\n"

    out += f"\n      <h2>{e(ui['start'])}</h2>\n"
    out += "".join(f"      <p>{e(nb(lang, p))}</p>\n" for p in t["start"])

    out += f"\n      <h2>{e(ui['track'])}</h2>\n"
    track = link_app(lang, nb(lang, ui["track_p"]), up).format(total=total, name=name)
    out += f"      <p>{track}</p>\n"

    out += f"\n      <h2>{e(ui['faq'])}</h2>\n"
    out += "".join(f"      <h3>{e(q)}</h3>\n      <p>{e(a)}</p>\n" for q, a in faq)

    others = [o for o in SAGAS if o != sid]
    i = list(SAGAS).index(sid)
    picks = (others[i:] + others[:i])[:4]
    out += f"\n      <h2>{e(ui['more'])}</h2>\n      <ul>\n"
    out += "".join(f'        <li><a href="{up}{saga_path(lang, o)}">{e(nb(lang, fill(lang, o, ui["h1"])))}</a></li>\n'
                   for o in picks)
    out += f'        <li><a href="{up}{hub_path(lang)}">{e(ui["hub_link"])}</a></li>\n      </ul>\n'

    out += f'\n      <p class="note">{nb(lang, ui["note"]).format(source=saga["source"])}</p>\n'
    out += foot(lang, up, alternates, None)
    return here, out


def hub_page(lang):
    ui = T[lang].UI
    here = hub_path(lang)
    up = "../" * here.count("/")
    alternates = {l: hub_path(l) for l in LANGS}
    title, description = ui["hub_title"], nb(lang, ui["hub_description"])
    ld = [
        {"@type": "CollectionPage", "@id": f"{SITE}/{here}", "url": f"{SITE}/{here}", "name": title,
         "description": description, "inLanguage": lang, "dateModified": TODAY, "isPartOf": {"@id": f"{SITE}/#website"},
         "about": {"@id": f"{SITE}/#app"}},
        breadcrumb_ld(lang, [("Porcom", home_path(lang)), (ui["hub_name"], here)]),
        {"@type": "ItemList", "name": ui["hub_list_name"], "numberOfItems": len(SAGAS), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": nb(lang, fill(lang, sid, ui["h1"])),
             "url": f"{SITE}/{saga_path(lang, sid)}"} for i, sid in enumerate(SAGAS)]},
    ]
    out = head(lang, here, title, description, ld, alternates)
    out += breadcrumb(lang, up, [(ui["hub_name"], None)])
    out += f"      <h1>{e(ui['hub_h1'])}</h1>\n"
    out += f'      <p class="updated">{e(nb(lang, ui["updated"]))}</p>\n\n'
    out += f'      <p class="lede">{e(nb(lang, ui["hub_lede"]))}</p>\n'
    out += store_button(lang)
    out += '\n      <div class="table-scroll">\n        <table class="compare">\n          <thead>\n'
    out += (f'            <tr><th scope="col">{e(ui["hub_th_saga"])}</th><th scope="col">{e(ui["hub_th_movies"])}</th>'
            f'<th scope="col">{e(ui["hub_th_time"])}</th><th scope="col">{e(ui["hub_th_years"])}</th></tr>\n')
    out += "          </thead>\n          <tbody>\n"
    for sid in SAGAS:
        st = stats(sid)
        out += (f'            <tr><th scope="row"><a href="{up}{saga_path(lang, sid)}">{e(nb(lang, T[lang].SAGAS[sid]["name"]))}</a></th>'
                f'<td>{st["n"]}</td><td>{e(duration(lang, st["minutes"]))}</td><td>{st["first"]}–{st["last"]}</td></tr>\n')
    out += "          </tbody>\n        </table>\n      </div>\n"
    out += f"\n      <h2>{e(ui['hub_how'])}</h2>\n      <p>{e(nb(lang, ui['hub_how_p']))}</p>\n"
    out += f"\n      <h2>{e(ui['track'])}</h2>\n"
    hub_track = T[lang].UI.get("hub_track_p")
    out += f"      <p>{link_app(lang, nb(lang, hub_track), up)}</p>\n"
    out += foot(lang, up, alternates, here)
    return here, out


def write(here, text):
    path = ROOT / here / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def all_pages():
    """(path per language) for the hub and each saga."""
    yield {l: hub_path(l) for l in LANGS}
    for sid in SAGAS:
        yield {l: saga_path(l, sid) for l in LANGS}


def update_sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text()
    # Drop what this script wrote last time, then add it back before </urlset>.
    s = re.sub(r"  <url>\n    <loc>https://porcom\.app/(?:(?:fr|es)/)?(?:watch-order|films-dans-l-ordre|peliculas-en-orden)/.*?</url>\n",
               "", s, flags=re.S)
    block = ""
    for alts in all_pages():
        for l in LANGS:
            links = "".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{SITE}/{alts[x]}"/>\n' for x in LANGS)
            links += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{alts["en"]}"/>\n'
            block += f"  <url>\n    <loc>{SITE}/{alts[l]}</loc>\n    <lastmod>{TODAY}</lastmod>\n{links}  </url>\n"
    p.write_text(s.replace("</urlset>", block + "</urlset>"))


def update_llms():
    p = ROOT / "llms.txt"
    s = p.read_text()
    s = re.sub(r"\n- \[[^\]]*\]\(https://porcom\.app/(?:(?:fr|es)/)?(?:watch-order|films-dans-l-ordre|peliculas-en-orden)/[^)]*\)[^\n]*", "", s)
    anchors = {"en": "https://porcom.app/where-to-watch/", "fr": "https://porcom.app/fr/ou-regarder/",
               "es": "https://porcom.app/es/donde-ver/"}
    for l in LANGS:
        ui = T[l].UI
        lines = [f"- [{ui['hub_name']}]({SITE}/{hub_path(l)})" + (f": {ui['hub_description']}" if l == "en" else "")]
        lines += [f"- [{fill(l, sid, ui['h1'])}]({SITE}/{saga_path(l, sid)})" for sid in SAGAS]
        m = re.search(r"\n- \[[^\]]*\]\(" + re.escape(anchors[l]) + r"\)[^\n]*", s)
        s = s[:m.end()] + "\n" + "\n".join(lines) + s[m.end():]
    p.write_text(s)


def update_footers():
    """Add the hub to the Guides list of every page this script didn't write, right after "Where to watch"."""
    made = {ROOT / p / "index.html" for alts in all_pages() for p in alts.values()}
    where = {"en": ("where-to-watch/", "watch-order/", "Movies in order"),
             "fr": ("ou-regarder/", "films-dans-l-ordre/", "Films dans l’ordre"),
             "es": ("donde-ver/", "peliculas-en-orden/", "Películas en orden")}
    for path in sorted(ROOT.rglob("*.html")):
        if path in made or "porcom.app-audit" in path.parts or "scripts" in path.parts:
            continue
        s = path.read_text()
        if 'class="guides"' not in s:
            continue
        nav = re.search(r'<nav class="guides".*?</nav>', s, flags=re.S)
        block = nav.group(0)
        if any(new in block for _, new, _ in where.values()):
            continue
        for old, new, label in where.values():
            m = re.search(r'( *)<a href="([^"]*)' + re.escape(old) + r'"[^>]*>[^<]*</a>\n', block)
            if m:
                line = f'{m.group(1)}<a href="{m.group(2)}{new}">{label}</a>\n'
                block = block[:m.end()] + line + block[m.end():]
                break
        else:
            print("no Where to watch link in", path.relative_to(ROOT))
            continue
        path.write_text(s[:nav.start()] + block + s[nav.end():])


def main():
    for l in LANGS:
        write(*hub_page(l))
        for sid in SAGAS:
            write(*saga_page(l, sid))
    update_sitemap()
    update_llms()
    update_footers()


if __name__ == "__main__":
    main()
