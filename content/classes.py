"""Classi in ascendancyji (1.0). Vsebina v gaming slovenščini, imena iz igre v angleščini.

Nodi obstoječih ascendancyjev pridejo samodejno iz uradnega 1.0 treeja (tools/tree.py) + spremembe iz patch notes.
Za nove ascendancyje (Knight, Master at Arms, Assassin, Infiltrator) so nodi zapisani tukaj v slovenščini.
"""

CLASSES = [
    {
        "id": "warrior", "name": "Warrior", "attrs": ["str"], "letter": "W",
        "weapons": "One-hand in two-hand mace, shieldi (Tower Shield)",
        "start": "Spodaj levo na treeju; tree deli z Druidom (totemi)",
        "tagline": "Težki slami, potresi, warcryji in neuničljiv armour.",
        "desc": "Warrior je počasen, a izredno tanky: mace, slami, ki sprožajo Aftershocke, Heavy Stun in Armour Break na mobih. "
                "V 1.0 dobi 22 novih nodov za fissure in 37 novih za toteme. Odlična izbira za prvi char, ker veliko odpusti.",
        "leveling": "{{g:Rolling Slam}} in {{g:Boneshatter}} od levela 1, {{g:Earthquake}} za večje packe, {{g:Infernal Cry}} za dodaten damage, {{g:Shield Wall}} za defence s shieldom.",
        "ascendancies": [
            {"name": "Titan", "focus": "Slami, Aftershocki, ogromno life in armourja",
             "summary": "Najpreprostejši Warrior: 15 % več life, 50 % več armourja z body armourja in večji efekt small passivov. "
                        "Earthbreaker v 1.0 da 35 % *Surpassing* možnost za dodaten Aftershock, Mountain Splitter pa vsak tretji slam razširi v 3 dodatne Aftershocke. "
                        "Idealen za league start s slami."},
            {"name": "Warbringer", "focus": "Totemi, shield, warcryji, Jade armour",
             "summary": "Tank s shieldom in totemi. Wooden Wall v 1.0 preusmeri **30 %** damage na najbližji totem (prej 20 %), Turtle Charm zmanjša damage blockanih hitov na 15 %. "
                        "Answered Call doda totem in summona Ancestral Spirits, ki so v 1.0 dobili dodatne efekte. Prvi Maxroll vodič za 1.0 je prav Shield Wall Warbringer."},
            {"name": "Smith of Kitava", "focus": "Fire attacki, kovanje weapona, prilagodljiv body armour",
             "summary": "Smith, ki svoj body armour spremeni v vir defenca (resi, life, Spirit, armour proti chaosu …). "
                        "V 1.0 Fire Spell on Hit daje socketanim spellom 20–400 % več damage, Manifest Weapon pa 50 % več damage. Dober za melee, ki ob hitih proži fire spelle."},
        ],
    },
    {
        "id": "ranger", "name": "Ranger", "attrs": ["dex"], "letter": "R",
        "weapons": "Bowi in quiverji; v 1.0 lahko z Arcane Archery nosiš tudi wand",
        "start": "Zgoraj desno; tree deli s Huntress",
        "tagline": "Bow, speed in projectili, ki clearajo cel ekran.",
        "desc": "Ranger je klasičen bow class z Evasionom in speedom. V 1.0 dobi nov keystone **Arcane Archery** (wand ob bowu, a 50 % manjši bonusi wanda) "
                "in 35 novih nodov za flaske. Crit je v 1.0 močno nerfan, zato so elemental bow buildi varnejša izbira kot čisti crit buildi.",
        "leveling": "{{g:Lightning Arrow}} od začetka, {{g:Escape Shot}} za beg, {{g:Ice Shot}} za single target, {{g:Poisonburst Arrow}} za poison builde, {{g:Barrage}} za bosse.",
        "ascendancies": [
            {"name": "Deadeye", "focus": "Več projectilov, Tailwind, Frenzy Charge, Marki",
             "summary": "Najbolj priljubljen bow ascendancy: Endless Munitions doda projectile, Gathering Winds da Tailwind (speed), Mirage Deadeye in Called Shots pa avtomatizirata dodatne shote in Marke. "
                        "V 1.0 je ostal skoraj nespremenjen, kar ga dela za varno izbiro."},
            {"name": "Pathfinder", "focus": "Flaski in Concoction skilli, poison, speed",
             "summary": "Flask specialist: Concoction skilli (Explosive, Shattering, Fulminating, Bleeding) mečejo flaske namesto arrowov. "
                        "V 1.0 so **vsi Concoction skilli močno buffani** (Explosive Concoction 100–408 % Added Damage effectiveness), Running Assault ima 40 % manjši movement penalty, "
                        "tree pa dobi 35 novih flask nodov. Eden najbolj buffanih ascendancyjev v 1.0."},
        ],
    },
    {
        "id": "huntress", "name": "Huntress", "attrs": ["dex", "str"], "letter": "H",
        "weapons": "Speari in Buckler shieldi",
        "start": "Zgoraj desno ob Rangerju",
        "tagline": "Spear za blizu in daleč, Parry in Azmeri spiriti.",
        "desc": "Huntress meče in zabada speare, uporablja Parry z Bucklerjem in ima ogromno mobilityja. V 1.0 dobi 31 novih nodov. "
                "Bleed je v 1.0 močnejši (30 % magnitude, 8 s na monstrih), a ga je težje nanesti, kar odpira nove builde.",
        "leveling": "{{g:Twister}} in {{g:Whirling Slash}} od začetka, {{g:Lightning Spear}} od levela ~6, {{g:Rake}} za bleed, {{g:Spearfield}} za packe, {{g:Disengage}} za beg.",
        "ascendancies": [
            {"name": "Amazon", "focus": "Accuracy v crit, Elemental Surge, weak pointi",
             "summary": "Accuracy nad 100 % se pretvori v crit chance, Penetrate doda physical damage glede na Accuracy weapona, Predatory Instinct pa razkrije weak pointe na bossih (50 % več damage). "
                        "Lightning Spear Amazon je bil eden najmočnejših buildov 0.5 in ostaja odličen tudi v 1.0."},
            {"name": "Ritualist", "focus": "Dodaten ring, charmi, Blood Boil, žrtvovanje rare monstrov",
             "summary": "Nenavaden ascendancy: +1 ring, 25 % večji efekt ringov in amuletov, več charmov in Ritual Sacrifice (prevzameš mode rare monstra). "
                        "V 1.0 je Blood Boil predelan (Corrupted Blood). Najmočnejši z dobrim gearom, zato bolj za drugi char."},
            {"name": "Spirit Walker", "focus": "Companioni, zveri, Azmeri spiriti",
             "summary": "Tameaš unique zveri (v 1.0 dve novi: The Vermin Lord in Siro, the Tortured Beast), dobiš medveda Wild Protector in sove za Primal Bounty. "
                        "Odličen za igranje s companioni; Twister Spirit Walker je bil med najboljšimi starterji."},
        ],
    },
    {
        "id": "mercenary", "name": "Mercenary", "attrs": ["str", "dex"], "letter": "M",
        "weapons": "Crossbowi; v 1.0 grenade tudi z drugimi weaponi (Trarthan Ingenuity)",
        "start": "Spodaj desno; tree deli z novim Duelistom",
        "tagline": "Crossbowi, grenade in različne vrste ammota.",
        "desc": "Mercenary strelja s crossbowom, ki ga polniš z različnim ammom, in meče grenade. "
                "V 1.0 so crossbowi spremenjeni (attack speed, implicit modi), two-hand weaponi pa naredijo ~1,3× damage one-hand weapona (prej 1,4×). Nov keystone **Trarthan Ingenuity** dovoli grenade s katerimkoli weaponom, a porabi 10 chargev mana flaska.",
        "leveling": "{{g:Permafrost Bolts}} in {{g:Fragmentation Rounds}} od začetka, {{g:Explosive Grenade}} in {{g:Gas Grenade}} za packe, {{g:Shockburst Shards}} za lightning, {{g:Armour Piercing Rounds}} za bosse.",
        "ascendancies": [
            {"name": "Tactician", "focus": "Artillery (Supporting Fire), bannerji, Pin",
             "summary": "Najmočnejši Mercenary za league start: Unleash Hell! da Supporting Fire (topničarji, ki streljajo na ukaz), Cannons, Ready! doda totem, A Solid Plan pa prepolovi reservation permanentnih buffov. "
                        "V 1.0 Whoever Pays Best podvoji maksimum Glory; neomejeni bannerji so zdaj default za vse."},
            {"name": "Witchhunter", "focus": "Culling, Sorcery Ward, Concentration",
             "summary": "Lovec na čarovnice: Culling Strike, Decimating Strike in lomljenje Concentration mobov. "
                        "V 1.0 ima Sorcery Ward **nizek cap** (največ 5000 namesto 32000), zato je defence bolj odvisen od geara."},
            {"name": "Gemling Legionnaire", "focus": "Gemi, atributi, gem quality",
             "summary": "Socketani gemi dajejo dodatne efekte glede na quality in barvo. V 0.5.5 je bil najmočnejši, v 1.0 pa so bonusi Advanced Thaumaturgy **večinoma nerfani**. "
                        "Še vedno zelo fleksibilen, a ne več samoumeven S-tier."},
        ],
    },
    {
        "id": "monk", "name": "Monk", "attrs": ["dex", "int"], "letter": "Mo",
        "weapons": "Quarterstaffi, unarmed",
        "start": "Zgoraj na sredini; tree deli z novim Shadowom",
        "tagline": "Hitri hiti s quarterstaffom, combo in elementi.",
        "desc": "Monk je hiter melee z Evasionom in Energy Shieldom, gradi Combo in Power Charge. "
                "V 1.0 Combo vedno pade po 6 sekundah, Shadow pa prinese 166 novih nodov v njegov del treeja.",
        "leveling": "{{g:Tempest Flurry}} in {{g:Ice Strike}} (Quarterstaff), {{g:Falling Thunder}} z Power Charge, {{g:Glacial Cascade}} za packe, {{g:Storm Wave}} za razdaljo.",
        "ascendancies": [
            {"name": "Invoker", "focus": "Elemental melee, ailmenti, Unbound Avatar",
             "summary": "V 1.0 buffan: I am the Blizzard/Thunder dasta 15 % extra damage (prej 10 %), Unbound Avatar 50 % več elemental damage in ves damage šteje za ailmente, "
                        "Elemental Expression je zdaj attack. Odlična izbira za Ice Strike ali Tempest Flurry."},
            {"name": "Acolyte of Chayula", "focus": "Chaos, Darkness namesto Spirita, nov companion",
             "summary": "V 1.0 velik rework: Order of the Keepers da companiona Keeper of the Flame (uporablja tvoje Quarterstaff attacke), "
                        "Herald of the Dreamer da Herald of Chayula (Decay in chaos eksplozije), Unravelling je izbira med 4 možnostmi. Inner Turmoil (Volatility) je odstranjen."},
            {"name": "Martial Artist", "focus": "Combo, Hollow tehnike, rune na telesu",
             "summary": "Hollow Form, Hollow Focus in Hollow Resonance ustvarjajo astralne kopije in zvonove; Runic Meridians doda sockete za rune. "
                        "Hollow Form Whirling Assault je bil S-tier v 0.5.5; v 1.0 med Hollow Form ne dobivaš Power Chargev, Fist of Stone pa je malo nerfan."},
        ],
    },
    {
        "id": "sorceress", "name": "Sorceress", "attrs": ["int"], "letter": "S",
        "weapons": "Wandi, Staff, Focus",
        "start": "Zgoraj levo; tree deli z Witch",
        "tagline": "Elemental spelli, Infusioni in čas.",
        "desc": "Sorceress obvlada fire, cold in lightning; spelli nabirajo in porabljajo Infusione za močnejše efekte. "
                "V 1.0 so +level modi nerfani (niso več edina izbira), rune v wandih in Staffih pa močnejše (npr. 12–18 % extra elemental damage).",
        "leveling": "{{g:Spark}} od levela 1, {{g:Frostbolt}} in {{g:Ice Nova}} za kombo, {{g:Flame Wall}} za fire, {{g:Arc}} za lightning, {{g:Comet}} pozneje.",
        "ascendancies": [
            {"name": "Stormweaver", "focus": "Arcane Surge, Shock in Chill, elemental nevihte",
             "summary": "Stalen Arcane Surge (v 1.0 traja 8 s), Elemental Storm ob spell critu, dvojni Shock ali Chill na tarči. "
                        "Klasika za Spark, Arc in Ice Nova; v 1.0 brez sprememb na samem ascendancyju."},
            {"name": "Chronomancer", "focus": "Čas: Time Freeze, Temporal Rift, ponavljanje spellov",
             "summary": "Ustavljanje časa (Time Freeze), rewind v preteklost (Temporal Rift resetira life in mano), Now and Again ponovi spelle. "
                        "Phased Form da 30 % manj prejetega damage. Varna defenzivna izbira za spelle z Repeat/Echo."},
            {"name": "Disciple of Varashta", "focus": "Djinni (minioni), Energy Shield, Time-Lost jeweli",
             "summary": "Summonaš tri Djinne (Navira, Kelari, Ruzhan) s commandi, ES se šteje v armour. Disciple Minion je bil S-tier starter v 0.5.5. "
                        "V 1.0 Kelari's Malediction skalira s Cooldown Recovery, Ruzhan's Trap pa se zdaj imenuje Ruzhan's Gambit."},
        ],
    },
    {
        "id": "witch", "name": "Witch", "attrs": ["int"], "letter": "Wi",
        "weapons": "Wandi, Sceptre (minioni), Staff, Focus",
        "start": "Zgoraj levo ob Sorceress",
        "tagline": "Minioni, chaos, kri in demonski fire.",
        "desc": "Witch je class za minione, chaos in curse. V 1.0 dobi novo mehaniko **Decay** (Contagion, Essence Drain, Profane Ritual jo nanesejo, Soul Extraction jo porabi), "
                "23 novih nodov za physical spelle in Pin ter 12 za Decay. Archon of Undeath zdaj velja le za Undead miniona.",
        "leveling": "{{g:Skeletal Warrior}} + {{g:Bone Blast}} (Sceptre) ali {{g:Contagion}} + {{g:Essence Drain}}; {{g:Raging Spirits}} za fire spelle, {{g:Unearth}} za hitre miniona.",
        "ascendancies": [
            {"name": "Infernalist", "focus": "Fire spelli, hellhoundi, Demon Form",
             "summary": "V 1.0 velik rework: Pyromantic Pact je zdaj skill (spelli porabijo več mane in dodajo fire damage glede na trenutno mano), Loyal Pack da 2 dodatna Infernal Houndsa, "
                        "Vassal of K'Tash summona Demon Magusa, ki casta tvoje spelle, Infernal Covenant pa izbiro med tremi pakti. Odstranjeni Bringer of Flame, Grinning Immolation in Seething Body."},
            {"name": "Blood Mage", "focus": "Kri: life namesto mane, Leech, curse",
             "summary": "Spelli stanejo life, 20 % spell damage kot Leech. V 1.0 trije novi skilli: Dominate (curse, ki ubite mobe začasno spremeni v tvoje miniona), "
                        "Exsanguinate (krvne vitice, ki chainajo, Corrupted Blood) in Blood Reservoir (nabira Leech in ga sprosti naenkrat). Gore Spike je odstranjen."},
            {"name": "Lich", "focus": "Energy Shield, curse, Unholy Might, jewel v Phylactery",
             "summary": "Eternal Life (life se ne spreminja, dokler imaš ES), neskončen curse in dodaten curse, 40 % več spell damage za Power Charge. "
                        "Odlična baza za chaos (Essence Drain, Contagion) z novo mehaniko Decay."},
            {"name": "Abyssal Lich", "focus": "Umbral Souls, skeletoni, Abyss",
             "summary": "Abyss verzija Licha. **Umbral Well** zamenja skeletone za buffe: skeleton gemi ne summonajo minionov, ampak ti dajo Umbral Souls (npr. Frost Mage 10 % damage kot extra Cold, Cleric 15 % več ES). "
                        "**Steward of Kulemak** porabi Power Charge in ponovi tvoj damaging spell. Za vojsko skeletonov je zato boljši navaden Lich."},
        ],
    },
    {
        "id": "druid", "name": "Druid", "attrs": ["str", "int"], "letter": "D",
        "weapons": "Talismani, Staff; shapeshift v medveda, volka in wyverna",
        "start": "Spodaj na sredini; tree deli z Warriorjem",
        "tagline": "Shapeshift, vulkani, nevihte in totemi.",
        "desc": "Druid se shapeshifta v živali (Bear, Wolf, Wyvern) in uporablja nature spelle: Volcano, Entangle, Thunderstorm. "
                "V 1.0 dobi 37 novih nodov za toteme (skupaj z Warriorjem) in 5 za Recoup.",
        "leveling": "{{g:Volcano}} in {{g:Entangle}} od začetka, {{g:Furious Slam}} in {{g:Rampage}} kot medved, {{g:Thunderstorm}} za lightning, {{g:Wing Blast}} za razdaljo.",
        "ascendancies": [
            {"name": "Oracle", "focus": "Totemi, alternativne poti po treeju, usoda",
             "summary": "The Unseen Path odpre skrite node, Entwined Realities dovoli node brez povezave. V 1.0 Harmony Within da totem skillom 50 % več cost efficiency, "
                        "Forced Outcome pa manj crit damage za zgrešen crit. Grim Pillars Spell Totem Oracle je bil S-tier starter."},
            {"name": "Shaman", "focus": "Rage za spelle, Apocalypse, elemental prilagajanje",
             "summary": "Rage poveča spell damage (Druidic Champion), Turning of the Seasons da Exposure (v 1.0 po defaultu -30 % resi!), Apocalypse pa sproži močne elemental spelle. "
                        "Dober defence proti elementom (Reactive Growth)."},
        ],
    },
    {
        "id": "duelist", "name": "Duelist", "attrs": ["str", "dex"], "letter": "Du", "new": True,
        "weapons": "Swordi: one-hand (tudi dual wield) in two-hand – v 1.0 več kot 40 novih baz",
        "start": "Spodaj desno; deli začetek z Mercenaryjem (140 novih nodov)",
        "tagline": "Nov class: swordi, stance, Parry in bleed.",
        "desc": "**Nov class v 1.0.** Duelist se bori s swordi, menja stance (Ready, Blood, Sand), uporablja Parry in Frenzy Charge. "
                "Skilli: {{g:Cyclone}}, {{g:Perforate}}, {{g:Haemorrhage}}, {{g:Charged Slash}}, {{g:Worldcutter}}, {{g:Rain of Steel}}, {{g:Blade Plunge}}, {{g:Earthrend}}, {{g:Engage}} in drugi. "
                "Nov keystone **Emergency Aid** da companionom tvoje life flaske; **Dance with Death** je v 1.0 odstranjen.",
        "leveling": "Prvi Uncut gem (lvl 1): {{g:Charged Slash}}, {{g:Sand Scour}} ali {{g:Engage}} (Frenzy Charge po Parryju). Uncut gem lvl 3: {{g:Earthrend}} in {{g:Intimidate}}; lvl 5: {{g:Rending Dash}} za movement in {{g:Blade Plunge}} za bosse; lvl 7: {{g:Cyclone}} in {{g:Blood Rage}}; lvl 11: {{g:Worldcutter}}.",
        "ascendancies": [
            {"name": "Knight", "new": True, "focus": "Squire, bannerji, Liberator's Chariot",
             "summary": "Leader na bojišču: summona **Squire** companiona, ki mu daš weapon in armour in uporablja tvoje melee skille. "
                        "Bannerlord da izbiro enega od petih bannerjev (Maraketh, Karui, Vaal, Ezomyte, Kalguuran), Glorious Entrance pa chariot Liberator's Chariot za Stun. "
                        "Honourbound ob Valour sproži Waves of Justice.",
             "nodes": [
                 ("Esteemed Mentor", "Grants Skill: Summon Squire – companion, ki je level nižji od tebe, nosi gear, ki mu ga daš (Non-Talisman Melee Martial Weapons), in uporablja Melee attacke, Warcrye in Marke; 20 % več damage za vsak različen skill v zadnjih 8 s, 80 % manj prejetega damage."),
                 ("Bannerlord", "Izberi enega: Maraketh Standard (vrtinci, Blind, Slow), Karui Standard (stebri iz zemlje, ki jih Warcry razbije v Slam), Vaal Standard (Blood Ground, Corrupted Blood), Ezomyte Standard (banner nanese socketan curse), Kalguuran Standard (rune z Electrocution)."),
                 ("Glorious Entrance", "Grants Skill: Liberator's Chariot – pri polni Glory channelaš vožnjo s chariotom: 400 % več Stun buildupa, eksplozije ob trku, na koncu postavi banner."),
                 ("Lead the Crusade", "Skilli, ki rabijo Glory, generirajo 3 Glory na 2 s. Izbira: 15 % več damage, ko je blizu en rare/unique mob, in 15 % manj prejetega damage, ko si obkoljen – ali obratno."),
                 ("Honourbound", "Grants Skill: Honourbound Blade – Valour (4 na 2 s ob rare/unique mobu, 4 na 10 porabljene Glory); pri polnem Valour tvoji Strike skilli sprožajo Waves of Justice."),
                 ("Oathsworn", "Ko postaneš Honourbound, dobiš naključen non-damaging Shrine buff za 20 s."),
                 ("Righteous Bastion", "Dobiš Guard za 4 s v višini 25 % blockanega damage."),
             ]},
            {"name": "Master at Arms", "new": True, "focus": "Tretji weapon set, vrženi weaponi (fire, cold, lightning), Weapon Mastery",
             "summary": "Duelist, ki zna uporabljati vse weapone. **Manifold Master** da dodaten weapon set in brezplačno Weapon Mastery za vsak set. "
                        "**Lessons in War** ponudi tri skille, pri katerih weapon vržeš na tla in ga izkoriščaš s Strikei, Slami ali projectili: fire (Redblade), cold (Mutewind) ali lightning (Brinerot). "
                        "Izbrani skill odklene svoje štiri node. Opisi so iz uradnega 1.0 treeja.",
             "nodes": [
                 ("Manifold Master", "Dodaten weapon set; za vsak set izbereš eno brezplačno Weapon Mastery. 20 % manjši attribute requirementi za Martial weapone, 6 passive pointov postane Weapon Set pointi."),
                 ("Weapon Mastery", "Izbiraš med sedmimi: Ruin (Strikei delajo Splash, dodaten Empowered attack od Warcryja), Determination (Intimidate on kill, daljši Parry debuff), Pinpoint (20 % more Ignite duration, hitrejši cooldowni), "
                                    "Bombardment (ponovitve attackov, Chain, +1 poison), Conviction (physical hit damage je Lucky, Leech iz Blood Lossa), Consideration (+15 % Block, 10 % več Spirita), Malice (Empowered attacki nanesejo Impale, Ambush Corrupted Blood)."),
                 ("Lessons in War", "Izbira: **Forge of the Molten One** (fire krogla; ob njej dobivaš Redblade-Forged, ki ga Strikei porabijo za flare, Slami v kroglo sprožijo izbruh lave), **Tempest of the Snowy Peaks** (cold; projectili skozi tempest se kopirajo), "
                                    "**Conduit of the Stormy Seas** (lightning; Strikei v conduit summonajo Living Conduite, projectili sprožijo Brinerot Arc). Z vrženim weaponom ne moreš napadati, dokler ga ne pokličeš nazaj."),
                 ("Fire nodi (Redblade)", "Forged in Pain, Heat Mirage (mirage ponovi Strike), From the Ashes (Ignite se širi na bližnje mobe), Molten Offering (added fire damage v višini 30 % fire damagea vrženega weapona)."),
                 ("Cold nodi (Mutewind)", "Myriad Flurry (3 tempesti z manj durability), Avalanche (uničen tempest sproži Icy Slam), One with Winter (Freeze lahko porabiš enkrat več), Mountain's Favour (added cold damage, 30 %)."),
                 ("Lightning nodi (Brinerot)", "Deadly Current (dodaten Chain, dva conduita), Lightning Strikes (Strike ob conduitu sproži Brinerot Arc), The Storm Lord (lightning hiti gradijo Electrocute, electrocutane tarče so Shockane), Tsoatha's Blessing (added lightning damage, 30 %)."),
                 ("Formative Years", "Izbira: Blades of the Blackguard (Slami sprožijo lightning rezila), Blood of the Arena (physical hiti povzročijo Blood Loss in Leech) ali Sand of the Dunes (Heavy Stun sproži Sand Disk; disk sam ne more Stunati)."),
                 ("Defensive Styles", "Izbira: Rage zmanjša izgubo lifea od hitov (do 50 %, nato jo izgubiš čez 4 s), Life Leech gre čez maximum life, ali Deflect hitov, če nedavno nisi Deflectal (da Frenzy Charge)."),
                 ("Traditions of Combat", "Izbira kulture: Karui (+200 life, Guard ob uporabi mana flaska), Vaal (Aggravate Bleeding, Leech tudi iz fire damagea) ali Maraketh (cold hiti prispevajo k Ignite, 15 % več Strengtha)."),
             ]},
        ],
    },
    {
        "id": "shadow", "name": "Shadow", "attrs": ["dex", "int"], "letter": "Sh", "new": True,
        "weapons": "Daggerji in trapi – v 1.0 več kot 40 novih baz",
        "start": "Zgoraj na sredini; deli začetek z Monkom (166 novih nodov)",
        "tagline": "Nov class: daggerji, trapi, Stealth in Shade.",
        "desc": "**Nov class v 1.0.** Shadow se skriva v Stealthu, napada iz zasede (Ambush), postavlja trape in ustvarja Shade, ki ponavljajo njegove attacke. "
                "Darkness je nov resource: Ambush attacki porabijo vso Darkness za več damage. Nov keystone **Embrace the Night** (brez Spirita, Nightguard 100 + 10 na level absorbira damage).",
        "leveling": "Prvi Uncut gem (lvl 1): {{g:Viper Strike}}, {{g:Ethereal Knives}}, {{g:Freezing Trap}} ali {{g:Shroud}} (Stealth). Uncut gem lvl 3: {{g:Pestilent Volley}}; lvl 5: {{g:Fire Trap}}; lvl 7: {{g:Whirling Blades}}; lvl 9: {{g:Detonate}}.",
        "ascendancies": [
            {"name": "Assassin", "new": True, "focus": "Killanje rarov, Necrotic Poison, Killstreak, Stealth",
             "summary": "Assassin, ki postaja močnejši z vsakim killom: **Killstreak** v vsaki zoni odklepa bonuse (od 25 do 1000 killov), Reaper's Touch omogoča Culling Strike na normal mobih, "
                        "Lethal Venom pa prinese Necrotic Poison (ne šteje v poison limit). Bloodstalker in Assassin's Mark za bosse, Into the Shadows za Stealth ob hitu.",
             "nodes": [
                 ("Soul Collector", "1 Killstreak na Power ubitega monstra. Milestoni v zoni: 25 = 15 % več Evasion in ES; 60 = 20 Reaper's Touch; 100 = 5 life na Opening Blow; 150 = Haunted; 250 = 8 % hitrejši skilli; 400 = Intimidate on kill; 600 = crit chance do 40 %; 800 = višji threshold za Opening Blow; 1000 = Culling Strike proti uniquom."),
                 ("Reaper's Touch", "1 Reaper's Touch na Power ubitega rare/unique monstra (do 100), 15 % več damage proti uniquom; zadeti normal ali magic mobi dobijo Culling Strike z neskončnim thresholdom."),
                 ("Lethal Venom", "Poisoni tickajo 30 % hitreje; na poisoned tarče ne moreš nanesti navadnega poisona, ob izteku pa ima 50 % chance, da postane Necrotic Poison (16 s, trajanje se ne skalira)."),
                 ("Prospero's Blade", "Odklene Soul Contracts; unique bossi dropajo Prospero's Coins; nosiš lahko do 2 coina."),
                 ("First Blood", "Grants Skill: Bloodstalker – greš v Stealth in pustiš Shade; označiš tarčo, kill te heala (15 % life) in sproži krvav dagger."),
                 ("Marked for Death", "Grants Skill: Assassin's Mark – Mark poveča Immobilisation buildup; ko tarčo immobiliziraš, dobi 10 Critical Weakness."),
                 ("Dark Fortune", "3 Darkness na sekundo; Darkness Remnanti dajo tudi 5 Shadowcloak (vsak stack -1 physical damage od hitov)."),
                 ("Into the Shadows", "Grants Skill: Into The Shadows (ob hitu greš v Stealth, nastane Shade, mobi te težje zaznajo). Izbira: v Stealthu Deflectaš vse hite ali pa Deflectani hiti ne prekinejo Stealtha."),
             ]},
            {"name": "Infiltrator", "new": True, "focus": "Trapi, cooldowni, Detonatorji, Neurotoxin",
             "summary": "Tat in trap specialist: Expert Planning da 30 % hitrejši cooldown in +1 use za non-instant skille, Leave No Trace naredi fire area skille za Detonatorje (20 % več damage). "
                        "The Grand Heist ponudi izbiro (Maligaro's Perfection, Izaro's Prototype ali Cadigan's Masterwork), cilji (Targets) pa Dart Traps, Neurotoxin ali Runic Ward.",
             "nodes": [
                 ("Stolen Sight", "Blindani mobi imajo 30 % manj crit chancea; ko je blindan mob v Presence, dobiš Stolen Sight (20 % več Accuracy in Evasion, 30 % več crit chancea)."),
                 ("Leave No Trace", "Non-duration fire area skilli so Detonatorji; skilli, ki jih ti sprožijo, naredijo 20 % več damage."),
                 ("Expert Planning", "30 % hitrejši Cooldown Recovery; non-instant skilli imajo +1 cooldown use."),
                 ("Perfect Crime", "Grants Skill: Scapegoat (ob hitu nastane Shade); 20 % damage od hitov tanka najbližji Shade."),
                 ("Target: Maligaro's Workshop", "Impale je Spectral (doda chaos damage in eksplozijo ob extractu); chaos area damage ob extractu nanese Neurotoxin (immobilize 5 s, 20 % več chaos damage)."),
                 ("The Grand Heist", "Izberi: Maligaro's Perfection (item, Level 1 Maligaro's Extraction, dodaten Impale), Izaro's Prototype (totem, ki postavlja trape in jih periodično detonira) ali Cadigan's Masterwork (Verisium Sentry z naključnimi rune modi)."),
                 ("Target: The Lord's Labyrinth", "Grants Skill: Dart Traps – ko detoniraš Hazarde, izstrelijo poison in maim darte v križ."),
                 ("Target: Cadigan's Forge", "Runic Ward glede na armour/Evasion/ES body armourja; izbrani skill (Leylines, Remnants of Kalguur, Conductive Runes ali Fragments of the Past) brez reservationa."),
             ]},
        ],
    },
]
