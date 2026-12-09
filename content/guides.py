"""Vodiči v mini-markdownu (glej tools/render.py: md()).

Oznake: {{g:Gem}} gem s tooltipom, {{u:Unikat}} unikat, {{c:Valuta}} valuta.
"""

# ---------------------------------------------------------------- OSNOVE
OSNOVE = r"""
> [!info] Za koga je ta stran
> Za vse, ki začenjajo PoE2 1.0 ali se vračajo iz Early Accessa. Vse mehanike so opisane po **1.0.0 patch notes**; kjer se je kaj spremenilo, je to označeno z **1.0**.

## Liki, razredi in ascendancy {#razredi}

V 1.0 je **10 razredov**: Warrior, Ranger, Huntress, Mercenary, Monk, Sorceress, Witch, Druid ter nova **Duelist** in **Shadow**. Vsak razred ima 2 do 4 **ascendancy** podrazrede (skupaj 27). Ascendancy točke dobiš v **Trialih**:

| Ascendancy | Kje | Točke |
|---|---|---|
| 1. | Trial of the Sekhemas (Akt 2) ali Trial of Chaos (Akt 3) | 2 |
| 2. | drugi Trial v kampanji (višja stopnja) | 2 |
| 3. in 4. | Triali v endgamu (višji nivoji Djinn Barya / Inscribed Ultimatum) | 4 |

> [!tip] Nasvet
> Prvi Trial naredi takoj, ko lahko (okoli levela 22–28). Prvi ascendancy je skoraj vedno največja okrepitev v kampanji.

## Atributi in oprema {#atributi}

- **Strength** (rdeči gemi): življenje, oklep (Armour), maci, ščiti.
- **Dexterity** (zeleni gemi): natančnost (Accuracy), izmikanje (Evasion), loki, sulice, samostreli.
- **Intelligence** (modri gemi): mana, Energy Shield, palice (Wands), Staffi, Sceptri.

Oprema ima zahteve po atributih, zato jih pobiraš na drevesu. Ni ti treba vzeti vseh malih vozlišč z atributi; pogosto zadostujejo oprema in nekaj točk v pravi smeri.

## Gemi in supporti {#gemi}

PoE2 nima socketov v opremi. Vse skille dobiš iz **Uncut Skill Gem** (izbereš skill) in **Uncut Support Gem** (izbereš support). Vsak skill gem ima do **5 support socketov**; socket dodajaš z {{c:Lesser Jeweller's Orb}}, {{c:Greater Jeweller's Orb}} in {{c:Perfect Jeweller's Orb}}.

- En support gem lahko uporabiš **le enkrat** na lika (razen nekaterih izjem).
- Supporti imajo **tier** (npr. {{g:Brutality I}}, Brutality II …). Višji tier je močnejši, a zahteva več atributov.
- **Spirit gemi** (Heraldi, auri, minioni) rezervirajo **Spirit**. Spirit dobiš iz kampanje (+30 dvakrat), Sceptrov, amuletov in prsnih oklepov.

> [!warn] 1.0: odstranjeni in preimenovani supporti
> **49 supportov je odstranjenih** (npr. vse Bleed I–IV in Poison I–III, Volatility, Armour Break I–III, ločeni Fire/Cold/Lightning Penetration so zdaj {{g:Elemental Penetration}}). **29 jih je preimenovanih** (npr. Ambush → {{g:Find Weakness}}). Seznam je na strani [Gemi](gemi.html) in [Patch 1.0](patch.html).

## Obramba {#obramba}

| Plast | Kaj dela | Glavni vir |
|---|---|---|
| **Life** | osnovno življenje | Strength, vozlišča, oprema |
| **Energy Shield** | ščit pred življenjem, se polni | Intelligence oprema |
| **Armour** | zmanjša fizično škodo (bolj pri manjših udarcih) | Strength oprema |
| **Evasion** | možnost, da se izogneš udarcu | Dexterity oprema |
| **Deflect** | zmanjša škodo dela udarcev | Evasion, Shadow (1.0) |
| **Block** | blokira udarec (ščit) | ščiti, Warbringer |
| **Resistances** | Fire/Cold/Lightning do 75 %, Chaos | oprema, kampanja |

**Odpornosti** po kampanji padejo (v endgamu je kazen), zato jih drži na **75 %**. Chaos resistance je bonus.

## Ailmenti in debuffi (1.0) {#ailmenti}

| Mehanika | 1.0 |
|---|---|
| **Ignite** | traja 5 s (prej 4 s) |
| **Bleeding** | 30 % fizične škode udarca na sekundo (prej 15 %), 8 s na pošastih; viri bleeda so odstranjeni z drevesa |
| **Poison** | traja 4 s (prej 2 s); nov **Necrotic Poison** ne šteje v omejitev strupov |
| **Shock / Freeze / Chill** | Freeze in Pin se lahko porabita večkrat (redki 2×, unikatni 3×) |
| **Exposure** | -30 % elementarne odpornosti (prej -20 %) |
| **Withered** | 5 % več prejete DoT škode na sklad, do 10 skladov |
| **Armour Break** | Fully Broken Armour = 25 % več prejete fizične škode, traja 15 s |
| **Impale** | največ 20 skladov (prej 60), lažje nanesti |
| **Decay** (novo) | debuff kaos skillov, ki ga {{g:Soul Extraction}} porabi za ogromno škodo |
| **Corrupted Blood** (predelano) | dodatna izguba življenja ob prejeti škodi, do polovice življenja |
| **Opening Blows** (novo) | prvi udarci v polnem življenju tarče, deluje tudi s soigralci |

## Kritični udarci v 1.0 {#crit}

1.0 je crit močno spremenil:

- Z drevesa so **odstranjeni skoraj vsi viri increased Critical Hit Chance**.
- **Critical Weakness** zdaj da +1 % *skupnega* crit chance (ni več osnovni) in traja 8 s.
- Crit chance lahko pride na **rokavice**, crit damage pa ne več.
- Crit modi na Martial orožjih so zdaj lokalni (veljajo za orožje).
- Na jewelih ni več Critical Hit Chance modov; increased Critical Damage Bonus lahko pride na vse jewele.

> [!tip] Kaj to pomeni
> Crit buildi niso mrtvi, a potrebujejo **visoko osnovno crit možnost orožja** in ascendancy vire (npr. Amazon Critical Strike). Za prvi lik so varnejši buildi brez crita (ailmenti, minioni, DoT).

## Flaski in charmi (1.0) {#flaski}

- Flask regeneracija na drevesu je ~2,5× večja (Mana Flask Recovery 25 %, naboji 0,25/s).
- Bonusi *med* flaskom so zdaj bonusi za **fiksno trajanje**.
- Lahko imaš do **6 charm slotov** (prej 3). Pasovi dajo +1–2, Rune of Liberation +1 v orožju.
- Nov prefix na pasovih: +0,56–0,62 Flask Charges per second.

## Orožja (1.0) {#orozja}

- Dvoročna Martial orožja (Quarterstaff, dvoročni maci, samostreli) delajo ~1,3× škode enoročnega (prej 1,4×). Added damage modi na dvoročnih so manjši za ~9 %.
- **Ščiti** so razdeljeni na **Tower Shield** (Strength), **Crest Shield** in **Targe**. Targe daje **Parry** namesto Raise Shield.
- Nova orožja: **meči** (Duelist), **bodala** in **pasti** (Shadow), več kot 120 novih baz v slogu Aktov 5 in 6.
- Rune v palicah in Staffih so močnejše (npr. {{c:Storm Rune|Storm Rune}} 12–18 % dodatne strelne škode).

## Drevo pasivnih veščin (1.0) {#drevo}

- **Brezplačen respec** za obstoječe like.
- **63 jewel socketov**, ki niso več na glavnih atributnih poteh, ampak za notable vozlišči.
- Več kot 500 novih vozlišč: Duelist (140), Shadow (166), totemi (37), flaski (35 + 23), Decay (12), fizični uroki in Pin (23) …
- Novi keystoni: **Emergency Aid**, **Trarthan Ingenuity**, **Arcane Archery**, **Withering Disintegration**, **Indomitable Will**, **Embrace the Night**.
- Viri Endurance, Frenzy in Power Charge so večinoma odstranjeni (ostanejo notable z +1).
"""

