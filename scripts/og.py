#!/usr/bin/env python3
"""Give every guide, comparison, saga and release-notes page its own Open Graph cover.

The words come from the page itself (its h1, its description, its ranking or its films), so run this again after
adding a page or changing one of those. It renders scripts/og.html with headless Chrome to assets/og/<page>.jpg,
1200 × 630, and points the page's og:image at it. The home, support and privacy pages keep the general cover
(build-og.sh). Needs Chrome. Run from anywhere:

    python3 scripts/og.py                  # every page
    python3 scripts/og.py marvel trakt     # only the pages whose path contains one of these words
"""
import base64
import html
import json
import os
import re
import select
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

import chrome

ROOT = chrome.ROOT
OUT = ROOT / "assets" / "og"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

# The guides, by their English path: the app's screens on the cover and the colour of the glow.
GUIDES = {
    "tv-show-tracker/": (["update"], "#1e7a4c"),
    "movie-diary/": (["calendar"], "#16707c"),
    "watchlist-app/": (["home"], "#8a3f9c"),
    "year-in-review/": (["statistics"], "#2a5f9c"),
    "where-to-watch/": (["detail"], "#b5532a"),
    "whats-new/": (["home", "statistics"], "#c83e38"),
}
# The words under the marker stroke, per language.
MARKED = {
    "tv-show-tracker/": {"en": "left off", "fr": "épisode par épisode", "es": "episodio a episodio"},
    "movie-diary/": {"en": "movie diary", "fr": "journal de films", "es": "diario de películas"},
    "watchlist-app/": {"en": "watchlist", "fr": "liste", "es": "lista"},
    "year-in-review/": {"en": "year", "fr": "année", "es": "año"},
    "where-to-watch/": {"en": "Where", "fr": "Où", "es": "Dónde"},
    "whats-new/": {"en": "new", "fr": "nouveautés", "es": "novedades"},
}
IN_ORDER = {"en": "in order", "fr": "dans l’ordre", "es": "en orden"}
ALT_TAGLINE = {
    "en": "The apps worth a look, with their prices, their limits and who each one suits.",
    "fr": "Les apps qui valent le détour, avec leurs prix, leurs limites et à qui chacune convient.",
    "es": "Las apps que valen la pena, con sus precios, sus límites y para quién es cada una.",
}
ALT_GLOW = ["#b3262c", "#1e7a4c", "#8a3f9c", "#2a5f9c", "#a03366", "#8a6a10", "#b5532a", "#16707c", "#4f56b8", "#5d7a22"]
SAGA_GLOW = {
    "marvel": "#b3262c", "star-wars": "#c79a2a", "harry-potter": "#6b4fb0", "james-bond": "#2a6f8a",
    "fast-and-furious": "#c2541c", "mission-impossible": "#a8324a", "lord-of-the-rings": "#4f7a3a",
    "jurassic-park": "#a87b1e", "alien": "#2f8a5b", "john-wick": "#3f55a8", "pirates-of-the-caribbean": "#1f8086",
    "hunger-games": "#c46a1a",
}


def name(here):
    return here.strip("/").replace("/", "-") + ".jpg"


def url(here):
    return f"{chrome.SITE}/assets/og/{name(here)}"


def alt(h1):
    return f"{h1} — Porcom"


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def mark(title, words):
    """The title in HTML, with the marker stroke under these words."""
    if words not in title:
        raise ValueError(f"“{words}” isn’t in the title “{title}”")
    return html.escape(title).replace(html.escape(words), f"<em class=swash>{html.escape(words)}</em>", 1)


def film_rows(items):
    """The first films with their year, without the saga's name when most of them start with it ("Saga: Title")."""
    films = [(i["item"]["name"], i["item"]["datePublished"]) for i in items[:4]]
    # Two words at least before the colon, so "Mission: Impossible" stays whole.
    starts = [re.match(r"(\S+\s.+?)\s?: ", title) for title, _ in films]
    names = [m[1] for m in starts if m]
    rows = []
    for i, ((title, year), m) in enumerate(zip(films, starts)):
        short = title[m.end():] if m and names.count(m[1]) >= 3 else title
        # The first film keeps its name when little is left without it ("Hunger Games : Le film").
        rows.append([title if i == 0 and len(short.split()) <= 2 else short, year])
    return rows


