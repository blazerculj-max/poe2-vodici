"""Vodiči v mini-markdownu (glej tools/render.py: md()).

Oznake: {{g:Gem}} gem s tooltipom, {{u:Unique}} unique, {{c:Currency}} currency.
"""

# ---------------------------------------------------------------- OSNOVE
OSNOVE = r"""
> [!info] Za koga je ta stran
> Za vse, ki začenjajo PoE2 1.0 ali se vračajo iz Early Accessa. Vse mehanike so opisane po **1.0.0 patch notes**; kjer se je kaj spremenilo, je to označeno z **1.0**.

## Classi in ascendancy {#razredi}

V 1.0 je **10 classov**: Warrior, Ranger, Huntress, Mercenary, Monk, Sorceress, Witch, Druid ter nova **Duelist** in **Shadow**. Vsak class ima 2 do 4 **ascendancyje** (skupaj 27). Ascendancy pointe dobiš v **Trialih**:

| Ascendancy | Kje | Pointi |
|---|---|---|
| 1. | Trial of the Sekhemas (Akt 2) ali Trial of Chaos (Akt 3) | 2 |
| 2. | drugi Trial v kampanji (višji tier) | 2 |
| 3. in 4. | Triali v endgamu (višji tieri Djinn Barya / Inscribed Ultimatum) | 4 |

> [!tip] Nasvet
> Prvi Trial naredi takoj, ko lahko (okoli levela 22–28). Prvi ascendancy je skoraj vedno največji power spike v kampanji.

## Atributi in gear {#atributi}

- **Strength** (rdeči gemi): life, armour, mace, shieldi.
- **Dexterity** (zeleni gemi): Accuracy, Evasion, bowi, speari, crossbowi.
- **Intelligence** (modri gemi): mana, Energy Shield, wandi, staffi, sceptri.

Gear ima attribute requirements, zato atribute pobiraš na treeju. Ni ti treba vzeti vseh small attribute nodov; pogosto zadostujejo gear in nekaj pointov v pravi smeri.

## Gemi in supporti {#gemi}

PoE2 nima socketov v gearu. Vse skille dobiš iz **Uncut Skill Gem** (izbereš skill) in **Uncut Support Gem** (izbereš support). Vsak skill gem ima do **5 support socketov**; socket dodajaš z {{c:Lesser Jeweller's Orb}}, {{c:Greater Jeweller's Orb}} in {{c:Perfect Jeweller's Orb}}.

- En support gem lahko uporabiš **le enkrat** na char (razen nekaterih izjem).
- Supporti imajo **tier** (npr. {{g:Brutality I}}, Brutality II …). Višji tier je močnejši, a rabi več atributov.
- **Spirit gemi** (Heraldi, auri, minioni) rezervirajo **Spirit**. Spirit dobiš iz kampanje (+30 dvakrat), sceptrov, amuletov in body armourjev.

> [!warn] 1.0: odstranjeni in preimenovani supporti
> **49 supportov je odstranjenih** (npr. vse Bleed I–IV in Poison I–III, Volatility, Armour Break I–III, ločeni Fire/Cold/Lightning Penetration so zdaj {{g:Elemental Penetration}}). **29 jih je preimenovanih** (npr. Ambush → {{g:Find Weakness}}). Seznam je na strani [Gemi](gemi.html) in [Patch 1.0](patch.html).

## Kako izbiraš geme {#izbira-gemov}

Vrstni red, ki velja za skoraj vsak build. Na vsaki strani builda je pod **Kako igraš** isti vrstni red že pripravljen za ta build.

:::steps
- **Glavni skill = tvoj primary damage source.** Prvi Uncut Skill Gem porabi za skill, ki bo ubijal. Vse ostalo (supporti, tree, gear) mora buffati prav ta skill.
- **Prva dva supporta na glavni skill.** Vsak skill gem ima na začetku 2 support socketa. Najprej supporti, ki dajo največ damagea (*more* damage, added damage, penetration), nato tisti za clear (area, chain, pierce, fork).
- **Setup ali combo skill.** Skill, ki pripravi tarčo za glavni skill: Heavy Stun, Freeze, Shock, Exposure, plin ali oil … Glej combo spodaj.
- **Movement in defence.** Dodge roll je zastonj; dodaj še escape ali movement skill in warcry ali buff za bosse.
- **Spirit gemi, ko imaš Spirit.** Prvih +30 Spirit dobiš v Aktu 1 (Freythorn), drugih +30 v Aktu 3 (The Azak Bog), več še na sceptrih, amuletih in body armourju. Najprej Herald ali aura, ki buffa glavni skill, nato defence.
- **Ostali supporti in socketi.** {{c:Lesser Jeweller's Orb}} in ostale Jeweller's Orbe porabi najprej na glavni skill (do 5 support socketov), šele nato na pomožne skille.
:::

### Skill, support, spirit: kaj je kaj

| Vrsta | Kaj je | Kdaj |
|---|---|---|
| **Skill gem** | aktiven skill na gumbu: attack, spell, warcry, minion … | glavni skill takoj, pomožni pozneje |
| **Support gem** | gre v socket skill gema in ga spremeni (več damagea, area, chain …) | prva dva na glavni skill čim prej |
| **Spirit gem** | trajen efekt, ki rezervira Spirit: heraldi, aure, persistent minioni | ko dobiš Spirit (Akt 1 in 3) |
| **Meta gem** | skill, v katerega socketaš druge skille (npr. {{g:Spell Totem}}, {{g:Fire Spell on Hit}}, {{g:Hollow Form}}) | ko je glavni del builda |

### Level gemov

- Skill gemi v PoE2 ne dobivajo XP. Level dvigneš z **Uncut Skill Gemom** višjega levela: z njim upgradeaš obstoječi gem.
- Najprej vedno dvigni **glavni skill**, ker ima od levela največ damagea. Pomožni skilli lahko čakajo.
- Supporti nimajo levelov, ampak **tiere** (I, II, III …). Višji tier dobiš iz Uncut Support Gema višjega tiera in rabi več atributov.
- En support lahko uporabiš **le enkrat na char**, zato ga daj tja, kjer dela največ (običajno na glavni skill).

### Primary damage source

To je skill, ki ubije večino mobov in bossov. Od njegove vrste je odvisno, kaj buffaš:

| Damage | Skaliraš z | Ne skalira |
|---|---|---|
| **Attack** (melee, bow, spear, crossbow) | damage weapona, attack speed, accuracy | spell damage |
| **Spell** | spell damage, **+level to spell skills** (wand, staff, focus, amulet), cast speed | damage weapona |
| **Minioni** | minion damage, level gemov, Spirit | tvoj damage in weapon |
| **DoT in ailmenti** (poison, bleed, ignite, chaos DoT) | magnitude in duration ailmenta, DoT damage, damage hita, ki ga nanese | – |
| **Totemi in trapi** | damage skilla v totemu ali trapu, število totemov ali trapov | – |

### Combo: povezovanje skillov

PoE2 ima veliko skillov, ki delujejo v paru: **setup** pripravi tarčo, **payoff** to stanje porabi za velik damage. Zato vrstni red pritiskov šteje.

| Setup (pripravi) | Payoff (porabi) | Primer |
|---|---|---|
| **Heavy Stun** (poln stun bar) | skill z dodatnim efektom na Heavy Stunned tarči | {{g:Rolling Slam}} → {{g:Boneshatter}} (shockwave) |
| **Freeze** | skill, ki porabi Freeze za velik hit | {{g:Permafrost Bolts}} → {{g:Fragmentation Rounds}}; {{g:Wave of Frost}} → {{g:Glacial Cascade}} |
| **Plin, oil, ground** | Detonator ali ignite, ki ga razstreli | {{g:Gas Grenade}} → {{g:Explosive Grenade}}; {{g:Gas Arrow}} → {{g:Explosive Concoction}} |
| **Infusion in remnant** | spell, ki porabi infusion za močnejšo verzijo | {{g:Frostbolt}} → {{g:Spark}} (krog sparkov) |
| **Charge** (Frenzy, Endurance, Power) | skill, ki porabi charge | {{g:Barrage}} → {{g:Lightning Arrow}}; {{g:Spell Totem}} porabi 3 charge |
| **Debuff** (Decay, Contagion, curse) | skill, ki ga porabi ali razširi | {{g:Essence Drain}} z Decayem → {{g:Soul Extraction}} |

> [!tip] Pravilo za bosse
> Najprej **curse ali debuff**, nato **setup**, šele nato **payoff**. Buffe (warcry, Barrage, Temper Weapon) uporabi tik pred payoffom, ker Empower velja le za naslednjih nekaj attackov.

## Defence {#obramba}

| Plast | Kaj dela | Glavni vir |
|---|---|---|
| **Life** | osnovni life | Strength, nodi, gear |
| **Energy Shield** | shield pred lifeom, se rechargea | Intelligence gear |
| **Armour** | zmanjša physical damage (bolj pri manjših hitih) | Strength gear |
| **Evasion** | chance, da se izogneš hitu | Dexterity gear |
| **Deflect** | zmanjša damage dela hitov | Evasion, Shadow (1.0) |
| **Block** | blocka hit (shield) | shieldi, Warbringer |
| **Resistances** | Fire/Cold/Lightning do 75 %, Chaos | gear, kampanja |

**Resi** po kampanji padejo (v endgamu je penalty), zato jih drži na **75 %**. Chaos res je bonus.

## Ailmenti in debuffi (1.0) {#ailmenti}

| Mehanika | 1.0 |
|---|---|
| **Ignite** | traja 5 s (prej 4 s) |
| **Bleeding** | 30 % physical damage hita na sekundo (prej 15 %), 8 s na monstrih; viri bleeda so odstranjeni s treeja |
| **Poison** | traja 4 s (prej 2 s); nov **Necrotic Poison** ne šteje v poison limit |
| **Shock / Freeze / Chill** | Freeze in Pin se lahko porabita večkrat (rari 2×, uniqui 3×) |
| **Exposure** | -30 % elemental resi (prej -20 %) |
| **Withered** | 5 % več prejetega DoT damage na stack, do 10 stackov |
| **Armour Break** | Fully Broken Armour = 25 % več prejetega physical damage, traja 15 s |
| **Impale** | največ 20 stackov (prej 60), lažje nanesti |
| **Decay** (novo) | debuff chaos skillov, ki ga {{g:Soul Extraction}} porabi za ogromno damage |
| **Corrupted Blood** (rework) | dodatna izguba lifea, ko prejmeš damage, do polovice lifea |
| **Opening Blows** (novo) | prvi hiti na tarčo s polnim lifeom, deluje tudi v partyju |

## Crit v 1.0 {#crit}

1.0 je crit močno spremenil:

- S treeja so **odstranjeni skoraj vsi viri increased Critical Hit Chance**.
- **Critical Weakness** zdaj da +1 % *skupnega* crit chance (ni več osnovni) in traja 8 s.
- Crit chance lahko pride na **gloves**, crit damage pa ne več.
- Crit modi na Martial weaponih so zdaj local (veljajo za weapon).
- Na jewelih ni več Critical Hit Chance modov; increased Critical Damage Bonus lahko pride na vse jewele.

> [!tip] Kaj to pomeni
> Crit buildi niso mrtvi, a rabijo **visok base crit chance weapona** in ascendancy vire (npr. Amazon Critical Strike). Za prvi char so varnejši buildi brez crita (ailmenti, minioni, DoT).

## Flaski in charmi (1.0) {#flaski}

- Flask regen na treeju je ~2,5× večji (Mana Flask Recovery 25 %, charges 0,25/s).
- Bonusi *med* flaskom zdaj trajajo **fiksen duration**.
- Lahko imaš do **6 charm slotov** (prej 3). Belti dajo +1–2, Rune of Liberation +1 v weaponu.
- Nov prefix na beltih: +0,56–0,62 Flask Charges per second.

## Weaponi (1.0) {#orozja}

- Two-hand Martial weaponi (quarterstaffi, two-hand mace, crossbowi) delajo ~1,3× damage one-hand weapona (prej 1,4×). Added damage modi na two-handih so manjši za ~9 %.
- **Shieldi** so razdeljeni na **Tower Shield** (Strength), **Crest Shield** in **Targe**. Targe daje **Parry** namesto Raise Shield.
- Novi weaponi: **swordi** (Duelist), **daggerji** in **trapi** (Shadow), več kot 120 novih baz v stilu Aktov 5 in 6.
- Rune v wandih in staffih so močnejše (npr. {{c:Storm Rune|Storm Rune}} 12–18 % extra lightning damage).

## Passive tree (1.0) {#drevo}

- **Free respec** za obstoječe chare.
- **63 jewel socketov**, ki niso več na glavnih attribute poteh, ampak za notable nodi.
- Več kot 500 novih nodov: Duelist (140), Shadow (166), totemi (37), flaski (35 + 23), Decay (12), physical spelli in Pin (23) …
- Novi keystoni: **Emergency Aid**, **Trarthan Ingenuity**, **Arcane Archery**, **Withering Disintegration**, **Indomitable Will**, **Embrace the Night**.
- Viri Endurance, Frenzy in Power Charge so večinoma odstranjeni (ostanejo notable z +1).
"""