# ---------------------------------------------------------------- LEVELING
LEVELING_INTRO = r"""
> [!ok] Kampanja v 1.0
> Kampanja ima zdaj **6 aktov**; **Interludiji so odstranjeni** in njihova vsebina je prenesena drugam. Izkušnje v kampanji so prilagojene, da ne zaostaneš za nivojem pošasti.

## Splošna pravila {#pravila}

:::steps
- **Menjaj orožje pogosto.** V PoE2 je škoda skoraj v celoti odvisna od orožja (pri napadih) ali od gemov in palice (pri urokih). Preveri prodajalce v vsakem mestu.
  Za kaster like je dobra palica s +level ali Spell Damage večji skok kot nov skill.
- **Odpornosti drži visoko.** Po Aktu 3 začni nabirati Fire/Cold/Lightning; ob začetku endgama potrebuješ 75 %.
- **Ne izpuščaj trajnih nagrad.** Spodaj so označene z ✦. To so odpornosti, +30 Spirit, +20 Life in točke za weapon set.
- **Prvi Trial čim prej.** Trial of the Sekhemas v Aktu 2 (ali Trial of Chaos v Aktu 3) ti da prvi ascendancy.
- **Uporabi Uncut gem takoj.** Skill gemi rastejo z levelom lika; nov Uncut gem višjega levela ti da močnejšo verzijo.
- **Ne kupuj dragih stvari v kampanji.** Zlato prihrani za Gamble pri prodajalcih (dobri Rare predmeti) in za respec.
:::

## Trajne nagrade v kampanji {#nagrade}

| Akt | Območje | Nagrada |
|---|---|---|
| 1 | Clearfell (Beira of the Rotten Pack) | ✦ +10 % Cold Resistance |
| 1 | Hunting Grounds | ✦ 2 Weapon Set točki |
| 1 | Freythorn (Ritual) | ✦ **+30 Spirit** |
| 1 | Ogham Farmlands | ✦ 2 Weapon Set točki |
| 1 | Ogham Manor (Count Geonor) | ✦ +20 maximum Life |
| 1 | The Lost Lute (Una) | ✦ 2 pasivni točki (Book of Specialisation) |
| 2 | Keth | ✦ 2 Weapon Set točki |
| 2 | Valley of the Titans | ✦ izbira charm bonusa (+1 Charm Slot …) |
| 2 | Deshar | ✦ 2 Weapon Set točki |
| 2 | The Spires of Deshar | ✦ +10 % Lightning Resistance |
| 2 | Tradition's Toll | ✦ 2 pasivni točki |
| 3 | Jungle Ruins | ✦ 2 Weapon Set točki |
| 3 | The Venom Crypts | ✦ izbira: Stun / Ailment Threshold / Mana Regen |
| 3 | Jiquani's Machinarium | ✦ +10 % Fire Resistance |
| 3 | The Azak Bog | ✦ **+30 Spirit** |
| 3 | Aggorat | ✦ 2 Weapon Set točki |
| 4 | Eye of Hinekora | ✦ 5 % increased maximum Mana |
| 4 | Halls of the Dead | ✦ 2 Weapon Set točki + izbira atributa/odpornosti |
| 4 | Abandoned Prison | ✦ izbira: Life ali Mana Recovery from Flasks |
| 5–6 | (nova akta) | dopolnimo po izidu 11. 12. |

> [!info] Akta 5 in 6
> Akta 5 (vrnitev v Oriath) in 6 sta nova v 1.0: 24 območij, 18 novih unikatnih šefov in več kot 20 novih Champion Rare srečanj. Natančne nagrade dodamo, ko bodo podatki po izidu na voljo. Znano je, da Akt 5 začne z nalogama *The Siege of Oriath* in *Infiltrating Oriath*.

## Liga med kampanjo {#liga}

V **Conquerors of Wraeclast** v vsakem območju najdeš **majhne zaloge (caches)**. Ubij pošasti, ki jih varujejo, poberi zalogo in jo odnesi **Varricu**. V kampanji je več kot **70 novih točk zanimanja**, kjer rekrutiraš enote ali opraviš misije. Več na strani [Liga](liga.html).
"""

