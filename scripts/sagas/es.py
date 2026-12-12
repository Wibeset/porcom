"""Texto en español (España, tuteo) de las páginas de sagas."""

HUB_SLUG = "peliculas-en-orden"

UI = {
    "skip": "Ir al contenido",
    "crumb_label": "Ruta de navegación",
    "hub_name": "Películas en orden",
    "updated": "Última actualización: 12 de diciembre de 2026",
    "store": "Descargar en el App Store",
    "app_lang": "App en inglés y francés",
    "release": "Por orden de estreno",
    "chrono": "Por orden cronológico",
    "eras": "Por actor de James Bond",
    "start": "Por dónde empezar",
    "track": "Sigue la saga en Porcom",
    "track_p": ("Añade cada película a tu <a href=\"{up}watchlist-app/\">lista para ver</a> en Porcom y toca «I watched it» "
                "después de cada una: la fecha, tu veredicto (👎 Meh, 👍 Liked, ❤️ Loved it! o 🔥 Devoured!) y tus notas "
                "van a tu <a href=\"{up}movie-diary/\">diario de películas</a>. Las películas de una saga se apilan en tu "
                "biblioteca, y las {total} que pasas con {name} cuentan para tus horas de pantalla y tu "
                "<a href=\"{up}year-in-review/\">resumen del año</a>. Gratis, sin cuenta y sin anuncios."),
    "faq": "Preguntas frecuentes",
    "q_count": "{name}: ¿cuántas películas hay?",
    "a_count": "La saga tiene {n} películas, estrenadas de {first} a {last}. {count_note}",
    "q_time": "{name}: ¿cuánto se tarda en ver todas las películas?",
    "a_time": "{total} para las {n} películas, en su versión de cine{days}, o {n} noches a película por noche.",
    "days_clause": ": unos {d} seguidos",
    "facts": "En resumen",
    "f_movies": "Películas",
    "f_total": "Duración total",
    "f_years": "Estreno",
    "f_start": "Empieza por",
    "note": ("Años de estreno y duraciones (versión de cine) de <a href=\"https://www.themoviedb.org/\" rel=\"noopener\">TMDB</a>; "
             "la lista de películas sigue <a href=\"{source}\" rel=\"noopener\">Wikipedia</a> (en inglés). Títulos de España, "
             "con el título original entre paréntesis. Porcom no está afiliado a ningún estudio; los títulos son marcas de sus "
             "propietarios."),
    "more": "Más sagas en orden",
    "hub_link": "Todas las sagas en orden",
    "title": "{name}: las películas en orden (estreno y cronología) — Porcom",
    "title_short": "{name}: las películas en orden — Porcom",
    "description": "Las {n} películas de {name} por orden de estreno y en orden cronológico, con su duración ({total} en total) y por dónde empezar.",
    "description_flat": "Las {n} películas de {name} en orden, con el año y la duración de cada una ({total} en total) y la mejor para empezar.",
    "h1": "{name}: las películas en orden",
    "min": "{h} h {m:02d} min",
    "min_only": "{m} min",
    "days": "{d} días",
    "day": "{d} día",
    "hub_title": "Sagas de películas en orden: Marvel, Star Wars… — Porcom",
    "hub_description": "Doce sagas de películas en orden, de Marvel a Star Wars y James Bond: orden de estreno, orden cronológico, duraciones y por dónde empezar.",
    "hub_h1": "Las sagas de películas en orden",
    "hub_lede": ("¿Orden de estreno u orden cronológico? Para cada saga, la lista completa de películas en los dos órdenes, "
                 "la duración total y la película por la que empezar. Después, sigue por dónde vas en Porcom, película a película."),
    "hub_th_saga": "Saga",
    "hub_th_movies": "Películas",
    "hub_th_time": "Duración total",
    "hub_th_years": "Años",
    "hub_how": "Cómo se hacen estas listas",
    "hub_how_p": ("Cada lista cuenta las películas estrenadas en cines, o directamente en streaming en algún caso, hasta el "
                  "12 de diciembre de 2026, sin las series. Las duraciones son las de la versión de cine según TMDB; las "
                  "versiones extendidas duran más. El orden cronológico sigue la época en la que transcurre cada película, y "
                  "cuando los fans no se ponen de acuerdo, la página lo dice."),
    "hub_track_p": ("Porcom lleva el diario de cada película que ves, con la fecha y tu veredicto, y apila las películas de una "
                    "saga en tu biblioteca. Añade una saga entera a tu <a href=\"{up}watchlist-app/\">lista para ver</a>, marca "
                    "cada película en tu <a href=\"{up}movie-diary/\">diario de películas</a> y mira cómo tus horas de pantalla "
                    "se suman en tu <a href=\"{up}year-in-review/\">resumen del año</a>. Gratis, sin cuenta y sin anuncios."),
    "hub_list_name": "Las sagas de películas en orden",
    "list_release_name": "{name}: las películas por orden de estreno",
    "og_alt": "Porcom — Un pequeño diario para todo lo que ves",
    "footer_label": "Pie de página",
    "guides_label": "Guías",
    "love": "amor",
    "made": 'Hecho con {heart} por <a href="https://wibeset.ca">Wibeset</a>. Desarrollado en Canadá.',
}

