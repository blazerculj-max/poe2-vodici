"""Damage model za Lightning Arrow / Ice Shot Deadeye (stran deadeye.html).

Vsi vhodni podatki skillov, supportov in bowov so s poe2db.tw (stanje 1.0). Česar igra ne pove
(koliko burstov dobi en Lightning Arrow, resi bossa, trajanje Snipa), je parameter, ne trditev.
Damage je non-crit, brez resov in ailmentov bossa: ti so za vse skille enaki, zato ne spremenijo primerjave.
"""

# gem level -> base damage v % bowa (indeks 0 = prvi level skilla)
_T = lambda first, vals: {first + i: v for i, v in enumerate(vals)}
LA = _T(1, [80, 88, 97, 106, 114, 122, 131, 139, 146, 153, 161, 169, 177, 186, 196, 205, 216, 226, 238, 250])
ROD = _T(1, [26, 29, 31, 34, 37, 40, 43, 46, 49, 51, 54, 58, 61, 65, 69, 73, 78, 83, 88, 94])
ICE = _T(5, [136, 147, 158, 168, 178, 188, 199, 210, 223, 237, 251, 267, 284, 303, 323, 344])
_ARROW = _T(3, [121, 132, 142, 153, 164, 174, 182, 191, 201, 211, 222, 233, 244, 257, 269, 283, 297, 312])
_EXPL = _T(3, [484, 529, 573, 618, 664, 708, 748, 790, 837, 886, 939, 997, 1059, 1125, 1197, 1275, 1358, 1449])
_ICY = _T(3, [582, 638, 695, 755, 818, 881, 942, 1010, 1086, 1170, 1265, 1370, 1488, 1620, 1769, 1936, 2124, 2337])
SNIPE = {k: (_ARROW[k], _EXPL[k], _ICY[k]) for k in _ARROW}  # arrow, eksplozija, Icy Blast (frozen)
LA_MANA = _T(1, [6, 7, 8, 9, 10, 11, 12, 14, 15, 17, 19, 21, 23, 25, 27, 29, 32, 35, 37, 40])
REQ = [1, 3, 6, 10, 14, 18, 22, 26, 31, 36, 41, 46, 52, 58, 64, 66, 72, 78, 84, 90]  # char level za gem level
BEAMS = lambda lvl: 2 if lvl < 10 else 3 if lvl < 20 else 4  # tarč poleg prve
ROD_HITS = 8        # rod izgine po 8 chainih
ROD_SPEED = 1.2     # attack speed, % osnove
ICE_SPEED = 0.9
SNIPE_SPEED = 0.45

# (ime, level itema, phys min, phys max, APS)
BOWS = [("Recurve Bow", 16, 15, 31, 1.10), ("Dualstring Bow", 28, 19, 35, 1.15), ("Cultist Bow", 33, 22, 37, 1.20),
        ("Zealot Bow", 39, 31, 47, 1.20), ("Artillery Bow", 45, 31, 57, 1.15), ("Twin Bow", 54, 32, 60, 1.15),
        ("Heavy Bow", 61, 45, 75, 1.15), ("Warmonger Bow", 77, 56, 84, 1.20), ("Gemini Bow", 78, 39, 72, 1.15),
        ("Obliterator Bow", 78, 49, 91, 1.15)]


class Gear:
    """phys/light/cold = povprečen damage enega hita bowa z vsem flat damageem z gearja."""

    def __init__(s, name, phys, light, cold, aps, inc, ias, arrows=0.0):
        s.name, s.phys, s.light, s.cold, s.aps, s.inc, s.ias, s.arrows = name, phys, light, cold, aps, inc, ias, arrows

    def hit(s, conv, ele="light"):
        """(phys, elemental enega tipa, ostalo elemental) po konverziji."""
        p = s.phys * (1 - conv)
        e = s.phys * conv
        return (p, e + s.light, s.cold) if ele == "light" else (p, e + s.cold, s.light)

    @property
    def base(s):
        return s.phys + s.light + s.cold


def weapon(base_min, base_max, inc_phys, flat):
    return ((base_min + base_max) / 2 + flat) * (1 + inc_phys)


def dmg(g, conv, pct, ele_more=1.0, more=1.0, gain=0.0, ele="light"):
    """Povprečen hit: base %, increased, gain as extra (elemental), more multiplierji."""
    p, a, b = g.hit(conv, ele)
    e = a + b + gain * g.base
    return (p + e * ele_more) * pct / 100 * (1 + g.inc) * more


