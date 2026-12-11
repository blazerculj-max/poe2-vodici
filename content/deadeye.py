"""Vsebina strani deadeye.html: Lightning Arrow / Ice Shot Deadeye od levela 1 do endgamea.

Številke v {zavitih oklepajih} vstavi tools/page_deadeye.py iz modela tools/la_math.py, zato se vedno ujemajo.
"""

DATE = "11. 12. 2026"

LEAD = ("Vse o bow Deadeyeu na enem mestu: katere verzije obstajajo, kaj je matematično najboljše, "
        "poceni verzija, leveling po levelih in video vodiči.")

# (vprašanje, odgovor)
TLDR = [
    ("Kaj je Lightning Arrow Deadeye?", "Ranger z ascendancyjem Deadeye. {{g:Lightning Arrow}} čisti mape z enim gumbom, {{g:Lightning Rod}} dela damage na bossih."),
    ("Kaj je matematično najboljše?", "**Mape:** Lightning Arrow. **Bossi:** {{g:Ice Shot}} + {{g:Snipe}}; en perfekten Snipe je vreden {snipe_x} Lightning Arrow strelov, na zamrznjenem bossu {frozen_x}."),
    ("Kaj je prijetna budget verzija?", "Non-crit Lightning Arrow + rodi. Currency daj najprej v bow, potem v quiver; ostalo so poceni rare itemi z resi."),
    ("Kako levelam?", "Lightning Arrow + Lightning Rod od levela 1. Na levelu 14 se odločiš: ostaneš ali greš na Ice Shot. Gear je isti."),
    ("Kateri video?", "[Fubgun: Lightning Arrow Deadeye 1.0](https://www.youtube.com/watch?v=isK6eCuvIgc) (14 min). Za pot skozi Akt 1 [Dopamine Hunter](https://www.youtube.com/watch?v=v3mHUeXGt1U) (38 min)."),
]

# ime, za koga, clear, boss, cena (5 = poceni), enostavnost, opis, vir
VARIANTS = [
    ("Lightning Arrow + rodi", "Začetek lige, hitre mape", 5, 3, 5, 5,
     "Non-crit. V mapah samo {{g:Lightning Arrow}}, na bossu najprej rodi. **Najbolj sproščena verzija in naš predlog zate.**",
     "Fubgun 1.0", "https://mobalytics.gg/poe-2/builds/lightning-arrow-farmer-fubgun", "buildi/lightning-arrow-deadeye.html"),
    ("Ice Shot + Snipe", "Bossi in pinnacle", 4, 5, 3, 3,
     "Cel ekran zamrzne, boss dobi {{g:Barrage}} + {{g:Snipe}}. Najmočnejši single target, a moraš zadeti Perfect Timing.",
     "Fubgun 1.0", "https://mobalytics.gg/poe-2/builds/ice-shot-deadeye", "buildi/ice-shot-deadeye.html"),
    ("Lightning Arrow hybrid in crit", "Endgame z dobrim gearjem", 5, 4, 2, 4,
     "Isti skilli, Evasion + Energy Shield helmet (Subterfuge Mask), Ghost Dance, pozneje crit ali Chaos Inoculation. Ni za prvi teden.",
     "Maxroll 1.0", "https://maxroll.gg/poe2/build-guides/lightning-arrow-deadeye", None),
    ("Crossbow Deadeye", "Če ti bow ne leži", None, None, None, None,
     "Isti ascendancy s crossbowom: drug gear in drugi skilli, zato vmes ne moreš preprosto zamenjati. Tega nismo računali, zato je brez ocene.",
     "Bigdaddy 1.0", "https://mobalytics.gg/poe-2/builds/big-daddy-deadeye-crossbow-levelling", None),
]