LEVELING_OUTRO = r"""
## Leveling po razredih {#razredi}

Vsak razred ima na strani [Razredi](razredi.html) priporočen začetni skill. Na kratko:

| Razred | Začetni skilli | Zakaj |
|---|---|---|
| Warrior | {{g:Rolling Slam}}, {{g:Boneshatter}} | močni slami, Stun |
| Ranger | {{g:Lightning Arrow}}, {{g:Escape Shot}} | hitro čiščenje |
| Huntress | {{g:Twister}}, {{g:Whirling Slash}} | Twister čisti zaslon |
| Mercenary | {{g:Permafrost Bolts}}, {{g:Explosive Grenade}} | Freeze in eksplozije |
| Monk | {{g:Tempest Flurry}}, {{g:Ice Strike}} | hitra palica |
| Sorceress | {{g:Spark}}, {{g:Frostbolt}} | poceni in varno |
| Witch | {{g:Skeletal Warrior}}, {{g:Contagion}}, {{g:Essence Drain}} | minioni ali DoT |
| Druid | {{g:Volcano}}, {{g:Entangle}} | Druidovi uroki |
| Duelist | {{g:Charged Slash}}, {{g:Slicing Winds}}, {{g:Cyclone}} | meč; Cyclone že iz Uncut gema lvl 7 |
| Shadow | {{g:Viper Strike}}, {{g:Pestilent Volley}}, {{g:Fire Trap}} | strup od začetka, pasti od Uncut gema lvl 5 |
"""