# ---------------------------------------------------------------- LEVELING
LEVELING_INTRO = r"""
> [!ok] Kampanja v 1.0
> Kampanja ima zdaj **6 aktov**; **Interludiji so odstranjeni** in njihova vsebina je prenesena drugam. XP v kampanji je prilagojen, da ne zaostaneš za levelom monstrov.

## Splošna pravila {#pravila}

:::steps
- **Pogosto menjaj weapon.** V PoE2 je damage skoraj v celoti odvisen od weapona (pri attackih) ali od gemov in wanda (pri spellih). Preveri vendorje v vsakem mestu.
  Za caster chare je dober wand s +level ali Spell Damage večji upgrade kot nov skill.
- **Resi drži visoko.** Po Aktu 3 začni nabirati Fire/Cold/Lightning; na začetku endgama rabiš 75 %.
- **Ne izpuščaj trajnih nagrad.** Spodaj so označene z ✦. To so resi, +30 Spirit, +20 Life in pointi za weapon set.
- **Prvi Trial čim prej.** Trial of the Sekhemas v Aktu 2 (ali Trial of Chaos v Aktu 3) ti da prvi ascendancy.
- **Uporabi Uncut gem takoj.** Skill gemi rastejo z levelom chara; nov Uncut gem višjega levela ti da močnejšo verzijo.
- **V kampanji ne kupuj dragih stvari.** Gold prihrani za gamble pri vendorjih (dobri Rare itemi) in za respec.
:::

## Trajne nagrade v kampanji {#nagrade}

| Akt | Zona | Nagrada |
|---|---|---|
| 1 | Clearfell (Beira of the Rotten Pack) | ✦ +10 % Cold Resistance |
| 1 | Hunting Grounds | ✦ 2 weapon set pointa |
| 1 | Freythorn (Ritual) | ✦ **+30 Spirit** |
| 1 | Ogham Farmlands | ✦ 2 weapon set pointa |
| 1 | Ogham Manor (Count Geonor) | ✦ +20 maximum Life |
| 1 | The Lost Lute (Una) | ✦ 2 passive pointa (Book of Specialisation) |
| 2 | Keth | ✦ 2 weapon set pointa |
| 2 | Valley of the Titans | ✦ izbira charm bonusa (+1 Charm Slot …) |
| 2 | Deshar | ✦ 2 weapon set pointa |
| 2 | The Spires of Deshar | ✦ +10 % Lightning Resistance |
| 2 | Tradition's Toll | ✦ 2 passive pointa |
| 3 | Jungle Ruins | ✦ 2 weapon set pointa |
| 3 | The Venom Crypts | ✦ izbira: Stun / Ailment Threshold / Mana Regen |
| 3 | Jiquani's Machinarium | ✦ +10 % Fire Resistance |
| 3 | The Azak Bog | ✦ **+30 Spirit** |
| 3 | Aggorat | ✦ 2 weapon set pointa |
| 4 | Eye of Hinekora | ✦ 5 % increased maximum Mana |
| 4 | Halls of the Dead | ✦ 2 weapon set pointa + izbira atributa ali resa |
| 4 | Abandoned Prison | ✦ izbira: Life ali Mana Recovery from Flasks |
| 5 | Dear Veronica (quest) | ✦ Book of Specialisation (v Aktih 1 in 2 je to 2 passive pointa) |

> [!info] Akta 5 in 6
> Akta 5 (vrnitev v Oriath, zone levela 54–60) in 6 (sanje in boj proti the Beast, zone levela 61–64) sta nova v 1.0: 18 novih unique bossov in več kot 20 novih Champion Rare encounterjev. Zone in bossi so v seznamu spodaj. Podatki so datamine s poe2db pred izidom, zato nagrade še niso popolne.

## Liga med kampanjo {#liga}

V **Conquerors of Wraeclast** v vsaki zoni najdeš **majhne cache**. Ubij monstre, ki jih varujejo, poberi cache in ga odnesi **Varricu**. V kampanji je več kot **70 novih točk zanimanja**, kjer rekrutiraš enote ali narediš misije. Več na strani [Liga](liga.html).
"""

