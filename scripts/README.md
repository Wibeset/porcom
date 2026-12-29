# Travailler sur le site de Porcom

Du HTML statique, une feuille de style et un petit script, publiés par GitHub Pages. Le design, en mode sombre
seulement, porte sur le web le langage « Encre » de l’app (`../porcom-ios`, `Encre.swift`, `PosterGlow.swift`,
`PorcomHalo`), mis en page comme le nouveau Reliure (`../reliure`) avec le pied de page en colonnes d’Arpente
(`../arpente`) : titres en Headland One (hébergée dans `assets/fonts/`), texte en Helvetica, une couleur par
fonction (celles de l’app), icônes bicolores, filets pointillés, gros bouton blanc.

Chaque page s’ouvre sur une barre transparente (logo, sections de l’accueil, langues, « Get the app ») qui se
givre au défilement, sur la lueur d’une affiche (bleu nuit, rouge Porcom, ambre), et finit par le pied de page en
colonnes. Les deux sont écrits par `scripts/chrome.py`. L’accueil, dans les trois langues : le titre sur la lueur,
les sept écrans à côté d’un iPhone collant dont l’écran et le halo suivent l’étape lue, deux titres comme les
cartes de l’app (sans affiches de studio : leur lueur en tient lieu) avec les quatre verdicts, les fonctions,
quatre sagas en tuiles de statistiques, guides et comparatifs, la FAQ ouverte, les autres apps et un dernier
appel.

## Pages

| English | Français | Español |
| --- | --- | --- |
| `/` | `/fr/` | `/es/` |
| `/support/` | `/fr/assistance/` | `/es/soporte/` |
| `/privacy/` | `/fr/confidentialite/` | `/es/privacidad/` |
| `/tv-show-tracker/` | `/fr/suivi-de-series/` | `/es/seguimiento-de-series/` |
| `/movie-diary/` | `/fr/journal-de-films/` | `/es/diario-de-peliculas/` |
| `/watchlist-app/` | `/fr/liste-a-voir/` | `/es/lista-para-ver/` |
| `/year-in-review/` | `/fr/bilan-annuel/` | `/es/resumen-anual/` |
| `/where-to-watch/` | `/fr/ou-regarder/` | `/es/donde-ver/` |
| `/tv-time-alternative/` | `/fr/alternative-tv-time/` | `/es/alternativa-tv-time/` |
| `/letterboxd-alternative/` | `/fr/alternative-letterboxd/` | `/es/alternativa-letterboxd/` |
| `/trakt-alternative/` | `/fr/alternative-trakt/` | `/es/alternativa-trakt/` |
| `/serializd-alternative/` | `/fr/alternative-serializd/` | `/es/alternativa-serializd/` |
| `/simkl-alternative/` | `/fr/alternative-simkl/` | `/es/alternativa-simkl/` |
| `/justwatch-alternative/` | `/fr/alternative-justwatch/` | `/es/alternativa-justwatch/` |
| `/imdb-alternative/` | `/fr/alternative-imdb/` | `/es/alternativa-imdb/` |
| `/betaseries-alternative/` | `/fr/alternative-betaseries/` | `/es/alternativa-betaseries/` |
| `/sequel-alternative/` | `/fr/alternative-sequel/` | `/es/alternativa-sequel/` |
| `/sofa-time-alternative/` | `/fr/alternative-sofa-time/` | `/es/alternativa-sofa-time/` |
| `/whats-new/` | `/fr/nouveautes/` | `/es/novedades/` |
| `/watch-order/` (+ `marvel/`, `star-wars/`, `harry-potter/`, `james-bond/`, `fast-and-furious/`, `mission-impossible/`, `lord-of-the-rings/`, `jurassic-park/`, `alien/`, `john-wick/`, `pirates-of-the-caribbean/`, `hunger-games/`) | `/fr/films-dans-l-ordre/` (mêmes fiches) | `/es/peliculas-en-orden/` (mêmes fiches) |

Les guides (suivi de séries, journal de films, liste à voir, bilan, où regarder) suivent la mise en page de
l’accueil, téléphone à droite ; les pages « alternative à… » et les nouveautés sont en une colonne. Les
tableaux comparatifs datent de novembre 2026 : revérifier les faits des concurrents (prix, pubs, compte)
avant de changer la date « Dernière mise à jour ». L’accueil les liste tous dans la section « Guides ».