# --- enotni seti supportov -------------------------------------------------
INNERVATE, ICE_BITE, VOLTAIC, ELE_ROD = 0.25, 0.30, 0.30, 0.20


def la_hit(g, lvl, gain=INNERVATE, pb=1.0, off=()):
    # Elemental Armament II 25 % more ele, Charged Shots II: vsak 3. strel +60 % gain
    return dmg(g, .8, LA[lvl], 1 if "la_ea" in off else 1.25, pb, gain + (0 if "la_charged" in off else .60 / 3))


def rod_burst(g, lvl, gain=INNERVATE, rod_more=1.0, off=()):
    # Concentrated Area 30 %, Elemental Armament II 25 %, Elemental Focus 25 %, Deliberation 20 %
    ele = (1 if "rod_ea" in off else 1.25) * (1 if "rod_focus" in off else 1.25)
    return dmg(g, 1.0, ROD[lvl], ele, (1 if "rod_conc" in off else 1.30) * (1 if "rod_delib" in off else 1.20) * rod_more, gain)


def aps(g, extra=0.0, tail=0.0):
    return g.aps * (1 + g.ias + extra + tail)


def la_rods(g, lvl, bursts, arrows=2.0, tail=0.20, gain=INNERVATE, pb=1.0, pb_rod=1.0, off=()):
    """DPS na mirujočem bossu pri stalnem obnavljanju rodov. bursts = koliko burstov sproži en LA strel."""
    a = la_hit(g, lvl, gain, pb, off)
    rapid = 0 if "la_rapid" in off else .20          # Rapid Attacks II
    if not bursts:
        return a * aps(g, rapid, tail)
    r = rod_burst(g, lvl, gain, pb_rod, off)
    shots = ROD_HITS / bursts                       # LA strelov na en rod
    time = 1 / (aps(g, 0, tail) * ROD_SPEED) / arrows + shots / aps(g, rapid, tail)
    return ((ROD_HITS + 1) * r + shots * a) / time  # +1: burst ob pristanku


def ice_hit(g, lvl, pb=1.0):
    # Elemental Armament II, Ice Bite II (30 % gain), Cold Attunement (25 % gain, 50 % less lightning)
    p, c, l = g.hit(.8, "cold")
    e = (c + l * .5 + (ICE_BITE + .25) * g.base) * 1.25
    return (p + e) * ICE[lvl] / 100 * (1 + g.inc) * pb


def ice_dps(g, lvl, tail=0.20, pb=1.0):
    return ice_hit(g, lvl, pb) * aps(g, .20, tail) * ICE_SPEED


def snipe_hit(g, lvl, frozen, pb=1.0):
    """Perfect Timing Snipe: arrow + eksplozija. Supporti: EA II, Concentrated Area, Elemental Focus, Window of Opportunity II."""
    arrow, expl, icy = SNIPE[lvl]
    em = 1.25 * 1.25
    a = dmg(g, 0, arrow, em, 1.45 * pb, ICE_BITE, "cold")
    x = dmg(g, 1 if frozen else 0, icy if frozen else expl, em, 1.45 * 1.30, ICE_BITE, "cold")
    return a + x


def snipe_dps(g, lvl, frozen, tail=0.20, pb=1.0):
    return snipe_hit(g, lvl, frozen, pb) * aps(g, 0, tail) * SNIPE_SPEED


def barrage(charges):
    """Celoten damage empoweranega attacka: original + (2 + charge) ponovitev po 50 % less."""
    return 1 + (2 + charges) * .5


# --- trije geari -----------------------------------------------------------
# flat z gearja: povprečja modov (rings, gloves, quiver); inc/ias iz treeja in gearja so predpostavke
def bow_phys(name, inc, flat):
    """Povprečen phys hit bowa: (osnova + flat) × (1 + % phys s quality in runami)."""
    b = next(x for x in BOWS if x[0] == name)
    return ((b[2] + b[3]) / 2 + flat) * (1 + inc)


CAMP = Gear("Konec kampanje", bow_phys("Artillery Bow", .60, 10) + 8, 16, 8, 1.15, 1.2, .25)
BUDGET = Gear("Budget mape", bow_phys("Heavy Bow", 1.20, 18) + 20, 60, 25, 1.15, 1.7, .45)
GOOD = Gear("Dober gear", 351 + 38.5, 128, 67.5, 1.15, 2.3, .70)  # bow 250–452 phys iz Fubgunovega planerja
GEARS = [(CAMP, 14), (BUDGET, 16), (GOOD, 20)]
MID = 4  # srednja predpostavka: 4 bursti na LA strel