# ---------------------------------------------------------------- CRAFTING
CRAFTING = r"""
> [!info] Kako brati ta vodič
> Najprej so osnove (rednosti predmetov, prefixi in suffixi), nato najpomembnejša valuta, metode za vsak budget in **novosti v 1.0**. Na dnu je celoten seznam valut z opisi iz igre.

## Osnove: rednost in modi {#osnove}

| Rednost | Modi | Kako |
|---|---|---|
| **Normal** (bela) | 0 | drop |
| **Magic** (modra) | do 1 prefix + 1 suffix | {{c:Orb of Transmutation}}, {{c:Orb of Augmentation}} |
| **Rare** (rumena) | do 3 prefixe + 3 suffixe | {{c:Regal Orb}}, {{c:Orb of Alchemy}}, {{c:Exalted Orb}} |
| **Unique** (oranžna) | fiksni modi | drop, {{c:Orb of Chance}} |

- **Prefixi** so večinoma škoda, življenje, ES, oklep.
- **Suffixi** so večinoma odpornosti, atributi, hitrost, crit.
- **Item level** določa, kateri tieri modov se lahko pojavijo. Za endgame iščeš baze z ilvl 75+ (za T1 mode 80+).
- **Greater** in **Perfect** verzije orbov (Transmutation, Augmentation, Regal, Exalted, Chaos) zagotovijo minimalni nivo moda.

## Ključna valuta {#valuta}

| Valuta | Kaj dela | Kdaj |
|---|---|---|
| {{c:Orb of Transmutation}} | Normal → Magic (1 mod) | začetek vsakega crafta |
| {{c:Orb of Augmentation}} | doda mod Magic predmetu | 2. mod na Magic |
| {{c:Regal Orb}} | Magic → Rare (+1 mod) | ko imaš dober Magic predmet |
| {{c:Orb of Alchemy}} | Normal/Magic → Rare s 4 modi | hitro do Rare |
| {{c:Exalted Orb}} | doda mod Rare predmetu | dopolnjevanje do 6 modov; glavna menjalna valuta |
| {{c:Chaos Orb}} | odstrani 1 naključen mod in doda nov | popravljanje slabega moda |
| {{c:Orb of Annulment}} | odstrani 1 naključen mod | odstranitev slabega moda (tveganje) |
| {{c:Divine Orb}} | ponovno vrže vrednosti modov | izboljšanje številk; visoka vrednost |
| {{c:Vaal Orb}} | pokvari (corrupt) predmet | nepredvidljivo; zadnji korak |
| {{c:Fracturing Orb}} | zaklene (fracture) naključen mod | **1.0:** samo na Rare s 4+ *fracturable* modi |
| {{c:Artificer's Orb}} | doda socket za rune | vsako orožje in oklep |
| {{c:Gemcutter's Prism}} | kvaliteta gema | izboljšanje glavnega skilla |
| {{c:Hinekora's Lock}} | pokaže rezultat naslednje valute | za drage crafte |

## Esence {#esence}

**Esence** pretvorijo Magic predmet v Rare z **zagotovljenim modom** (npr. Essence of the Body = življenje). **Perfect** esence zamenjajo naključen mod na Rare predmetu z zagotovljenim. Esence najdeš na pošastih, zaprtih v kristalu (ubij jih in poberi esenco). Corrupted esence (Hysteria, Delirium, Horror, Insanity) dajo posebne mode.

> [!tip] Najboljši začetni craft
> Bela baza z visokim ilvl → **Essence** za zagotovljen mod (npr. Life) → {{c:Exalted Orb}} za ostale mode. Za orožja: Essence of Abrasion (fizična škoda), Flames/Ice/Electricity (elementarna).

## Omeni {#omeni}

**Omeni** delujejo, ko jih imaš v inventarju in uporabiš ustrezno valuto. Najpomembnejši:

| Omen | Učinek |
|---|---|
| Omen of Sinistral / Dextral Exaltation | Exalted Orb doda le **prefix / suffix** |
| Omen of Greater Exaltation | Exalted Orb doda **dva** moda |
| Omen of Sinistral / Dextral Annulment | Annulment odstrani le prefix / suffix |
| Omen of Sinistral / Dextral Erasure | Chaos Orb odstrani le prefix / suffix |
| Omen of Whittling | Chaos Orb odstrani mod z najnižjim levelom |
| Omen of Homogenising Exaltation | Exalted doda mod iste vrste kot obstoječi |
| Omen of Corruption | Vaal Orb ima več možnih izidov |
| Omen of Sinistral / Dextral Coronation | Regal Orb doda le prefix / suffix |
| Omen of Abyssal Echoes | ponovno vrže izbiro Desecrated modov |
| Omen of the Sovereign / Liege / Blackblooded | Desecrated mod iz Amanamu / Ulaman / Kurgal skupine |

> [!warn] 1.0
> Ritual omeni *Omen of Chaotic Rarity, Quantity, Monsters* in *Effectiveness* se **ne dobijo več**. Amanamujevi Void omeni padejo le z možnostjo.

## Desecration (Abyss) {#desecration}

Kosti iz Abyssa (**Jawbone** za orožja, **Rib** za oklepe, **Collarbone** za nakit; Gnawed, Preserved, Ancient) dodajo Rare predmetu **skrit (desecrated) mod**. Razkriješ ga pri **Well of Souls** in izbereš med ponujenimi modi. **1.0:** Desecrated modi zdaj jasno povedo, da jih ni mogoče fracturati.

## Runes, Soul Cores in Idoli {#socketables}

Z {{c:Artificer's Orb}} dodaš socket, nato vanj vstaviš **socketable**:

- **Runes** (Iron, Body, Mind, Stone, Desert, Glacial, Storm, Vision …): 1.0 jih je okrepil v palicah in Staffih (npr. Iron Rune 25–60 % Spell Damage). Vision Runes se ne dobijo več.
- **Soul Cores**: močnejši socketabli iz Trial of Chaos. Nov **Soul Core of Vizoma**; Soul Core of Quipolatl je zdaj omejen na 1.
- **Idoli**: socketabli za Sceptre in druge predmete (npr. Idol of Maxarius +0,30 flask nabojev).
- **Aldur's Legacy Runes** so zdaj Socket-Bound; 7 novih.

## Katalizatorji in Distilled Emotions {#katalizatorji}

- **Catalysts** (Breach) dajo kvaliteto prstanom in amuletom, ki okrepi določeno vrsto modov (npr. Flesh = življenje, Xoph's = ogenj).
- **Distilled Emotions** (Delirium, *Liquid ...*): z njimi **anointaš** amulet (doda notable z drevesa) in craftaš Time-Lost jewele. 1.0 je spremenil nekaj Liquid učinkov na jewelih.

## Vaal in korupcija {#vaal}

{{c:Vaal Orb}} pokvari predmet: lahko doda implicit, spremeni mode ali naredi nič. Pokvarjenega predmeta ne moreš več spreminjati z navadno valuto. Dodatne Vaal valute (Vaal Cultivation Orb, Orbs of Sacrifice, Vaal Infusers, Crystallised Corruption) dajo bolj ciljane korupcije.

## Hooded One in Forgemaster's Bench {#bench}

- **Hooded One** (Akt 1) v 1.0 za zlato **preoblikuje skill in support geme**: gem spremeni v Uncut gem iste vrste in levela, ki ga nato porabiš za drug skill. Tako ne izgubiš visokega levela, ko zamenjaš build.
- **Reforging Bench** je preimenovan v **Forgemaster's Bench**: tri predmete iste vrste (npr. unikate ali rune) zamenjaš za naključen nov predmet te vrste.

## Novo v 1.0: ligaški material {#novo}

> [!ok] Conquerors of Wraeclast
> V zakladnicah osvojenih gradov najdeš **nov crafting material**, ki **zamenja neželene mode z naključnimi fractured modi**. Ti modi ostanejo zaklenjeni tudi pri nadaljnjih craftih. To je odlično za Rare predmete z dvema ali tremi dobrimi modi: slabe zamenjaš, nato pa craftaš naprej brez strahu, da izgubiš dobre.

## Metode po budgetu {#metode}

### Začetek lige (skoraj zastonj)

:::steps
- Poberi **bele baze z visokim ilvl** (orožja z dobro osnovo).
- {{c:Orb of Transmutation}} + {{c:Orb of Augmentation}} na več baz, obdrži tiste z dobrim modom.
- {{c:Regal Orb}}, nato {{c:Exalted Orb}}, dokler ne zapolniš.
- Za orožje: gamble pri prodajalcih z zlatom in Essence crafti.
:::

### Srednji budget

:::steps
- Kupi ali najdi bazo z **dvema dobrima modoma**.
- Uporabi **Omen of Sinistral/Dextral Exaltation**, da dodaš mod na pravo stran.
- Slab mod odstrani z **Omen of Sinistral/Dextral Annulment** + {{c:Orb of Annulment}}.
- Z **ligaškim materialom** zamenjaj neželene mode s fractured.
:::

### Visok budget

:::steps
- **Perfect Essence** za zagotovljen T1 mod.
- **Omen of Greater Exaltation** + {{c:Perfect Exalted Orb}} za dva moda naenkrat.
- {{c:Hinekora's Lock}} pred dragim korakom.
- {{c:Divine Orb}} za največje vrednosti, nato po želji {{c:Vaal Orb}} (Omen of Corruption).
:::
"""

