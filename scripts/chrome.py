#!/usr/bin/env python3
"""Put the home page's bar and footer on every page of the site, in its language.

The bar (logo, the home page's sections, the page in the other languages, Get the app) goes right after the skip
link; the footer in columns (Arpente's) goes at the end of the page, outside the column of words. Both are drawn
in assets/style.css (.top, .site-footer). Each page's language comes from <html lang>, its versions in the other
languages from its <link rel="alternate" hreflang>. Run it again after adding or editing a page; it replaces what
it wrote. make-sagas.py runs it on the pages it writes.

The search pages (movies in order and the alternatives) also get, to the right of their words, a card that
advertises the app (.ad): the pages about the app itself have the phone (.preview) there instead. Run from anywhere:

    python3 scripts/chrome.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://porcom.app"
STORE = "https://apps.apple.com/app/id6825954523"
BLOG = "https://porcom.tumblr.com"
LANGS = ["en", "fr", "es"]
HOME = {"en": "", "fr": "fr/", "es": "es/"}
LANG_NAME = {"en": "English", "fr": "Français", "es": "Español"}

APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1ZM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.2 1.1.1 2.3-.6 3-1.5Z"/></svg>')
HEART = ('<svg class="heart" viewBox="0 0 24 22" role="img" aria-label="{label}"><path d="M12 21.6 10.3 20C4.2 14.5 0 '
         '10.8 0 6.3 0 2.7 2.8 0 6.3 0c2 0 4 .9 5.7 2.5C13.7.9 15.7 0 17.7 0 21.2 0 24 2.7 24 6.3c0 4.5-4.2 8.2-10.3 '
         '13.7Z"/></svg>')

ALTS = [("tv-time", "TV Time"), ("letterboxd", "Letterboxd"), ("trakt", "Trakt"), ("serializd", "Serializd"),
        ("simkl", "Simkl"), ("justwatch", "JustWatch"), ("imdb", "IMDb"), ("betaseries", "BetaSeries"),
        ("sequel", "Sequel"), ("sofa-time", "Sofa Time")]

UI = {
    "en": {
        "sections": "Sections", "nav": ["The app", "Movies in order", "Questions", "The blog"], "get": "Get the app",
        "order": "watch-order/", "store": "Download on the App Store", "footer": "Footer", "lang": "Language",
        "brand": "A tiny journal for everything you watch, for iPhone. No account, no ads and no subscription.",
        "made": "Made with {heart} by <a href=\"https://wibeset.ca\">Wibeset</a>. Developed in Canada.", "love": "love",
        "cols": [
            ("Watching", [("watch-order/", "Movies in order"), ("where-to-watch/", "Where to watch"),
                          ("tv-show-tracker/", "TV show tracker"), ("movie-diary/", "Movie diary"),
                          ("watchlist-app/", "Watchlist"), ("year-in-review/", "Year in review")]),
            ("Compare", [(f"{k}-alternative/", f"{n} alternative") for k, n in ALTS]),
            ("The app", [("whats-new/", "What’s new"), (BLOG, "The blog ↗"), ("support/", "Support"),
                         ("privacy/", "Privacy")]),
        ],
    },
    "fr": {
        "sections": "Sections", "nav": ["L’app", "Films dans l’ordre", "Questions", "Le blogue"], "get": "Obtenir l’app",
        "order": "fr/films-dans-l-ordre/", "store": "Télécharger sur l’App Store", "footer": "Pied de page",
        "lang": "Langue",
        "brand": "Un petit journal pour tout ce que tu regardes, sur iPhone. Sans compte, sans pub et sans abonnement.",
        "made": "Fait avec {heart} par <a href=\"https://wibeset.ca\">Wibeset</a>. Développé au Canada.", "love": "amour",
        "cols": [
            ("Regarder", [("fr/films-dans-l-ordre/", "Films dans l’ordre"), ("fr/ou-regarder/", "Où regarder"),
                          ("fr/suivi-de-series/", "Suivi de séries"), ("fr/journal-de-films/", "Journal de films"),
                          ("fr/liste-a-voir/", "Liste à voir"), ("fr/bilan-annuel/", "Bilan de l’année")]),
            ("Comparer", [(f"fr/alternative-{k}/", f"Alternative à {n}") for k, n in ALTS]),
            ("L’app", [("fr/nouveautes/", "Nouveautés"), (BLOG, "Le blogue ↗"), ("fr/assistance/", "Assistance"),
                       ("fr/confidentialite/", "Confidentialité")]),
        ],
    },
    "es": {
        "sections": "Secciones", "nav": ["La app", "Películas en orden", "Preguntas", "El blog"], "get": "Descargar la app",
        "order": "es/peliculas-en-orden/", "store": "Descargar en el App Store", "footer": "Pie de página",
        "lang": "Idioma",
        "brand": "Un pequeño diario para todo lo que ves, para iPhone. Sin cuenta, sin anuncios y sin suscripción.",
        "made": "Hecho con {heart} por <a href=\"https://wibeset.ca\">Wibeset</a>. Desarrollado en Canadá.", "love": "amor",
        "cols": [
            ("Ver", [("es/peliculas-en-orden/", "Películas en orden"), ("es/donde-ver/", "Dónde ver"),
                     ("es/seguimiento-de-series/", "Seguimiento de series"), ("es/diario-de-peliculas/", "Diario de películas"),
                     ("es/lista-para-ver/", "Lista para ver"), ("es/resumen-anual/", "Resumen del año")]),
            ("Comparar", [(f"es/alternativa-{k}/", f"Alternativa a {n}") for k, n in ALTS]),
            ("La app", [("es/novedades/", "Novedades"), (BLOG, "El blog ↗"), ("es/soporte/", "Soporte"),
                        ("es/privacidad/", "Privacidad")]),
        ],
    },
}

AD = {
    "en": {
        "saga": ("Keep track of the marathon.",
                 "Log each movie as you watch it, with the date, your verdict and a note. Porcom keeps the count."),
        "alt": ("A tiny journal for everything you watch.",
                "Series, episodes and movies, with your verdicts and your notes. Everything stays on your iPhone."),
        "facts": ["Free", "No account", "No ads"], "note": "",
    },
    "fr": {
        "saga": ("Garde le fil du marathon.",
                 "Note chaque film au fil du visionnement, avec la date, ton verdict et un mot. Porcom tient le compte."),
        "alt": ("Un petit journal pour tout ce que tu regardes.",
                "Séries, épisodes et films, avec tes verdicts et tes notes. Tout reste sur ton iPhone."),
        "facts": ["Gratuite", "Sans compte", "Sans pub"], "note": "",
    },
    "es": {
        "saga": ("Lleva la cuenta del maratón.",
                 "Anota cada película al verla, con la fecha, tu veredicto y una nota. Porcom lleva la cuenta."),
        "alt": ("Un pequeño diario para todo lo que ves.",
                "Series, episodios y películas, con tus veredictos y tus notas. Todo se queda en tu iPhone."),
        "facts": ["Gratis", "Sin cuenta", "Sin anuncios"], "note": "App en inglés y francés",
    },
}
SAGA_RE = re.compile(r"^(?:[a-z]{2}/)?(?:watch-order|films-dans-l-ordre|peliculas-en-orden)/")
ALT_RE = re.compile(r"^(?:[a-z]{2}/)?(?:[a-z-]+-alternative|alternative-[a-z-]+|alternativa-[a-z-]+)/$")
AD_RE = re.compile(r'\n? *<!-- ad: scripts/chrome\.py -->.*?<!-- /ad -->', re.S)


def ad(lang, here, up):
    """The card advertising the app, for a search page; None for the other pages."""
    if here is None:
        return None
    kind = "saga" if SAGA_RE.match(here) else "alt" if ALT_RE.match(here) else None
    if kind is None:
        return None
    ui, t = UI[lang], AD[lang]
    title, text = t[kind]
    screen = f"{up}assets/screens/{lang}/{'detail' if kind == 'saga' else 'home'}-dark"
    facts = " · ".join(f'<span class="c-{c}">{e(f)}</span>' for c, f in zip(["episodes", "watching", "levels"], t["facts"]))
    note = f'\n        <p class="ad-note">{e(t["note"])}</p>' if t["note"] else ""
    return (f'\n    <!-- ad: scripts/chrome.py -->\n    <aside class="ad" aria-label="Porcom">\n'
            f'      <a class="ad-card" href="{STORE}">\n'
            '        <span class="ad-glow" aria-hidden="true"></span>\n'
            f'        <picture class="ad-shot"><source type="image/avif" srcset="{screen}.avif">'
            f'<img src="{screen}.webp" width="750" height="1630" alt="" loading="lazy" decoding="async"></picture>\n'
            f'        <span class="ad-brand"><img src="{up}assets/icon.png" width="40" height="40" alt="" loading="lazy" decoding="async">Porcom</span>\n'
            f'        <span class="ad-title">{e(title)}</span>\n'
            f'        <span class="ad-text">{e(text)}</span>\n'
            f'        <span class="ad-facts">{facts}</span>\n'
            f'        <span class="pill">{APPLE}{e(ui["store"])}</span>\n'
            f'      </a>{note}\n    </aside>\n    <!-- /ad -->')


e = html.escape
HEADER_RE = re.compile(r'  <header class="top[^"]*">.*?</header>\n', re.S)
FOOTER_RE = re.compile(r'\n? *<!-- footer: scripts/chrome\.py -->.*?<!-- /footer -->\n', re.S)
OLD_FOOTER_RE = re.compile(r'\n? *<footer>.*?</footer>\n', re.S)


def page_info(path, text):
    """The page's language, its path from the root, the way up to the root, and its versions by language."""
    rel = path.relative_to(ROOT).as_posix()
    here = "" if rel == "index.html" else rel.removesuffix("index.html")
    lang = re.search(r'<html lang="([a-z]{2})', text).group(1)
    alternates = {l: p.removeprefix(SITE + "/") for l, p in
                  re.findall(r'<link rel="alternate" hreflang="([a-z]{2})" href="([^"]+)"', text)}
    if rel == "404.html":
        # Served at any address: links from the root.
        return lang, None, "/", {l: HOME[l] for l in LANGS}
    up = "../" * here.count("/")
    return lang, here, up, alternates or {lang: here}