LEVELING_OUTRO = r"""
## Leveling po classih {#razredi}

Vsak class ima na strani [Classi](razredi.html) priporočen začetni skill. Na kratko:

| Class | Začetni skilli | Zakaj |
|---|---|---|
| Warrior | {{g:Rolling Slam}}, {{g:Boneshatter}} | močni slami, Stun |
| Ranger | {{g:Lightning Arrow}}, {{g:Escape Shot}} | hiter clear |
| Huntress | {{g:Twister}}, {{g:Whirling Slash}} | Twister cleara cel ekran |
| Mercenary | {{g:Permafrost Bolts}}, {{g:Explosive Grenade}} | Freeze in eksplozije |
| Monk | {{g:Tempest Flurry}}, {{g:Ice Strike}} | hiter quarterstaff |
| Sorceress | {{g:Spark}}, {{g:Frostbolt}} | poceni in varno |
| Witch | {{g:Skeletal Warrior}}, {{g:Contagion}}, {{g:Essence Drain}} | minioni ali DoT |
| Druid | {{g:Volcano}}, {{g:Entangle}} | Druidovi spelli |
| Duelist | {{g:Bloodied Blade}}, {{g:Charged Slash}}, {{g:Cyclone}} | sword; Cyclone iz Uncut gema lvl 7 (~level 22) |
| Shadow | {{g:Viper Strike}}, {{g:Pestilent Volley}}, {{g:Fire Trap}} | poison od začetka, trapi od Uncut gema lvl 5 |
"""

