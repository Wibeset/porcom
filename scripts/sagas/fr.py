"""Texte français (Québec, tutoiement) des pages de sagas. Les espaces insécables sont ajoutées par make-sagas.py."""

HUB_SLUG = "films-dans-l-ordre"

UI = {
    "skip": "Aller au contenu",
    "crumb_label": "Fil d’Ariane",
    "hub_name": "Films dans l’ordre",
    "updated": "Dernière mise à jour : 12 décembre 2026",
    "store": "Télécharger sur l’App Store",
    "release": "Dans l’ordre de sortie",
    "chrono": "Dans l’ordre de l’histoire",
    "eras": "Par interprète de James Bond",
    "start": "Par où commencer",
    "track": "Suis la saga dans Porcom",
    "track_p": ("Ajoute chaque film à ta <a href=\"{up}watchlist-app/\">liste à voir</a> dans Porcom, puis touche "
                "« Je l’ai vu » après chacun : la date, ton verdict (👎 Bof, 👍 Aimé, ❤️ Adoré ! ou 🔥 Dévoré !) et tes notes "
                "vont dans ton <a href=\"{up}movie-diary/\">journal de films</a>. Les films d’une saga s’empilent dans ta "
                "bibliothèque, et les {total} passées sur {name} comptent dans tes heures d’écran et ton "
                "<a href=\"{up}year-in-review/\">bilan de l’année</a>. Gratuit, sans compte et sans pub."),
    "faq": "Questions fréquentes",
    "q_count": "{name} : combien y a-t-il de films ?",
    "a_count": "La saga compte {n} films, sortis de {first} à {last}. {count_note}",
    "q_time": "{name} : combien de temps faut-il pour voir tous les films ?",
    "a_time": "{total} pour les {n} films, dans leur version cinéma{days}, ou {n} soirées à raison d’un film par soir.",
    "days_clause": " : environ {d} sans pause",
    "facts": "En bref",
    "f_movies": "Films",
    "f_total": "Durée totale",
    "f_years": "Sortie",
    "f_start": "Commencer par",
    "note": ("Années de sortie et durées (version cinéma) de <a href=\"https://www.themoviedb.org/\" rel=\"noopener\">TMDB</a> ; "
             "la liste des films suit <a href=\"{source}\" rel=\"noopener\">Wikipédia</a> (en anglais). Titres québécois, "
             "titre original entre parenthèses. Porcom n’est affilié à aucun studio ; les titres sont des marques de leurs "
             "propriétaires."),
    "more": "D’autres sagas dans l’ordre",
    "hub_link": "Toutes les sagas dans l’ordre",
    "title": "{name} : les films dans l’ordre (sortie et histoire) — Porcom",
    "title_short": "{name} : les films dans l’ordre — Porcom",
    "description": "Les {n} films {name} dans l’ordre de sortie et dans l’ordre de l’histoire, avec leur durée ({total} en tout) et par où commencer.",
    "description_flat": "Les {n} films {name} dans l’ordre, avec l’année et la durée de chacun ({total} en tout) et le meilleur pour commencer.",
    "h1": "{name} : les films dans l’ordre",
    "min": "{h} h {m:02d}",
    "min_only": "{m} min",
    "days": "{d} jours",
    "day": "{d} jour",
    "hub_title": "Sagas de films dans l’ordre : Marvel, Star Wars… — Porcom",
    "hub_description": "Douze sagas de films dans l’ordre, de Marvel à Star Wars et James Bond : ordre de sortie, ordre de l’histoire, durées et par où commencer.",
    "hub_h1": "Les sagas de films dans l’ordre",
    "hub_lede": ("Ordre de sortie ou ordre de l’histoire ? Pour chaque saga, la liste complète des films dans les deux ordres, "
                 "la durée totale et le film par lequel commencer. Ensuite, suis où tu en es dans Porcom, un film à la fois."),
    "hub_th_saga": "Saga",
    "hub_th_movies": "Films",
    "hub_th_time": "Durée totale",
    "hub_th_years": "Années",
    "hub_how": "Comment ces listes sont faites",
    "hub_how_p": ("Chaque liste compte les films sortis en salle, ou directement en streaming pour quelques-uns, jusqu’au "
                  "12 décembre 2026, sans les séries. Les durées sont celles des versions cinéma, selon TMDB ; les versions "
                  "longues durent plus longtemps. L’ordre de l’histoire suit l’époque où se passe chaque film, et quand les "
                  "fans ne s’entendent pas, la page le dit."),
    "hub_track_p": ("Porcom tient le journal de chaque film que tu regardes, avec la date et ton verdict, et empile les films "
                    "d’une saga dans ta bibliothèque. Ajoute une saga entière à ta <a href=\"{up}watchlist-app/\">liste à voir</a>, "
                    "coche chaque film dans ton <a href=\"{up}movie-diary/\">journal de films</a> et regarde tes heures d’écran "
                    "s’additionner jusqu’à ton <a href=\"{up}year-in-review/\">bilan de l’année</a>. Gratuit, sans compte et sans pub."),
    "hub_list_name": "Les sagas de films dans l’ordre",
    "list_release_name": "{name} : les films dans l’ordre de sortie",
    "og_alt": "Porcom — Un petit journal pour tout ce que tu regardes",
    "footer_label": "Pied de page",
    "guides_label": "Guides",
    "love": "amour",
    "made": 'Fait avec {heart} par <a href="https://wibeset.ca">Wibeset</a>. Développé au Canada.',
}