def bar(lang, here, up, alternates, home):
    ui = UI[lang]
    root = up + HOME[lang]
    links = [(("" if home else root) + "#app", ui["nav"][0]), (up + ui["order"], ui["nav"][1]),
             (("" if home else root) + "#faq", ui["nav"][2]), (BLOG, ui["nav"][3])]
    nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in links)
    langs = []
    for l in LANGS:
        if l == lang:
            langs.append(f'<span aria-current="true">{l.upper()}</span>')
        elif l in alternates:
            langs.append(f'<a href="{up}{alternates[l]}" hreflang="{l}" lang="{l}">{l.upper()}</a>')
    cls = "top over" if home else "top"
    return (f'  <header class="{cls}">\n    <div class="top-in">\n'
            f'      <a class="top-logo" href="{root or "./"}"><img src="{up}assets/icon.png" width="32" height="32" alt="">Porcom</a>\n'
            f'      <nav aria-label="{e(ui["sections"])}">{nav}</nav>\n'
            f'      <span class="top-lang">{" ".join(langs)}</span>\n'
            f'      <a class="pill small" href="{STORE}">{e(ui["get"])}</a>\n'
            '    </div>\n  </header>\n')


def footer(lang, here, up, alternates, home):
    ui = UI[lang]
    root = up + HOME[lang]
    cols = []
    for title, items in ui["cols"]:
        lis = []
        for p, t in items:
            href = p if p.startswith("http") else up + p
            cur = ' aria-current="page"' if p == here else ""
            lis.append(f'              <li><a href="{href}"{cur}>{e(t)}</a></li>')
        cols.append(f'          <div>\n            <p class="foot-title">{e(title)}</p>\n            <ul>\n'
                    + "\n".join(lis) + '\n            </ul>\n          </div>')
    langs = []
    for l in LANGS:
        if l == lang:
            langs.append(f'<span aria-current="true">{LANG_NAME[l]}</span>')
        elif l in alternates:
            langs.append(f'<a href="{up}{alternates[l]}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a>')
    made = ui["made"].format(heart=HEART.format(label=ui["love"]))
    wrap = "wrap" if home else "foot-wrap"
    return (f'\n  <!-- footer: scripts/chrome.py -->\n  <div class="{wrap}">\n    <footer class="site-footer">\n'
            '      <div class="foot-top">\n        <div class="foot-brand">\n'
            f'          <a class="foot-logo" href="{root or "./"}"><img src="{up}assets/icon.png" width="36" height="36" alt="" loading="lazy" decoding="async">Porcom</a>\n'
            f'          <p>{e(ui["brand"])}</p>\n'
            f'          <a class="pill small" href="{STORE}">{APPLE}{e(ui["store"])}</a>\n'
            '        </div>\n'
            f'        <nav aria-label="{e(ui["footer"])}">\n' + "\n".join(cols) + '\n        </nav>\n      </div>\n'
            '      <div class="foot-bottom">\n'
            f'        <p>{made}</p>\n'
            f'        <nav class="foot-lang" aria-label="{e(ui["lang"])}">{"".join(langs)}</nav>\n'
            '      </div>\n    </footer>\n  </div>\n  <!-- /footer -->\n')