VARIANTS_NOTE = """
> [!warn] Pazi na stare vodiče
> Mobalytics pri vodičih kaže datum zadnje spremembe strani, ne patcha. [MrRonitov budget Lightning Arrow](https://mobalytics.gg/poe-2/builds/budget-optimized-lightning-arrow-deadeye) ima datum 10. 12. 2026, a je napisan za **0.3**; [Spud the King](https://mobalytics.gg/poe-2/builds/dead-eye-league-starter-spud-the-king) je za 0.5. Glej oznako patcha v naslovu. Znak, da je vodič star: **Lightning Penetration** (v 1.0 odstranjen, zamenjaj z {{g:Elemental Penetration}}), **Mirage Archer** (zdaj {{g:Projected Mirage}}) ali **Elemental Armament III** (predelan).
"""

MATH_INTRO = """
Uradne številke skillov, supportov in bowov (poe2db, stanje 1.0) smo dali v model in primerjali skille **z istim bowom in istim gearjem**. Vse je non-crit. Graf kaže damage na sekundo na bossu, ki stoji pri miru; vrednosti lahko spremeniš.
"""

MATH_RODS = """
### Kaj iz tega sledi {#sklepi}

- **Sam Lightning Arrow je na bossu šibek.** Z rodi narediš {r2}- do {r8}-krat toliko, odvisno od tega, koliko rodov sproži vsak strel. Zato je na bossu vedno prvo vprašanje: ali rodi stojijo?
- **Ice Shot sam je le 10 do 20 % boljši** od Lightning Arrowa. Razliko naredi Snipe: en perfekten strel je {snipe_x} Lightning Arrow strelov, na zamrznjenem bossu {frozen_x}.
- **Z 8 bursti na strel** je Lightning Arrow približno enak neprekinjenim perfektnim Snipeom brez freeza. Bolj ko je boss pri miru, bolj je izenačeno.
- **V mapah zmaga Lightning Arrow.** En strel na gem levelu 20 lahko zadene do 13 tarč (beami sami iščejo mobe), Ice Shot do 8. Skupaj je to do {pack_pct} % več damagea po velikem packu; na majhnih packih sta izenačena.
"""

MATH_LIMITS = """
> [!info] Česa model ne ve
> Igra nikjer ne napiše, **koliko burstov** sproži en strel: to je odvisno od postavitve rodov, zato računamo z 2, 4 in 8. Resi bossa, shock, crit, Tornado Shot in Mirage niso všteti, ker bi pomagali vsem verzijam. Snipe računamo s trajanjem 1 / 45 % attack speeda in vedno zadetim Perfect Timingom. DPS zato ni številka iz igre: zanesljiva so **razmerja**, ne absolutne vrednosti.
"""

ASC_TEXT = """
### Ascendancy: kaj vzeti prvo {#ascendancy}

Vodiča se tu razhajata: Fubgun začne s Point Blank, Maxroll z Gathering Winds. Na bossu z rodi vsak node doda:

| Node | Damage na bossu | Kaj še da |
|---|---|---|
| **Endless Munitions** | +{em} % | dva roda na strel, torej pol krajša priprava; dve puščici v mapah |
| **Gathering Winds** | +{gw} % | do +10 % movement speeda, +100 % Evasion, manj damagea z deflectanih hitov |
| **Projectile Proximity** (Point Blank) | +{pb_lo} do +20 % | nič drugega; je pa **pogoj** za Endless Munitions |

**Najboljše za damage:** Projectile Proximity → Endless Munitions → Gathering Winds → Mirage Deadeye. To je Fubgunov vrstni red in ga uporabljamo tudi mi. **Če pogosto umiraš,** začni z Gathering Winds (Maxrollov vrstni red): izgubiš malo damagea, dobiš pa Evasion in hitrost.

> [!tip] Zakaj ne +100 % damagea?
> Puščice, ki jih ustreliš **hkrati**, iste tarče ne zadenejo večkrat, zato druga puščica na bossu ne podvoji direktnega hita. Podvoji pa število rodov. Če druga puščica zadene steno ali moba ob bossu, sproži še svoje beame, zato je dodatek v praksi lahko večji. Ponovitve z {{g:Barrage}} gredo ena za drugo in zadenejo vse.
"""

SUPPORT_TEXT = """
### Supporti: kaj je vredno mesta {#supporti}
"""

