"""Kje najti še več buildov: zunanji viri (stran viri.html).

icon: pot ikone iz igre na cdn.poe2db.tw (Art/2DItems/...), samo za okras.
"""

INTRO = (
    "Naših 26 buildov je dober začetek, a meta se po izidu hitro spreminja. Tukaj so najboljši viri za "
    "nove builde, PoB-je in to, kar dejansko igrajo top igralci."
)

SECTIONS = [
    {
        "id": "vodici",
        "title": "Build vodiči",
        "lead": "Napisani vodiči s skilli, treejem, gearom in levelingom. Najboljši za league start.",
        "items": [
            {
                "name": "Mobalytics", "url": "https://mobalytics.gg/poe-2/builds", "tag": "Vodiči · creatorji",
                "icon": "Currency/CurrencyAddModToRare",
                "desc": "Največ build vodičev od content creatorjev, s PoB-ji, levelingom in tier listo. Že ima prve "
                        "1.0 league starterje, tudi za Duelista in Shadowa.",
                "when": "Zdaj, pred izidom: preglej starter builde in creator builde.",
                "links": [("Starter buildi", "https://mobalytics.gg/poe-2/starter-builds"),
                          ("Creator starterji", "https://mobalytics.gg/poe-2/creator-starter-builds"),
                          ("Tier list", "https://mobalytics.gg/poe-2/tier-list")],
            },
            {
                "name": "Maxroll", "url": "https://maxroll.gg/poe2/build-guides", "tag": "Vodiči · meta",
                "icon": "Currency/CurrencyModValues",
                "desc": "Urejeni vodiči z interaktivnim planerjem, leveling stepi in variantami za budget in endgame. "
                        "Sodeluje z ekipo Path of Building.",
                "when": "Ko izbereš build in rabiš natančen leveling in gear po fazah.",
                "links": [("Build meta", "https://maxroll.gg/poe2/meta/the-build-meta")],
            },
            {
                "name": "Game8", "url": "https://game8.co/games/Path-of-Exile-2", "tag": "Tier liste",
                "icon": "Currency/CurrencyRerollRare",
                "desc": "Tier liste in hitri pregledi buildov. Manj podrobno, a dober hiter pregled, kaj je močno.",
                "when": "Za hiter občutek o meti; podrobnosti preveri drugje.",
                "links": [],
            },
        ],
    },
    {
        "id": "meta",
        "title": "Meta in ladder",
        "lead": "Kaj res igrajo igralci v ligi. Najbolj zanesljiv vir po izidu, ker temelji na pravih charih.",
        "items": [
            {
                "name": "poe.ninja", "url": "https://poe.ninja/poe2/builds", "tag": "Ladder · economy",
                "icon": "Currency/CurrencyDuplicate",
                "desc": "Pregled vseh charov na ladderju: classi, ascendancyji, skilli, uniqui, keystoni in tree. "
                        "Klik na chara pokaže cel gear, geme in tree, ki ga lahko izvoziš v PoB. Ima tudi cene itemov.",
                "when": "Od prvega dne lige. Najboljše po 3–7 dneh, ko se meta ustali.",
                "links": [("Passive tree", "https://poe.ninja/poe2/passive-skill-tree"),
                          ("Economy", "https://poe.ninja/poe2/economy/standard/currency")],
            },
        ],
    },
    {
        "id": "pob",
        "title": "Path of Building",
        "lead": "Planer, ki izračuna damage in defence builda. Skoraj vsak vodič ima PoB kodo.",
        "items": [
            {
                "name": "Path of Building (PoE2)", "url": "https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases",
                "tag": "Planer · brezplačen", "icon": "QuestItems/Skillbooks/BileSoakedTome",
                "desc": "Community planer za PoE2: tree, geme, gear in izračun DPS-a ter defence. Uvozi PoB kodo ali "
                        "svojega chara. Po izidu počakaj na posodobitev za 1.0 tree.",
                "when": "Ko hočeš preveriti, ali build res dela, ali primerjati iteme.",
                "links": [],
            },
            {
                "name": "pobb.in", "url": "https://pobb.in", "tag": "Deljenje PoB",
                "icon": "Currency/CurrencyIdentification",
                "desc": "Stran za deljenje PoB kod. Build si ogledaš v brskalniku brez namestitve PoB-ja.",
                "when": "Ko ti nekdo pošlje PoB povezavo.",
                "links": [],
            },
        ],
    },
    {
        "id": "skupnost",
        "title": "Skupnost",
        "lead": "Novi in nišni buildi, ki jih v velikih vodičih še ni, in odgovori na vprašanja.",
        "items": [
            {
                "name": "r/PathOfExileBuilds", "url": "https://www.reddit.com/r/PathOfExileBuilds/", "tag": "Reddit",
                "icon": "Currency/CurrencyAddModToMagic",
                "desc": "Subreddit samo za builde: ideje, PoB-ji, vprašanja o gearu in treeju.",
                "when": "Ko iščeš nekaj drugačnega od mete ali rabiš nasvet.",
                "links": [("r/PathOfExile2", "https://www.reddit.com/r/PathOfExile2/")],
            },
            {
                "name": "YouTube", "url": "https://www.youtube.com/results?search_query=poe2+1.0+league+starter",
                "tag": "Video vodiči", "icon": "Currency/CurrencyVaal",
                "desc": "Video vodiči in showcase buildov. Znani creatorji za PoE builde so npr. Zizaran, Palsteron, "
                        "Fubgun, Mathil, Ghazzy, Goratha in Lolcohol.",
                "when": "Ko hočeš videti, kako build izgleda v igri, preden ga začneš.",
                "links": [],
            },
        ],
    },
    {
        "id": "podatki",
        "title": "Podatki o igri",
        "lead": "Baze z vsemi itemi, gemi in modi. Iz njih je narejena tudi ta stran.",
        "items": [
            {
                "name": "poe2db", "url": "https://poe2db.tw/us/", "tag": "Baza podatkov",
                "icon": "Maps/EndgameMaps/EndgameMap15",
                "desc": "Vsi gemi, uniqui, modi, base itemi in passive nodi, z opisi iz igre in spremembami po patchih.",
                "when": "Ko rabiš natančen opis skilla, moda ali tier itema.",
                "links": [],
            },
        ],
    },
]

STEPS = [
    "Odpri **poe.ninja → Builds** in izberi ligo **Conquerors of Wraeclast**.",
    "Filtriraj po **ascendancyju** ali **skillu**, ki te zanima. Vidiš, koliko igralcev ga igra in kateri uniqui ter keystoni so najpogostejši.",
    "Klikni na chara z visokim levelom. Vidiš njegov gear, geme in tree; z gumbom za **Path of Building** ga izvoziš.",
    "V **PoB** preveri damage in defence ter poglej, kateri itemi so ključni in kateri zamenljivi.",
    "Za **leveling** uporabi vodič z Mobalytics ali Maxroll, ker ladder pokaže le končni build.",
]