def variant(g, **kw):
    d = dict(name=g.name, phys=g.phys, light=g.light, cold=g.cold, aps=g.aps, inc=g.inc, ias=g.ias)
    d.update(kw)
    return Gear(**d)


def gain_pct(new, old):
    return (new / old - 1) * 100


def asc_rows(g=BUDGET, lvl=16, n=MID):
    """Koliko doda vsak ascendancy node na bossu (LA + rodi)."""
    full = la_rods(g, lvl, n)
    return {"em": gain_pct(full, la_rods(g, lvl, n, arrows=1)), "gw": gain_pct(full, la_rods(g, lvl, n, tail=0)),
            "pb_lo": gain_pct(la_rods(g, lvl, n, pb=1.2), full), "pb_hi": 20.0}


def gear_rows(g=BUDGET, lvl=16, n=MID):
    """Koliko DPS-a doda posamezen mod pri budget gearju (LA + rodi)."""
    f = lambda gg, l=lvl: la_rods(gg, l, n)
    o = f(g)
    w = 60 + 18
    return [
        ("Bow: +50 % increased Physical Damage", gain_pct(f(variant(g, phys=g.phys + w * .5)), o)),
        ("Bow: +10 % Attack Speed (local)", gain_pct(f(variant(g, aps=g.aps * 1.10)), o)),
        ("Quiver: 43 % increased Damage with Bow Skills", gain_pct(f(variant(g, inc=g.inc + .43)), o)),
        ("+1 level vseh Projectile Skillov", gain_pct(f(g, lvl + 1), o)),
        ("Quiver: Adds 1–60 Lightning Damage", gain_pct(f(variant(g, light=g.light + 30.5)), o)),
        ("Ring: Adds 16–25 Cold Damage", gain_pct(f(variant(g, cold=g.cold + 20.5)), o)),
        ("Quiver ali gloves: 12 % Attack Speed", gain_pct(f(variant(g, ias=g.ias + .12)), o)),
        ("Ring: Adds 7–14 Physical Damage", gain_pct(f(variant(g, phys=g.phys + 10.5)), o)),
        ("Passive: 10 % increased damage", gain_pct(f(variant(g, inc=g.inc + .10)), o)),
    ]


def support_rows(g=BUDGET, lvl=16, n=MID):
    """Koliko DPS-a doda support na bossu (LA + rodi) in koliko samemu LA v mapi."""
    o, c = la_rods(g, lvl, n), la_rods(g, lvl, 0)
    f = lambda **k: (gain_pct(o, la_rods(g, lvl, n, **k)), gain_pct(c, la_rods(g, lvl, 0, **k)))
    return {
        "la": sorted([("Innervate", *f(gain=0)), ("Rapid Attacks II", *f(off=("la_rapid",))),
                      ("Elemental Armament II", *f(off=("la_ea",))), ("Charged Shots II", *f(off=("la_charged",)))], key=lambda x: -x[1]),
        "rod": sorted([("Concentrated Area", f(off=("rod_conc",))[0]), ("Elemental Armament II", f(off=("rod_ea",))[0]),
                       ("Elemental Focus", f(off=("rod_focus",))[0]), ("Deliberation", f(off=("rod_delib",))[0])], key=lambda x: -x[1]),
        "voltaic": gain_pct(la_rods(g, lvl, n, gain=INNERVATE + VOLTAIC), o),
        "ele_rod": gain_pct(la_rods(g, lvl, n, gain=INNERVATE + ELE_ROD), o),
        "both": gain_pct(la_rods(g, lvl, n, gain=INNERVATE + VOLTAIC + ELE_ROD), o),
    }


def pen_gain(res, pen=30):
    """Elemental Penetration (30 %) pri dani resi tarče: resa ne pade pod 0."""
    return ((100 - max(res - pen, 0)) / (100 - res) - 1) * 100


def crit_gain(inc_crit, base=.05, bonus=1.0):
    """Povprečen damage iz 'x % increased Critical Hit Chance' pri osnovnem crit bonusu 100 %."""
    return (1 + base * (1 + inc_crit) * bonus) / (1 + base * bonus) * 100 - 100