# ---------------------------------------------------------------- CRAFTING
CRAFTING = r"""
> [!info] Kako brati ta vodič
> Najprej so osnove (rarity itemov, prefixi in suffixi), nato najpomembnejši currency, metode za vsak budget in **novosti v 1.0**. Na dnu je celoten seznam currencyja z opisi iz igre.

## Osnove: rarity in modi {#osnove}

| Rarity | Modi | Kako |
|---|---|---|
| **Normal** (bela) | 0 | drop |
| **Magic** (modra) | do 1 prefix + 1 suffix | {{c:Orb of Transmutation}}, {{c:Orb of Augmentation}} |
| **Rare** (rumena) | do 3 prefixe + 3 suffixe | {{c:Regal Orb}}, {{c:Orb of Alchemy}}, {{c:Exalted Orb}} |
| **Unique** (oranžna) | fiksni modi | drop, {{c:Orb of Chance}} |

- **Prefixi** so večinoma damage, life, ES, armour.
- **Suffixi** so večinoma resi, atributi, speed, crit.
- **Item level** določa, kateri tieri modov se lahko pojavijo. Za endgame iščeš baze z ilvl 75+ (za T1 mode 80+).
- **Greater** in **Perfect** verzije orbov (Transmutation, Augmentation, Regal, Exalted, Chaos) zagotovijo minimalni level moda.

## Ključni currency {#valuta}

| Currency | Kaj dela | Kdaj |
|---|---|---|
| {{c:Orb of Transmutation}} | Normal → Magic (1 mod) | začetek vsakega crafta |
| {{c:Orb of Augmentation}} | doda mod Magic itemu | 2. mod na Magic |
| {{c:Regal Orb}} | Magic → Rare (+1 mod) | ko imaš dober Magic item |
| {{c:Orb of Alchemy}} | Normal/Magic → Rare s 4 modi | hitro do Rare |
| {{c:Exalted Orb}} | doda mod Rare itemu | dopolnjevanje do 6 modov; glavni trade currency |
| {{c:Chaos Orb}} | odstrani 1 naključen mod in doda nov | popravljanje slabega moda |
| {{c:Orb of Annulment}} | odstrani 1 naključen mod | odstranitev slabega moda (tveganje) |
| {{c:Divine Orb}} | rerolla vrednosti modov | boljše številke; visoka vrednost |
| {{c:Vaal Orb}} | corrupta item | nepredvidljivo; zadnji korak |
| {{c:Fracturing Orb}} | fracturea (zaklene) naključen mod | **1.0:** samo na Rare s 4+ *fracturable* modi |
| {{c:Artificer's Orb}} | doda socket za rune | vsak weapon in armour |
| {{c:Gemcutter's Prism}} | gem quality | upgrade glavnega skilla |
| {{c:Hinekora's Lock}} | pokaže rezultat naslednjega currencyja | za drage crafte |

## Essence {#esence}

**Essence** pretvorijo Magic item v Rare z **zagotovljenim modom** (npr. Essence of the Body = life). **Perfect** essence zamenjajo naključen mod na Rare itemu z zagotovljenim. Essence najdeš na monstrih, zaprtih v kristalu (ubij jih in poberi essence). Corrupted essence (Hysteria, Delirium, Horror, Insanity) dajo posebne mode.

> [!tip] Najboljši začetni craft
> Bela baza z visokim ilvl → **Essence** za zagotovljen mod (npr. Life) → {{c:Exalted Orb}} za ostale mode. Za weapone: Essence of Abrasion (physical damage), Flames/Ice/Electricity (elemental).

## Omeni {#omeni}

**Omeni** delujejo, ko jih imaš v inventarju in uporabiš ustrezen currency. Najpomembnejši:

| Omen | Efekt |
|---|---|
| Omen of Sinistral / Dextral Exaltation | Exalted Orb doda le **prefix / suffix** |
| Omen of Greater Exaltation | Exalted Orb doda **dva** moda |
| Omen of Sinistral / Dextral Annulment | Annulment odstrani le prefix / suffix |
| Omen of Sinistral / Dextral Erasure | Chaos Orb odstrani le prefix / suffix |
| Omen of Whittling | Chaos Orb odstrani mod z najnižjim levelom |
| Omen of Homogenising Exaltation | Exalted doda mod iste vrste kot obstoječi |
| Omen of Corruption | Vaal Orb ima več možnih outcomeov |
| Omen of Sinistral / Dextral Coronation | Regal Orb doda le prefix / suffix |
| Omen of Abyssal Echoes | rerolla izbiro Desecrated modov |
| Omen of the Sovereign / Liege / Blackblooded | Desecrated mod iz Amanamu / Ulaman / Kurgal skupine |

> [!warn] 1.0
> Ritual omeni *Omen of Chaotic Rarity, Quantity, Monsters* in *Effectiveness* se **ne dobijo več**. Amanamujevi Void omeni dropajo le z določenim chanceom.

## Desecration (Abyss) {#desecration}

Bones iz Abyssa (**Jawbone** za weapone, **Rib** za armour, **Collarbone** za jewellery; Gnawed, Preserved, Ancient) dodajo Rare itemu **skrit (desecrated) mod**. Razkriješ ga pri **Well of Souls** in izbereš med ponujenimi modi. **1.0:** Desecrated modi zdaj jasno povedo, da jih ni mogoče fracturati.

## Runes, Soul Cores in Idoli {#socketables}

Z {{c:Artificer's Orb}} dodaš socket, nato vanj socketaš **socketable**:

- **Runes** (Iron, Body, Mind, Stone, Desert, Glacial, Storm, Vision …): 1.0 jih je buffal v wandih in staffih (npr. Iron Rune 25–60 % Spell Damage). Vision Runes se ne dobijo več.
- **Soul Cores**: močnejši socketabli iz Trial of Chaos. Nov **Soul Core of Vizoma**; Soul Core of Quipolatl ima zdaj limit 1.
- **Idoli**: socketabli za sceptre in druge iteme (npr. Idol of Maxarius +0,30 flask chargev).
- **Aldur's Legacy Runes** so zdaj Socket-Bound; 7 novih.

## Catalysti in Distilled Emotions {#katalizatorji}

- **Catalysti** (Breach) dajo ringom in amuletom quality, ki buffa določeno vrsto modov (npr. Flesh = life, Xoph's = fire).
- **Distilled Emotions** (Delirium, *Liquid ...*): z njimi **anointaš** amulet (doda notable s treeja) in craftaš Time-Lost jewele. 1.0 je spremenil nekaj Liquid efektov na jewelih.

## Vaal in corruption {#vaal}

{{c:Vaal Orb}} corrupta item: lahko doda implicit, spremeni mode ali ne naredi nič. Corruptanega itema ne moreš več craftati z navadnim currencyjem. Dodaten Vaal currency (Vaal Cultivation Orb, Orbs of Sacrifice, Vaal Infusers, Crystallised Corruption) da bolj ciljane corruptione.

## Hooded One in Forgemaster's Bench {#bench}

- **Hooded One** (Akt 1) v 1.0 za gold **preoblikuje skill in support geme**: gem spremeni v Uncut gem iste vrste in levela, ki ga nato porabiš za drug skill. Tako ne izgubiš visokega levela, ko zamenjaš build.
- **Reforging Bench** je preimenovan v **Forgemaster's Bench**: tri iteme iste vrste (npr. unique ali rune) zamenjaš za naključen nov item te vrste.

## Novo v 1.0: league material {#novo}

> [!ok] Conquerors of Wraeclast
> V treasuryjih osvojenih gradov najdeš **nov crafting material**, ki **zamenja neželene mode z naključnimi fractured modi**. Ti modi ostanejo zaklenjeni tudi pri nadaljnjih craftih. To je odlično za Rare iteme z dvema ali tremi dobrimi modi: slabe zamenjaš, nato pa craftaš naprej brez strahu, da izgubiš dobre.

## Metode po budgetu {#metode}

### Začetek lige (skoraj zastonj)

:::steps
- Poberi **bele baze z visokim ilvl** (weapone z dobro bazo).
- {{c:Orb of Transmutation}} + {{c:Orb of Augmentation}} na več baz, obdrži tiste z dobrim modom.
- {{c:Regal Orb}}, nato {{c:Exalted Orb}}, dokler ne zapolniš.
- Za weapon: gamble pri vendorjih za gold in Essence crafti.
:::

### Srednji budget

:::steps
- Kupi ali najdi bazo z **dvema dobrima modoma**.
- Uporabi **Omen of Sinistral/Dextral Exaltation**, da dodaš mod na pravo stran.
- Slab mod odstrani z **Omen of Sinistral/Dextral Annulment** + {{c:Orb of Annulment}}.
- Z **league materialom** zamenjaj neželene mode s fractured modi.
:::

### Visok budget

:::steps
- **Perfect Essence** za zagotovljen T1 mod.
- **Omen of Greater Exaltation** + {{c:Perfect Exalted Orb}} za dva moda naenkrat.
- {{c:Hinekora's Lock}} pred dragim korakom.
- {{c:Divine Orb}} za max rolle, nato po želji {{c:Vaal Orb}} (Omen of Corruption).
:::
"""

