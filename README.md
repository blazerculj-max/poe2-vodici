# PoE2 1.0 vodiči

Neuradna slovenska stran za **Path of Exile 2 · 1.0 · Conquerors of Wraeclast**: build vodiči, razredi in ascendancy, leveling, crafting, unikati, gemi, endgame, liga in celotne patch notes z iskalnikom.

**Stran:** https://blazerculj-max.github.io/poe2-vodici/

## Vsebina

| Stran | Kaj |
|---|---|
| Buildi | 26 build vodičev (vsi ascendancyji razen Master at Arms): hitri pregled (najboljši za mapping / bossing / oboje), skilli in supporti, načrt po levelih (kdaj dobiš kateri gem), interaktivno pasivno drevo s točkami po levelih, ascendancy, oprema in 1.0 spremembe |
| Razredi | 10 razredov, 27 ascendancyjev, vozlišča in 1.0 spremembe |
| Leveling | pravila, trajne nagrade v kampanji, akti 1–6, začetni skilli |
| Crafting | valute, esence, omeni, desecration, rune, novi ligaški material, metode po budgetu |
| Unikati / Gemi | iskalnik z oznakami *novo* / *spremenjeno* / *odstranjeno* / *preimenovano* |
| Endgame, Liga, Osnove | vodiči |
| Patch 1.0 | uradne patch notes z iskanjem |

## Viri

- Uradne [1.0.0 patch notes](https://pathofexile2.com/community/post/683) (JSON: `https://pathofexile2.com/internal-api/community/posts/683`)
- [poe2db.tw](https://poe2db.tw) (CC BY-NC-SA 3.0): gemi, unikati, valute, ascendancy, akti; 1.0 datamine strani `Conquerors_of_Wraeclast_gems` in `_uniques`
- [RePoE](https://repoe-fork.github.io/poe2/)
- Uradni izvoz pasivnega drevesa: [grindinggear/poe2-skilltree-export](https://github.com/grindinggear/poe2-skilltree-export)
- Slike predmetov in skillov so last Grinding Gear Games. Stran ni povezana z GGG.

## Osvežitev

```bash
./tools/update.sh          # predpomnjeni podatki, hitro
./tools/update.sh --force  # na novo prenese vse (po izidu 1.0, ko poe2db preklopi na 1.0)
```

Vsebina vodičev je v `content/` (`builds.py`, `classes.py`, `guides.py`, `viri.py` za stran z viri buildov, `igra.py` za primarni damage in combo vsakega builda, `meta.py` za primerjavo z meto). Imena gemov v vodičih (`{{g:Ime}}`) se ob gradnji preverijo; neznani, odstranjeni ali preimenovani gemi se izpišejo kot opozorilo.

**Pasivno drevo:** `tools/tree.py` prenese uradni `data.json`, izvozi `docs/assets/tree.json` za pregledovalnik (`docs/assets/tree.js`) in za vsak build izračuna načrt točk. Načrt je požrešen: išče vozlišča po ključnih besedah in utežeh iz `content/tree_plans.py` (npr. `mace`, `stun`, `maximum life`) in jih dodaja v vrstnem redu najboljše vrednosti na točko. Vrstice o stvareh, ki jih build ne uporablja (polje `uses`), ne štejejo. Iz istega izvoza pridejo uradni opisi ascendancy nodov; gradnja opozori, če vrstni red ascendancyja ni izvedljiv (predpogoji, 2 pointa na Trial). Ko GGG posodobi drevo, `./tools/update.sh --force` vse preračuna.

Stran se gradi v `docs/` in je objavljena z GitHub Pages (veja `main`, mapa `/docs`).
