# PoE2 1.0 vodiči

Neuradna slovenska stran za **Path of Exile 2 · 1.0 · Conquerors of Wraeclast**: build vodiči, razredi in ascendancy, leveling, crafting, unikati, gemi, endgame, liga in celotne patch notes z iskalnikom.

**Stran:** https://blazerculj-max.github.io/poe2-vodici/

## Vsebina

| Stran | Kaj |
|---|---|
| Buildi | 26 build vodičev (vsi ascendancyji razen Master at Arms) s skilli, supporti, ascendancy vrstnim redom, opremo, levelingom in 1.0 spremembami |
| Razredi | 10 razredov, 27 ascendancyjev, vozlišča in 1.0 spremembe |
| Leveling | pravila, trajne nagrade v kampanji, akti 1–4, začetni skilli |
| Crafting | valute, esence, omeni, desecration, rune, novi ligaški material, metode po budgetu |
| Unikati / Gemi | iskalnik z oznakami *novo* / *spremenjeno* / *odstranjeno* / *preimenovano* |
| Endgame, Liga, Osnove | vodiči |
| Patch 1.0 | uradne patch notes z iskanjem |

## Viri

- Uradne [1.0.0 patch notes](https://pathofexile2.com/community/post/683) (JSON: `https://pathofexile2.com/internal-api/community/posts/683`)
- [poe2db.tw](https://poe2db.tw) (CC BY-NC-SA 3.0): gemi, unikati, valute, ascendancy, akti; 1.0 datamine strani `Conquerors_of_Wraeclast_gems` in `_uniques`
- [RePoE](https://repoe-fork.github.io/poe2/)
- Slike predmetov in skillov so last Grinding Gear Games. Stran ni povezana z GGG.

## Osvežitev

```bash
./tools/update.sh          # predpomnjeni podatki, hitro
./tools/update.sh --force  # na novo prenese vse (po izidu 1.0, ko poe2db preklopi na 1.0)
```

Vsebina vodičev je v `content/` (`builds.py`, `classes.py`, `guides.py`). Imena gemov v vodičih (`{{g:Ime}}`) se ob gradnji preverijo; neznani, odstranjeni ali preimenovani gemi se izpišejo kot opozorilo.

Stran se gradi v `docs/` in je objavljena z GitHub Pages (veja `main`, mapa `/docs`).