SUPPORT_NOTE = """
- **Innervate je najboljši support v buildu.** Socketan je v Lightning Arrow, a buff (25 % damagea kot extra lightning) velja za ves tvoj damage, tudi za rode.
- **Quality in peti support najprej v Lightning Rod**, potem v {{g:Herald of Thunder}}, nazadnje v Lightning Arrow.
- {{g:Elemental Focus}} prepreči, da bi rodi shockali. To ni problem, ker shocka Lightning Arrow; nanj ga zato ne daj.
- {{g:Elemental Penetration}} je močnejši od vseh, **če ima boss rese**: pri 20 % resi doda 25 %, pri 30 % že 43 %, pri 0 % nič. Pri navadnih mobih ga ne rabiš.
- {{g:Voltaic Mark}} (ko se sproži) doda še +{voltaic} %, rod od {{g:Electrocuting Arrow}} +{ele_rod} %, oba skupaj +{both} %. Na dolgih bossih se splača, na map bossih ne.
- {{g:Barrage}} naslednji attack podvoji (×2), s 3 Frenzy Chargi ×3,5.
"""

GEAR_TEXT = """
### Gear: koliko DPS-a da posamezen mod {#gear}

Izhodišče je budget gear okoli levela 65. Vsi modi so v isti enoti, zato lahko na tržnici hitro primerjaš dva itema.
"""

GEAR_NOTE = """
- **Flat damage na ringih je običajno najcenejši DPS.** Ring s flat cold damageem naredi približno toliko kot dva passive noda po 10 % damagea, resi pa dobiš zraven.
- **Crit na začetku ne pomeni skoraj nič:** 10 % increased Critical Hit Chance pri bowu s 5 % critom doda {crit10} %, 10 % increased damage pa {inc10} %. Crit pride na vrsto šele z bowom in quiverjem, ki ga imata sama, ter s crit damage bonusom.
- **Mana:** na gem levelu 16 porabiš okoli {mana16} mane na sekundo, na 20 okoli {mana20}. Zato rabiš jewel z 2 % mana on kill in dober mana flask, ne več mana regena.

#### Kateri bow (isti modi, druga osnova)
"""

BOW_NOTE = """
Bow z dodatno puščico (Dualstring, Twin, Gemini) ima nižji base damage in se na bossu ne splača, v mapah pa je prijeten. Maxroll ga ima zato rad, Fubgun raje vzame največji DPS; pri bossih ima po računu prav Fubgun. {{u:Widowhail}} z dobrim quiverjem doseže okoli {widow} % budget Heavy Bowa, zato je dobra začasna rešitev, če ga dobiš poceni.
"""

BUDGET = """
Cilj: prve mape brez nakupa dragih itemov. Cene po startu lige skačejo, zato so tu prioritete, ne cene.

:::steps
- **Bow: približno polovica vse currency.** Išči visok % increased Physical Damage, potem flat damage ali attack speed. Osnova: Artillery Bow (45) ali Heavy Bow (61).
- **Quiver:** increased Damage with Bow Skills (do {quiver} % DPS-a) in flat lightning (do {qflat} %).
- **Dva ringa in gloves:** flat damage to Attacks + resi. Tu popraviš rese in dobiš damage hkrati.
- **Boots:** movement speed (vsaj 25 %), ostalo resi in life.
- **Body armour:** največja Evasion, ki jo dobiš, + life. **Helmet in belt:** life in resi.
- **Amulet:** 30 Spirit je dovolj za en Herald ali aura več; +level projectile skillov šele, ko imaš currency.
- **Jewel z 2 % mana on kill:** poceni in reši mano v mapah.
:::

### Kaj pri budget verziji izpustiš

- **Crit** v celoti. Non-crit na začetku ni kompromis: po računu zgoraj je boljši.
- **Uniqui** niso potrebni. Če ti padejo med levelanjem, so uporabni {{u:Asphyxia's Wrath}} in {{u:Widowhail}} (level 1), {{u:Wanderlust}}, {{u:Foxshade}}, {{u:Goldrim}} in {{u:Surefooted Sigil}}.
- **Peti support** na Lightning Arrowu in {{g:Electrocuting Arrow}} + {{g:Voltaic Mark}} na map bossih.

### Doma narejen bow

1. Poišči osnovo z najvišjim tierom **% increased Physical Damage** (magic ali rare).
2. Dodaj flat physical z {{c:Greater Essence of Abrasion}}.
3. Z desecrationom poskusi dobiti še en damage prefix.
4. Prazna mesta zapolni z {{c:Exalted Orb}}; če je rezultat slab, začni znova na drugi osnovi.
5. V sockete daj iron rune za physical damage.

Postopek je povzet po Fubgunovem 1.0 vodiču; podrobnosti o vsaki currency so na strani [Crafting](crafting.html).

### Vrstni red nadgradenj

Bow → quiver → +level amulet → jewel z mano → Energy Shield helmet in hybrid → šele nato crit.
"""