L’espagnol (`/es/`) ne traduit que le site : l’app est en anglais et en français. Les pages espagnoles le
disent, montrent les captures anglaises et gardent les libellés de l’app en anglais (Continue, To watch,
Profile › Data…). Espagnol neutre, tutoyé. L’anglais est la langue par défaut (`x-default`). Chaque page déclare son équivalent (`hreflang`) et
le lien de langue mène à la même page dans l’autre langue. Les liens sont relatifs
(`../assets/…`), donc les pages s’ouvrent aussi bien depuis le disque que servies d’un sous-dossier ;
seule `404.html` garde des liens depuis la racine, puisque GitHub Pages la sert à n’importe quelle adresse. Le français est tutoyé, comme
l’app, avec des espaces insécables avant `? ! : ;` et dans les « guillemets ».

## Au quotidien

- **Barre et pied de page** : `python3 scripts/chrome.py` les remet sur toutes les pages, dans leur langue (lue
  dans `<html lang>`, les autres langues dans les `hreflang`). À relancer après avoir ajouté une page ou changé
  leurs liens, qui sont dans le script ; il remplace ce qu’il a écrit. Il pose aussi, à droite des pages de
  recherche (films dans l’ordre et alternatives), une carte qui fait la pub de l’app (`.ad`) ; les pages qui parlent
  de l’app elle-même gardent le téléphone (`.preview`).
- **Sagas dans l’ordre** : `python3 scripts/make-sagas.py` écrit le hub et les douze fiches dans les trois
  langues, avec la barre et le pied de page (`chrome.py`), et les ajoute à `sitemap.xml` et à `llms.txt`. Les films (année, durée TMDB en version cinéma, titres québécois et espagnols) sont dans
  `scripts/sagas/films.py`, le texte dans `scripts/sagas/{en,fr,es}.py`. Les titres sont québécois en français
  et d’Espagne en espagnol, avec le titre original entre parenthèses. À chaque nouveau film d’une saga (prochain :
  Avengers: Doomsday, le 18 décembre 2026), l’ajouter à `films.py`, revoir le texte qui cite le dernier film,
  changer `TODAY` et la date « Dernière mise à jour », puis relancer.
- **Images de partage** : `python3 scripts/og.py` donne à chaque guide, comparatif, saga et page de nouveautés sa
  propre image Open Graph (`assets/og/<page>.jpg`, dessinée par `scripts/og.html`) et la déclare dans la page. Les mots
  viennent de la page (titre, description, classement, films) : à relancer après avoir ajouté une page ou changé son
  titre, et après `make-sagas.py`. `python3 scripts/og.py marvel trakt` n’en refait qu’une partie. Une nouvelle saga, un
  nouveau comparatif ou guide a besoin de sa couleur dans `og.py`. L’accueil, l’assistance et la confidentialité gardent
  l’image générale (`scripts/build-og.sh`).
- **Styles** : modifier `assets/style.css`, puis `scripts/build-css.sh` pour produire `style.min.css`,
  que les pages chargent. La barre et le pied de page montrent l’icône de l’app (`assets/icon.png`) ; le fil
  d’Ariane et les héros des guides gardent l’avatar du blogue détouré (`assets/logo-blog.png`) ; les favicons
  restent l’icône de l’app.
- **Script** : `assets/main.js` change l’écran du téléphone selon la section lue (l’étape, sur l’accueil, qui
  s’allume dans sa couleur et teinte le halo) et ajoute les points de navigation ; il givre la barre au
  défilement. Sans JavaScript, le premier écran reste affiché.
- **Captures de l’app** : `scripts/capture-screens.sh fr` (puis `en`) compile l’app, la lance dans
  le simulateur avec les données de démo du blogue et capture les sept écrans du téléphone, en sombre,
  en AVIF et WebP. `SCREENS="home:"` n’en refait qu’une partie ; `APPEARANCES="light dark"` capture aussi le clair.
- **Prévisualiser** : ouvrir `index.html`, ou `python3 -m http.server` à la racine puis http://localhost:8000.
- **Publier** : un push sur `main` déploie avec `.github/workflows/pages.yml`.

## Lancement

- **App Store** : les liens pointent vers https://apps.apple.com/app/id6825954523 (en-tête, titre, appel à
  l’action, pied de page, `apple-itunes-app`, `installUrl` du JSON-LD). Le QR code y mène aussi ; pour le
  régénérer : `npx qrcode -t svg -d '#f2f2f3' -l '#0000' -m 0 -o assets/qr.svg <lien>`.
- **Captures** : sans jeton TMDB, les affiches sont des affiches de remplacement et l’écran d’ajout
  dit que la recherche est indisponible. Avec un jeton dans `Config/Secrets.xcconfig`, relancer les captures.

