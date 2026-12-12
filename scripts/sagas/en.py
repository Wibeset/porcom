"""English text for the saga pages. {n}, {total} and the like are filled in by scripts/make-sagas.py."""

HUB_SLUG = "watch-order"
HOME = ""

UI = {
    "skip": "Skip to content",
    "crumb_label": "Breadcrumb",
    "hub_name": "Movies in order",
    "updated": "Last updated: December 12, 2026",
    "store": "Download on the App Store",
    "release": "In release order",
    "chrono": "In story order",
    "eras": "By James Bond actor",
    "start": "Where to start",
    "track": "Keep track of the saga in Porcom",
    "track_p": ("Add each movie to your watchlist in <a href=\"{up}watchlist-app/\">Porcom</a>, then tap "
                "“I watched it” after each one: the date, your verdict (👎 Meh, 👍 Liked, ❤️ Loved it! or 🔥 Devoured!) "
                "and your notes go into your <a href=\"{up}movie-diary/\">movie diary</a>. The movies of a saga stack together "
                "in your library, and the {total} you spend on {name} count toward your hours on screen and your "
                "<a href=\"{up}year-in-review/\">year in review</a>. Free, with no account and no ads."),
    "faq": "Frequently asked questions",
    "q_count": "How many {name} movies are there?",
    "a_count": "There are {n} {name} movies, released from {first} to {last}. {count_note}",
    "q_time": "How long does it take to watch every {name} movie?",
    "a_time": "{total} for the {n} movies, in their theatrical versions{days}, or {n} evenings at one movie a night.",
    "days_clause": ": about {d} back to back",
    "facts": "At a glance",
    "f_movies": "Movies",
    "f_total": "Total running time",
    "f_years": "Released",
    "f_start": "Start with",
    "note": ("Release years and running times (theatrical versions) from <a href=\"https://www.themoviedb.org/\" "
             "rel=\"noopener\">TMDB</a>; the list of films follows <a href=\"{source}\" rel=\"noopener\">Wikipedia</a>. "
             "Porcom is not affiliated with the studios; the titles are trademarks of their owners."),
    "more": "More sagas in order",
    "hub_link": "Every saga in order",
    "title": "{name} Movies in Order: Release and Story — Porcom",
    "title_short": "{name} Movies in Order — Porcom",
    "description": "All {n} {name} movies in order, by release date and in story order, with running times ({total} in all) and where to start.",
    "description_flat": "All {n} {name} movies in order, with the year and running time of each ({total} in all) and the best one to start with.",
    "h1": "{name} movies in order",
    "min": "{h} h {m:02d} min",
    "min_only": "{m} min",
    "days": "{d} days",
    "day": "{d} day",
    "hub_title": "Movie Sagas in Order: Marvel, Star Wars and More — Porcom",
    "hub_description": "Twelve movie sagas in order, from Marvel to Star Wars and James Bond: release and story order, running times and where to start.",
    "hub_h1": "Movie sagas in order",
    "hub_lede": ("Release order or story order? For each saga below, the full list of movies both ways, the total running "
                 "time and the movie to start with. Then keep track of where you are in Porcom, one movie at a time."),
    "hub_th_saga": "Saga",
    "hub_th_movies": "Movies",
    "hub_th_time": "Total time",
    "hub_th_years": "Years",
    "hub_how": "How these lists are made",
    "hub_how_p": ("Each list counts the movies released in theaters, or straight to streaming for a few, up to December 12, 2026, "
                  "and leaves out the TV series. Running times are the theatrical versions from TMDB; extended editions are "
                  "longer. Story order follows when each movie is set, and where fans disagree, the page says so."),
    "hub_track_p": ("Porcom keeps a diary of every movie you watch, with the date and your verdict, and stacks the movies of a "
                    "saga together in your library. Add a whole saga to your <a href=\"{up}watchlist-app/\">watchlist</a>, "
                    "check off each movie in your <a href=\"{up}movie-diary/\">movie diary</a>, and watch your hours on "
                    "screen add up to your <a href=\"{up}year-in-review/\">year in review</a>. Free, with no account and no ads."),
    "hub_list_name": "Movie sagas in order",
    "list_release_name": "{name} movies in release order",
    "og_alt": "Porcom — A tiny journal for everything you watch",
    "footer_label": "Footer",
    "guides_label": "Guides",
    "love": "love",
    "made": 'Made with {heart} by <a href="https://wibeset.ca">Wibeset</a>. Developed in Canada.',
}