LEVELING_INTRO = """
Leveli gemov in bowov so preverjeni za 1.0. Velja za Lightning Arrow; če greš na Ice Shot, zamenjaj na levelu 14 ali pozneje. Passive tree po levelih je na strani [builda](buildi/lightning-arrow-deadeye.html#drevo).
"""

LEVELING_OUTRO = """
### Pravila, ki prihranijo največ časa {#pravila}

- **Currency hrani do levela 16.** Prvi pravi bow je Recurve Bow; prej se vlaganje ne splača.
- **Bow zamenjaj na 11 → 16 → 28/33 → 45 → 61.** Če mobi padajo počasi, je skoraj vedno kriv bow, ne gemi.
- **Movement speed boots** vzemi takoj, ko jih vidiš pri vendorju.
- **Flaske** menjaj na levelih 10, 16, 23, 30, 40, 50 in 60.
- **Leech ne dela**, ker je tvoj damage večinoma elemental. Zanašaj se na life flask.
- **Loot filter:** [Fubgunov filter](https://www.pathofexile.com/item-filter/orPBmkto) je narejen za ta build.
- Celotna pot po aktih in trajne nagrade so na strani [Leveling](leveling.html).
"""

ROTATIONS = [
    ("Mape", ["{{g:Lightning Arrow}} v sredino packa, nič drugega.", "Ko prvi shockan mob umre, {{g:Herald of Thunder}} pobije ostale.",
              "Teci naprej med streljanjem: Tailwind raste z vsakim skillom, hit pa ga pobriše."]),
    ("Rare in map boss", ["4–5× {{g:Lightning Rod}} na bossa (8–10 rodov z Endless Munitions).", "1× {{g:Tornado Shot}} na bossa.",
                          "{{g:Barrage}}, nato {{g:Lightning Arrow}}, dokler rodi stojijo.", "Po približno 10 strelih obnovi rode."]),
    ("Pinnacle boss", ["Rodi in {{g:Tornado Shot}}.", "{{g:Electrocuting Arrow}}, nato {{g:Voltaic Mark}}.",
                       "{{g:Lightning Arrow}}; ko boss dobi Electrocute, imaš 10 s močnega buffa: takrat {{g:Barrage}}.", "Stoj do 3,5 m stran (Point Blank), ob premiku bossa postavi rode znova."]),
]