# ---------------------------------------------------------------- ENDGAME
ENDGAME = r"""
## Pot v endgame {#pot}

Po koncu **Akta 6** odkleneš **Atlas**: zemljevid z mapami, ki jih odpiraš z **Waystoni**. Mape imajo tier (1–16); višji tier pomeni težje pošasti in boljši plen.

:::steps
- **Waystoni T1–T4**: spoznavanje Atlasa, nabiranje točk in Waystonov.
- **Odpornosti na 75 %** in vsaj 2000 življenja (ali ekvivalent ES), preden greš na T10+.
- **Tablets** dodajo mapam v okolici dodatne mehanike in plen.
- **Pinnacle šefi** (Arbiter of Ash in ligaški šefi), ko je build pripravljen.
:::

## Atlas Passive Tree (1.0) {#atlas}

> [!ok] Popolnoma prenovljen
> **Core Atlas Tree** je v 1.0 na novo narejen: obstoječi bonusi so združeni v **precej manj vozlišč**, za celotno drevo potrebuješ **75 točk**. Nekatera vozlišča, ki so večala težavnost, so zdaj **izbirna** (multi-choice).

- Točke za Core Atlas Tree dobiš **samo iz map z ikonami v trdnjavi ali iz nalog**. Točk je veliko več, kot jih potrebuješ, zato je večina teh map neobvezna.
- Prejšnja mehanika, ki je mape v trdnjavi opravila namesto tebe, je odstranjena.
- **League Pinnacle šefi** dajo 3 točke za svoje drevo (prej 6); Expedition ni spremenjen.

## Waystoni in Tablets {#waystoni}

- **Waystone** odpre mapo. Rare Waystoni imajo mode (težje + več plena). Craftaš jih z navadno valuto.
- **Tablets** vplivajo na mape v okolici in jim dodajo mehanike (Breach, Delirium, Ritual, Expedition, Abyss …) ali več plena.
- **1.0:** nekatere mape se lahko **izgubijo ob smrti** (The Jade Isles, Sacred Reservoir, Derelict Mansion, Sealed Vault, The Patriarch Halls, The Matriarch Halls).

## Ligaške mehanike na Atlasu {#mehanike}

| Mehanika | Kaj | Plen |
|---|---|---|
| **Breach** | razpoke s pošastmi, ki jih zapreš z ubijanjem | Breach Splinters, katalizatorji |
| **Delirium** | megla s težjimi pošastmi | Distilled Emotions, Simulacrum |
| **Ritual** | oltarji, kjer žrtvuješ pošasti | Tribute za Omene |
| **Expedition** | izkopavanje z eksplozivi | Artifacts, Rogue's Marker, Exotic Coinage |
| **Abyss** | prepadi z Abyssal pošastmi | kosti za Desecration, Abyssal Omeni |
| **Strongboxes, Essences, Azmeri Spirits** | dodatni izzivi v mapah | valuta, esence |
| **Trial of the Sekhemas / Chaos** | endgame Triali | ascendancy, Soul Cores |

## Pinnacle šefi {#sefi}

- **Arbiter of Ash** (glavni pinnacle), **Xesht** (Breach), **The King in the Mists** (Ritual), **Olroth** (Expedition) in **Simulacrum** (Delirium).
- **1.0:** pri šefovskih fragmentih (Crisis Fragments, Origin Cradle, Origin Spark) možnost dropa ne raste več z Waystone modom na Area Tablets, le z modi na Waystonih samih.

## Nasveti {#nasveti}

> [!tip] Pred mapami
> - Odpornosti 75 %, Chaos vsaj 0 %.
> - Gibalni skill in hitrost gibanja (škornji 25 %+).
> - Life flask z dobrimi modi in 6 charm slotov (1.0).
> - Ne hiti v visoke tiere; T1–T5 so dobri za nabiranje Waystonov in točk.
"""