# ---------------------------------------------------------------- ENDGAME
ENDGAME = r"""
## Pot v endgame {#pot}

Po koncu **Akta 6** odkleneš **Atlas**: zemljevid z mapami, ki jih odpiraš z **Waystoni**. Mape imajo tier (1–16); višji tier pomeni težje monstre in boljši loot.

:::steps
- **Waystoni T1–T4**: spoznavanje Atlasa, nabiranje pointov in Waystonov.
- **Resi na 75 %** in vsaj 2000 life (ali ekvivalent ES), preden greš na T10+.
- **Tablets** dodajo mapam v okolici dodatne mehanike in loot.
- **Pinnacle bossi** (Arbiter of Ash in league bossi), ko je build pripravljen.
:::

## Atlas Passive Tree (1.0) {#atlas}

> [!ok] Popolnoma prenovljen
> **Core Atlas Tree** je v 1.0 na novo narejen: obstoječi bonusi so združeni v **precej manj nodov**, za cel tree rabiš **75 pointov**. Nekateri nodi, ki so večali težavnost, so zdaj **izbirni** (multi-choice).

- Pointe za Core Atlas Tree dobiš **samo iz map z ikonami v trdnjavi ali iz questov**. Pointov je veliko več, kot jih rabiš, zato je večina teh map neobveznih.
- Prejšnja mehanika, ki je mape v trdnjavi opravila namesto tebe, je odstranjena.
- **League Pinnacle bossi** dajo 3 pointe za svoj tree (prej 6); Expedition ni spremenjen.

## Waystoni in Tablets {#waystoni}

- **Waystone** odpre mapo. Rare Waystoni imajo mode (težje + več loota). Craftaš jih z navadnim currencyjem.
- **Tablets** vplivajo na mape v okolici in jim dodajo mehanike (Breach, Delirium, Ritual, Expedition, Abyss …) ali več loota.
- **1.0:** nekatere mape se lahko **izgubijo ob smrti** (The Jade Isles, Sacred Reservoir, Derelict Mansion, Sealed Vault, The Patriarch Halls, The Matriarch Halls).

## League mehanike na Atlasu {#mehanike}

| Mehanika | Kaj | Loot |
|---|---|---|
| **Breach** | razpoke z monstri, ki jih zapreš s killanjem | Breach Splinterji, catalysti |
| **Delirium** | megla s težjimi monstri | Distilled Emotions, Simulacrum |
| **Ritual** | oltarji, kjer žrtvuješ monstre | Tribute za Omene |
| **Expedition** | izkopavanje z eksplozivi | Artifacts, Rogue's Marker, Exotic Coinage |
| **Abyss** | prepadi z Abyssal monstri | bones za Desecration, Abyssal Omeni |
| **Strongboxes, Essences, Azmeri Spirits** | dodatni izzivi v mapah | currency, essence |
| **Trial of the Sekhemas / Chaos** | endgame Triali | ascendancy, Soul Cores |

## Pinnacle bossi {#sefi}

- **Arbiter of Ash** (glavni pinnacle), **Xesht** (Breach), **The King in the Mists** (Ritual), **Olroth** (Expedition) in **Simulacrum** (Delirium).
- **1.0:** pri boss fragmentih (Crisis Fragments, Origin Cradle, Origin Spark) drop chance ne raste več z Waystone modom na Area Tablets, le z modi na samih Waystonih.

## Nasveti {#nasveti}

> [!tip] Pred mapami
> - Resi 75 %, Chaos vsaj 0 %.
> - Movement skill in movement speed (boots 25 %+).
> - Life flask z dobrimi modi in 6 charm slotov (1.0).
> - Ne hiti v visoke tiere; T1–T5 so dobri za nabiranje Waystonov in pointov.
"""