SAGAS = {
    "marvel": {
        "name": "Marvel",
        "long": "Marvel Cinematic Universe",
        "lede": ("The Marvel Cinematic Universe has {n} movies, from Iron Man in 2008 to Spider-Man: Brand New Day in 2026, "
                 "or {total} of superheroes. Here they are in release order, the way the story was built, and in story order, "
                 "from World War II to today."),
        "chrono_note": ("Captain America: The First Avenger opens in the 1940s and Captain Marvel in the 1990s, so both come before "
                        "Iron Man. After Endgame, the timeline is looser: this order follows the one Disney+ uses. "
                        "The Fantastic Four: First Steps takes place in another universe, so it goes last."),
        "start": ["Start with Iron Man and watch in release order. The post-credits scenes, the cameos and the big team-ups were "
                  "written to be discovered in that order, and Captain America: The First Avenger and Captain Marvel play "
                  "better once you know the characters.",
                  "Short on time? Iron Man, Captain America: The Winter Soldier, Guardians of the Galaxy, Avengers: Infinity War "
                  "and Avengers: Endgame tell the heart of the first eleven years in about twelve hours."],
        "count_note": ("This count leaves out the Disney+ series and the Sony Spider-Man movies outside the MCU. Avengers: Doomsday "
                       "opens on December 18, 2026, and will be added then."),
        "faq": [("Do I need to watch the Disney+ series?",
                 "No. The movies stand on their own. A few series add context, like WandaVision before Doctor Strange in the "
                 "Multiverse of Madness, but every movie recaps what you need.")],
    },
    "star-wars": {
        "name": "Star Wars",
        "long": "Star Wars",
        "lede": ("Star Wars has {n} live-action movies in theaters: the nine episodes of the Skywalker saga, two stories "
                 "set between them, Rogue One and Solo, and The Mandalorian and Grogu in 2026. That is {total} from a galaxy far, far away, in release order "
                 "and in story order."),
        "chrono_note": ("Story order starts with the prequels (Episodes I to III), puts Solo and Rogue One just before "
                        "Episode IV, then follows the episodes to IX. Rogue One ends minutes before A New Hope begins, and The Mandalorian and Grogu "
                        "takes place between Return of the Jedi and The Force Awakens."),
        "start": ["Start with Episode IV – A New Hope (1977) and follow the release order. The big reveal of The Empire Strikes "
                  "Back only works if you haven’t seen the prequels yet.",
                  "Many fans use the “machete order”: IV, V, then II and III as a long flashback, then VI. It skips Episode I, "
                  "which you can watch later. The Mandalorian and Grogu follows the Disney+ series: watch The Mandalorian first."],
        "count_note": "The animated movie The Clone Wars (2008) and the series, like The Mandalorian and Andor, are not counted; the movie The Mandalorian and Grogu is.",
        "faq": [("Where do the series fit, like The Mandalorian and Andor?",
                 "Andor comes just before Rogue One. The Mandalorian, The Book of Boba Fett and Ahsoka take place between "
                 "Return of the Jedi and The Force Awakens.")],
    },
    "harry-potter": {
        "name": "Harry Potter",
        "long": "Harry Potter and the Wizarding World",
        "lede": ("The Wizarding World has {n} movies: the eight Harry Potter films, from 2001 to 2011, and the three Fantastic "
                 "Beasts prequels. That is {total} of magic, in release order and in story order."),
        "chrono_note": ("The Fantastic Beasts movies take place in the 1920s and 1930s, decades before Harry arrives at "
                        "Hogwarts, so they come first in story order."),
        "start": ["Start with Harry Potter and the Philosopher’s Stone (Sorcerer’s Stone in the U.S.) and watch the eight "
                  "Harry Potter films in order. They grow up with their audience: the first two are family movies, the last "
                  "four are darker.",
                  "Keep the Fantastic Beasts movies for afterwards: they are full of names and places that mean more once you "
                  "know Harry’s story."],
        "count_note": "Harry Potter 20th Anniversary: Return to Hogwarts (2022) is a reunion special, not a movie of the saga.",
        "faq": [("Is it Philosopher’s Stone or Sorcerer’s Stone?",
                 "It is the same movie. It came out as Harry Potter and the Philosopher’s Stone in Canada and the U.K., and as "
                 "Harry Potter and the Sorcerer’s Stone in the U.S.")],
    },
    "james-bond": {
        "name": "James Bond",
        "long": "James Bond 007",
        "lede": ("There are {n} official James Bond movies, made by Eon Productions from Dr. No in 1962 to No Time to Die in 2021, "
                 "with six actors as 007. That is {total} of martinis and car chases, in order and by actor."),
        "order_note": ("Bond has no story order: until 2006, each movie stands mostly on its own. The Daniel Craig movies start "
                       "over with Casino Royale and tell one continuous story, so watch those five in order."),
        "start": ["New to Bond? Start with Casino Royale (2006): it is the beginning of Bond’s career, and the five Daniel Craig "
                  "movies form a complete story ending with No Time to Die.",
                  "For the classics, pick one movie per actor: Goldfinger for Sean Connery, On Her Majesty’s Secret Service for "
                  "George Lazenby, The Spy Who Loved Me for Roger Moore, The Living Daylights for Timothy Dalton and GoldenEye "
                  "for Pierce Brosnan."],
        "count_note": "Casino Royale (1967) and Never Say Never Again (1983) were made outside Eon and are not counted.",
        "faq": [("Do I need to watch the James Bond movies in order?",
                 "Only the Daniel Craig movies, from Casino Royale to No Time to Die, which tell one story. Before them, each "
                 "movie stands on its own, with a few recurring characters like M, Q and Moneypenny.")],
    },
    "fast-and-furious": {
        "name": "Fast & Furious",
        "long": "Fast & Furious",
        "lede": ("The Fast & Furious saga has {n} movies, from street racing in Los Angeles in 2001 to Fast X in 2023, "
                 "counting the spin-off Hobbs & Shaw. That is {total} of family and nitrous, in release order and in story "
                 "order."),
        "chrono_note": ("The one trap is Tokyo Drift: it came out third, but it takes place after Fast & Furious 6, which "
                        "explains Han’s fate. In story order, it moves to sixth place."),
        "start": ["Start with The Fast and the Furious (2001). The first four are about cars and street racing; from Fast Five "
                  "on, the saga turns into heist and action movies around Dom’s “family”.",
                  "If you only want the big-action era, start with Fast Five: it recaps what you need. Watch Tokyo Drift right "
                  "after Fast & Furious 6."],
        "count_note": "Hobbs & Shaw is a spin-off; it is counted here because it takes place between The Fate of the Furious and F9.",
        "faq": [("Do I need to watch Hobbs & Shaw?",
                 "No. Hobbs & Shaw is a side story with Dwayne Johnson and Jason Statham; the main story continues in F9 "
                 "without it.")],
    },
    "mission-impossible": {
        "name": "Mission: Impossible",
        "long": "Mission: Impossible",
        "lede": ("The Mission: Impossible saga has {n} movies with Tom Cruise as Ethan Hunt, from 1996 to The Final Reckoning "
                 "in 2025. That is {total} of masks, stunts and lit fuses, in order."),
        "order_note": ("The story follows the release order. The first three stand on their own; from Ghost Protocol on, the "
                       "team and the villains carry over, and Dead Reckoning and The Final Reckoning form one story in two "
                       "parts."),
        "start": ["Start with Mission: Impossible (1996), directed by Brian De Palma, and follow the order. If you are short on "
                  "time, you can skip the second one: Mission: Impossible III sets up Ethan’s story for the rest of the saga.",
                  "Rogue Nation and Fallout make a pair, with the same villain: watch them back to back."],
        "count_note": "The 1960s and 1980s TV series are not counted.",
        "faq": [("Is The Final Reckoning the last Mission: Impossible?",
                 "It was presented as the end of Ethan Hunt’s story, and no new movie had been announced as of December 2026.")],
    },
    "lord-of-the-rings": {
        "name": "Lord of the Rings",
        "long": "The Lord of the Rings and The Hobbit",
        "lede": ("Middle-earth has {n} movies: The Lord of the Rings trilogy, The Hobbit trilogy and the anime The War of the "
                 "Rohirrim. That is {total} in their theatrical versions, and many more in the extended editions."),
        "chrono_note": ("The War of the Rohirrim takes place about 180 years before The Hobbit, and The Hobbit about 60 years "
                        "before The Fellowship of the Ring, so story order runs backwards from release order."),
        "start": ["Start with The Fellowship of the Ring and watch The Lord of the Rings trilogy first. It is the heart of "
                  "the saga, and The Hobbit was made as a prequel full of nods to it.",
                  "The extended editions add almost three hours to the trilogy: 228, 235 and 263 minutes. They are worth it for a "
                  "second viewing."],
        "count_note": "The series The Rings of Power and the animated movies of the 1970s and 1980s are not counted.",
        "faq": [("Should I watch the extended editions?",
                 "For a first viewing, the theatrical versions are enough. The extended editions add scenes that fans love, "
                 "but they bring the trilogy from 9 h 18 min to just over 12 hours.")],
    },
    "jurassic-park": {
        "name": "Jurassic Park",
        "long": "Jurassic Park and Jurassic World",
        "lede": ("The Jurassic saga has {n} movies: the Jurassic Park trilogy, from 1993 to 2001, and the four Jurassic World "
                 "movies, up to Rebirth in 2025. That is {total} of dinosaurs, in order."),
        "order_note": ("The story follows the release order. Jurassic World takes place 22 years after the first movie, on the "
                       "same island, and Rebirth comes after Dominion, in a world where dinosaurs are dying out."),
        "start": ["Start with Jurassic Park (1993), Steven Spielberg’s original. Jurassic World can be watched without the two "
                  "sequels, and the Jurassic World movies follow one another closely.",
                  "Rebirth starts a new story with new characters: you can watch it on its own."],
        "count_note": "The animated series Camp Cretaceous and Chaos Theory are not counted.",
        "faq": [("Can I watch Jurassic World without the Jurassic Park movies?",
                 "Yes. Jurassic World recaps what you need, but it is full of nods to the 1993 movie, so start there if you can.")],
    },
    "alien": {
        "name": "Alien",
        "long": "Alien",
        "lede": ("The Alien saga has {n} movies, from Ridley Scott’s Alien in 1979 to Alien: Romulus in 2024, including the "
                 "prequels Prometheus and Covenant. That is {total} in space, in release order and in story order."),
        "chrono_note": ("Prometheus (2093) and Covenant (2104) take place before Alien (2122). Romulus is set between Alien "
                        "and Aliens."),
        "start": ["Start with Alien (1979), then Aliens (1986): two classics, one a horror movie, the other an action movie. "
                  "Romulus follows them well, since it takes place between the two.",
                  "Watch Prometheus and Covenant after the originals: they answer questions you will only ask once you have met "
                  "the creature."],
        "count_note": "The two Alien vs. Predator movies and the series Alien: Earth are not counted.",
        "faq": [("Are the Alien vs. Predator movies part of the saga?",
                 "Not officially. They are crossovers with the Predator movies, and the later Alien movies ignore them.")],
    },
    "john-wick": {
        "name": "John Wick",
        "long": "John Wick",
        "lede": ("The John Wick saga has {n} movies: the four chapters with Keanu Reeves, from 2014 to 2023, and the spin-off "
                 "Ballerina in 2025. That is {total} of action, in release order and in story order."),
        "chrono_note": ("Ballerina takes place during and just after Chapter 3 – Parabellum, so in story order it comes "
                        "before Chapter 4."),
        "start": ["Start with John Wick (2014) and watch the four chapters in order: each one picks up right where the "
                  "previous one ended.",
                  "Ballerina can wait until after Chapter 4: it follows a new hero, and John Wick only appears briefly."],
        "count_note": "The prequel series The Continental (2023) is not counted.",
        "faq": [("Is Ballerina a John Wick movie?",
                 "It is a spin-off from the same world, with the same Continental hotels and a short appearance by Keanu "
                 "Reeves. Ana de Armas plays the lead.")],
    },
    "pirates-of-the-caribbean": {
        "name": "Pirates of the Caribbean",
        "long": "Pirates of the Caribbean",
        "lede": ("Pirates of the Caribbean has {n} movies with Johnny Depp as Captain Jack Sparrow, from The Curse of the Black "
                 "Pearl in 2003 to Dead Men Tell No Tales in 2017. That is {total} at sea, in order."),
        "order_note": ("The story follows the release order. The first three form one trilogy; On Stranger Tides starts a new "
                       "adventure, and Dead Men Tell No Tales brings back characters from the trilogy."),
        "start": ["Start with The Curse of the Black Pearl, which works on its own. Dead Man’s Chest and At World’s End were "
                  "shot together and tell one story: watch them close together.",
                  "On Stranger Tides can be watched alone, but stay until the end of the credits of At World’s End first."],
        "count_note": "",
        "faq": [("Do I need to stay after the credits?",
                 "Yes, for every movie. At World’s End and Dead Men Tell No Tales in particular have scenes after the credits "
                 "that matter for what comes next.")],
    },
    "hunger-games": {
        "name": "Hunger Games",
        "long": "The Hunger Games",
        "lede": ("The Hunger Games has {n} movies: the four films with Jennifer Lawrence as Katniss, from 2012 to 2015, and two "
                 "prequels, The Ballad of Songbirds & Snakes in 2023 and Sunrise on the Reaping in 2026. That is {total} in Panem, in release order and in story "
                 "order."),
        "chrono_note": ("The Ballad of Songbirds & Snakes takes place at the 10th Hunger Games, 64 years before Katniss "
                        "volunteers, and Sunrise on the Reaping at the 50th, the Games Haymitch won. Both come first in story order."),
        "start": ["Start with The Hunger Games (2012) and watch the four Katniss movies in order: Mockingjay is one story in "
                  "two parts.",
                  "Keep the two prequels for afterwards: The Ballad of Songbirds & Snakes tells the youth of President Snow, and "
                  "Sunrise on the Reaping the Games of Haymitch. Both hit harder when you already know what they become."],
        "count_note": "",
        "faq": [],
    },
}