# ---------------------------------------------------------------- LIGA
LIGA = r"""
> [!ok] Conquerors of Wraeclast
> Prva liga ob izidu 1.0 (**11. 12. 2026**). Pridruži se **Varricu** in njegovim plačancem in osvoji Wraeclast. Na voljo so Standard, Hardcore in Solo Self-Found različice.

## Zgodba lige {#zgodba}

Raziskuješ novo endgame zgodbo in preprečiš prebujenje starodavnega **Blood Lorda**. Rešuješ nove zaveznike, iščeš sovražne utrdbe, razporejaš enote na bojišče in vodiš vojsko do zmage.

## Kampanja: zaloge in točke zanimanja {#kampanja}

:::steps
- V **vsakem območju** kampanje so **majhne zaloge (caches)**. Ubij pošasti, ki jih varujejo, in jih poberi.
- Vrni se k **Varricu** in pripravi naslednji bojni načrt.
- V kampanji je **več kot 70 novih točk zanimanja**, kjer rekrutiraš enote ali opraviš posebne misije.
:::

## Vojska in bitke {#vojska}

- **Rekrutiraj enote**: vsaka ima svoje prednosti in slabosti, zato izbiraj premišljeno.
- Ko se bitka začne, **podpri vojsko**: prodri v sovražno zaledje in ubij najmočnejše borce.

## Endgame: trdnjava in frakcije {#trdnjava}

- Z Varricom zgradiš **trdnjavo** za svojo vojsko.
- Izbereš eno od **treh frakcij**; vsaka ima svoj slog trdnjave in edinstvene enote.
- **Osvajaj gradove** in odkrivaj njihove **zakladnice**: zlato, uporabni predmeti in pogosto **nov crafting material**, ki zamenja neželene mode z naključnimi **fractured** modi (ti ostanejo zaklenjeni tudi pri nadaljnjih craftih).

## Poveljniki (commanders) {#poveljniki}

Nov sistem v realnem času: napredek na Atlasu lahko **predaš svojim poveljnikom**. Dodeliš jim enote in Waystone, njihova vojska počisti mape in pobere nagrade.

## Globalna vojna frakcij {#vojna}

Ko končaš endgame zgodbo, se pridružiš **vsem igralcem svoje frakcije** v osvajanju Wraeclasta:

- Več kot **100 gradov** za obleganje.
- Grad, zavzet drugi frakciji, da **večjo rednost predmetov** in dostop do **posebnih map z donosnimi modi**.
- Vsak grad tvoje frakcije je izhodišče za raziskovanje Atlasa.

## Izzivi in nagrade {#izzivi}

| Izzivi | Nagrada |
|---|---|
| 2, 4, 6, 8 | kosi **Lordsworn Armour Set** (samo v tej ligi) |
| od 1. naprej | kosi **Conquerors of Wraeclast Totem** za hideout |

> [!tip] Nasvet za ligo
> Zaloge v kampanji poberi sproti, ker so osnova za prve bitke. V endgamu izberi frakcijo, ki jo igrajo tvoji prijatelji: skupna vojna frakcij nagrajuje skupno igro.
"""