def apply(path, text):
    """The page with the bar and the footer of its language, in place of the old ones."""
    lang, here, up, alternates = page_info(path, text)
    home = 'class="home"' in text
    text = HEADER_RE.sub("", text)
    text = FOOTER_RE.sub("", text)
    text = OLD_FOOTER_RE.sub("\n", text)
    text = AD_RE.sub("", text).replace('<main id="main" class="with-ad">', '<main id="main">')
    card = ad(lang, here, up)
    if card:
        text = text.replace('<main id="main">', '<main id="main" class="with-ad">', 1)
        at = text.index("\n  </main>")
        text = text[:at] + card + text[at:]
    top = bar(lang, here, up, alternates, home)
    skip = re.search(r'  <a class="skip"[^\n]*\n', text)
    at = skip.end() if skip else text.index("<body>\n") + len("<body>\n")
    text = text[:at] + top + text[at:]
    foot = footer(lang, here, up, alternates, home)
    script = re.search(r'\n  <script src="[^"]*main\.js" defer></script>', text)
    at = script.start() if script else text.index("\n</body>")
    text = text[:at].rstrip("\n") + "\n" + foot + text[at:]
    return re.sub(r"\n{3,}", "\n\n", text)


def pages():
    for path in sorted(ROOT.rglob("*.html")):
        parts = path.relative_to(ROOT).parts
        if parts[0] in ("scripts", "porcom.app-audit", "node_modules", ".well-known"):
            continue
        yield path


def main():
    for path in pages():
        text = path.read_text()
        new = apply(path, text)
        if new != text:
            path.write_text(new)
            print("updated", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