# (kanal, naslov, url, dolžina, patch, zakaj)
VIDEOS = [
    ("Začni tukaj", [
        ("Fubgun", "Lightning Arrow Deadeye Got Buffed, Updated 1.0 Leveling & Endgame Guide", "isK6eCuvIgc", "13:56", "1.0", "Glavni vodič za Lightning Arrow: leveling in endgame. Zraven ima pisni [leveling](https://mobalytics.gg/poe-2/builds/fubgun-deadeye-leveling) in [endgame](https://mobalytics.gg/poe-2/builds/lightning-arrow-farmer-fubgun) vodič."),
        ("Dopamine Hunter", "Fubgun's Ice/Lightning Arrow Ranger Act 1 Leveling Guide", "v3mHUeXGt1U", "38:05", "1.0", "Akt 1 korak za korakom: pot, gemi in bossi. Najboljši za prvi večer."),
        ("Fubgun", "Ice Shot Deadeye Survived 1.0, Updated League Starter Guide", "OBQQ1RGUwNs", "19:19", "1.0", "Ice Shot + Snipe. Pisni [leveling](https://mobalytics.gg/poe-2/builds/ice-shot-deadeye-leveling-guide) in [endgame](https://mobalytics.gg/poe-2/builds/ice-shot-deadeye)."),
    ]),
    ("Za primerjavo starterjev", [
        ("Fubgun", "1.0 League Start Tier List, Going over The Best Starters", "fJQnG0HP9vQ", "16:32", "1.0", "Kje je Deadeye med vsemi starterji."),
        ("P4wnyhof", "I Tested 8 PoE 2 1.0 Starters. The Patch Notes Killed One", "JyKH1gUvn3E", "21:29", "1.0", "Primerjava osmih starterjev."),
        ("Dopamine Hunter", "7 Reasons You NEED to Play Lightning Arrow Ranger!", "LyYCxcko-og", "8:28", "1.0", "Kratek pregled, zakaj Lightning Arrow."),
        ("Nova Gaming", "12 Best Starter Builds for Busy Dads", "ZCPDaQFc4lU", "14:27", "1.0", "Če imaš malo časa za igranje."),
    ]),
    ("Celoten run in starejši", [
        ("P4wnyhof", "PoE 2 1.0 Preparation - Ranger Act 1 to 4 in 5 Hours?", "fiBs7BZmn50", "4:45:54", "1.0", "Posnetek celega runa z Rangerjem: dobro za ogled posameznih zon."),
        ("GuyThatDies", "Ice Shot Ranger: Level 1 to Maps in 3:57", "26VqzBJ98VA", "", "0.5.5", "Speedrun kampanje. Pred 1.0: Ice Shot je bil takrat šele na levelu 31."),
        ("Spud the King", "I Made Ranger Leveling EASY in POE2 0.5", "nZu-hiOedXE", "", "0.5", "Verzija z enim gumbom. Pred 1.0, uporabi samo kot idejo."),
        ("NOSTRO (francosko)", "Ice Shot Deadeye, Guide complet", "QPlqnjZecBw", "20:16", "1.0", "Ice Shot vodič v francoščini."),
    ]),
]
VIDEO_NOTE = ("Naslove, kanale in povezave smo preverili {date}; videov nismo pogledali v celoti, zato je opis povzet po naslovu in pisnem vodiču.").format(date=DATE)

SOURCES = [
    ("Fubgun: Lightning Arrow Deadeye (1.0)", "https://mobalytics.gg/poe-2/builds/lightning-arrow-farmer-fubgun"),
    ("Fubgun: Lightning Arrow leveling (1.0)", "https://mobalytics.gg/poe-2/builds/fubgun-deadeye-leveling"),
    ("Fubgun: Ice Shot Deadeye (1.0)", "https://mobalytics.gg/poe-2/builds/ice-shot-deadeye"),
    ("Maxroll: Lightning Arrow Deadeye (11. 12.)", "https://maxroll.gg/poe2/build-guides/lightning-arrow-deadeye"),
    ("Maxroll: Lightning Arrow leveling (0.5.5)", "https://maxroll.gg/poe2/build-guides/lightning-arrow-deadeye-leveling-build-guide"),
    ("poe2db: Lightning Arrow", "https://poe2db.tw/us/Lightning_Arrow"),
    ("poe2db: Lightning Rod", "https://poe2db.tw/us/Lightning_Rod"),
    ("poe2db: Ice Shot", "https://poe2db.tw/us/Ice_Shot"),
    ("poe2db: Snipe", "https://poe2db.tw/us/Snipe"),
    ("PoE2 Wiki: Projectile behaviour", "https://www.poe2wiki.net/wiki/Projectile_behaviour"),
    ("Uradne 1.0.0 patch notes", "https://pathofexile2.com/community/post/683"),
]
