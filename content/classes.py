"""Razredi in ascendancyji (1.0). Vsebina v slovenščini, imena iz igre v angleščini.

Vozlišča obstoječih ascendancyjev pridejo samodejno iz poe2db (0.5) + 1.0 spremembe iz patch notes.
Za nove ascendancyje (Knight, Assassin, Infiltrator) so vozlišča zapisana tukaj (uradne slike dreves iz 1.0 patch notes).
"""

CLASSES = [
    {
        "id": "warrior", "name": "Warrior", "attrs": ["str"], "letter": "W",
        "weapons": "Enoročni in dvoročni maci, ščiti (Tower Shield)",
        "start": "Marauder (spodaj levo na drevesu); drevo deli z Druidom (totemi)",
        "tagline": "Težki udarci, potresi, bojni kriki in neuničljiv oklep.",
        "desc": "Warrior je počasen, a izredno trden: maci, slami (Slam), ki povzročajo Aftershocke, Heavy Stun in razbijanje oklepa sovražnikov. "
                "V 1.0 dobi 22 novih vozlišč za fissure in 37 novih za toteme. Odlična izbira za prvi lik, ker veliko odpusti.",
        "leveling": "{{g:Rolling Slam}} in {{g:Boneshatter}} od levela 1, {{g:Earthquake}} za večje skupine, {{g:Infernal Cry}} za dodatno škodo, {{g:Shield Wall}} za obrambo s ščitom.",
        "ascendancies": [
            {"name": "Titan", "focus": "Slami, Aftershocki, ogromno življenja in oklepa",
             "summary": "Najpreprostejši Warrior: 15 % več življenja, 50 % več oklepa s prsnega oklepa in večji učinek malih pasivk. "
                        "Earthbreaker v 1.0 da 35 % *Surpassing* možnost za dodaten Aftershock, Mountain Splitter pa vsak tretji slam razširi v 3 dodatne Aftershocke. "
                        "Idealen za league start s slami."},
            {"name": "Warbringer", "focus": "Totemi, ščit, bojni kriki, Jade oklep",
             "summary": "Tank s ščitom in totemi. Wooden Wall v 1.0 preusmeri **30 %** škode na najbližji totem (prej 20 %), Turtle Charm zmanjša škodo blokiranih udarcev na 15 %. "
                        "Answered Call doda totem in prikliče Ancestral Spirits, ki so v 1.0 dobili dodatne učinke. Prvi Maxroll vodič za 1.0 je prav Shield Wall Warbringer."},
            {"name": "Smith of Kitava", "focus": "Ognjeni napadi, kovanje orožja, prilagodljiv prsni oklep",
             "summary": "Kovač, ki svoj prsni oklep spremeni v vir obrambe (odpornosti, življenje, Spirit, oklep proti kaosu …). "
                        "V 1.0 Fire Spell on Hit daje 20–400 % več škode vstavljenim urokom, Manifest Weapon pa 50 % več škode. Dober za melee z ognjenimi uroki na udarec."},
        ],
    },
    {
        "id": "ranger", "name": "Ranger", "attrs": ["dex"], "letter": "R",
        "weapons": "Loki in tulci (Quiver); v 1.0 lahko z Arcane Archery nosiš tudi palico (Wand)",
        "start": "Zgoraj desno; drevo deli s Huntress",
        "tagline": "Lok, hitrost in projektili, ki počistijo cel zaslon.",
        "desc": "Ranger je klasičen lokostrelec z izmikanjem (Evasion) in hitrostjo. V 1.0 dobi novi keystone **Arcane Archery** (palica ob loku, a 50 % manjši bonusi palice) "
                "in 35 novih vozlišč za flaske. Kritični udarci so v 1.0 močno porezani, zato so elementarni loki varnejša izbira kot čisti crit buildi.",
        "leveling": "{{g:Lightning Arrow}} od začetka, {{g:Escape Shot}} za beg, {{g:Ice Shot}} za posamezne tarče, {{g:Poisonburst Arrow}} za strupene builde, {{g:Barrage}} za šefe.",
        "ascendancies": [
            {"name": "Deadeye", "focus": "Več projektilov, Tailwind, Frenzy Charge, oznake (Marks)",
             "summary": "Najbolj priljubljen lokostrelec: Endless Munitions doda projektil, Gathering Winds da Tailwind (hitrost), Mirage Deadeye in Called Shots pa avtomatizirata dodatne strele in oznake. "
                        "V 1.0 je ostal skoraj nespremenjen, kar ga dela za varno izbiro."},
            {"name": "Pathfinder", "focus": "Flaski in Concoction skilli, strup, hitrost",
             "summary": "Mojster flaskov: Concoction skilli (Explosive, Shattering, Fulminating, Bleeding) mečejo flaske namesto puščic. "
                        "V 1.0 so **vsi Concoction skilli močno okrepljeni** (Explosive Concoction 100–408 % učinkovitosti dodane škode), Running Assault ima 40 % manjšo kazen gibanja, "
                        "drevo pa dobi 35 novih flask vozlišč. Ena najbolj okrepljenih ascendancyjev v 1.0."},
        ],
    },
    {
        "id": "huntress", "name": "Huntress", "attrs": ["dex", "str"], "letter": "H",
        "weapons": "Sulice (Spear) in ščiti (Buckler)",
        "start": "Zgoraj desno ob Rangerju",
        "tagline": "Sulica za blizu in daleč, parry in Azmeri duhovi.",
        "desc": "Huntress meče in zabada sulice, uporablja Parry z Bucklerjem in ima ogromno mobilnosti. V 1.0 dobi 31 novih vozlišč. "
                "Bleed je v 1.0 močnejši (30 % magnitude, 8 s na pošastih), a ga je težje nanesti, kar odpira nove builde.",
        "leveling": "{{g:Twister}} in {{g:Whirling Slash}} od začetka, {{g:Lightning Spear}} od levela ~6, {{g:Rake}} za bleed, {{g:Spearfield}} za skupine, {{g:Disengage}} za beg.",
        "ascendancies": [
            {"name": "Amazon", "focus": "Natančnost v crit, Elemental Surge, šibke točke",
             "summary": "Natančnost (Accuracy) prek 100 % se pretvori v kritično možnost, Penetrate doda fizično škodo glede na natančnost orožja, Predatory Instinct pa razkrije šibke točke na šefih (50 % več škode). "
                        "Lightning Spear Amazon je bil eden najmočnejših buildov 0.5 in ostaja odličen tudi v 1.0."},
            {"name": "Ritualist", "focus": "Dodatni prstan, charmi, Blood Boil, žrtvovanje redkih pošasti",
             "summary": "Nenavaden ascendancy: +1 prstan, 25 % večji učinek prstanov in amuletov, več charmov in Ritual Sacrifice (prevzameš modifikatorje redke pošasti). "
                        "V 1.0 je Blood Boil predelan (Corrupted Blood). Najmočnejši z dobro opremo, zato bolj za drugi lik."},
            {"name": "Spirit Walker", "focus": "Spremljevalci, zveri, Azmeri duhovi",
             "summary": "Ukrotiš unikatne zveri (v 1.0 dve novi: The Vermin Lord in Siro, the Tortured Beast), dobiš medveda Wild Protector in sove za Primal Bounty. "
                        "Odličen za igranje s spremljevalci; Twister Spirit Walker je bil med najboljšimi starterji."},
        ],
    },
    {
        "id": "mercenary", "name": "Mercenary", "attrs": ["str", "dex"], "letter": "M",
        "weapons": "Samostreli (Crossbow); v 1.0 granate tudi z drugim orožjem (Trarthan Ingenuity)",
        "start": "Spodaj desno; drevo deli z novim Duelistom",
        "tagline": "Samostreli, granate in različne vrste streliva.",
        "desc": "Mercenary strelja s samostrelom, ki ga polniš z različnim strelivom (Ammunition), in meče granate. "
                "V 1.0 so samostreli spremenjeni (hitrosti, implicitni modi), dvoročna orožja pa naredijo ~1,3× škodo enoročnega (prej 1,4×). Nov keystone **Trarthan Ingenuity** dovoli granate z vsakim orožjem, a porabi 10 nabojev mana flaska.",
        "leveling": "{{g:Permafrost Bolts}} in {{g:Fragmentation Rounds}} od začetka, {{g:Explosive Grenade}} in {{g:Gas Grenade}} za skupine, {{g:Galvanic Shards}} za strelo, {{g:Armour Piercing Rounds}} za šefe.",
        "ascendancies": [
            {"name": "Tactician", "focus": "Topništvo (Supporting Fire), zastave, Pin",
             "summary": "Najmočnejši Mercenary za začetek: Unleash Hell! da Supporting Fire (topničarji, ki streljajo na ukaz), Cannons, Ready! doda totem, A Solid Plan pa prepolovi rezervacijo trajnih buffov. "
                        "V 1.0 Whoever Pays Best podvoji največjo Glory; neomejene zastave so zdaj privzete za vse."},
            {"name": "Witchhunter", "focus": "Culling, Sorcery Ward, Concentration",
             "summary": "Lovec na čarovnice: Culling Strike, Decimating Strike in razbijanje koncentracije sovražnikov. "
                        "V 1.0 je Sorcery Ward **močno omejen** (največ 5000 namesto 32000), zato je obramba bolj odvisna od opreme."},
            {"name": "Gemling Legionnaire", "focus": "Gemi, atributi, kvaliteta gemov",
             "summary": "Vstavljeni gemi dajejo dodatne učinke glede na kvaliteto in barvo. Bil je najmočnejši v 0.5.5, v 1.0 pa so dodatni učinki Advanced Thaumaturgy **večinoma oslabljeni**. "
                        "Še vedno zelo prilagodljiv, a ne več samoumeven S-tier."},
        ],
    },
    {
        "id": "monk", "name": "Monk", "attrs": ["dex", "int"], "letter": "Mo",
        "weapons": "Palice (Quarterstaff), boj brez orožja",
        "start": "Zgoraj na sredini; drevo deli z novim Shadowom",
        "tagline": "Hitri udarci s palico, kombinacije in elementi.",
        "desc": "Monk je hiter melee z izmikanjem in Energy Shieldom, gradi Combo in Power Charge. "
                "V 1.0 je kombo padec vedno po 6 sekundah, Shadow pa prinese 166 novih vozlišč v njegov del drevesa.",
        "leveling": "{{g:Tempest Flurry}} in {{g:Ice Strike}} (Quarterstaff), {{g:Falling Thunder}} z Power Charge, {{g:Glacial Cascade}} za skupine, {{g:Storm Wave}} za razdaljo.",
        "ascendancies": [
            {"name": "Invoker", "focus": "Elementarni melee, ailmenti, Unbound Avatar",
             "summary": "V 1.0 okrepljen: I am the Blizzard/Thunder dasta 15 % dodatne škode (prej 10 %), Unbound Avatar 50 % več elementarne škode in vsa škoda prispeva k ailmentom, "
                        "Elemental Expression je zdaj napad. Odlična izbira za Ice Strike ali Tempest Flurry."},
            {"name": "Acolyte of Chayula", "focus": "Kaos, Darkness namesto Spirita, nov spremljevalec",
             "summary": "V 1.0 velika predelava: Order of the Keepers da spremljevalca Keeper of the Flame (uporablja tvoje Quarterstaff napade), "
                        "Herald of the Dreamer da Herald of Chayula (Decay in kaos eksplozije), Unravelling je izbira med 4 možnostmi. Inner Turmoil (Volatility) je odstranjen."},
            {"name": "Martial Artist", "focus": "Combo, Hollow tehnike, rune na telesu",
             "summary": "Hollow Form, Hollow Focus in Hollow Resonance ustvarjajo astralne kopije in zvonove; Runic Meridians doda sockete za rune. "
                        "Hollow Form Whirling Assault je bil S-tier v 0.5.5; v 1.0 med Hollow Form ne dobivaš Power Charge, Fist of Stone pa je nekoliko oslabljen."},
        ],
    },
    {
        "id": "sorceress", "name": "Sorceress", "attrs": ["int"], "letter": "S",
        "weapons": "Palice (Wand), Staff, Focus",
        "start": "Zgoraj levo; drevo deli z Witch",
        "tagline": "Elementarni uroki, infuzije in čas.",
        "desc": "Sorceress obvlada ogenj, led in strelo; uroki zbirajo in porabljajo Infusions za močnejše učinke. "
                "V 1.0 so modi z +level gemov oslabljeni (manj prevladujejo), rune v palicah in Staffih pa močnejše (npr. 12–18 % dodatne elementarne škode).",
        "leveling": "{{g:Spark}} od levela 1, {{g:Frostbolt}} in {{g:Ice Nova}} za kombinacijo, {{g:Flame Wall}} za ogenj, {{g:Arc}} za strelo, {{g:Comet}} pozneje.",
        "ascendancies": [
            {"name": "Stormweaver", "focus": "Arcane Surge, Shock in Chill, elementarne nevihte",
             "summary": "Stalen Arcane Surge (v 1.0 traja 8 s), Elemental Storm ob kritičnem udarcu uroka, dvojni Shock ali Chill na tarči. "
                        "Klasika za Spark, Arc in Ice Nova; v 1.0 brez sprememb na samem ascendancyju."},
            {"name": "Chronomancer", "focus": "Čas: Time Freeze, Temporal Rift, ponavljanje urokov",
             "summary": "Ustavljanje časa (Time Freeze), vrnitev v preteklost (Temporal Rift ponastavi življenje in mano), Now and Again ponovi uroke. "
                        "Phased Form da 30 % manj škode takoj. Varna obrambna izbira za uroke z Repeat/Echo."},
            {"name": "Disciple of Varashta", "focus": "Djinni (minioni), Energy Shield, Time-Lost dragulji",
             "summary": "Prikličeš tri Djinne (Navira, Kelari, Ruzhan) z ukazi, ES se šteje v oklep. Disciple Minion je bil S-tier starter v 0.5.5. "
                        "V 1.0 Kelari's Malediction pospešuje Cooldown Recovery, Ruzhan's Trap pa se zdaj imenuje Ruzhan's Gambit."},
        ],
    },
    {
        "id": "witch", "name": "Witch", "attrs": ["int"], "letter": "Wi",
        "weapons": "Palice, Sceptre (minioni), Staff, Focus",
        "start": "Zgoraj levo ob Sorceress",
        "tagline": "Minioni, kaos, kri in ogenj demonov.",
        "desc": "Witch je razred minionov, kaosa in prekletstev. V 1.0 dobi novo mehaniko **Decay** (Contagion, Essence Drain, Profane Ritual jo nanesejo, Soul Extraction jo porabi), "
                "23 novih vozlišč za fizične uroke in Pin ter 12 za Decay. Archon of Undeath zdaj velja le za Undead miniona.",
        "leveling": "{{g:Skeletal Warrior}} + {{g:Bone Blast}} (Sceptre) ali {{g:Contagion}} + {{g:Essence Drain}}; {{g:Raging Spirits}} za ognjene uroke, {{g:Unearth}} za hitre miniona.",
        "ascendancies": [
            {"name": "Infernalist", "focus": "Ognjeni uroki, peklenski psi, demonska oblika",
             "summary": "V 1.0 velika predelava: Pyromantic Pact je zdaj skill (uroki porabijo več mane in dodajo ognjeno škodo glede na trenutno mano), Loyal Pack da 2 dodatna Infernal Houndsa, "
                        "Vassal of K'Tash prikliče Demon Magusa, ki uporablja tvoje uroke, Infernal Covenant pa izbiro med tremi zavezami. Odstranjeni Bringer of Flame, Grinning Immolation in Seething Body."},
            {"name": "Blood Mage", "focus": "Kri: življenje namesto mane, Leech, prekletstva",
             "summary": "Uroki stanejo življenje, 20 % škode urokov kot Leech. V 1.0 trije novi skilli: Dominate (prekletstvo, ki ubite pošasti začasno spremeni v tvoje miniona), "
                        "Exsanguinate (verižne krvne vitice, Corrupted Blood) in Blood Reservoir (shranjuje Leech in ga izbruhne). Gore Spike je odstranjen."},
            {"name": "Lich", "focus": "Energy Shield, prekletstva, Unholy Might, dragulj v Phylactery",
             "summary": "Eternal Life (življenje se ne spreminja, dokler imaš ES), neskončna prekletstva in dodatno prekletstvo, 40 % več škode urokov za Power Charge. "
                        "Odlična osnova za kaos (Essence Drain, Contagion) z novo mehaniko Decay."},
            {"name": "Abyssal Lich", "focus": "Umbral Souls, okostnjaki, Abyss",
             "summary": "Abyss različica Licha, ki iz duš okostnjakov dobiva bonuse. V 1.0 so bonusi Umbral Souls prerazporejeni (npr. Frost Mage da 10 % škode kot dodatni Cold, Cleric 15 % več ES)."},
        ],
    },
    {
        "id": "druid", "name": "Druid", "attrs": ["str", "int"], "letter": "D",
        "weapons": "Talismani (Talisman), Staff; preobrazbe v medveda, volka in wyverna",
        "start": "Spodaj na sredini (Templar); drevo deli z Warriorjem",
        "tagline": "Preobrazbe, vulkani, nevihte in totemi.",
        "desc": "Druid se spreminja v živali (Bear, Wolf, Wyvern) in uporablja uroke narave: Volcano, Entangle, Thunderstorm. "
                "V 1.0 dobi 37 novih vozlišč za toteme (skupaj z Warriorjem) in 5 za Recoup.",
        "leveling": "{{g:Volcano}} in {{g:Entangle}} od začetka, {{g:Furious Slam}} in {{g:Rampage}} kot medved, {{g:Thunderstorm}} za strelo, {{g:Wing Blast}} za razdaljo.",
        "ascendancies": [
            {"name": "Oracle", "focus": "Totemi, alternativne poti drevesa, usoda",
             "summary": "The Unseen Path odpre skrita vozlišča, Entwined Realities dovoli vozlišča brez povezave. V 1.0 Harmony Within da totemom 50 % večjo učinkovitost stroškov, "
                        "Forced Outcome pa manj kritične škode na zgrešen crit. Grim Pillars Spell Totem Oracle je bil S-tier starter."},
            {"name": "Shaman", "focus": "Rage za uroke, Apocalypse, elementarna prilagoditev",
             "summary": "Rage poveča škodo urokov (Druidic Champion), Turning of the Seasons da Exposure (v 1.0 privzeto -30 % odpornosti!), Apocalypse pa sproži močne elementarne uroke. "
                        "Dobra obramba proti elementom (Reactive Growth)."},
        ],
    },
    {
        "id": "duelist", "name": "Duelist", "attrs": ["str", "dex"], "letter": "Du", "new": True,
        "weapons": "Meči: enoročni (tudi dva naenkrat) in dvoročni – v 1.0 več kot 40 novih baz",
        "start": "Spodaj desno; deli začetek z Mercenaryjem (140 novih vozlišč)",
        "tagline": "Nov razred: mečevalec, stance, parry in krvavitev.",
        "desc": "**Nov razred v 1.0.** Duelist se bojuje z meči, preklaplja med stancami (Ready, Blood, Sand), uporablja Parry in Frenzy Charge. "
                "Skilli: {{g:Cyclone}}, {{g:Perforate}}, {{g:Haemorrhage}}, {{g:Charged Slash}}, {{g:Worldcutter}}, {{g:Rain of Steel}}, {{g:Blade Plunge}}, {{g:Earthrend}}, {{g:Engage}} in drugi. "
                "Nov keystone **Dance with Death** (Parry) je prestavljen v njegov del drevesa, **Emergency Aid** pa da spremljevalcem tvoje life flaske.",
        "leveling": "Prvi Uncut gem (lvl 1): {{g:Charged Slash}}, {{g:Sand Scour}} ali {{g:Engage}} (Frenzy Charge po Parryju). Uncut gem lvl 3: {{g:Slicing Winds}} in {{g:Earthrend}}; lvl 5: {{g:Rending Dash}} za gibanje in {{g:Perforate}}; lvl 7: {{g:Cyclone}}.",
        "ascendancies": [
            {"name": "Knight", "new": True, "focus": "Oproda (Squire), bojne zastave, Liberator's Chariot",
             "summary": "Vodja na bojišču: prikliče **Squire** spremljevalca, ki ga opremiš z orožjem in oklepom in uporablja tvoje melee skille. "
                        "Bannerlord da izbiro ene od petih zastav (Maraketh, Karui, Vaal, Ezomyte, Kalguuran), Glorious Entrance pa voz Liberator's Chariot za Stun. "
                        "Honourbound ob Valour sproži Waves of Justice.",
             "nodes": [
                 ("Esteemed Mentor", "Grants Skill: Summon Squire – spremljevalec, ki je level nižji od tebe, nosi tvojo opremo (Non-Talisman Melee Martial Weapons) in uporablja Melee napade, Warcrye in Marke; 20 % več škode za vsak različen skill v zadnjih 8 s, 80 % manj prejete škode."),
                 ("Bannerlord", "Izberi eno: Maraketh Standard (vrtinci, Blind, Slow), Karui Standard (zemeljski stebri, ki jih Warcry razbije v Slam), Vaal Standard (Blood Ground, Corrupted Blood), Ezomyte Standard (zastava nanese vstavljeno prekletstvo), Kalguuran Standard (rune z Electrocution)."),
                 ("Glorious Entrance", "Grants Skill: Liberator's Chariot – pri največji Glory kanaliziraš vožnjo z vozom: 400 % več Stun buildupa, eksplozije ob trku, ob koncu postavi zastavo."),
                 ("Lead the Crusade", "Skilli, ki zahtevajo Glory, ustvarijo 3 Glory na 2 s. Izbira: 15 % več škode ob enem redkem/unikatnem sovražniku in 15 % manj prejete škode, ko si obkoljen – ali obratno."),
                 ("Honourbound", "Grants Skill: Honourbound Blade – Valour (4 na 2 s ob redkem/unikatnem sovražniku, 4 na 10 porabljene Glory); ob največji Valour tvoji Strike-i sprožajo Waves of Justice."),
                 ("Oathsworn", "Ko postaneš Honourbound, dobiš naključen ne-škodljiv Shrine buff za 20 s."),
                 ("Righteous Bastion", "Dobiš Guard za 4 s v višini 25 % blokirane škode."),
             ]},
            {"name": "Master at Arms", "new": True, "focus": "Mojster vseh orožij (podrobnosti še niso objavljene)",
             "summary": "Drugi Duelistov ascendancy. Uradne 1.0 patch notes ga navajajo kot nov ascendancy, a brez podrobnosti, in drevo še ni pokazano; nekateri viri pišejo, da bo prišel šele po izidu. Po opisu GGG je to mojster tisočerih oblik boja s pravim orožjem za vsak boj. "
                        "Neuraden datamine na poe2db (lahko je napačen) omenja **tretji weapon slot** in **dodaten učinek kvalitete orožja**. Ko bo drevo potrjeno, stran osvežimo.",
             "nodes": []},
        ],
    },
    {
        "id": "shadow", "name": "Shadow", "attrs": ["dex", "int"], "letter": "Sh", "new": True,
        "weapons": "Bodala (Dagger) in pasti (Trap) – v 1.0 več kot 40 novih baz",
        "start": "Zgoraj na sredini; deli začetek z Monkom (166 novih vozlišč)",
        "tagline": "Nov razred: bodala, pasti, Stealth in sence (Shades).",
        "desc": "**Nov razred v 1.0.** Shadow se skriva v Stealthu, napada iz zasede (Ambush), postavlja pasti in ustvarja sence (Shades), ki ponavljajo njegove napade. "
                "Darkness je nov vir: Ambush napadi porabijo vso Darkness za več škode. Nov keystone **Embrace the Night** (brez Spirita, Nightguard 100 + 10 na level absorbira škodo).",
        "leveling": "Prvi Uncut gem (lvl 1): {{g:Viper Strike}}, {{g:Ethereal Knives}}, {{g:Freezing Trap}} ali {{g:Shroud}} (Stealth). Uncut gem lvl 3: {{g:Pestilent Volley}}; lvl 5: {{g:Fire Trap}}; lvl 7: {{g:Whirling Blades}}; lvl 9: {{g:Detonate}}.",
        "ascendancies": [
            {"name": "Assassin", "new": True, "focus": "Ubijanje elite, nekrotični strup, Killstreak, Stealth",
             "summary": "Morilec, ki se krepi z ubijanjem: **Killstreak** v vsakem območju odklepa bonuse (od 25 do 1000 ubojev), Reaper's Touch omogoča Culling Strike na navadnih pošasteh, "
                        "Lethal Venom pa uvede Necrotic Poison (ne šteje v omejitev strupov). Bloodstalker in Assassin's Mark za šefe, Elusive Shade za Deflect v Stealthu.",
             "nodes": [
                 ("Soul Collector", "1 Killstreak na Power ubite pošasti. Mejniki v območju: 25 = 15 % več Evasion in ES; 60 = 20 Reaper's Touch; 100 = 5 življenja na Opening Blow; 150 = Haunted; 250 = 8 % hitrejši skilli; 400 = Intimidate ob uboju; 600 = crit možnost do 40 %; 800 = večji prag Opening Blow; 1000 = Culling Strike proti unikatnim."),
                 ("Reaper's Touch", "1 Reaper's Touch na Power ubite redke/unikatne pošasti (do 100), 15 % več škode proti unikatnim; zadeti navadni ali magic sovražniki dobijo Culling Strike z neskončnim pragom."),
                 ("Lethal Venom", "Strupi delujejo 30 % hitreje; na zastrupljene tarče ne moreš nanesti navadnega strupa, ob izteku pa ima 20 % možnost, da postane Necrotic Poison (20 s)."),
                 ("Prospero's Blade", "Odklene Soul Contracts; unikatni šefi spustijo Prospero's Coins; nosiš lahko do 2 kovanca."),
                 ("First Blood", "Grants Skill: Bloodstalker – vstop v Stealth in senca; izbereš plen, uboj plena te zdravi (15 % življenja) in sproži krvavo bodalo."),
                 ("Marked for Death", "Grants Skill: Assassin's Mark – oznaka poveča Immobilisation buildup; ko tarčo imobiliziraš, dobi 10 Critical Weakness."),
                 ("Dark Fortune", "3 Darkness na sekundo; Darkness Remnants dajo tudi 5 Shadowcloak (vsak sklad -1 fizične škode od udarcev)."),
                 ("Elusive Shade / Veil of Night", "Grants Skill: Into The Shadows (ob zadetku v Stealth, senca, oslepitev); Deflect vseh udarcev v Stealthu; Deflectani udarci ne prekinejo Stealtha."),
             ]},
            {"name": "Infiltrator", "new": True, "focus": "Pasti, cooldowni, Detonatorji, Neurotoxin",
             "summary": "Tat in mojster pasti: Expert Planning da 30 % hitrejši Cooldown in +1 uporabo za ne-instant skille, Leave No Trace naredi ognjene area skille za Detonatorje (20 % več škode). "
                        "The Grand Heist ponudi izbiro (Maligaro's Perfection, Izaro's Prototype ali Cadigan's Masterwork), cilji (Targets) pa Dart Traps, Neurotoxin ali Runic Ward.",
             "nodes": [
                 ("Stolen Sight", "Oslepljeni sovražniki imajo 30 % manj crit možnosti; ko je oslepljen sovražnik v Presence, dobiš Stolen Sight (20 % več Accuracy in Evasion, 30 % več crit možnosti)."),
                 ("Leave No Trace", "Ne-trajni ognjeni area skilli so Detonatorji; skilli, ki jih ti sprožijo, naredijo 20 % več škode."),
                 ("Expert Planning", "30 % hitrejši Cooldown Recovery; ne-instant skilli imajo +1 Cooldown uporabo."),
                 ("Perfect Crime", "Grants Skill: Scapegoat (ob zadetku nastane senca); 20 % škode od udarcev prevzame najbližja senca."),
                 ("Target: Maligaro's Workshop", "Impale je Spectral (doda kaos škodo in eksplozijo ob ekstrakciji); kaos area škoda ob ekstrakciji nanese Neurotoxin (imobilizacija 5 s, 20 % več kaos škode)."),
                 ("The Grand Heist", "Izberi: Maligaro's Perfection (predmet, Level 1 Maligaro's Extraction, dodaten Impale), Izaro's Prototype (totem, ki drži pasti in jih periodično detonira) ali Cadigan's Masterwork (Verisium Sentry z naključnimi runskimi modi)."),
                 ("Target: The Lord's Labyrinth", "Grants Skill: Dart Traps – ob detonaciji Hazardov streli zastrupljajočih in pohabljajočih puščic v križ."),
                 ("Target: Cadigan's Forge", "Runic Ward glede na oklep/Evasion/ES prsnega oklepa; izbrani skill (Leylines, Remnants of Kalguur, Conductive Runes ali Fragments of the Past) brez rezervacije."),
             ]},
        ],
    },
]