SAGAS = {
    "marvel": {
        "name": "Marvel",
        "long": "Univers cinématographique Marvel",
        "lede": ("L’univers cinématographique Marvel compte {n} films, d’Iron Man en 2008 à Spider-Man : Un jour nouveau "
                 "en 2026, soit {total} de superhéros. Les voici dans l’ordre de sortie, celui dans lequel l’histoire a été "
                 "construite, et dans l’ordre de l’histoire, de la Seconde Guerre mondiale à aujourd’hui."),
        "chrono_note": ("Capitaine America : Le premier vengeur commence dans les années 1940 et Capitaine Marvel dans les années "
                        "1990 : les deux passent donc avant Iron Man. Après Phase finale, la chronologie est plus floue ; cet "
                        "ordre suit celui de Disney+. Les Quatre Fantastiques : Premiers pas se passe dans un autre univers, "
                        "alors il vient en dernier."),
        "start": ["Commence par Iron Man et suis l’ordre de sortie. Les scènes après le générique, les apparitions surprises "
                  "et les grandes réunions ont été pensées pour être découvertes dans cet ordre, et Le premier vengeur et "
                  "Capitaine Marvel passent mieux quand tu connais déjà les personnages.",
                  "Pressé ? Iron Man, Le soldat de l’hiver, Les gardiens de la galaxie, La guerre de l’infini et Phase finale "
                  "racontent l’essentiel des onze premières années en environ douze heures."],
        "count_note": ("Ce compte exclut les séries Disney+ et les films Spider-Man de Sony hors du MCU. Avengers : Docteur Doom "
                       "sort le 18 décembre 2026 et sera ajouté à ce moment."),
        "faq": [("Faut-il regarder les séries Disney+ ?",
                 "Non. Les films se tiennent seuls. Quelques séries ajoutent du contexte, comme WandaVision avant Docteur "
                 "Strange dans le multivers de la folie, mais chaque film rappelle ce qu’il faut savoir.")],
    },
    "star-wars": {
        "name": "Star Wars",
        "long": "Star Wars (La guerre des étoiles)",
        "lede": ("Star Wars compte {n} films en prises de vues réelles sortis en salle : les neuf épisodes de la saga Skywalker, "
                 "deux histoires qui se glissent entre eux, Rogue One et Solo, et Le Mandalorian et Grogu en 2026. Ça fait {total} dans une galaxie lointaine, "
                 "très lointaine, dans l’ordre de sortie et dans l’ordre de l’histoire."),
        "chrono_note": ("L’ordre de l’histoire commence par la prélogie (épisodes I à III), place Solo et Rogue One juste avant "
                        "l’épisode IV, puis suit les épisodes jusqu’au IX. Rogue One se termine quelques minutes avant le début "
                        "d’Un nouvel espoir, et Le Mandalorian et Grogu se passe entre Le retour du Jedi et Le réveil de la Force."),
        "start": ["Commence par l’épisode IV, Un nouvel espoir (1977), et suis l’ordre de sortie. La grande révélation de "
                  "L’Empire contre-attaque ne fonctionne que si tu n’as pas encore vu la prélogie.",
                  "Beaucoup de fans suivent l’« ordre machette » : IV, V, puis II et III comme un long retour en arrière, puis VI. "
                  "Il saute l’épisode I, que tu peux voir plus tard. Le Mandalorian et Grogu fait suite à la série "
                  "de Disney+ : regarde The Mandalorian avant."],
        "count_note": "Le film d’animation The Clone Wars (2008) et les séries, comme The Mandalorian et Andor, ne sont pas comptés ; le film Le Mandalorian et Grogu, oui.",
        "faq": [("Où se placent les séries, comme The Mandalorian et Andor ?",
                 "Andor vient juste avant Rogue One. The Mandalorian, Le livre de Boba Fett et Ahsoka se passent entre Le retour "
                 "du Jedi et Le réveil de la Force.")],
    },
    "harry-potter": {
        "name": "Harry Potter",
        "long": "Harry Potter et le monde des sorciers",
        "lede": ("Le monde des sorciers compte {n} films : les huit Harry Potter, de 2001 à 2011, et les trois Animaux fantastiques, "
                 "qui se passent avant. Ça fait {total} de magie, dans l’ordre de sortie et dans l’ordre de l’histoire."),
        "chrono_note": ("Les Animaux fantastiques se passent dans les années 1920 et 1930, des décennies avant l’arrivée de Harry à "
                        "Poudlard : ils viennent donc en premier dans l’ordre de l’histoire."),
        "start": ["Commence par Harry Potter à l’école des sorciers et regarde les huit Harry Potter dans l’ordre. Ils grandissent "
                  "avec leur public : les deux premiers sont des films familiaux, les quatre derniers sont plus sombres.",
                  "Garde Les animaux fantastiques pour après : ils sont pleins de noms et de lieux qui prennent tout leur sens "
                  "quand tu connais l’histoire de Harry."],
        "count_note": "Harry Potter, 20e anniversaire : Retour à Poudlard (2022) est une émission de retrouvailles, pas un film de la saga.",
        "faq": [("À l’école des sorciers ou La pierre philosophale ?",
                 "C’est le même film. Au Québec et en France, il est sorti sous le titre Harry Potter à l’école des sorciers ; "
                 "en anglais, c’est Philosopher’s Stone au Canada et Sorcerer’s Stone aux États-Unis.")],
    },
    "james-bond": {
        "name": "James Bond",
        "long": "James Bond 007",
        "lede": ("Il y a {n} films officiels de James Bond, produits par Eon de James Bond 007 contre Dr No en 1962 à Mourir peut "
                 "attendre en 2021, avec six acteurs dans le rôle de 007. Ça fait {total} de martinis et de poursuites, dans "
                 "l’ordre et par acteur."),
        "order_note": ("Bond n’a pas d’ordre de l’histoire : jusqu’en 2006, chaque film se tient à peu près seul. Les films avec "
                       "Daniel Craig repartent de zéro avec Casino Royale et racontent une seule histoire : regarde ces cinq-là "
                       "dans l’ordre."),
        "start": ["Tu découvres Bond ? Commence par Casino Royale (2006) : c’est le début de la carrière de Bond, et les cinq films "
                  "avec Daniel Craig forment une histoire complète qui se termine avec Mourir peut attendre.",
                  "Pour les classiques, choisis un film par acteur : Goldfinger pour Sean Connery, Au service secret de Sa "
                  "Majesté pour George Lazenby, L’espion qui m’aimait pour Roger Moore, Tuer n’est pas jouer pour Timothy Dalton "
                  "et GoldenEye pour Pierce Brosnan."],
        "count_note": "Casino Royale (1967) et Jamais plus jamais (1983) ont été produits hors d’Eon et ne sont pas comptés.",
        "faq": [("Faut-il regarder les James Bond dans l’ordre ?",
                 "Seulement les films avec Daniel Craig, de Casino Royale à Mourir peut attendre, qui racontent une seule histoire. "
                 "Avant eux, chaque film se tient seul, avec quelques personnages qui reviennent, comme M, Q et Moneypenny.")],
    },
    "fast-and-furious": {
        "name": "Fast & Furious",
        "long": "Fast & Furious (Rapides et dangereux)",
        "lede": ("La saga Fast & Furious, Rapides et dangereux au Québec, compte {n} films, des courses de rue à Los Angeles en 2001 "
                 "à Rapides X en 2023, en comptant le film dérivé Hobbs et Shaw. Ça fait {total} de famille et de "
                 "nitro, dans l’ordre de sortie et dans l’ordre de l’histoire."),
        "chrono_note": ("Le seul piège, c’est Tokyo Drift : il est sorti en troisième, mais il se passe après Rapides et dangereux 6, "
                        "qui explique le sort de Han. Dans l’ordre de l’histoire, il passe en sixième place."),
        "start": ["Commence par Rapides et dangereux (2001). Les quatre premiers parlent d’autos et de courses de rue ; à partir "
                  "du cinquième, la saga devient une série de films de casse et d’action autour de la « famille » de Dom.",
                  "Si tu veux seulement l’époque des grosses cascades, commence par Rapides et dangereux 5 : il rappelle ce "
                  "qu’il faut savoir. Regarde Tokyo Drift juste après Rapides et dangereux 6."],
        "count_note": "Hobbs et Shaw est un film dérivé ; il est compté ici parce qu’il se passe entre Le destin des dangereux et Rapides et dangereux 9.",
        "faq": [("Faut-il regarder Hobbs et Shaw ?",
                 "Non. Hobbs et Shaw est une histoire parallèle avec Dwayne Johnson et Jason Statham ; l’histoire principale "
                 "continue dans Rapides et dangereux 9 sans lui.")],
    },
    "mission-impossible": {
        "name": "Mission Impossible",
        "long": "Mission Impossible",
        "lede": ("La saga Mission Impossible compte {n} films avec Tom Cruise dans le rôle d’Ethan Hunt, de 1996 à Bilan final "
                 "en 2025. Ça fait {total} de masques, de cascades et de mèches allumées, dans l’ordre."),
        "order_note": ("L’histoire suit l’ordre de sortie. Les trois premiers se tiennent seuls ; à partir de Protocole Fantôme, "
                       "l’équipe et les méchants reviennent d’un film à l’autre, et les deux derniers forment une seule "
                       "histoire en deux parties."),
        "start": ["Commence par Mission Impossible (1996), réalisé par Brian De Palma, et suis l’ordre. Si tu manques de temps, "
                  "tu peux sauter le deuxième : Mission Impossible 3 pose l’histoire d’Ethan pour le reste de la saga.",
                  "La nation Rogue et Répercussions forment une paire, avec le même méchant : regarde-les l’un après l’autre."],
        "count_note": "Les séries télé des années 1960 et 1980 ne sont pas comptées.",
        "faq": [("Bilan final est-il le dernier Mission Impossible ?",
                 "Il a été présenté comme la fin de l’histoire d’Ethan Hunt, et aucun nouveau film n’était annoncé en décembre 2026.")],
    },
    "lord-of-the-rings": {
        "name": "Le seigneur des anneaux",
        "long": "Le seigneur des anneaux et Le Hobbit",
        "lede": ("La Terre du Milieu compte {n} films : la trilogie du Seigneur des anneaux, la trilogie du Hobbit et le film "
                 "d’animation La guerre des Rohirrim. Ça fait {total} en version cinéma, et bien plus en version longue."),
        "chrono_note": ("La guerre des Rohirrim se passe environ 180 ans avant Le Hobbit, et Le Hobbit environ 60 ans avant La "
                        "communauté de l’anneau : l’ordre de l’histoire est donc à l’inverse de l’ordre de sortie."),
        "start": ["Commence par La communauté de l’anneau et regarde d’abord la trilogie du Seigneur des anneaux. C’est le cœur de "
                  "la saga, et Le Hobbit a été tourné comme une préquelle pleine de clins d’œil à celle-ci.",
                  "Les versions longues ajoutent près de trois heures à la trilogie : 228, 235 et 263 minutes. Elles valent le coup "
                  "pour un deuxième visionnement."],
        "count_note": "La série Les anneaux de pouvoir et les films d’animation des années 1970 et 1980 ne sont pas comptés.",
        "faq": [("Faut-il regarder les versions longues ?",
                 "Pour un premier visionnement, les versions cinéma suffisent. Les versions longues ajoutent des scènes que les "
                 "fans adorent, mais elles font passer la trilogie de 9 h 18 à un peu plus de 12 heures.")],
    },
    "jurassic-park": {
        "name": "Jurassic Park",
        "long": "Le parc jurassique et Monde jurassique",
        "lede": ("La saga jurassique compte {n} films : la trilogie du Parc jurassique, de 1993 à 2001, et les quatre Monde "
                 "jurassique, jusqu’à La renaissance en 2025. Ça fait {total} de dinosaures, dans l’ordre."),
        "order_note": ("L’histoire suit l’ordre de sortie. Monde jurassique se passe 22 ans après le premier film, sur la même île, "
                       "et La renaissance vient après La domination, dans un monde où les dinosaures disparaissent."),
        "start": ["Commence par Le parc jurassique (1993), l’original de Steven Spielberg. Monde jurassique peut se voir sans les "
                  "deux suites, et les Monde jurassique s’enchaînent de près.",
                  "La renaissance commence une nouvelle histoire avec de nouveaux personnages : tu peux le voir seul."],
        "count_note": "Les séries d’animation La colo du Crétacé et La théorie du chaos ne sont pas comptées.",
        "faq": [("Peut-on voir Monde jurassique sans Le parc jurassique ?",
                 "Oui. Monde jurassique rappelle ce qu’il faut savoir, mais il est plein de clins d’œil au film de 1993 : "
                 "commence par celui-là si tu peux.")],
    },
    "alien": {
        "name": "Alien",
        "long": "Alien",
        "lede": ("La saga Alien compte {n} films, de l’Alien de Ridley Scott en 1979 à Alien : Romulus en 2024, en comptant les "
                 "préquelles Prometheus et Covenant. Ça fait {total} dans l’espace, dans l’ordre de sortie et dans l’ordre de "
                 "l’histoire."),
        "chrono_note": ("Prometheus (2093) et Covenant (2104) se passent avant Alien (2122). Romulus se situe entre Alien et Aliens."),
        "start": ["Commence par Alien (1979), puis Aliens (1986) : deux classiques, l’un d’horreur, l’autre d’action. Romulus "
                  "se regarde bien ensuite, puisqu’il se passe entre les deux.",
                  "Garde Prometheus et Covenant pour après les originaux : ils répondent à des questions que tu ne te poseras "
                  "qu’après avoir rencontré la créature."],
        "count_note": "Les deux Alien vs. Predator et la série Alien: Earth ne sont pas comptés.",
        "faq": [("Les Alien vs. Predator font-ils partie de la saga ?",
                 "Pas officiellement. Ce sont des croisements avec les films Predator, et les Alien suivants n’en tiennent pas compte.")],
    },
    "john-wick": {
        "name": "John Wick",
        "long": "John Wick",
        "lede": ("La saga John Wick compte {n} films : les quatre chapitres avec Keanu Reeves, de 2014 à 2023, et le film dérivé "
                 "Ballerine en 2025. Ça fait {total} d’action, dans l’ordre de sortie et dans l’ordre de l’histoire."),
        "chrono_note": ("Ballerine se passe pendant et juste après le chapitre 3 – Parabellum : dans l’ordre de l’histoire, il vient "
                        "donc avant le chapitre 4."),
        "start": ["Commence par John Wick (2014) et regarde les quatre chapitres dans l’ordre : chacun reprend exactement là où "
                  "le précédent s’arrête.",
                  "Ballerine peut attendre après le chapitre 4 : il suit une nouvelle héroïne, et John Wick n’y fait qu’une "
                  "courte apparition."],
        "count_note": "La série préquelle The Continental (2023) n’est pas comptée.",
        "faq": [("Ballerine est-il un film John Wick ?",
                 "C’est un film dérivé du même univers, avec les mêmes hôtels Continental et une courte apparition de Keanu "
                 "Reeves. Ana de Armas tient le rôle principal.")],
    },
    "pirates-of-the-caribbean": {
        "name": "Pirates des Caraïbes",
        "long": "Pirates des Caraïbes",
        "lede": ("Pirates des Caraïbes compte {n} films avec Johnny Depp dans le rôle du capitaine Jack Sparrow, de La malédiction "
                 "de la Perle noire en 2003 à Les morts ne racontent pas d’histoires en 2017. Ça fait {total} en mer, dans l’ordre."),
        "order_note": ("L’histoire suit l’ordre de sortie. Les trois premiers forment une trilogie ; La fontaine de Jouvence "
                       "commence une nouvelle aventure, et Les morts ne racontent pas d’histoires ramène des personnages de la trilogie."),
        "start": ["Commence par La malédiction de la Perle noire, qui se tient seul. Le coffre du mort et Jusqu’au bout du monde "
                  "ont été tournés ensemble et racontent une seule histoire : regarde-les rapprochés.",
                  "La fontaine de Jouvence peut se voir seul, mais reste d’abord jusqu’à la fin du générique de Jusqu’au bout du monde."],
        "count_note": "",
        "faq": [("Faut-il rester après le générique ?",
                 "Oui, pour chaque film. Jusqu’au bout du monde et Les morts ne racontent pas d’histoires, surtout, ont des scènes après le "
                 "générique qui comptent pour la suite.")],
    },
    "hunger-games": {
        "name": "Hunger Games",
        "long": "Hunger Games",
        "lede": ("Hunger Games compte {n} films : les quatre avec Jennifer Lawrence dans le rôle de Katniss, de 2012 à 2015, et deux "
                 "préquelles, La ballade du serpent et de l’oiseau chanteur en 2023 et Lever de soleil sur la moisson en 2026. Ça fait {total} à Panem, dans l’ordre de "
                 "sortie et dans l’ordre de l’histoire."),
        "chrono_note": ("La ballade du serpent et de l’oiseau chanteur se passe aux 10es Hunger Games, 64 ans avant que Katniss se "
                        "porte volontaire, et Lever de soleil sur la moisson aux 50es, ceux qu’a gagnés Haymitch. Les deux viennent "
                        "en premier dans l’ordre de l’histoire."),
        "start": ["Commence par Hunger Games : Le film (2012) et regarde les quatre films de Katniss dans l’ordre : "
                  "La révolte est une seule histoire en deux parties.",
                  "Garde les deux préquelles pour après : La ballade du serpent et de l’oiseau chanteur raconte la jeunesse du "
                  "président Snow, et Lever de soleil sur la moisson les Jeux de Haymitch. Elles frappent plus fort quand tu sais "
                  "déjà ce qu’ils deviennent."],
        "count_note": "",
        "faq": [],
    },
}