def cover(path, text):
    """What the page's cover shows, or None for a page that keeps the general one."""
    lang, here, _, alternates = chrome.page_info(path, text)
    en = alternates.get("en")
    if here is None or not en:
        return None
    saga, alternative = chrome.SAGA_RE.match(here), chrome.ALT_RE.match(here)
    if not (saga or alternative or en in GUIDES):
        return None
    h1 = plain(re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S).group(1))
    description = html.unescape(re.search(r'property="og:description" content="([^"]*)"', text).group(1))
    if lang == "fr":
        description = re.sub(r" (?=[:;?!])", "\u00a0", description)
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S).group(1))["@graph"]
    items = next((g["itemListElement"] for g in graph if g["@type"] == "ItemList"), [])
    columns = [title for title, _ in chrome.UI[lang]["cols"]]
    page = {"lang": lang, "h1": h1, "tagline": description}

    if saga:
        page["title"] = mark(h1, IN_ORDER[lang])
        page["label"] = "Porcom — " + chrome.UI[lang]["nav"][1]
        table = re.search(r"<tbody>(.*?)</tbody>", text, re.S).group(1)
        rows = [[plain(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
                for r in re.findall(r"<tr>(.*?)</tr>", table, re.S)]
        sid = en.removeprefix("watch-order/").strip("/")
        if sid:
            (movies, count), (_, total) = rows[:2]
            page |= {"glow": SAGA_GLOW[sid], "figure": count, "unit": f"{movies.lower()} · {total}",
                     "rows": film_rows(items)}
        else:
            page |= {"glow": "#4f56b8", "figure": str(len(rows)), "unit": "sagas", "rows": [r[:2] for r in rows[:4]]}
    elif alternative:
        slug = en.removesuffix("-alternative/")
        slugs = [k for k, _ in chrome.ALTS]
        page |= {"title": mark(h1, dict(chrome.ALTS)[slug]), "label": f"Porcom — {columns[1]}",
                 "tagline": ALT_TAGLINE[lang], "glow": ALT_GLOW[slugs.index(slug)],
                 "rows": [[i["name"], ""] for i in items]}
    else:
        shots, glow = GUIDES[en]
        page |= {"title": mark(h1, MARKED[en][lang]), "label": f"Porcom — {columns[2 if en == 'whats-new/' else 0]}",
                 "shots": shots, "glow": glow}
    return here, page


class Browser:
    """One headless Chrome for all the covers, driven over its debugging pipe (JSON messages ending in a null)."""

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        to_read, self.to = os.pipe()
        self.back, back_write = os.pipe()
        self.process = subprocess.Popen(
            ["/bin/bash", "-c", f'exec "$0" "$@" 3<&{to_read} 4>&{back_write}', CHROME, "--headless=new",
             "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--allow-file-access-from-files",
             f"--user-data-dir={self.tmp.name}", "--remote-debugging-pipe", "about:blank"],
            pass_fds=(to_read, back_write), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(to_read)
        os.close(back_write)
        self.buffer, self.id = b"", 0
        return self

    def __exit__(self, *_):
        self.process.terminate()
        self.process.wait()
        os.close(self.to)
        os.close(self.back)
        self.tmp.cleanup()

    def message(self):
        while b"\0" not in self.buffer:
            if not select.select([self.back], [], [], 30)[0]:
                raise TimeoutError("Chrome didn’t answer in 30 seconds")
            chunk = os.read(self.back, 1 << 20)
            if not chunk:
                raise RuntimeError("Chrome quit")
            self.buffer += chunk
        raw, self.buffer = self.buffer.split(b"\0", 1)
        return json.loads(raw)

    def call(self, method, session=None, **params):
        self.id += 1
        request = {"id": self.id, "method": method, "params": params} | ({"sessionId": session} if session else {})
        data = json.dumps(request).encode() + b"\0"
        while data:
            data = data[os.write(self.to, data):]
        while (answer := self.message()).get("id") != self.id:
            pass
        if "error" in answer or "exceptionDetails" in answer.get("result", {}):
            raise RuntimeError(f"{method}: {answer}")
        return answer["result"]

    def shoot(self, address):
        """A 1200 × 630 JPEG of the cover, once its fonts and images are in."""
        target = self.call("Target.createTarget", url="about:blank")["targetId"]
        session = self.call("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]
        self.call("Emulation.setDeviceMetricsOverride", session, width=1200, height=630, deviceScaleFactor=1, mobile=False)
        self.call("Page.navigate", session, url=address)
        wait = """new Promise((done, fail) => { const look = () =>
            window.ready ? window.ready.then(() => done(true), fail) : setTimeout(look, 20); look(); })"""
        self.call("Runtime.evaluate", session, expression=wait, awaitPromise=True)
        shot = self.call("Page.captureScreenshot", session, format="jpeg", quality=85)["data"]
        self.call("Target.closeTarget", targetId=target)
        return base64.b64decode(shot)


def tag(here, page, text):
    """The page with its og:image and the image's description."""
    text = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m[1] + url(here), text)
    return re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1] + html.escape(alt(page["h1"])), text)


def main(only):
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    for path in chrome.pages():
        text = path.read_text()
        found = cover(path, text)
        if found and (not only or any(word in found[0] for word in only)):
            jobs.append((path, text, *found))
    with Browser() as browser:
        for path, text, here, page in jobs:
            address = f"{(ROOT / 'scripts/og.html').as_uri()}#{quote(json.dumps(page, ensure_ascii=False))}"
            (OUT / name(here)).write_bytes(browser.shoot(address))
            print(f"assets/og/{name(here)}")
            new = tag(here, page, text)
            if new != text:
                path.write_text(new)


if __name__ == "__main__":
    main(sys.argv[1:])