# ---------------------------------------------------------------- PATCH POVZETEK
PATCH_SUMMARY = r"""
## Najpomembnejše spremembe 1.0 {#povzetek}

| Področje | Kaj je novo |
|---|---|
| **Kampanja** | Akta 5 in 6 (24 območij, 18 novih šefov), Interludiji odstranjeni, prilagojene izkušnje |
| **Razredi** | **Duelist** (Knight, Master at Arms) in **Shadow** (Assassin, Infiltrator) |
| **Liga** | Conquerors of Wraeclast: vojska, gradovi, frakcije, poveljniki |
| **Skilli** | 58 novih skillov, 70 novih supportov, 49 supportov odstranjenih, 29 preimenovanih |
| **Unikati** | 66 novih unikatov, 48 predelanih |
| **Crit** | skoraj vsi viri crit chance odstranjeni z drevesa |
| **Ailmenti** | Bleed 30 %/8 s, Poison 4 s + Necrotic Poison, Ignite 5 s, nov Decay |
| **Drevo** | 63 jewel socketov, več kot 500 novih vozlišč, 6 novih keystonov |
| **Flaski** | ~2,5× več regeneracije, 6 charm slotov |
| **Atlas** | Core Atlas Tree prenovljen (75 točk) |
| **Crafting** | Fracturing Orb zahteva 4 fracturable mode, ligaški material za fractured mode |
"""

# ---------------------------------------------------------------- STANJE PODATKOV (začetna stran)
STATUS = (
    "**Stanje 9. 12. 2026:** uradne patch notes so nespremenjene od objave. Drevo pasivk za 1.0, Akta 5–6 in "
    "Master at Arms še niso objavljeni; dopolnimo jih ob izidu 11. 12."
)