SAGAS = {
    "marvel": {
        "name": "Marvel",
        "long": "Universo cinematográfico de Marvel",
        "lede": ("El universo cinematográfico de Marvel tiene {n} películas, de Iron Man en 2008 a Spider-Man: Brand New Day en "
                 "2026: {total} de superhéroes. Aquí están por orden de estreno, el orden en que se construyó la historia, y en "
                 "orden cronológico, de la Segunda Guerra Mundial a hoy."),
        "chrono_note": ("Capitán América: El primer vengador empieza en los años cuarenta y Capitana Marvel en los noventa, así que "
                        "las dos van antes de Iron Man. Después de Endgame, la cronología es más flexible: este orden sigue el de "
                        "Disney+. Los 4 Fantásticos: Primeros pasos transcurre en otro universo, así que va al final."),
        "start": ["Empieza por Iron Man y sigue el orden de estreno. Las escenas poscréditos, los cameos y los grandes encuentros "
                  "se pensaron para descubrirse en ese orden, y El primer vengador y Capitana Marvel funcionan mejor cuando ya "
                  "conoces a los personajes.",
                  "¿Poco tiempo? Iron Man, El soldado de invierno, Guardianes de la galaxia, Infinity War y Endgame cuentan lo "
                  "esencial de los primeros once años en unas doce horas."],
        "count_note": ("Este recuento deja fuera las series de Disney+ y las películas de Spider-Man de Sony fuera del UCM. "
                       "Vengadores: Doomsday se estrena el 18 de diciembre de 2026 y se añadirá entonces."),
        "faq": [("¿Hay que ver las series de Disney+?",
                 "No. Las películas se sostienen solas. Algunas series añaden contexto, como WandaVision antes de Doctor Strange "
                 "en el multiverso de la locura, pero cada película recuerda lo que necesitas saber.")],
    },
    "star-wars": {
        "name": "Star Wars",
        "long": "Star Wars (La guerra de las galaxias)",
        "lede": ("Star Wars tiene {n} películas de imagen real estrenadas en cines: los nueve episodios de la saga Skywalker, dos "
                 "historias situadas entre ellos, Rogue One y Han Solo, y The Mandalorian and Grogu en 2026. Son {total} en una "
                 "galaxia muy, muy lejana, por orden de estreno y en orden cronológico."),
        "chrono_note": ("El orden cronológico empieza por las precuelas (episodios I a III), coloca Han Solo y Rogue One justo antes "
                        "del episodio IV y sigue los episodios hasta el IX. Rogue One termina minutos antes de que empiece Una "
                        "nueva esperanza, y The Mandalorian and Grogu transcurre entre El retorno del Jedi y El despertar de la Fuerza."),
        "start": ["Empieza por el episodio IV, Una nueva esperanza (1977), y sigue el orden de estreno. La gran revelación de El "
                  "Imperio contraataca solo funciona si aún no has visto las precuelas.",
                  "Muchos fans siguen el «orden machete»: IV, V, luego II y III como un largo flashback, y después VI. Se salta el "
                  "episodio I, que puedes ver más tarde. The Mandalorian and Grogu continúa la serie de Disney+: ve The "
                  "Mandalorian antes."],
        "count_note": ("La película de animación The Clone Wars (2008) y las series, como The Mandalorian y Andor, no se cuentan; "
                       "la película The Mandalorian and Grogu, sí."),
        "faq": [("¿Dónde encajan las series, como The Mandalorian y Andor?",
                 "Andor va justo antes de Rogue One. The Mandalorian, El libro de Boba Fett y Ahsoka transcurren entre El retorno "
                 "del Jedi y El despertar de la Fuerza.")],
    },
    "harry-potter": {
        "name": "Harry Potter",
        "long": "Harry Potter y el mundo mágico",
        "lede": ("El mundo mágico tiene {n} películas: las ocho de Harry Potter, de 2001 a 2011, y las tres de Animales fantásticos, "
                 "que transcurren antes. Son {total} de magia, por orden de estreno y en orden cronológico."),
        "chrono_note": ("Las películas de Animales fantásticos transcurren en los años veinte y treinta, décadas antes de que Harry "
                        "llegue a Hogwarts, así que van primero en orden cronológico."),
        "start": ["Empieza por Harry Potter y la piedra filosofal y ve las ocho películas de Harry Potter en orden. Crecen con su "
                  "público: las dos primeras son películas familiares, las cuatro últimas son más oscuras.",
                  "Deja Animales fantásticos para después: están llenas de nombres y lugares que cobran sentido cuando ya conoces "
                  "la historia de Harry."],
        "count_note": "Harry Potter: Regreso a Hogwarts (2022) es un especial de reencuentro, no una película de la saga.",
        "faq": [("¿Piedra filosofal o Sorcerer’s Stone?",
                 "Es la misma película. En inglés se estrenó como Philosopher’s Stone en Canadá y el Reino Unido, y como "
                 "Sorcerer’s Stone en Estados Unidos; en España es Harry Potter y la piedra filosofal.")],
    },
    "james-bond": {
        "name": "James Bond",
        "long": "James Bond 007",
        "lede": ("Hay {n} películas oficiales de James Bond, producidas por Eon de Agente 007 contra el Dr. No en 1962 a Sin tiempo "
                 "para morir en 2021, con seis actores en el papel de 007. Son {total} de martinis y persecuciones, en orden y "
                 "por actor."),
        "order_note": ("Bond no tiene un orden cronológico: hasta 2006, cada película se sostiene casi sola. Las películas de Daniel "
                       "Craig empiezan de cero con Casino Royale y cuentan una sola historia: ve esas cinco en orden."),
        "start": ["¿Nuevo en Bond? Empieza por Casino Royale (2006): es el comienzo de la carrera de Bond, y las cinco películas de "
                  "Daniel Craig forman una historia completa que termina con Sin tiempo para morir.",
                  "Para los clásicos, elige una película por actor: James Bond contra Goldfinger para Sean Connery, 007 al "
                  "servicio secreto de Su Majestad para George Lazenby, La espía que me amó para Roger Moore, Alta tensión para "
                  "Timothy Dalton y GoldenEye para Pierce Brosnan."],
        "count_note": "Casino Royale (1967) y Nunca digas nunca jamás (1983) se hicieron fuera de Eon y no se cuentan.",
        "faq": [("¿Hay que ver las películas de James Bond en orden?",
                 "Solo las de Daniel Craig, de Casino Royale a Sin tiempo para morir, que cuentan una sola historia. Antes, cada "
                 "película se sostiene sola, con algunos personajes que vuelven, como M, Q y Moneypenny.")],
    },
    "fast-and-furious": {
        "name": "Fast & Furious",
        "long": "Fast & Furious (A todo gas)",
        "lede": ("La saga Fast & Furious, A todo gas en España, tiene {n} películas, de las carreras callejeras de Los Ángeles en "
                 "2001 a Fast & Furious X en 2023, contando el spin-off Hobbs & Shaw. Son {total} de familia y nitro, por orden "
                 "de estreno y en orden cronológico."),
        "chrono_note": ("La única trampa es Tokyo Race: se estrenó en tercer lugar, pero transcurre después de Fast & Furious 6, que "
                        "explica lo que le pasa a Han. En orden cronológico, pasa al sexto puesto."),
        "start": ["Empieza por A todo gas (2001). Las cuatro primeras van de coches y carreras callejeras; desde Fast & Furious 5, "
                  "la saga se convierte en películas de atracos y acción alrededor de la «familia» de Dom.",
                  "Si solo quieres la época de la gran acción, empieza por Fast & Furious 5: recuerda lo que necesitas saber. Ve "
                  "Tokyo Race justo después de Fast & Furious 6."],
        "count_note": "Hobbs & Shaw es un spin-off; se cuenta aquí porque transcurre entre Fast & Furious 8 y Fast & Furious 9.",
        "faq": [("¿Hay que ver Hobbs & Shaw?",
                 "No. Hobbs & Shaw es una historia paralela con Dwayne Johnson y Jason Statham; la historia principal sigue en "
                 "Fast & Furious 9 sin ella.")],
    },
    "mission-impossible": {
        "name": "Misión: Imposible",
        "long": "Misión: Imposible",
        "lede": ("La saga Misión: Imposible tiene {n} películas con Tom Cruise como Ethan Hunt, de 1996 a Sentencia final en 2025. "
                 "Son {total} de máscaras, especialistas y mechas encendidas, en orden."),
        "order_note": ("La historia sigue el orden de estreno. Las tres primeras se sostienen solas; desde Protocolo fantasma, el "
                       "equipo y los villanos pasan de una película a otra, y las dos últimas forman una sola historia en dos partes."),
        "start": ["Empieza por Misión: Imposible (1996), de Brian De Palma, y sigue el orden. Si vas justo de tiempo, puedes saltarte "
                  "la segunda: Misión: Imposible III plantea la historia de Ethan para el resto de la saga.",
                  "Nación secreta y Fallout forman una pareja, con el mismo villano: velas seguidas."],
        "count_note": "Las series de televisión de los años sesenta y ochenta no se cuentan.",
        "faq": [("¿Es Sentencia final la última Misión: Imposible?",
                 "Se presentó como el final de la historia de Ethan Hunt, y en diciembre de 2026 no se había anunciado ninguna "
                 "película nueva.")],
    },
    "lord-of-the-rings": {
        "name": "El Señor de los Anillos",
        "long": "El Señor de los Anillos y El Hobbit",
        "lede": ("La Tierra Media tiene {n} películas: la trilogía de El Señor de los Anillos, la trilogía de El Hobbit y el anime La "
                 "guerra de los Rohirrim. Son {total} en su versión de cine, y muchas más en las versiones extendidas."),
        "chrono_note": ("La guerra de los Rohirrim transcurre unos 180 años antes de El Hobbit, y El Hobbit unos 60 años antes de La "
                        "Comunidad del Anillo, así que el orden cronológico es el inverso del de estreno."),
        "start": ["Empieza por La Comunidad del Anillo y ve primero la trilogía de El Señor de los Anillos. Es el corazón de la "
                  "saga, y El Hobbit se rodó como una precuela llena de guiños a ella.",
                  "Las versiones extendidas añaden casi tres horas a la trilogía: 228, 235 y 263 minutos. Merecen la pena para un "
                  "segundo visionado."],
        "count_note": "La serie Los Anillos de Poder y las películas de animación de los años setenta y ochenta no se cuentan.",
        "faq": [("¿Hay que ver las versiones extendidas?",
                 "Para un primer visionado, las versiones de cine bastan. Las extendidas añaden escenas que los fans adoran, pero "
                 "llevan la trilogía de 9 h 18 min a algo más de 12 horas.")],
    },
    "jurassic-park": {
        "name": "Jurassic Park",
        "long": "Parque Jurásico y Jurassic World",
        "lede": ("La saga jurásica tiene {n} películas: la trilogía de Parque Jurásico, de 1993 a 2001, y las cuatro de Jurassic "
                 "World, hasta El renacer en 2025. Son {total} de dinosaurios, en orden."),
        "order_note": ("La historia sigue el orden de estreno. Jurassic World transcurre 22 años después de la primera película, en "
                       "la misma isla, y El renacer llega después de Dominion, en un mundo donde los dinosaurios se extinguen."),
        "start": ["Empieza por Parque Jurásico (1993), la original de Steven Spielberg. Jurassic World se puede ver sin las dos "
                  "secuelas, y las de Jurassic World se encadenan de cerca.",
                  "El renacer empieza una historia nueva con personajes nuevos: puedes verla sola."],
        "count_note": "Las series de animación Campamento Cretácico y Teoría del caos no se cuentan.",
        "faq": [("¿Se puede ver Jurassic World sin Parque Jurásico?",
                 "Sí. Jurassic World recuerda lo que necesitas saber, pero está lleno de guiños a la película de 1993: empieza "
                 "por ella si puedes.")],
    },
    "alien": {
        "name": "Alien",
        "long": "Alien",
        "lede": ("La saga Alien tiene {n} películas, de Alien, el octavo pasajero de Ridley Scott en 1979 a Alien: Romulus en 2024, "
                 "contando las precuelas Prometheus y Covenant. Son {total} en el espacio, por orden de estreno y en orden "
                 "cronológico."),
        "chrono_note": "Prometheus (2093) y Covenant (2104) transcurren antes de Alien (2122). Romulus se sitúa entre Alien y Aliens.",
        "start": ["Empieza por Alien, el octavo pasajero (1979) y luego Aliens: El regreso (1986): dos clásicos, uno de terror y otro "
                  "de acción. Romulus encaja bien después, porque transcurre entre los dos.",
                  "Deja Prometheus y Covenant para después de las originales: responden a preguntas que solo te harás cuando "
                  "conozcas a la criatura."],
        "count_note": "Las dos Alien vs. Predator y la serie Alien: Planeta Tierra no se cuentan.",
        "faq": [("¿Las Alien vs. Predator son parte de la saga?",
                 "No oficialmente. Son cruces con las películas de Predator, y las Alien posteriores no las tienen en cuenta.")],
    },
    "john-wick": {
        "name": "John Wick",
        "long": "John Wick",
        "lede": ("La saga John Wick tiene {n} películas: los cuatro capítulos con Keanu Reeves, de 2014 a 2023, y el spin-off "
                 "Ballerina en 2025. Son {total} de acción, por orden de estreno y en orden cronológico."),
        "chrono_note": ("Ballerina transcurre durante y justo después de Capítulo 3 – Parabellum, así que en orden cronológico va "
                        "antes de John Wick 4."),
        "start": ["Empieza por John Wick (2014) y ve los cuatro capítulos en orden: cada uno sigue justo donde acaba el anterior.",
                  "Ballerina puede esperar hasta después de John Wick 4: sigue a una nueva protagonista, y John Wick solo aparece "
                  "un momento."],
        "count_note": "La serie precuela The Continental (2023) no se cuenta.",
        "faq": [("¿Ballerina es una película de John Wick?",
                 "Es un spin-off del mismo universo, con los mismos hoteles Continental y una breve aparición de Keanu Reeves. "
                 "Ana de Armas es la protagonista.")],
    },
    "pirates-of-the-caribbean": {
        "name": "Piratas del Caribe",
        "long": "Piratas del Caribe",
        "lede": ("Piratas del Caribe tiene {n} películas con Johnny Depp como el capitán Jack Sparrow, de La maldición de la Perla "
                 "Negra en 2003 a La venganza de Salazar en 2017. Son {total} en el mar, en orden."),
        "order_note": ("La historia sigue el orden de estreno. Las tres primeras forman una trilogía; En mareas misteriosas empieza "
                       "una aventura nueva, y La venganza de Salazar recupera personajes de la trilogía."),
        "start": ["Empieza por La maldición de la Perla Negra, que se sostiene sola. El cofre del hombre muerto y En el fin del "
                  "mundo se rodaron juntas y cuentan una sola historia: velas seguidas.",
                  "En mareas misteriosas se puede ver sola, pero quédate antes hasta el final de los créditos de En el fin del mundo."],
        "count_note": "",
        "faq": [("¿Hay que quedarse después de los créditos?",
                 "Sí, en todas. En el fin del mundo y La venganza de Salazar, sobre todo, tienen escenas poscréditos que importan "
                 "para lo que viene.")],
    },
    "hunger-games": {
        "name": "Los juegos del hambre",
        "long": "Los juegos del hambre",
        "lede": ("Los juegos del hambre tiene {n} películas: las cuatro con Jennifer Lawrence como Katniss, de 2012 a 2015, y dos "
                 "precuelas, Balada de pájaros cantores y serpientes en 2023 y Amanecer en la cosecha en 2026. Son {total} en "
                 "Panem, por orden de estreno y en orden cronológico."),
        "chrono_note": ("Balada de pájaros cantores y serpientes transcurre en los décimos Juegos del Hambre, 64 años antes de que "
                        "Katniss se presente voluntaria, y Amanecer en la cosecha en los quincuagésimos, los que ganó Haymitch. Las "
                        "dos van primero en orden cronológico."),
        "start": ["Empieza por Los juegos del hambre (2012) y ve las cuatro películas de Katniss en orden: Sinsajo es una sola "
                  "historia en dos partes.",
                  "Deja las dos precuelas para después: Balada de pájaros cantores y serpientes cuenta la juventud del presidente "
                  "Snow, y Amanecer en la cosecha los Juegos de Haymitch. Golpean más fuerte cuando ya sabes en qué se convierten."],
        "count_note": "",
        "faq": [],
    },
}
