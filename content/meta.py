"""Meta pred izidom: primerjava naših tierov s tier listami in creatorji (stanje 10. 12. 2026).

Igra izide 11. 12. ob 20:00, zato ladder podatkov (poe.ninja) še ni. Po izidu to zamenjamo s pravimi podatki.
"""

DATE = "10.–11. 12. 2026"

SOURCES = [
    ("Geeky Inc: tier list 1.0", "https://www.geekyinc.com/path-of-exile-2-tier-list-1-0-classes-ascendancies/",
     "vse ascendancyje, posodobljeno po patch notes (8. 12.)"),
    ("Geeky Inc: 6 varnih starterjev", "https://www.geekyinc.com/path-of-exile-2-best-league-starter-builds-1-0/",
     "izhodišče je Maxroll tier list iz 0.5.5"),
    ("Evergamer: starter za vsak class", "https://poe2.evergamer.com/best-1-0-starter-build-for-each-class-as-of-dec-9-2026",
     "povzetek ocen CrimsonCasts in Nova Gaming (10. 12.)"),
    ("Mobalytics: Cyclone / Worldcutter Master at Arms", "https://mobalytics.gg/poe-2/builds/cyclone-duelist-build-leveling-starter",
     "Ronarray, 11. 12., v izdelavi"),
    ("Guides Factory: Master at Arms", "https://guides-factory.com/guides/poe2-master-at-arms-build",
     "two-hand sword starter, 10. 12."),
]

SAFEST = (
    "Viri se najbolj strinjajo pri teh starterjih: **Djinn Disciple of Varashta**, **Shield Wall Warbringer**, "
    "**Titan**, **Pathfinder** (Concoction) in **Deadeye** (creatorji raje Ice Shot kot Lightning Arrow). "
    "Za **Duelista** in **Shadowa** so 10. 12. vsi svetovali, da ju igraš kot drugi char, ker številke ascendancyjev še niso bile znane. Zdaj so, a v ligi ju še nihče ni preizkusil."
)

# slug -> (prejšnji tier ali None, kaj pravijo viri)
ROWS = {
    "boneshatter-titan": (None, "Geeky: S. Earthbreaker Aftershock 25 → 35 %; slam buildi so boljši od fissure buildov."),
    "shield-wall-warbringer": ("A", "Geeky: 2. najvarnejši starter, buffana skill in ascendancy. Evergamer: Start, S."),
    "manifest-weapon-smith": ("B", "Geeky: A, Manifest Weapon ima 50 % more damage."),
    "lightning-arrow-deadeye": ("S", "Deadeye je S, a creatorji raje igrajo Ice Shot (A). CrimsonCasts ima Lightning Arrow za najšibkejši bow build. Fubgun in Maxroll sta vodiča posodobila za 1.0 (11. 12.). V 1.0 je dobil 100 % base attack speed."),
    "ice-shot-deadeye": (None, "A med creatorji in pogostejša izbira kot Lightning Arrow. Fubgun ga ima za najboljši bow build in ima svež 1.0 vodič; Icy Blast (Snipe) je nerfan, Ice Shot pa dobiš že na levelu 14."),
    "explosive-concoction-pathfinder": (None, "Geeky: S, največji zmagovalec patcha (added damage 70–185 % → 100–408 %). Evergamer: Start."),
    "lightning-spear-amazon": ("S", "Geeky: A; v patch notes skoraj nespremenjena (spear skilli slowajo 50 % namesto 70 %)."),
    "twister-spirit-walker": ("A", "Geeky: A (prej S), Twister je izpadel s seznama starterjev (nerf Primal Bounty). Evergamer: brez priporočila (nerf tamed beastov)."),
    "rake-bleed-ritualist": (None, "Geeky: C, Blood Boil je predelan okoli Corrupted Blood."),
    "supporting-fire-tactician": ("S", "Mnenja so deljena: Nova Gaming ga ima še vedno za S starter, CrimsonCasts za F (Muster zdaj šteje samo Undead minione). Geeky: A."),
    "grenade-gemling": (None, "Geeky: A (prej S), odstranjenih je 38 supportov. Maxroll 0.5.5: S."),
    "permafrost-witchhunter": (None, "Geeky: B, Sorcery Ward cap 32.000 → 5.000."),
    "ice-strike-invoker": (None, "Geeky: B (prej C). Evergamer: počakaj, A (Unbound Avatar 50 % more elemental damage)."),
    "whirling-assault-martial-artist": (None, "Geeky: 3. najboljši starter in najhitrejši melee start (A; Maxroll 0.5.5: S). Evergamer: počakaj, A."),
    "herald-chayula-acolyte": (None, "Geeky: A, rework je potrjen, številke še niso znane."),
    "spark-stormweaver": (None, "Geeky: B (ni v patch notes). Evergamer: počakaj, A (z Ice Nova in Frost Wall)."),
    "frostbolt-chronomancer": (None, "Geeky: C; Maxroll ga ima kot starter na D."),
    "djinn-disciple-of-varashta": (None, "Soglasje: najvarnejši 1.0 starter (Geeky S, Maxroll 0.5.5 S)."),
    "hound-magus-infernalist": ("S", "Geeky: A, rework (Demon Magus casta socketane spelle). Nova Gaming: zmagovalec patcha."),
    "essence-drain-lich": (None, "Geeky: A. Evergamer: Start, Essence Drain je močnejši na gem levelu 20 in 30."),
    "exsanguinate-blood-mage": (None, "Geeky: B, rework brez številk."),
    "comet-abyssal-lich": (None, "Abyssal Lich je rebalansiran; viri ga ne ocenjujejo posebej. Build je naš koncept iz uradnih opisov."),
    "spell-totem-oracle": (None, "Geeky: S (totemi buffani), a Grim Pillars je nerfan in Grim Pillars Oracle je izpadel s seznama starterjev."),
    "walking-calamity-shaman": (None, "Geeky: A. Evergamer: Start, B (Bear z Rampage)."),
    "cyclone-squire-knight": ("A", "Geeky: B* (začasno, ascendancy še ni znan). Evergamer: Start, Squire build je 'vsaj high B'."),
    "worldcutter-master-at-arms": (None, "Mobalytics (Ronarray) in Ulfhednar ga igrata za league start, oba s Cyclonom. Guides Factory: bossing 4/5, za začetnike 2/5. Vsi vodiči so napisani pred startom."),
    "fire-trap-infiltrator": (None, "Geeky: B* (začasno). Evergamer: počakaj, predvidoma S (s Freezing Trapom)."),
    "poison-assassin": (None, "Geeky: B* (začasno). Evergamer: Viper Strike in poison daggerji so zelo močni, za nove igralce A."),
}
