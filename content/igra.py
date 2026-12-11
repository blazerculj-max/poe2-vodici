"""Kako igraš build: primarni damage in combo (rotacija) za vsak build.

dmg:   kaj dela damage in s čim ga skaliraš.
combo: koraki v vrstnem redu (setup -> payoff). Za buildi brez comba en sam korak.
Imena gemov v {{g:...}} se ob gradnji preverijo.
"""

PLAY = {
    "boneshatter-titan": {
        "dmg": "{{g:Boneshatter}} (melee attack, physical). Največ damagea dela **shockwave**, ki ga Boneshatter sproži ob Heavy Stunu. "
               "Skaliraš ga z damageem mace, physical damageem in **stun buildupom**: hitreje ko mob pride do Heavy Stuna, več shockwaveov.",
        "combo": [
            "{{g:Infernal Cry}} pred packom ali bossom: Empower za naslednje melee attacke, mobi ob smrti combustajo.",
            "{{g:Rolling Slam}} ali nekaj hitov, da napolniš stun bar (tarča je **Primed for Stun**).",
            "{{g:Boneshatter}} na primed tarčo: **Heavy Stun + shockwave**, ki clear-a cel pack.",
            "Na bossih vmes {{g:Earthquake}}: Jagged Ground po kratkem času eksplodira v Aftershock.",
        ],
    },
    "shield-wall-warbringer": {
        "dmg": "**Eksplozije zidu** iz {{g:Shield Wall}} (melee attack, physical). Segmenti zidu eksplodirajo, ko jih razbiješ s slamom, warcryjem ali Shield Chargeom. "
               "Skaliraš z armourjem shielda, physical damageem in area damageem.",
        "combo": [
            "{{g:Shield Wall}} pred pack ali boss (mobi napadajo zid namesto tebe).",
            "{{g:Seismic Cry}}: razbije zid, Heavy Stuna primed tarče in Empowera naslednje slame.",
            "{{g:Earthquake}} kot slam: razbije nove segmente in pusti Aftershock.",
            "Ko imaš 3 Endurance Charge, postavi {{g:Ancestral Warrior Totem}}; pred bossom {{g:Fortifying Cry}} za Guard.",
        ],
    },
    "manifest-weapon-smith": {
        "dmg": "**Fire spelli**, ki jih sproži {{g:Fire Spell on Hit}}, in tvoj weapon kot companion ({{g:Manifest Weapon}}). "
               "Melee hiti polnijo Energy; ko je polna, se sprožijo socketani spelli ({{g:Fireball}}, {{g:Flame Wall}}). Skaliraš s fire damageem in hitrostjo hitov.",
        "combo": [
            "Pred bossom channelaj {{g:Temper Weapon}}: naslednji attacki sprožijo Combust.",
            "Hitro udarjaj z {{g:Boneshatter}}: vsak hit polni Energy za {{g:Fire Spell on Hit}}.",
            "Ob polni Energy se sami sprožijo {{g:Fireball}} in {{g:Flame Wall}}; {{g:Manifest Weapon}} ves čas napada sam.",
        ],
    },
    "lightning-arrow-deadeye": {
        "dmg": "V mapah {{g:Lightning Arrow}} (bow attack, lightning): puščica ob hitu sproži **chaining lightning beame** na bližnje mobe. "
               "Na bossih {{g:Lightning Rod}}: vsak beam, ki chaina v rod, sproži **burst**. Z rodi narediš 2- do 4-krat toliko damagea kot s samo puščico. "
               "Skaliraš z damageem bowa, flat damageem, attack speedom in levelom projectile skillov.",
        "combo": [
            "Mapping: samo {{g:Lightning Arrow}} v pack; {{g:Herald of Thunder}} doda bolte, ko ubiješ shockane mobe.",
            "Rare ali map boss: 8–10 rodov ({{g:Lightning Rod}} 4–5× z Endless Munitions), enkrat {{g:Tornado Shot}} na bossa, nato {{g:Lightning Arrow}}.",
            "Težji boss: rodi → {{g:Electrocuting Arrow}} → {{g:Voltaic Mark}} → {{g:Lightning Arrow}}. Ko dobi Electrocute, imaš 10 s buffa.",
            "{{g:Barrage}} na cooldownu pred Lightning Arrowom. Rod izgine po 8 chainih ali 20 s, zato jih na približno 10 strelov obnovi.",
            "Stoj blizu (do 3,5 m), če si na Projectile Proximity izbral Point Blank.",
        ],
    },
    "ice-shot-deadeye": {
        "dmg": "V mapah {{g:Ice Shot}} (bow attack, cold): puščica ob hitu raztrosi 7 ledenih shardov in freeza. Na bossih {{g:Snipe}}: "
               "**perfektno tempiran strel na zamrznjenega bossa** naredi Icy Blast, po naših izračunih vreden približno 20 Lightning Arrow strelov. "
               "Skaliraš z damageem bowa, cold in projectile damageem.",
        "combo": [
            "Mapping: {{g:Ice Shot}} v pack; {{g:Herald of Ice}} razstreli shattane mobe.",
            "Boss: {{g:Freezing Mark}}, nato {{g:Tornado Shot}} in {{g:Ice-Tipped Arrows}} ter {{g:Ice Shot}}, dokler ne zamrzne.",
            "Ko zamrzne: {{g:Barrage}} in takoj {{g:Snipe}}; spusti ga ob Perfect Timingu (utrip na bowu).",
            "Če boss še ni zamrznjen, je perfekten Snipe še vedno boljši od navadnega streljanja.",
        ],
    },
    "explosive-concoction-pathfinder": {
        "dmg": "{{g:Explosive Concoction}} (attack, fire). Porabi **charge mana flaska** in vrže flask, ki eksplodira; manjši flaski letijo na ignitane mobe. "
               "Damage **ni odvisen od weapona**: skaliraš z levelom gema, fire in projectile damageem. Pazi na flask charge.",
        "combo": [
            "Mapping: {{g:Explosive Concoction}} v pack; ignitani mobi pritegnejo dodatne flaske, {{g:Herald of Ash}} širi ignite.",
            "Boss: {{g:Gas Arrow}} pod bossa (oblak plina).",
            "{{g:Shattering Concoction}} za Exposure (manj elemental resov).",
            "{{g:Explosive Concoction}}: ignite razstreli plin za dodaten burst.",
        ],
    },
    "lightning-spear-amazon": {
        "dmg": "{{g:Lightning Spear}} (spear attack, lightning). Ob hitu poči in izstreli lightning bolte na mobe v velikem območju; s **Frenzy Chargeom** je glavni spear močnejši. "
               "Skaliraš z damageem speara, lightning damageem in številom Frenzy Chargeov.",
        "combo": [
            "Mapping: {{g:Lightning Spear}} v pack, {{g:Herald of Thunder}} za bolte on kill.",
            "Boss: nabiraj Frenzy Charge ({{g:Disengage}} po Parryju da Frenzy Charge).",
            "{{g:Barrage}} porabi Frenzy Charge za več ponovitev, nato {{g:Lightning Spear}}.",
            "Za packe na levelingu: {{g:Whirlwind Lance}} postavi Whirlwind, {{g:Twister}} skozenj naredi več twisterjev.",
        ],
    },
    "twister-spirit-walker": {
        "dmg": "{{g:Twister}} (spear attack, physical/wind). Twister, ki se dotakne Whirlwinda, ga porabi in ustvari **dodatne twisterje**. "
               "Skaliraš z damageem speara, projectile damageem in številom projectilov.",
        "combo": [
            "{{g:Whirlwind Lance}} pred pack ali pod bossa (Whirlwind).",
            "{{g:Twister}} skozi Whirlwind: več twisterjev hkrati.",
            "Sove iz {{g:Primal Bounty}} Empowerajo naslednji projectile skill (več projectilov), zato ga uporabi tik pred Twisterjem.",
            "{{g:Wild Protector}} in zver iz {{g:Tame Beast}} tankata in delata dodaten damage sama.",
        ],
    },
    "rake-bleed-ritualist": {
        "dmg": "**Bleed** iz {{g:Rake}} (melee attack, physical DoT). Rake se dasha do moba in nanese Bleed vsem, ki jih zadane; v 1.0 Bleed dela 30 % physical damagea hita na sekundo. "
               "Skaliraš z damageem speara (večji hit = večji bleed) in bleed magnitude.",
        "combo": [
            "{{g:Rake}} v pack: dash + Bleed na vse.",
            "{{g:Spearfield}} za packe, ki pridejo do tebe (eksplodira ob dotiku in Maima).",
            "{{g:Blood Boil}} dela sam: ko mob umre, poči in nanese Corrupted Blood okoli.",
            "Pred bossom {{g:Ritual Sacrifice}} na corpse rare monstra za njegove mode.",
        ],
    },
    "supporting-fire-tactician": {
        "dmg": "Topničarji iz {{g:Supporting Fire}} (minioni) in tvoji crossbow bolti. Topničarji streljajo le na **Command**. "
               "Skaliraš z minion damageem, damageem crossbowa in projectile damageem.",
        "combo": [
            "{{g:Permafrost Bolts}}: Freeze na packu ali bossu.",
            "{{g:Fragmentation Rounds}}: bolti porabijo Freeze in naredijo shrapnel eksplozijo.",
            "Command na {{g:Supporting Fire}} na isto tarčo (volley puščic).",
            "{{g:Artillery Ballista}} Pina mobe; ob polni Glory postavi {{g:Defiance Banner}}.",
        ],
    },
    "grenade-gemling": {
        "dmg": "{{g:Explosive Grenade}} (attack, fire) kot **Detonator** za plin in oil. Fire eksplozija razstreli poison oblak iz Gas Grenade in vžge oil. "
               "Skaliraš z damageem crossbowa, fire damageem in area damageem.",
        "combo": [
            "{{g:Oil Grenade}} na pack ali bossa (oil na tleh in mobih).",
            "{{g:Gas Grenade}}: poison oblak.",
            "{{g:Explosive Grenade}} kot zadnji: razstreli plin in vžge oil.",
            "Kasneje {{g:Mortar Cannon}} totem meče iste grenade sam.",
        ],
    },
    "permafrost-witchhunter": {
        "dmg": "{{g:Permafrost Bolts}} (crossbow attack, cold). Bolti se razcepijo in zelo hitro Freezajo. "
               "Skaliraš z damageem crossbowa, cold damageem in reload/attack speedom.",
        "combo": [
            "Mapping: {{g:Permafrost Bolts}} v packe, freeze jih ustavi.",
            "{{g:Glacial Bolt}} za zid Ice Crystalov, ko pride preveč mobov.",
            "Boss: nabrane bolte iz {{g:Hailstorm Rounds}} prihrani in jih sprosti naenkrat na bossa.",
        ],
    },
    "ice-strike-invoker": {
        "dmg": "{{g:Ice Strike}} (quarterstaff attack, cold). Vsak tretji zaporedni hit je **final strike**, počasnejši in močnejši. "
               "Skaliraš z damageem quarterstaffa, cold damageem in attack speedom; {{g:Unbound Avatar}} da velik elemental buff.",
        "combo": [
            "{{g:Ice Strike}} 3× zapored: final strike in build-up Freeza.",
            "{{g:Wave of Frost}}: takoj Freeza vse, ki so Primed for Freeze.",
            "{{g:Glacial Cascade}}: zadnji spike porabi Freeze za velik damage; {{g:Herald of Ice}} razbije frozen mobe v eksplozijo.",
            "Ko je Unbound Fury polna, {{g:Unbound Avatar}} za burst.",
        ],
    },
    "whirling-assault-martial-artist": {
        "dmg": "{{g:Whirling Assault}} prek {{g:Hollow Form}} (melee attack). Med channelom Hollow Form astralne kopije izvedejo socketan Whirling Assault. "
               "Skaliraš z damageem quarterstaffa, attack speedom in area damageem.",
        "combo": [
            "Mapping: channelaj {{g:Hollow Form}} proti packu; kopije vrtijo {{g:Whirling Assault}}.",
            "Boss: {{g:Hollow Focus}} ustvarja zvonove; udari jih za shockwave in Heavy Stun.",
            "{{g:Tempest Flurry}} 4× zapored: četrti use je Final Strike z lightning boltom.",
        ],
    },
    "herald-chayula-acolyte": {
        "dmg": "**Chaos eksplozije** iz {{g:Herald of Chayula}}. Tvoji attack hiti nanesejo **Decay**; ko mob umre, Decay eksplodira v chaos damage. "
               "Eksplozija skalira s količino Decaya na tarči, **ne z weaponom**.",
        "combo": [
            "{{g:Tempest Flurry}} v pack: hiti nanesejo Decay.",
            "Prvi kill sproži chaos eksplozijo, ki ubije sosede in sproži nove.",
            "{{g:Keeper of the Flame}} uporablja tvoje quarterstaff skille; {{g:Dreamer's Path}} te teleportira k njemu z eksplozijo (movement + damage).",
        ],
    },
    "spark-stormweaver": {
        "dmg": "{{g:Spark}} (spell, lightning). Sparki tečejo po tleh, dokler ne zadenejo moba; s **Cold Infusion** izstreli krog sparkov. "
               "Skaliraš s spell in lightning damageem, **+level to spell skills** in cast speedom.",
        "combo": [
            "{{g:Frostbolt}} za Cold Infusion.",
            "{{g:Spark}} porabi Cold Infusion: krog sparkov za cel pack.",
            "{{g:Orb of Storms}} ob bossu; ko poteče, pusti Lightning Infusion remnant (poberi ga).",
            "{{g:Arc}} z Lightning Infusionom: več damagea in daljši chain.",
        ],
    },
    "frostbolt-chronomancer": {
        "dmg": "{{g:Ice Nova}} iz {{g:Frostbolt}} (spell, cold). Ice Nova, castana blizu Frostbolta, se sproži **iz projectila**, ne iz tebe. "
               "Skaliraš s spell in cold damageem, levelom gemov in cast speedom.",
        "combo": [
            "{{g:Frostbolt}} proti packu (počasen projectile).",
            "{{g:Ice Nova}} na Frostbolt: nova eksplodira okoli projectila; ponovi, medtem ko leti.",
            "Boss: {{g:Time Freeze}} ga ustavi, nato burst s Frostbolt + Ice Nova.",
            "Ko ti pade life, {{g:Temporal Rift}} te vrne nazaj z life in mano od prej.",
        ],
    },
    "djinn-disciple-of-varashta": {
        "dmg": "**Djinni** (minioni): {{g:Ruzhan, the Blazing Sword}} udari ob vsakem tvojem damaging skillu, {{g:Kelari, the Tainted Sands}} dela velike crite na Command. "
               "Skaliraš z minion damageem in levelom gemov; tvoj spell je le sprožilec.",
        "combo": [
            "Ves čas castaj {{g:Frostbolt}}: vsak cast sproži udarec Ruzhana.",
            "Command na Ruzhana za njegove fire spelle na packu ali bossu.",
            "Boss: Command na {{g:Kelari, the Tainted Sands}} za crit burst.",
            "Ko rabiš heal ali buff, Command na {{g:Navira, the Last Mirage}}.",
        ],
    },
    "hound-magus-infernalist": {
        "dmg": "**Minioni**: {{g:Summon Infernal Hound}} ignitajo mobe okoli sebe, {{g:Demon Magus}} casta socketane spelle. Tvoj {{g:Fireball}} summona še {{g:Raging Spirits}}. "
               "Skaliraš z minion damageem, fire damageem in levelom gemov.",
        "combo": [
            "{{g:Fireball}} v pack: vsak tvoj fire spell summona Raging Spirits.",
            "Boss: postavi {{g:Covenant of K'Tash}} in stoj v njem (več minion damagea).",
            "Command psom: eksplodirajo na tarči.",
        ],
    },
    "essence-drain-lich": {
        "dmg": "{{g:Essence Drain}} (spell, chaos DoT) in {{g:Soul Extraction}}, ki porabi Decay za ogromen hit. Decay nanese {{g:Decay}} support na Essence Drainu. "
               "Skaliraš s chaos damageem, DoT damageem in levelom gemov.",
        "combo": [
            "Mapping: {{g:Contagion}} na enega moba, nato {{g:Essence Drain}}; ko mob umre, Contagion razširi vse DoT-e na sosede.",
            "Boss: {{g:Despair}} (manj chaos resa).",
            "2–3× {{g:Essence Drain}}: DoT in Decay se naberata.",
            "Channelaj {{g:Soul Extraction}}: porabi Decay za velik hit; ponovi.",
        ],
    },
    "exsanguinate-blood-mage": {
        "dmg": "{{g:Exsanguinate}} (spell, physical). Krvne vitice chainajo v stožcu pred tabo in nanesejo Bleeding. "
               "Skaliraš s spell in physical damageem, levelom gema in cast speedom.",
        "combo": [
            "{{g:Dominate}} na pack: ubiti mobi se za kratek čas borijo zate.",
            "{{g:Exsanguinate}} v pack (chain + bleed).",
            "Boss: channelaj {{g:Bonestorm}} (porabi Power Charge).",
            "Ko je {{g:Blood Reservoir}} poln (iz leecha), ga sprosti za burst okoli sebe.",
        ],
    },
    "comet-abyssal-lich": {
        "dmg": "{{g:Comet}} (spell, cold). Skeleton gemi po Umbral Wellu ne summonajo minionov, ampak buffajo tebe: {{g:Skeletal Frost Mage}} da 10 % damage kot extra Cold. "
               "Skaliraš s spell in cold damageem, levelom gemov in cast speedom.",
        "combo": [
            "{{g:Profane Ritual}} na corpse: dobiš Power Charge.",
            "{{g:Elemental Weakness}} na pack ali bossa (manj elemental resov).",
            "{{g:Comet}}: porabi Power Charge in Abyssal Apparition ponovi isti spell (60 % less damage).",
            "Ponavljaj Comet, dokler imaš charge; na bossih obnovi curse in charge med njegovimi premori.",
        ],
    },
    "spell-totem-oracle": {
        "dmg": "**Spelli v totemu**: {{g:Spell Totem}} casta socketana {{g:Grim Pillars}} in {{g:Volcano}}. Ti stojiš zadaj, totem dela damage. "
               "Skaliraš s spell damageem, cold in fire damageem ter levelom gemov.",
        "combo": [
            "Nabiraj Power ali Endurance Charge (totem jih porabi 3).",
            "{{g:Spell Totem}} ob pack ali bossa: casta Grim Pillars in Volcano.",
            "Razbij ledene stebre (hit nanje) za cold eksplozijo.",
            "{{g:Entangle}} za slow in kontrolo, ko mobi pridejo do tebe.",
        ],
    },
    "walking-calamity-shaman": {
        "dmg": "**Meteorji** iz {{g:Walking Calamity}} in elemental spelli iz {{g:Apocalypse}}. Oba se napolnita z **Glory**. "
               "Skaliraš z elemental damageem, area damageem in hitrostjo nabiranja Rage in Glory.",
        "combo": [
            "{{g:Furious Slam}} in {{g:Rampage}} v obliki medveda: nabiraš Rage.",
            "Ko je Rage poln, nadaljnji Rage polni Glory.",
            "Ob polni Glory {{g:Walking Calamity}}: meteorji padajo okoli tebe.",
            "Ob polni Glory iz elemental hitov še {{g:Apocalypse}}.",
        ],
    },
    "cyclone-squire-knight": {
        "dmg": "{{g:Cyclone}} (channel melee attack). Vrtiš se naprej in hitaš vse okoli sebe; na elemental tleh prevzame element. "
               "Skaliraš z damageem weapona, attack speedom in area damageem; {{g:Summon Squire}} doda svoj damage.",
        "combo": [
            "Mapping: channelaj {{g:Cyclone}} skozi packe.",
            "Boss: po Parryju {{g:Engage}} (eksplozija in Frenzy Charge).",
            "Ob polni Glory channelaj {{g:Liberator's Chariot}} za velik Stun buildup.",
            "Postavljen banner z {{g:Vaal Standard}} ustvarja Blood Ground in buffa allye.",
        ],
    },
    "worldcutter-master-at-arms": {
        "dmg": "{{g:Cyclone}} (channel Strike) za packe in {{g:Worldcutter}} (channel Strike, 3 Stagi) za bosse. Oba skalirata s physical damageem istega two-hand sworda, "
               "melee damageem in Burgeonom, ki nagradi daljši channel. Elemental damage je dodatek: lightning s Shocked Grounda in fire iz krogle.",
        "combo": [
            "Mapping: {{g:Blade Conduit}} pusti Shocked Ground → {{g:Cyclone}} skozenj in naprej skozi pack. Po želji prej {{g:Intimidate}}.",
            "Boss, priprava: {{g:Forge of the Molten One}} vrže drugi weapon pod bossa. Stoj do 3 m od krogle; Redblade-Forged dobiš vsake 0,6 s.",
            "Boss, nabiranje: {{g:Cyclone}} za Rage → {{g:Blood Rage}} ga spremeni v Frenzy Charge → {{g:Echoing Strikes}} jih porabi.",
            "Boss, finisher: {{g:Intimidate}} → drži {{g:Worldcutter}} do 3. Staga in spusti. Afterimagei in mirage hit ponovijo.",
            "Ko je boss Primed for Stun, ga prej Heavy Stunaj s {{g:Sand Scour}}: dobiš varno okno za channel in Sand Stance.",
            "Len način: samo Cyclone za packe in Worldcutter za rare in bosse. Ostalo dodajaj po en gumb naenkrat.",
        ],
    },
    "fire-trap-infiltrator": {
        "dmg": "{{g:Fire Trap}} (trap, fire) in **Detonate** vseh trapov naenkrat. Fire Trap zelo dobro Ignita. "
               "Skaliraš s trap damageem, fire damageem in številom trapov.",
        "combo": [
            "Vrzi 2–3× {{g:Fire Trap}} in {{g:Cluster Trap}} pod pack ali bossa.",
            "Iz Stealtha {{g:Detonate}}: vsi trapi eksplodirajo z več damagea in kot Ambush.",
            "{{g:Contingency Plan}}: resetira cooldown trapov in Empowera naslednje (ne prekine Stealtha).",
            "{{g:Scrap Collector}}: poberi Scrap za dodatne use trapov.",
        ],
    },
    "poison-assassin": {
        "dmg": "**Poison** (chaos DoT). {{g:Viper Strike}} nanese poison, {{g:Pestilent Volley}} ga širi: noži v poisoned mobu ustvarijo gas, ki razširi največji poison. "
               "Skaliraš s chaos damageem, poison magnitude in duration.",
        "combo": [
            "{{g:Viper Strike}}: poison na tarčo (iz Stealtha je Ambush in Empowera naslednje attacke).",
            "{{g:Pestilent Volley}}: odskok, noži eksplodirajo in razširijo poison na pack.",
            "Boss z addi: {{g:Whispers of the Damned}} poveže tarče, chaos damage na eni zadene vse.",
            "{{g:Shroud}} za Stealth in nov Ambush.",
        ],
    },
}