# ---------------------------------------------------------------- LIGA
LIGA = r"""
> [!ok] Conquerors of Wraeclast
> Prva liga ob izidu 1.0 (**11. 12. 2026**). Pridruži se **Varricu** in njegovim plačancem in osvoji Wraeclast. Na voljo so Standard, Hardcore in Solo Self-Found različice.

## Zgodba lige {#zgodba}

Raziskuješ novo endgame zgodbo in preprečiš prebujenje starodavnega **Blood Lorda**. Rešuješ nove zaveznike, iščeš sovražne utrdbe, razporejaš enote na bojišče in vodiš vojsko do zmage.

## Kampanja: cache in točke zanimanja {#kampanja}

:::steps
- V **vsaki zoni** kampanje so **majhni cache**. Ubij monstre, ki jih varujejo, in jih poberi.
- Vrni se k **Varricu** in pripravi naslednji bojni načrt.
- V kampanji je **več kot 70 novih točk zanimanja**, kjer rekrutiraš enote ali narediš posebne misije.
:::

## Vojska in bitke {#vojska}

- **Rekrutiraj enote**: vsaka ima svoje pluse in minuse, zato izbiraj premišljeno.
- Ko se bitka začne, **podpri vojsko**: prodri v sovražno zaledje in ubij najmočnejše borce.

## Endgame: trdnjava in frakcije {#trdnjava}

- Z Varricom zgradiš **trdnjavo** za svojo vojsko.
- Izbereš eno od **treh frakcij**; vsaka ima svoj stil trdnjave in unikatne enote.
- **Osvajaj gradove** in odkrivaj njihove **treasuryje**: gold, uporabni itemi in pogosto **nov crafting material**, ki zamenja neželene mode z naključnimi **fractured** modi (ti ostanejo zaklenjeni tudi pri nadaljnjih craftih).

## Poveljniki (commanders) {#poveljniki}

Nov sistem v realnem času: napredek na Atlasu lahko **predaš svojim poveljnikom**. Dodeliš jim enote in Waystone, njihova vojska cleara mape in pobere nagrade.

## Globalna vojna frakcij {#vojna}

Ko končaš endgame zgodbo, se pridružiš **vsem igralcem svoje frakcije** v osvajanju Wraeclasta:

- Več kot **100 gradov** za obleganje.
- Grad, zavzet drugi frakciji, da **večji item rarity** in dostop do **posebnih map z donosnimi modi**.
- Vsak grad tvoje frakcije je izhodišče za raziskovanje Atlasa.

## Izzivi in nagrade {#izzivi}

| Izzivi | Nagrada |
|---|---|
| 2, 4, 6, 8 | kosi **Lordsworn Armour Set** (samo v tej ligi) |
| od 1. naprej | kosi **Conquerors of Wraeclast Totem** za hideout |

> [!tip] Nasvet za ligo
> Cache v kampanji poberi sproti, ker so osnova za prve bitke. V endgamu izberi frakcijo, ki jo igrajo tvoji prijatelji: skupna vojna frakcij nagrajuje skupno igro.
"""