def bow_rows(n=MID):
    """Isti modi (120 % phys, +18 flat), isti ostali gear, različna osnova."""
    out = []
    for nm, req, lo, hi, a in BOWS:
        if req < 45:
            continue
        ar = 2.5 if nm in ("Dualstring Bow", "Twin Bow", "Gemini Bow") else 2.0
        g = variant(BUDGET, phys=bow_phys(nm, 1.20, 18) + 20, aps=a)
        out.append((nm, req, f"{lo}–{hi}", a, la_rods(g, 16, n, arrows=ar), la_rods(g, 16, 0)))
    # Widowhail: 200 % increased bonuses gained from Equipped Quiver (quiver: 1–60 lightning, 30 % bow damage, 10 % AS)
    g = variant(BUDGET, phys=7.5 + 20, light=BUDGET.light + 30.5 * 2, inc=BUDGET.inc + .30 * 2, ias=BUDGET.ias + .10 * 2, aps=1.2)
    out.append(("Widowhail", 1, "6–9", 1.2, la_rods(g, 16, n), la_rods(g, 16, 0)))
    return out


def calc(pmin, pmax, emin, emax, aps_, flat, inc, ias, lvl, bursts, em=True, gw=True):
    """Isti izračun kot kalkulator na strani (docs/assets/deadeye.js); flat damage z gearja šteje kot lightning."""
    g = Gear("", (pmin + pmax) / 2, (emin + emax) / 2 + flat, 0, aps_, inc / 100, ias / 100)
    t = .20 if gw else 0
    return {"la": la_rods(g, lvl, 0, tail=t), "rods": la_rods(g, lvl, bursts, arrows=2 if em else 1, tail=t),
            "ice": ice_dps(g, lvl, t), "snipe": snipe_dps(g, lvl, False, t),
            "one_la": la_hit(g, lvl), "one_snipe": snipe_hit(g, lvl, False), "one_frozen": snipe_hit(g, lvl, True)}


def pack(lvl):
    """Največ damagea enega strela po packu (v % bowa × attack speed): LA beami proti Ice Shot shardom."""
    la = (1 + BEAMS(lvl) * 3) * LA[lvl]
    return la, (1 + 7) * ICE[lvl] * ICE_SPEED


if __name__ == "__main__":
    for g, l in GEARS:
        print(f"\n== {g.name}: hit {g.base:.0f} (phys {g.phys:.0f}, light {g.light}, cold {g.cold}), gem {l}, LA APS {aps(g,.2,.2):.2f}")
        base = la_rods(g, l, 0)
        print(f"LA sam {base:,.0f}")
        for n in (1, 2, 4, 6, 8):
            print(f"LA + rodi, {n} burst/strel: {la_rods(g, l, n):,.0f}  ({la_rods(g,l,n)/base:.2f}x)  brez EM {la_rods(g,l,n,arrows=1):,.0f}  brez GW {la_rods(g,l,n,tail=0):,.0f}  PB samo arrow {la_rods(g,l,n,pb=1.2):,.0f} PB vse {la_rods(g,l,n,pb=1.2,pb_rod=1.2):,.0f}")
        print(f"Ice Shot sam {ice_dps(g,l):,.0f} ({ice_dps(g,l)/base:.2f}x)")
        print(f"Snipe perfect {snipe_dps(g,l,False):,.0f} ({snipe_dps(g,l,False)/base:.2f}x), frozen {snipe_dps(g,l,True):,.0f} ({snipe_dps(g,l,True)/base:.2f}x)")
        print(f"en hit: LA {la_hit(g,l):,.0f} rod {rod_burst(g,l):,.0f} ({rod_burst(g,l)/la_hit(g,l):.2f}) ice {ice_hit(g,l):,.0f} snipe {snipe_hit(g,l,False):,.0f}/{snipe_hit(g,l,True):,.0f}")
    print("\nasc", asc_rows())
    for r in gear_rows(): print(f"{r[1]:5.1f} %  {r[0]}")
    print("crit 10 %:", crit_gain(.10), " crit 200 %:", crit_gain(2.0))
    for r in bow_rows(): print(r)
    for l in (14, 16, 20): print("pack", l, pack(l))
    for g, l in GEARS: print("mana/s", g.name, LA_MANA[l] * 1.2 * 1.2 * aps(g, .2, .2))
    for c in (0, 3): print("barrage", c, barrage(c))
    print(support_rows())
    print("pen", [(r, round(pen_gain(r))) for r in (0, 10, 20, 30, 40, 50)])
    print("calc", {k: round(v) for k, v in calc(129, 215, 1, 60, 1.15, 75, 170, 45, 16, 4).items()})
