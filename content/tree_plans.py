"""Načrt pasivnega drevesa za vsak build.

Načrtovalnik (tools/tree.py) od začetne točke razreda pohlepno izbira vozlišča z največ "vrednosti na točko".
Vrednost vozlišča = vsota uteži ključnih besed (regex, neobčutljiv na velike črke), ki se pojavijo v njegovih statih.
Notable vozlišča štejejo več. Keystone vzame samo, če je naveden v "keystones".

def: obrambni profil, doda splošne ključne besede (life / es / hybrid) in odpornosti.
Ob izidu 1.0 se drevo zamenja, načrti pa se samodejno preračunajo z istimi ključnimi besedami.
"""

DEF = {
    "life": {r"maximum life": 3, r"life regeneration|life recovery": 1, r"resistance": 1},
    "es": {r"maximum energy shield|energy shield from": 3, r"energy shield recharge": 1.2, r"resistance": 1},
    "hybrid": {r"maximum life": 2.2, r"maximum energy shield|energy shield from": 2.2, r"resistance": 1},
}

TREE = {
    "boneshatter-titan": {"def": "life", "kw": {r"\bmace": 3, r"\bstun": 2, r"\bslam": 3, r"aftershock": 3, r"\barmour": 2,
                                                r"melee": 1.5, r"physical damage": 2, r"strength": 0.6, r"warcr": 1}},
    "shield-wall-warbringer": {"def": "life", "kw": {r"shield": 3, r"\bblock": 3, r"totem": 2.5, r"\bslam": 2, r"\barmour": 2,
                                                     r"warcr": 2, r"physical damage": 1}},
    "manifest-weapon-smith": {"def": "life", "kw": {r"\bmace": 3, r"fire damage": 2, r"melee": 2, r"\barmour": 2,
                                                    r"elemental damage": 1, r"ignite": 1}},
    "lightning-arrow-deadeye": {"def": "life", "kw": {r"\bbow": 3, r"projectile": 3, r"lightning": 3, r"attack speed": 2,
                                                      r"evasion": 2, r"frenzy": 1, r"accuracy": 1.5, r"elemental damage": 1.5, r"shock": 1.5}},
    "explosive-concoction-pathfinder": {"def": "life", "kw": {r"flask": 4, r"fire damage": 2, r"area of effect": 2, r"charm": 2,
                                                              r"evasion": 2, r"ignite": 1.5, r"projectile": 1}},
    "lightning-spear-amazon": {"def": "life", "kw": {r"\bspear": 3, r"projectile": 2.5, r"lightning": 3, r"accuracy": 2,
                                                     r"attack speed": 2, r"evasion": 2, r"critical": 1.5, r"frenzy": 1, r"parry": 1}},
    "twister-spirit-walker": {"def": "life", "kw": {r"\bspear": 3, r"projectile": 2.5, r"companion": 2.5, r"physical damage": 2,
                                                    r"evasion": 2, r"attack speed": 2}},
    "rake-bleed-ritualist": {"def": "life", "kw": {r"\bspear": 3, r"bleed": 3, r"physical damage": 2.5, r"evasion": 2, r"charm": 2,
                                                   r"damage over time": 1.5}},
    "supporting-fire-tactician": {"def": "life", "kw": {r"crossbow": 3, r"projectile": 2.5, r"totem|ballista": 2.5, r"banner": 2,
                                                        r"glory": 1.5, r"\barmour": 1.5, r"evasion": 1.5, r"minion": 1}},
    "grenade-gemling": {"def": "life", "kw": {r"grenade": 4, r"fire damage": 2, r"ignite": 2, r"area of effect": 2, r"crossbow": 1.5,
                                              r"\barmour": 1.5, r"evasion": 1, r"cooldown": 1.5}},
    "permafrost-witchhunter": {"def": "life", "kw": {r"crossbow": 3, r"projectile": 2, r"cold": 3, r"freez": 3, r"\barmour": 1.5,
                                                     r"bolt|ammo": 1.5}},
    "ice-strike-invoker": {"def": "hybrid", "kw": {r"quarterstaff": 3, r"cold": 3, r"freez": 3, r"attack speed": 2, r"evasion": 2,
                                                   r"combo": 2, r"elemental damage": 1.5}},
    "whirling-assault-martial-artist": {"def": "hybrid", "kw": {r"quarterstaff": 3, r"attack speed": 2.5, r"physical damage": 2, r"melee": 2,
                                                                r"evasion": 2, r"combo": 2, r"area of effect": 1, r"power charge": 1}},
    "herald-chayula-acolyte": {"def": "hybrid", "kw": {r"quarterstaff": 3, r"chaos": 3, r"attack speed": 2, r"evasion": 2, r"combo": 1}},
    "spark-stormweaver": {"def": "es", "kw": {r"lightning": 3, r"spell": 3, r"cast speed": 2.5, r"shock": 2, r"projectile": 1.5,
                                              r"\bmana\b": 1.5, r"elemental damage": 1.5}},
    "frostbolt-chronomancer": {"def": "es", "kw": {r"cold": 3, r"spell": 3, r"freez": 2.5, r"cast speed": 2, r"area of effect": 1.5,
                                                   r"\bmana\b": 1.5}},
    "djinn-disciple-of-varashta": {"def": "es", "kw": {r"minion": 4, r"spirit": 2.5, r"command": 1, r"\bmana\b": 1}},
    "hound-magus-infernalist": {"def": "life", "kw": {r"minion": 3.5, r"fire damage": 2.5, r"spell": 1.5, r"ignite": 1.5, r"spirit": 2}},
    "essence-drain-lich": {"def": "es", "kw": {r"chaos": 3, r"damage over time": 3, r"spell": 2, r"curse": 2, r"wither": 2,
                                               r"duration": 1, r"decay": 2}},
    "exsanguinate-blood-mage": {"def": "life", "kw": {r"physical damage": 3, r"spell": 3, r"leech": 2, r"cast speed": 2, r"\bpin": 1.5}},
    "skeleton-abyssal-lich": {"def": "es", "kw": {r"minion": 4, r"spirit": 2.5, r"undead|skeleton": 2}},
    "spell-totem-oracle": {"def": "hybrid", "kw": {r"totem": 3.5, r"spell": 2.5, r"cold": 2.5, r"area of effect": 1.5, r"cast speed": 1.5}},
    "walking-calamity-shaman": {"def": "life", "kw": {r"shapeshift|\bbear|werewolf|wyvern": 3, r"elemental damage": 2.5, r"rage": 2,
                                                      r"area of effect": 1.5, r"\bslam": 2, r"talisman": 2.5}},
    "cyclone-squire-knight": {"def": "life", "kw": {r"\bsword": 3, r"melee": 2.5, r"physical damage": 2, r"attack speed": 2,
                                                    r"\barmour": 2, r"evasion": 1.5, r"banner": 2, r"parry": 1.5, r"companion": 2}},
    "fire-trap-infiltrator": {"def": "hybrid", "kw": {r"\btrap": 4, r"fire damage": 2.5, r"cooldown": 2.5, r"area of effect": 1.5,
                                                      r"evasion": 1.5, r"hazard": 2, r"ignite": 1.5}},
    "poison-assassin": {"def": "life", "kw": {r"poison": 3.5, r"chaos": 3, r"dagger": 3, r"damage over time": 2, r"evasion": 2,
                                              r"projectile": 1.5, r"attack speed": 1.5}},
}