# ---------------------------------------------------------------- PATCH POVZETEK
PATCH_SUMMARY = r"""
## Najpomembnejše spremembe 1.0 {#povzetek}

| Področje | Kaj je novo |
|---|---|
| **Kampanja** | Akta 5 in 6 (24 zon, 18 novih bossov), Interludiji odstranjeni, prilagojen XP |
| **Classi** | **Duelist** (Knight, Master at Arms) in **Shadow** (Assassin, Infiltrator) |
| **Liga** | Conquerors of Wraeclast: vojska, gradovi, frakcije, poveljniki |
| **Skilli** | 58 novih skillov, 70 novih supportov, 49 supportov odstranjenih, 29 preimenovanih |
| **Uniqui** | 66 novih uniquov, 48 predelanih |
| **Crit** | skoraj vsi viri crit chancea odstranjeni s treeja |
| **Ailmenti** | Bleed 30 %/8 s, Poison 4 s + Necrotic Poison, Ignite 5 s, nov Decay |
| **Passive tree** | 63 jewel socketov, več kot 500 novih nodov, 6 novih keystonov |
| **Flaski** | ~2,5× več regena, 6 charm slotov |
| **Atlas** | Core Atlas Tree prenovljen (75 pointov) |
| **Crafting** | Fracturing Orb rabi 4 fracturable mode, league material za fractured mode |
"""

# ---------------------------------------------------------------- STANJE PODATKOV (začetna stran)
STATUS = (
    "**Stanje 11. 12. 2026 (pred startom lige ob 20:00):** načrti treeja in opisi ascendancyjev so na **uradnem 1.0 treeju**, dodani so Akta 5–6 in build za **Master at Arms**. "
    "Tieri so iz tier list pred izidom ([Buildi → meta](buildi.html#meta)); po izidu jih preverimo s poe.ninja."
)
