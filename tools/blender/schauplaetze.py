# Die Schauplätze von Klepi Noir. Maße und Lage wie in docs/story/schauplaetze.md.
from bausatz import *
import bausatz as B


def _schrankinhalt(j, b, h):
    if j < 1: return
    u = -b / 2 + .03
    while u < b / 2 - .06:
        w = rng.uniform(.04, .11); hh = min(h * .9, rng.uniform(.06, .17)); box((u + w / 2, hh / 2, rng.uniform(-.05, .04)), (w, hh, rng.uniform(.06, .12)), rng.choice(["papier", "kunststoff_hell", "stoff_blau", "stoff_grau", "keramik"]), .002, seg=1); u += w + rng.uniform(.004, .05)

def waschbecken(x, z, rot):
    with bei(x, z, rot):
        kissen((0, .80, .24), (.56, .17, .44), "keramik", rund=.35, hart=4); box((0, .888, .26), (.42, .008, .28), "kunststoff_grau", .03); zyl((0, .4, .16), .035, .72, "keramik"); rohr([(0, .88, .07), (0, 1.02, .07), (0, 1.05, .14), (0, 1.01, .22)], .013, "chrom")
        box((0, 1.55, .012), (.5, .7, .012), "glas_dunkel", .003); box((0, 1.2, .07), (.52, .015, .12), "chrom", .003); box((.42, 1.32, .06), (.12, .25, .10), "kunststoff_hell", .01); kollision(0, .24, .56, .46)

def garderobe(x, z, rot, n=5):
    with bei(x, z, rot):
        box((0, 1.72, .012), (.16 * n, .10, .022), "holz_mittel", .006)
        for i in range(n): rohr([(-.08 * n + .08 + i * .16, 1.72, .02), (-.08 * n + .08 + i * .16, 1.70, .08), (-.08 * n + .08 + i * .16, 1.75, .10)], .008, "messing", 6)

def kittel(x, z, rot, y=.98):
    with bei(x, z, rot, y): kissen((0, -.02, 0), (.54, .10, .16), "stoff_weiss", hart=1); stoffbahn(0, -.09, .50, -.62, .02, "stoff_weiss", 3, .02); stoffbahn(0, .08, .48, -.42, .02, "stoff_weiss", 3, .02)

def deckenspots(xs, z, h, kalt=True):
    for x in xs: deckenleuchte(x, z, h, kalt=kalt)

def steckdose(x, y, z, rot):
    with bei(x, z, rot, y): box((0, 0, .006), (.08, .08, .012), "kunststoff_hell", .004); zyl((0, 0, .012), .02, .004, "kunststoff_grau", kipp=90, seg=14)


def sprechzimmer():
    raum(-3, -2.5, 3, 2.5, oeff={"N": [(.6, 1.7, .95, 2.75)], "O": [(1.5, .95, 0, 2.12)]})
    fenster(.6, -2.5, 0, 1.7, .95, 2.75, "bild:strasse_nacht:.5", jalousie=.62); heizung(.6, -2.5, 0, 1.3)
    tuer(3, 1.5, -90, offen=78, mat="lack_weiss")
    schreibtisch(-.5, -1.5, 0); monitor(-.95, -1.55, 165); tastatur(-.75, -1.72, 180); schreibtischlampe(.34, -1.64, 205); papierstapel(-.15, .76, -1.35, 9, rot=12); papierstapel(-.42, .76, -1.25, 5, rot=-24); tasse(.05, .76, -1.22, unter=False, rot=40)
    rohr([(-.95, .72, -1.9), (-.95, .3, -1.92), (-.8, .06, -2.1), (-.3, .012, -2.35), (.2, .012, -2.42)], .006, "schwarz")
    with teil("stuhl_arzt"): buerostuhl(-.5, -2.12, 12)
    with teil("kittel"): kittel(-.46, -2.32, 12, 1.33)
    with teil("stuhl_patient"): wartestuhl(1.0, -.85, 200)
    liege(-2.6, .95, 180); box((-2.72, .77, 1.45), (.42, .09, .30), "stoff_grau", .04, rot=8)
    # Ladestation mit Aktenzugang, auf Klepis Höhe
    with bei(-2.96, -1.2, 90):
        kissen((0, .02, .62), (.66, .05, .60), "kunststoff_grau", rund=.4, hart=5); dreh((0, .042, .62), [(.215, 0), (.225, .012), (.245, .012), (.255, 0)], "leucht_blau", 48)
        box((0, .42, .05), (.42, .84, .09), "kunststoff_grau", .02); box((0, .56, .10), (.32, .23, .02), "kunststoff_dunkel", .006); flaeche((0, .56, .112), .29, .20, "bild:akte:1.1"); zyl((0, .30, .10), .018, .01, "leucht_blau", kipp=90); rohr([(.16, .05, .06), (.30, .03, .05), (.55, .02, .03), (.72, .25, .015)], .006, "schwarz")
    steckdose(-2.99, .30, -1.95, 90)
    regal(2.2, -2.27, 0, 1.2, 2.0, .40, 5, "lack_weiss", _schrankinhalt)
    with gruppe("scheibe"):
        for s in (-1, 1): flaeche((2.2 + s * .29, 1.05, -2.058), .55, 1.8, "glas")
    for s in (-1, 0, 1): box((2.2 + s * .585, 1.05, -2.06), (.035, 1.9, .02), "lack_weiss", .004)
    waschbecken(1.3, 2.5, 180); bild_wand(-.2, 1.65, 2.49, 180, .60, .80, "bild:anatomie"); bild_wand(-1.5, 1.62, 2.49, 180, .42, .60, "bild:sehtafel", "lack_weiss", False)
    bild_wand(-2.99, 1.75, .6, 90, .62, .46, "bild:landschaft"); garderobe(2.99, .1, -90, 4); regal(-2.2, -2.36, 0, .95, 1.0, .26, 3, "lack_weiss", lambda j, b, h: ordnerreihe(b) if j < 3 else None)
    papierkorb(.62, -1.35); pflanze(2.6, -.9 - .6, .9) if False else pflanze(-1.45, -2.2, .8); deckenleuchte(.4, .3, 3.3, 1.3, .32, an=False)
    with bei(2.55, .75): dreh((0, 0, 0), [(0, 0), (.20, 0), (.20, .02), (.02, .05), (.015, 1.0), (0, 1.0)], "chrom"); box((0, 1.12, 0), (.16, .24, .10), "kunststoff_hell", .012); flaeche((0, 1.15, .052), .12, .10, "bildschirm"); rohr(bogen((.06, 1.0, 0), (.1, .75, .06), .1), .006, "schwarz"); kollision(0, 0, .3, .3)


def _tresen():
    mt = "holz_dunkel"
    for x, z, rot, l in ((-1.6, -1.35, 0, 2.8), (-3.0 + .02, -1.95, -90, 1.25)):
        with bei(x, z, rot):
            box((0, .53, 0), (l, 1.06, .09), mt, .006); box((0, 1.085, -.04), (l + .10, .045, .40), mt, .014); box((0, .74, -.36), (l, .035, .66), "holz_mittel", .006); box((0, .06, .055), (l, .12, .03), "schwarz", .004)
            n = round(l / .56)
            for i in range(n):
                u = -l / 2 + (i + .5) * l / n
                for sx in (-1, 1): box((u + sx * (l / n / 2 - .06), .58, .052), (.03, .78, .022), mt, .008)
                for y in (.19, .97): box((u, y, .052), (l / n - .09, .03, .022), mt, .008)
            for s in (-1, 1): box((s * (l / 2 - .02), .37, -.35), (.04, .74, .66), mt, .004)
            kollision(0, -.3, l, .75); sicht((0, .55, -.1), (l, 1.1, .4))

def empfang():
    raum(-4.5, -3.5, 4.5, 3.5, oeff={"N": [(2.5, .95, 0, 2.12)], "W": [(1.5, .95, 0, 2.12)], "O": [(-1.2, .95, 0, 2.12), (1.4, 2.5, .85, 2.75)], "S": [(0, 1.05, 0, 2.2)]})
    fenster(4.5, 1.4, -90, 2.5, .85, 2.75, "bild:strasse_nacht:.35", fluegel=3); heizung(4.5, 1.4, -90, 2.0)
    tuer(2.5, -3.5, 0, mat="holz_dunkel", offen=9, dunkel=True); tuer(-4.5, 1.5, 90, offen=80); tuer(4.5, -1.2, -90, offen=72); tuer(0, 3.5, 180, w=1.05, h=2.2, mat="holz_dunkel", glas=True)
    _tresen(); buerostuhl(-.7, -2.35, 195, "stoff_grau", False); monitor(-1.95, -1.72, 185); tastatur(-1.95, -1.88, 180); papierstapel(-1.3, .76, -1.65, 8, rot=10); papierstapel(-2.6, 1.11, -1.38, 4, rot=-8)
    # Telefonanlage am rechten Ende des Tresens, Anzeige zum Raum
    with bei(-.72, -1.33, 0, 1.108):
        with bei(kipp=24, y=.05): box((0, 0, 0), (.36, .045, .26), "kunststoff_dunkel", .01); flaeche((.09, .024, .085), .10, .045, "glas_dunkel", kipp=-90); [box((-.02 + c * .032, .026, -.09 + r * .032), (.022, .010, .020), "kunststoff_grau", .003, seg=1) for r in range(4) for c in range(5)]
        kissen((-.115, .10, -.01), (.055, .045, .22), "kunststoff_dunkel", hart=2, kipp=24); box((0, .02, 0), (.30, .04, .20), "kunststoff_dunkel", .008)
        rohr([(-.16, .06, .08)] + [(-.19 + .012 * math.cos(i * 1.6), .03 - i * .0085, .10 + .012 * math.sin(i * 1.6)) for i in range(26)], .0028, "schwarz", 5)
    # Schilder, Prospekte
    with bei(-2.35, -1.33, 0, 1.108): box((0, .09, 0), (.16, .18, .04), "kunststoff_hell", .004); flaeche((0, .09, .0215), .14, .16, "papier")
    regal(-1.4, -3.27, 0, 2.6, 2.3, .40, 6, "holz_mittel", lambda j, b, h: ordnerreihe(b) if j not in (2,) else buecherreihe(b, .24, .2, .8))
    bild_wand(-3.6, 1.35, -3.49, 0, .78, .98, "bild:dienstplan", "stahl_dunkel", False)
    with teil("stuehle"):
        for x in (1.75, 2.35, 2.95, 3.55): wartestuhl(x, 3.18, 180)
        for z in (.2, .8, 1.4, 2.0, 2.6): wartestuhl(4.12, z, -90)
        for x in (-3.75, -3.15, -2.55, -1.95, -1.35): wartestuhl(x, 3.18, 180)
    with teil("stuehle_hoch"):
        for i, x in enumerate((1.9, 3.0)):
            for k in range(4): wartestuhl(x, 3.0, 180, y=k * .13, koll=k == 0)
        for z in (.6, 2.0):
            for k in range(3): wartestuhl(4.05, z, -90, y=k * .13, koll=k == 0)
        with bei(2.8, 1.45, 20, .93, 180): wartestuhl(0, 0, 0, koll=False)
        with bei(2.55, 1.85, 160, .93, 180): wartestuhl(0, 0, 0, koll=False)
    tisch(2.8, 1.6, .9, .7, .44, "holz_mittel"); [papierstapel(2.8 + a, .44, 1.6 + b, 3, .21, .28, r) for a, b, r in ((-.2, .05, 15), (.12, -.1, -30), (.2, .16, 70))]
    schirmstaender(.92, 3.22)
    with teil("schirm"): stockschirm(.95, 3.20, .03, 7, 30); dreh((1.06, .001, 3.05), [(0, .002), (.17, .002), (.21, 0)], "glas_dunkel", 26)
    with teil("karte"): box((-2.75, .80, -1.29), (.30, .21, .004), "papier", .001, kipp=-4); flaeche((-2.75, .80, -1.284), .28, .19, "bild:karte_epilog", kipp=-4)
    bild_wand(-.0 - 1.5, 1.75, 3.49, 180, .9, .66, "bild:landschaft"); bild_wand(4.49, 1.75, -2.6, -90, .5, .66, "bild:anatomie"); garderobe(2.9, 3.49, 180, 7); bild_wand(-4.49, 1.7, -.4, 90, .66, .5, "bild:festung_klein")
    pflanze(4.05, -2.95, 1.3, 20); pflanze(-4.1, 2.75, 1.0) if False else None; deckenleuchte(-1.8, .4, 3.3, 1.3, an=False); deckenleuchte(1.9, .4, 3.3, 1.3, an=False)
    with bei(-4.38, .55, 90): box((0, .92, .11), (.30, .46, .22), "kunststoff_hell", .015); zyl((0, 1.32, .11), .12, .34, "glas"); kollision(0, .1, .3, .22); box((0, .34, .11), (.28, .68, .20), "kunststoff_grau", .01)


def labor():
    raum(-2, -2, 2, 2, mat="putz", oeff={"W": [(0, .95, 0, 2.12)]}, rosette=False)
    tuer(-2, 0, 90, offen=75)
    with bei(-.35, -1.69):
        box((0, .885, 0), (3.0, .04, .62), "stahl", .006)
        for i in range(5):
            u = -1.2 + i * .6; box((u, .45, -.01), (.585, .82, .56), "lack_weiss", .006); rohr([(u + .2, .58, .275), (u + .2, .58, .30), (u + .2, .74, .30), (u + .2, .74, .275)], .005, "chrom", 6)
        box((0, .04, -.03), (2.95, .08, .5), "schwarz", 0); kollision(0, 0, 3.0, .62)
        for i in range(4): u = -1.05 + i * .7; box((u, 1.85, -.13), (.68, .7, .34), "lack_weiss", .008); rohr([(u + .24, 1.58, .04), (u + .24, 1.58, .065), (u + .24, 1.72, .065), (u + .24, 1.72, .04)], .005, "chrom", 6)
        # Zentrifuge, Mikroskop, Röhrchen
        kissen((-.95, 1.04, 0), (.40, .26, .40), "kunststoff_hell", rund=.4, hart=4); zyl((-.95, 1.17, 0), .13, .02, "glas_dunkel")
        box((.1, .93, 0), (.17, .03, .22), "kunststoff_dunkel", .01); rohr([(.1, .94, -.08), (.1, 1.16, -.09), (.1, 1.22, .02)], .02, "kunststoff_hell"); zyl((.1, 1.12, .03), .022, .16, "chrom", kipp=12); zyl((.1, 1.0, .01), .05, .012, "stahl_dunkel")
        box((.55, .935, .08), (.26, .05, .09), "kunststoff_grau", .004); [zyl((.45 + i * .04, .98, .08), .008, .10, "glas" if i % 2 else "stoff_rot", seg=10) for i in range(6)]
        with bei(1.0, 0, 0, .905): box((0, .0, 0), (.4, .02, .3), "kunststoff_grau", .004); [zyl((-.12 + i * .08, .06, 0), .025, .11, "keramik", seg=14) for i in range(4)]
    # Medikamentenkühlschrank, Tür einen Spalt offen, Licht innen
    with bei(1.58, -1.62):
        for s in (-1, 1): box((s * .325, .92, 0), (.05, 1.78, .62), "lack_weiss", .008)
        box((0, .92, -.30), (.70, 1.78, .03), "lack_weiss", .004); box((0, 1.79, 0), (.70, .06, .64), "lack_weiss", .01); box((0, .06, 0), (.70, .10, .62), "lack_weiss", .008); box((0, .92, -.28), (.60, 1.66, .01), "leucht_weiss", 0)
        for y in (.13, .50, .85, 1.2, 1.5): box((0, y, -.02), (.60, .012, .5), "glas", .002)
        for y in (.51, .86, 1.21):
            for i in range(7): box((-.24 + i * .08, y + .045, -.05 + (i % 2) * .08), (.065, .075, .10), "papier" if i % 3 else "stoff_blau", .002, seg=1)
        with teil("pens"): kissen((-.05, .20, .08), (.26, .13, .17), "glas", hart=1); [rohr([(-.13 + i * .05, .19, .10), (.05 + i * .05, .215, .06)], .010, "kunststoff_hell" if i else "stoff_blau", 10) for i in range(2)]; box((-.03, .21, .172), (.10, .05, .002), "papier", 0)
        with bei(.35, .32, 0): 
            with bei(rot=34): kollision(-.35, .025, .70, .05); box((-.35, .92, .025), (.70, 1.74, .05), "lack_weiss", .01); rohr([(-.64, .8, .05), (-.64, .8, .085), (-.64, 1.15, .085), (-.64, 1.15, .05)], .008, "chrom")
        kollision(0, 0, .72, .66); sicht((0, .9, 0), (.72, 1.8, .66))
    with bei(1.62, 1.15, -90):
        box((0, .30, 0), (.62, .60, .56), "kunststoff_grau", .012); box((0, .78, 0), (.60, .34, .54), "kunststoff_hell", .02); box((0, .97, 0), (.62, .05, .56), "kunststoff_dunkel", .01); box((0, .66, .20), (.44, .05, .22), "schwarz", .003); box((0, .655, .32), (.21, .006, .22), "papier", 0, kipp=8); flaeche((.18, .90, .272), .13, .07, "bildschirm")
        for y in (.14, .32, .48): box((0, y, .285), (.54, .15, .012), "kunststoff_hell", .004); box((0, y + .03, .295), (.16, .02, .01), "kunststoff_dunkel", .002)
        kollision(0, 0, .62, .6)
    with bei(-.8, 1.985, 180): box((0, .62, .008), (.25, .35, .012), "holz_mittel", .004); flaeche((0, .60, .0155), .21, .297, "bild:liste"); box((0, .78, .02), (.09, .03, .02), "chrom", .004); rohr(bogen((.11, .78, .02), (.13, .5, .02), .0), .002, "schwarz", 5); rohr([(.13, .50, .02), (.13, .37, .02)], .005, "stoff_blau")
    regal(.55, 1.82, 180, 1.0, 1.9, .32, 5, "stahl", lambda j, b, h: [karton_klein(u) for u in (-.3, 0, .3)] if j % 2 else _schrankinhalt(1, b, h))
    papierkorb(-1.65, -1.05); deckenleuchte(0, 0, 3.3, 1.2, .3, an=False); steckdose(1.99, 1.1, 0, -90)

def karton_klein(u): box((u, .11, 0), (.26, .22, .24), "pappe", .004)


def wenning_zimmer():
    raum(-2.5, -2.5, 2.5, 2.5, boden="parkett", mat="tapete", sockel=None, taefel=2.15, oeff={"S": [(0, .95, 0, 2.12)]})
    tuer(0, 2.5, 180, mat="holz_dunkel", offen=0, dunkel=True)
    platte(-1.75, -1.0, 1.55, 1.35, .008, "stoff_rot"); flaeche((-.1, .0125, .18), 3.3, 2.35, "bild:perser", kipp=-90)
    schreibtisch(0, -1.35, 0, 1.9, .95, .78, "holz_dunkel"); bankerlampe(.55, -1.42, 0, .78); papierstapel(-.05, .78, -1.2, 7, rot=5); papierstapel(-.5, .78, -1.4, 14, rot=-10); buecherreihe(0) if False else None
    box((-.05, .785, -1.32), (.62, .006, .42), "leder", .002); rohr([(.18, .80, -1.18), (.05, .802, -1.24)], .006, "schwarz"); zyl((.26, .80, -1.55), .022, .045, "glas_dunkel"); tasse(-.72, .78, -1.1, unter=True)
    with bei(-.55, -1.62, 25, .78): box((0, .10, 0), (.16, .20, .012), "messing", .003, kipp=-12)
    with teil("foto"):
        with bei(.42, -.74, 14): box((0, .115, 0), (.19, .24, .014), "messing", .004, kipp=-16); flaeche((0, .115, .009), .15, .20, "bild:foto_helga", kipp=-16)
    buerostuhl(.05, -2.02, 8, "leder")
    # Röntgenbetrachter an der Westwand
    with bei(-2.48, -.5, 90): box((0, 1.5, .05), (1.02, .70, .10), "stahl_dunkel", .012); flaeche((0, 1.5, .1015), .92, .58, "bild:roentgen:3.2"); box((0, 1.80, .105), (.92, .025, .012), "chrom", .003); zyl((.40, 1.19, .09), .012, .03, "kunststoff_dunkel", kipp=90)
    def f(j, b, h):
        if j == 1: flaeche((0, min(.13, h / 2), .06), b * .98, min(.27, h - .02), "bild:karten"); [box((-b / 2 + .06 + i * .105, .08, .12 + (i % 2) * .03), (.09, .13 + (i % 3) * .015, .002), ["papier", "stoff_beige", "keramik"][i % 3], 0, rot=rng.uniform(-14, 14), kipp=-9) for i in range(8)]
        elif j == 0: [karteikasten_bei(u) for u in (-.24, .24)]
        else: buecherreihe(b, min(h - .02, .28), .22, .93)
    regal(2.24, -.1, -90, 3.3, 2.5, .44, 7, "holz_dunkel", f)
    with teil("tasche"): tasche(-1.0, -.45, 22)
    sessel(-1.75, 1.45, 130, "leder"); stehlampe(-2.15, .75, 1.5, an=False) if False else None
    bild_wand(-1.35, 2.62, -2.485, 0, .7, .5, "bild:landschaft"); bild_wand(0, 2.62, -2.485, 0, .44, .56, "bild:hochzeit", "messing"); bild_wand(1.3, 2.62, -2.485, 0, .5, .62, "bild:anatomie")
    with bei(1.75, 2.1): dreh((0, 0, 0), [(0, 0), (.17, 0), (.17, .02), (.025, .05), (.02, 1.7), (0, 1.72)], "holz_dunkel"); [rohr([(0, 1.62, 0), (.13 * math.cos(a), 1.66, .13 * math.sin(a)), (.17 * math.cos(a), 1.74, .17 * math.sin(a))], .012, "holz_dunkel") for a in (0, 1.57, 3.14, 4.71)]; stoffbahn(.02, .06, .42, .75, 1.6, "stoff_beige", 3, .04); kollision(0, 0, .34, .34)
    with bei(-1.9, -2.12): box((0, .5, 0), (.8, 1.0, .5), "holz_dunkel", .01); [karte_front(u, y) for u in (-.19, .19) for y in (.2, .5, .8)]; kollision(0, 0, .8, .5); kugel((.1, 1.2, 0), .16, "holz_mittel"); rohr([(.1 + .19 * math.sin(a / 8 * math.pi), 1.2 + .19 * math.cos(a / 8 * math.pi), 0) for a in range(9)], .008, "messing"); zyl((.1, 1.015, 0), .09, .03, "holz_dunkel")

def karte_front(u, y): box((u, y, .255), (.36, .27, .014), "holz_dunkel", .005); box((u, y + .05, .265), (.11, .04, .004), "messing", .002); kugel((u, y - .04, .275), .013, "messing", seg=10)
def karteikasten_bei(u):
    with bei(u, 0): karteikasten(.44, .22, .32)


def keller():
    h = 2.7
    for a in ((-3, -2.5, 3, -2.5), (3, 2.5, -3, 2.5), (-3, 2.5, -3, -2.5), (3, -2.5, 3, 2.5)): wand(*a, "ziegel", 1.9, [(3, 1.15, 0, 1.9)] if a[1] == 2.5 and a[0] == 3 else [], None, False)
    platte(-3.3, -2.8, 3.3, 2.8, 0, "beton")
    bm = bmesh.new(); V = []; n = 20  # Gewölbe
    for i in range(n + 1): a = math.pi * i / n; V.append([bm.verts.new((-3.05 * math.cos(a), 1.85 + 1.0 * math.sin(a), z)) for z in (-2.55, -1.2, 0, 1.2, 2.55)])
    for p, q in zip(V, V[1:]):
        for k in range(4): bm.faces.new((p[k], q[k], q[k + 1], p[k + 1]))
    bm.normal_update(); B._rein(bm, "ziegel", smooth=True)
    for z, r in ((-2.5, 0), (2.5, 180)):
        with bei(0, z, r):
            bm = bmesh.new(); vs = [bm.verts.new((-3.05 * math.cos(math.pi * i / n), 1.85 + 1.0 * math.sin(math.pi * i / n), 0)) for i in range(n + 1)]; bm.faces.new(vs[::-1]); bm.normal_update(); B._rein(bm, "ziegel")
    for z in (-1.25, 1.25): rohr([(-2.98 * math.cos(math.pi * i / 16), 1.80 + .98 * math.sin(math.pi * i / 16), z) for i in range(17)], .09, "ziegel", 8)
    # Aufzug
    with bei(0, 2.5, 180): box((0, .95, -.08), (1.12, 1.9, .05), "stahl", .004); box((0, .95, -.05), (.012, 1.9, .01), "schwarz", 0); [box((s * .60, .97, .02), (.10, 1.96, .08), "stahl_dunkel", .008) for s in (-1, 1)]; box((0, 1.95, .02), (1.3, .10, .08), "stahl_dunkel", .008); box((.78, 1.10, .015), (.09, .16, .03), "stahl", .004); zyl((.78, 1.12, .035), .018, .012, "leucht_warm", kipp=90)
    def f(j, b, hh):
        with bei(-b / 4, 0): karteikasten(b / 2 - .02, min(.24, hh - .03), .36)
        if rng.random() < .75:
            with bei(b / 4, 0): karteikasten(b / 2 - .02, min(.24, hh - .03), .36, rng.choice(["holz_mittel", "pappe", "stahl_dunkel"]))
    regal(-2.7, -.3, 90, 4.0, 2.05, .46, 6, "stahl", f, rueck=False); regal(2.7, -.3, -90, 4.0, 2.05, .46, 6, "stahl", f, rueck=False); regal(0, -2.22, 0, 4.2, 2.35, .46, 7, "stahl", f, rueck=False)
    with bei(.4, .2, 12):  # der herausgezogene Kasten K bis S
        for s in (-1, 1): box((s * .26, .13, 0), (.02, .26, .56), "holz_mittel", .004)
        for s in (-1, 1): box((0, .13, s * .28), (.54, .26, .02), "holz_mittel", .004)
        box((0, .012, 0), (.52, .02, .54), "holz_mittel", 0); box((0, .16, .293), (.18, .07, .004), "messing", .002); flaeche((0, .16, .2965), .16, .05, "bild:k_bis_s")
        for i in range(70): box((rng.uniform(-.004, .004), .125 + (rng.random() > .85) * .03, -.25 + i * .0071), (.46, .20, .0012), "papier" if i % 9 else "stoff_beige", 0, kipp=rng.uniform(-9, -4))
        kollision(0, 0, .56, .6)
    [box((.95 + i * .1, .004 + i * .002, .75 - i * .16), (.148, .002, .21), "papier", 0, rot=20 + i * 24) for i in range(4)]
    with teil("birne"): rohr([(0, .0, 0), (0, -.62, 0)], .004, "schwarz", 6); zyl((0, -.65, 0), .018, .06, "kunststoff_dunkel"); kugel((0, -.72, 0), .036, "leucht_warm", sy=1.2)
    karton(-1.7, 1.9, 14); karton(1.9, 2.0, -20, .45, .32); rohr([(-2.9, 2.35, 2.3), (-2.9, 2.35, -2.4)], .05, "stahl_dunkel"); rohr([(2.85, 2.2, 2.4), (2.85, 2.2, -2.4)], .035, "messing")


def wohnung():
    raum(-4, -3, 4, 3, boden="dielen", mat="tapete", h=3.1, oeff={"S": [(0, .95, 0, 2.12)], "N": [(-2.5, 1.3, 1.15, 2.5), (2.8, 1.3, .9, 2.5)]})
    tuer(0, 3, 180, mat="holz_mittel", offen=0); fenster(-2.5, -3, 0, 1.3, 1.15, 2.5, "bild:strasse_nacht:.4", vorhang=None); 
    with teil("alt"): stoffbahn(-3.22, -2.86, .3, 1.2, 2.7, "stoff_weiss", 4, .025); stoffbahn(-1.78, -2.86, .3, 1.2, 2.7, "stoff_weiss", 4, .025)
    fenster(2.8, -3, 0, 1.3, .9, 2.5, "bild:strasse_nacht:.4", vorhang="stoff_rot"); heizung(2.8, -3, 0, 1.0, .5)
    with bei(-2.5, -2.68):
        box((0, .885, .0), (2.7, .035, .62), "holz_hell", .006)
        for i in range(4): u = -.99 + i * .66; box((u, .45, -.01), (.645, .82, .56), "lack_weiss", .008); rohr([(u - .06, .76, .275), (u - .05, .755, .30), (u + .05, .755, .30), (u + .06, .76, .275)], .006, "messing", 6)
        box((.85, .902, .02), (.52, .012, .44), "stahl", .004); rohr([(.85, .90, -.2), (.85, 1.15, -.2), (.85, 1.18, -.1), (.85, 1.12, .0)], .012, "chrom"); box((-.9, .905, 0), (.56, .02, .5), "kunststoff_dunkel", .004); [zyl((-.9 + a, .918, b), .085, .008, "stahl_dunkel") for a in (-.13, .13) for b in (-.11, .11)]
        dreh((-.77, .92, -.11), [(0, 0), (.09, 0), (.10, .05), (.085, .13), (.03, .15), (.03, .165), (0, .17)], "stoff_rot"); rohr([(-.70, .99, -.11), (-.62, 1.04, -.11)], .012, "stoff_rot"); rohr([(-.85, 1.05, -.11), (-.82, 1.15, -.11), (-.72, 1.15, -.11), (-.69, 1.05, -.11)], .007, "stahl_dunkel")
        [dreh((.15 + i * .13, .905, -.15), [(0, 0), (.05, 0), (.052, .12 - i * .015), (.045, .13 - i * .015), (0, .135 - i * .015)], "keramik") for i in range(3)]; kollision(0, 0, 2.7, .62)
    # Küchentisch mit Wachstuch, vier Stühle
    with teil("alt"):
        tisch(-2.2, -.8, 1.0, 1.0, .74, "holz_mittel"); box((-2.2, .744, -.8), (1.06, .006, 1.06), "karo", .003); [box((-2.2 + a * .53, .66, -.8 + b * .53), (1.06 if b else .004, .17, .004 if b else 1.06), "karo", 0) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        kuechenstuhl(-1.45, -.8, -90); kuechenstuhl(-2.95, -.75, 90); kuechenstuhl(-2.2, -1.5, 0); kuechenstuhl(-2.6, .12, 160)
        papierstapel(-2.15, .749, -.6, 4, rot=4); rohr([(-1.95, .765, -.62), (-1.92, .765, -.48)], .005, "stoff_blau"); tasse(-2.5, .749, -.95, unter=True); dreh((-2.05, .749, -1.05), [(0, 0), (.04, 0), (.05, .05), (.035, .14), (.045, .17)], "keramik")
        platte(.3, -.6, 3.0, 1.35, .006, "stoff_rot"); flaeche((1.55, .010, .45), 2.6, 1.75, "bild:perser", kipp=-90)
        bild_wand(-3.99, 1.32, -1.6, 90, .26, .38, "bild:kalender", "lack_weiss", False)
        bett(2.8, -1.45, 0, 2.05, 1.15, decke="stoff_beige"); pantoffeln(1.95, -.75, 90)
        with bei(3.75, -2.35): box((0, .28, 0), (.42, .56, .40), "holz_mittel", .01); dreh((0, .56, 0), [(0, 0), (.06, 0), (.05, .02), (.02, .06), (.03, .16), (0, .17)], "keramik"); dreh((0, .70, 0), [(.13, 0), (.07, .14)], "stoff_beige")
        # Telefontischchen
        with bei(.4, -2.68): box((0, .60, 0), (.52, .03, .40), "holz_mittel", .008); [rohr([(a * .21, .59, b * .15), (a * .23, 0, b * .17)], .014, "holz_mittel") for a in (-1, 1) for b in (-1, 1)]; box((-.08, .65, 0), (.22, .06, .20), "stoff_gruen", .015); kissen((-.08, .715, -.01), (.24, .05, .06), "stoff_gruen", hart=1.5); [box((-.115 + c * .035, .684, .02 + r * .025), (.022, .008, .016), "keramik", .002, seg=1) for r in range(3) for c in range(3)]; box((.15, .625, .04), (.15, .016, .21), "stoff_blau", .002, rot=-8); flaeche((.15, .634, .04), .14, .20, "bild:telefonheft", kipp=-90, rot=-8); kollision(0, 0, .52, .4)
        with bei(-.95, -2.72): box((0, .45, 0), (.8, .9, .42), "holz_mittel", .012); [box((s * .19, .45, .215), (.36, .78, .014), "holz_mittel", .006) for s in (-1, 1)]; [kugel((s * .04, .5, .23), .012, "messing", seg=10) for s in (-1, 1)]; dreh((.2, .9, 0), [(0, 0), (.05, 0), (.07, .08), (.04, .2), (.05, .24)], "keramik"); box((-.2, 1.0, 0), (.26, .20, .10), "holz_dunkel", .03); zyl((-.2, 1.0, .052), .075, .006, "papier", kipp=90); kollision(0, 0, .8, .42)
        stehlampe(1.4, -2.45, 1.6)
        sessel(3.35, 1.7, -125, "stoff_gruen"); kollision(3.35, 1.7, .7, .7); bild_wand(-3.99, 1.75, .8, 90, .7, .5, "bild:landschaft"); pflanze(-3.55, 2.45, .8)
    with teil("geraeumt"):
        stehlampe(1.4, -2.45, 1.6, schirm=False)
        for a in ((-.35, -.35, 10, .5, .4), (.35, -.45, -8, .5, .4), (0, -.95, 4, .55, .42), (-2.4, -.9, 20, .5, .4), (2.6, -1.7, -14, .5, .4), (3.1, -1.3, 30, .45, .36)): karton(a[0], a[1], a[2], a[3], a[4]); kollision(a[0], a[1], .5, .4)
        karton(-.05, -.42, 24, .48, .36, y=.40); karton(2.75, -1.65, 5, .45, .34, y=.40)
        rohr([(2.2, .16, .9), (3.6, .16, 2.3)], .15, "stoff_rot", 18); [box((x, 1.5, -2.985), (.5, .7, .002), "tapete", 0) for x in (.4,)]
    bild_wand(-.35, 1.50, -2.99, 0, .52, .40, "bild:kartenrunde"); garderobe(-1.2, 2.99, 180, 4); pendelleuchte(-2.2, -.8, 3.1, .95, .19)


def pflegedienst():
    raum(-3, -2.5, 3, 2.5, h=3.0, oeff={"S": [(0, .95, 0, 2.15), (-1.85, 1.9, .55, 2.45), (1.85, 1.9, .55, 2.45)]}, stuck=False, rosette=False)
    tuer(0, 2.5, 180, h=2.15, mat="stahl_dunkel", glas=True); fenster(-1.85, 2.5, 180, 1.9, .55, 2.45, "bild:schaufenster:.5", 1, mat="stahl_dunkel"); fenster(1.85, 2.5, 180, 1.9, .55, 2.45, "bild:schaufenster:.5", 1, mat="stahl_dunkel")
    schreibtisch(0, -1.2, 0, 1.8, .85, .75, "kunststoff_hell", griff="stahl"); monitor(-.45, -1.25, 170, .75); tastatur(-.35, -1.42, 180, .75); papierstapel(.35, .75, -1.1, 16, rot=8); papierstapel(.62, .75, -1.3, 7, rot=-20); buerostuhl(.05, -1.98, 10, "stoff_blau", False)
    box((-.02, .78, -.96), (.30, .06, .22), "kunststoff_grau", .006)
    with teil("tassen"): tasse(-.72, .75, -.95, rot=30); tasse(.72, .75, -.93, "stoff_blau", rot=140)
    with teil("telefon"): box((.9, .006, .1), (.074, .010, .155), "kunststoff_dunkel", .004, rot=35); flaeche((.9, .0125, .1), .066, .14, "bildschirm", kipp=-90, rot=35)
    with bei(-2.99, -.5, 90): box((0, 1.45, .012), (1.7, 1.15, .022), "stahl", .006); flaeche((0, 1.45, .0245), 1.62, 1.07, "bild:tourenplan"); [zyl((rng.uniform(-.7, .7), 1.45 + rng.uniform(-.45, .4), .032), .014, .012, rng.choice(["stoff_rot", "stoff_blau", "messing", "schwarz"]), kipp=90, seg=12) for _ in range(22)]
    with bei(2.99, -1.0, -90):
        box((0, 1.3, .035), (.98, .80, .07), "stahl_dunkel", .008); box((0, 1.3, .072), (.90, .72, .004), "schwarz", 0)
        for r in range(5):
            for c in range(6):
                x, y = -.375 + c * .15, 1.58 - r * .14; rohr([(x, y, .072), (x, y - .004, .09), (x, y + .008, .096)], .003, "chrom", 5)
                if rng.random() < .8: zyl((x, y - .035, .09), .012, .003, "messing", kipp=90, seg=12); box((x, y - .065, .09), (.007, .045, .002), "messing", 0); box((x + .012, y - .05, .092), (.02, .03, .002), rng.choice(["stoff_rot", "papier", "stoff_blau"]), 0)
    regal(2.76, 1.0, -90, 1.5, 2.0, .42, 5, "kunststoff_hell", lambda j, b, h: ordnerreihe(b)); flaeche((2.545, .24, 1.0), .05, .14, "bild:abgaenge", rot=-90)
    papierkorb(-1.3, -1.0, .17, .36); regal(-2.2, -2.3, 0, 1.4, 1.1, .36, 3, "kunststoff_hell", lambda j, b, h: _schrankinhalt(1, b, h)); wartestuhl(-2.55, 1.05, 90, "stoff_grau"); pflanze(2.6, -2.1, .7, 9); garderobe(1.4, -2.49, 0, 5); stoffbahn(1.3, -2.38, .4, .8, 1.68, "stoff_blau", 3, .03)
    for x in (-1.2, 1.2): box((x, 2.96, 0), (1.5, .05, .16), "lack_weiss", .008); rohr([(x - .7, 2.915, 0), (x + .7, 2.915, 0)], .016, "leucht_kalt", 10)


def mainkai():
    platte(-14, -4, 14, 9, 0, "pflaster", n=2); box((0, .26, -4.1), (28, .52, .5), "stein", .03); box((0, .54, -4.1), (28, .07, .62), "stein", .02); [box((x, .30, -3.84), (.03, .44, .02), "schwarz", 0) for x in range(-13, 14, 2)]
    kollision(0, -4.1, 28, .6); platte(-60, -60, 60, -4.3, -1.6, "glas_dunkel"); box((0, -.9, -4.36), (28, 1.8, .1), "stein", 0)
    with gruppe("himmel"): flaeche((0, 9.2, -46), 96, 41, "bild:festung:1.0"); flaeche((-60, 5, -30), 70, 30, "bild:mainufer:.5", rot=52); flaeche((60, 5, -30), 70, 30, "bild:mainufer:.5", rot=-52)
    # Alter Kranen: runder Unterbau, Mansarddach, zwei Ausleger
    with bei(4.8, -1.9):
        dreh((0, 0, 0), [(1.95, 0), (1.95, .35), (1.82, .42), (1.78, 3.4), (1.92, 3.5), (1.92, 3.72), (1.78, 3.8), (1.76, 4.7), (1.95, 4.82), (2.05, 4.95)], "stein", 40); dreh((0, 4.95, 0), [(2.12, 0), (1.75, 1.15), (1.5, 1.5), (.35, 2.5), (0, 2.6)], "stahl_dunkel", 12); kollision(0, 0, 3.5, 3.5); sicht((0, 2.5, 0), (3.6, 5, 3.6))
        for a in (-35, 35):
            with bei(rot=180 + a): box((0, 5.6, 2.3), (.28, .30, 4.6), "holz_dunkel", .02, kipp=-14); box((0, 5.0, 1.8), (.18, .2, 2.4), "holz_dunkel", .02, kipp=-38); rohr([(0, 6.1, 4.4), (0, 3.2, 4.4)], .018, "schwarz"); box((0, 3.1, 4.4), (.16, .24, .08), "stahl_dunkel", .02)
        for a in (20, 90, 160):
            with bei(rot=a): box((0, 2.5, 1.80), (.5, .8, .10), "schwarz", .01); box((0, 2.95, 1.84), (.7, .12, .14), "stein", .02); box((0, 2.07, 1.84), (.7, .10, .18), "stein", .02)
        with bei(rot=-20): box((0, 1.15, 1.83), (1.1, 2.3, .14), "holz_dunkel", .02); box((0, 2.42, 1.86), (1.5, .24, .2), "stein", .03)
    for x in (-2.0, -6.5, 1.9 + 7.0):
        z = .2 if x < 5 else -3.0
        with bei(x, z):
            dreh((0, 0, 0), [(0, 0), (.17, 0), (.17, .08), (.10, .14), (.085, .55), (.05, .62), (.038, 2.85), (.07, 2.9), (.05, 2.98)], "stahl_dunkel", 16); dreh((0, 2.98, 0), [(.07, 0), (.15, .34)], "leucht_warm", 6); dreh((0, 3.32, 0), [(.20, 0), (.17, .05), (.05, .17), (.02, .24), (0, .25)], "stahl_dunkel", 6); [rohr([(.072 * math.cos(a), 2.98, .072 * math.sin(a)), (.152 * math.cos(a), 3.32, .152 * math.sin(a))], .008, "stahl_dunkel", 5) for a in [i * math.pi / 3 for i in range(6)]]; kollision(0, 0, .3, .3)
    with bei(-5, 1.4, 180):
        for s in (-1, 1): box((s * .7, .22, 0), (.07, .44, .42), "stahl_dunkel", .015); box((s * .7, .66, -.22), (.06, .5, .05), "stahl_dunkel", .01, kipp=-10)
        for i in range(4): box((0, .46, -.16 + i * .11), (1.8, .035, .09), "holz_dunkel", .008)
        for i in range(3): box((0, .60 + i * .12, -.215 - i * .02), (1.8, .09, .03), "holz_dunkel", .008, kipp=-10)
        kollision(0, 0, 1.8, .5)
    for x in range(-12, 13, 4):
        if abs(x) != 4 or x < 0: dreh((x + .5, 0, -3.35), [(0, 0), (.13, 0), (.12, .3), (.16, .36), (.15, .44), (0, .48)], "stahl_dunkel", 16); kollision(x + .5, -3.35, .28, .28)
    auto(6.9, 3.35, 96); [baum(x, z, s) for x, z, s in ((-9.5, 3.5, 5), (-3.2, 5.8, 6), (2.6, 6.2, 5.5), (10.8, 5.2, 6))]
    for x0 in range(-14, 15, 7): haus(x0 + 3.5, 9.2, 180, 7, 9 + (x0 % 3))

def haus(x, z, rot, w, h):
    with bei(x, z, rot):
        box((0, h / 2, -.5), (w, h, 1), "putz_dunkel", 0); box((0, h + .8, -.8), (w, 1.7, 1.2), "schwarz", 0, kipp=-30); box((0, .5, .03), (w, 1.0, .08), "stein", .01); box((0, h, .1), (w, .25, .35), "stein", .03)
        for j in range(int(h // 3)):
            for i in range(3):
                u = -w / 2 + (i + .5) * w / 3; y = 1.9 + j * 2.9; an = rng.random() < .16; box((u, y, .02), (1.0, 1.65, .04), "schlitz" if an else "glas_dunkel", 0); [box((u + s * .55, y, .05), (.12, 1.85, .09), "stein", .01) for s in (-1, 1)]; box((u, y + .92, .07), (1.35, .14, .16), "stein", .01); box((u, y - .9, .08), (1.35, .10, .18), "stein", .01); box((u, y, .05), (.05, 1.65, .05), "lack_weiss", .004); box((u, y + .35, .05), (1.0, .05, .05), "lack_weiss", .004)
        kollision(0, -.3, w, 1); sicht((0, h / 2, -.5), (w, h, 1))

def auto(x, z, rot, mat="stoff_gruen"):
    """Milas alter Polo, vereinfacht."""
    with bei(x, z, rot):
        bm = bmesh.new(); P = [(-1.82, .32), (-1.86, .62), (-1.74, .86), (-1.5, .90), (-1.15, 1.36), (-.75, 1.44), (.25, 1.42), (.78, .98), (1.55, .84), (1.80, .68), (1.84, .34)]; n = len(P); R = []
        for s, e in ((-.78, 0), (-.72, .04), (.72, .04), (.78, 0)):
            R.append([bm.verts.new((px * (1 if abs(s) > .75 else 1.0), py + (e if py > .85 else 0), s * (1 - max(0, py - .88) * .32))) for px, py in P])
        for a, b in zip(R, R[1:]):
            for i in range(n - 1): bm.faces.new((a[i], b[i], b[i + 1], a[i + 1]))
        bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); B._rein(bm, "lack_auto", smooth=False)
        for s in (-1, 1):
            q = lambda pts: _poly([(a, b, s * (.785 - max(0, b - .88) * .25 + .006)) for a, b in pts], "glas_dunkel", s < 0)
            q([(-1.30, .93), (-1.08, 1.32), (-.35, 1.37), (-.35, .93)]); q([(-.28, .93), (-.28, 1.37), (.20, 1.36), (.62, .93)]); box((-.31, .62, s * .787), (.012, .58, .004), "schwarz", 0); box((.60, .62, s * .787), (.012, .5, .004), "schwarz", 0); box((-.48, .80, s * .80), (.14, .025, .02), "schwarz", .006)
            for u in (-1.16, 1.14): zyl((u, .29, s * .70), .29, .19, "kunststoff_dunkel", kipp=90, seg=28); zyl((u, .29, s * .80), .17, .02, "stahl", kipp=90, seg=20); zyl((u, .32, s * .765), .34, .03, "schwarz", kipp=90, seg=28)
            box((1.77, .66, s * .56), (.08, .15, .28), "leucht_warm" if False else "keramik", .02); box((-1.83, .70, s * .60), (.05, .20, .20), "stoff_rot", .01)
        _poly([(.27, 1.445, -.60), (.27, 1.445, .60), (.80, 1.005, .70), (.80, 1.005, -.70)], "glas_dunkel", False); _poly([(-1.17, 1.37, -.60), (-1.17, 1.37, .60), (-1.50, .93, .68), (-1.50, .93, -.68)], "glas_dunkel", True)
        box((1.84, .40, 0), (.10, .18, 1.5), "kunststoff_dunkel", .03); box((-1.86, .40, 0), (.10, .18, 1.5), "kunststoff_dunkel", .03); box((1.89, .42, 0), (.01, .10, .46), "papier", 0); kollision(0, 0, 3.7, 1.6); sicht((0, .72, 0), (3.7, 1.44, 1.6))

def _poly(pts, mat, flip):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; bm.faces.new(vs[::-1] if flip else vs); bm.normal_update(); B._rein(bm, mat)

def baum(x, z, h=6, tiefe=5):
    def ast(p, d, l, r, t):
        q = p + d * l * .5 + Vector((rng.uniform(-.1, .1), 0, rng.uniform(-.1, .1))) * l; e = p + d * l; rohr([tuple(p), tuple(q), tuple(e)], r, "rinde", max(4, 9 - (tiefe - t)))
        if t:
            for _ in range(3 if t > 1 else 2): nd = (d + Vector((rng.uniform(-.8, .8), rng.uniform(-.05, .5), rng.uniform(-.8, .8)))).normalized(); ast(e if rng.random() < .6 else q, nd, l * rng.uniform(.58, .78), r * .58, t - 1)
    ast(Vector((x, -.1, z)), Vector((rng.uniform(-.08, .08), 1, rng.uniform(-.08, .08))).normalized(), h * .33, .05 * h * .55, tiefe); kollision(x, z, .45, .45)


def friedhof():
    platte(-24, -24, 24, 24, -.02, "gras", n=2); platte(-7.5, -3.6, 7.5, 5.6, 0, "kies"); platte(-1.6, 5.6, 1.6, 20, 0, "kies")
    for a in ((0, -3.62, 15, .1), (-7.5, 1, .1, 9.2), (7.5, 1, .1, 9.2)): box((a[0], .03, a[1]), (a[2], .12, a[3]), "stein", .02)
    with gruppe("himmel"): [flaeche((26 * math.sin(math.radians(r)), 5.2, 26 * math.cos(math.radians(r))), 44, 16.5, "bild:baeume:1.0", rot=r + 180) for r in (0, 72, 144, 216, 288)]
    with bei(0, -2.2):  # Sarg auf Böcken
        for s in (-1, 1): box((s * .7, .16, 0), (.08, .32, .6), "schwarz", .02)
        bm = bmesh.new(); V = []
        for y, w, d in ((.32, .92, .27), (.36, .98, .31), (.66, 1.05, .37), (.70, 1.09, .40), (.74, 1.06, .38), (.90, .92, .20), (.92, .88, .17)): V.append([bm.verts.new((sx * w * (1 if abs(sx) == 1 else 1.02), y, sz * d * (1 if sx else 1.16))) for sx, sz in ((-1, -1), (0, -1), (1, -1), (1, 1), (0, 1), (-1, 1))])
        for a, b in zip(V, V[1:]): [bm.faces.new((a[i], b[i], b[(i + 1) % 6], a[(i + 1) % 6])) for i in range(6)]
        bm.faces.new(V[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.012, segments=2, affect="EDGES"); bm.normal_update(); B._rein(bm, "holz_hell")
        for s in (-1, 0, 1): rohr([(s * .6 - .09, .56, .40), (s * .6 - .08, .53, .44), (s * .6 + .08, .53, .44), (s * .6 + .09, .56, .40)], .011, "messing")
        for i in range(60): a, r = rng.uniform(0, 6.28), rng.random() ** .5; kugel((r * .62 * math.cos(a), .95 + .15 * (1 - r) + rng.uniform(0, .04), r * .20 * math.sin(a)), rng.uniform(.035, .06), "keramik", sy=.7, seg=8)
        for i in range(34): a = rng.uniform(0, 6.28); kugel((.68 * math.cos(a), .93, .23 * math.sin(a)), .055, "laub", sy=.45, seg=7)
        kollision(0, 0, 2.2, .8)
    for s, x in ((1, -1.75), (-1, 1.75)):
        with bei(x, -2.85, 10 * s, 0, -14):
            rohr([(.36 * math.cos(a / 14 * math.pi), .42 + .36 * math.sin(a / 14 * math.pi), 0) for a in range(29)], .085, "laub", 9)
            for i in range(26): a = i * .2417; kugel((.36 * math.cos(a), .42 + .36 * math.sin(a), .07), rng.uniform(.03, .05), "keramik" if i % 3 else "stoff_rot", seg=8)
            box((.10 * s, .22, .12), (.09, .50, .004), "papier", 0, kipp=-6); box((-.05 * s, .20, .125), (.09, .46, .004), "papier", 0, kipp=-3)
        kollision(x, -2.85, .8, .3)
    for i in range(46):
        x, z = rng.uniform(-20, 20), rng.uniform(-18, 16)
        if -8.6 < x < 8.6 and -4.3 < z < 6.6 or abs(x) < 2.6 and z > 4: continue
        grabstein(x, z, rng.uniform(-8, 8), i)
    for x, z, k in ((-3.4, -4.5, 1), (3.3, -4.4, 2), (-5.6, -4.7, 3), (5.4, -4.6, 0), (-1.2, -4.8, 2), (1.3, -4.9, 3)): grabstein(x, z, rng.uniform(-4, 4), k)
    for x, z, h in ((-5.6, -3.9, 8), (5.8, -4.0, 9), (6.4, 3.6, 8), (-7.9, 3.0, 9), (-12, -8, 9), (11, -9, 9), (-11, 9, 8), (12, 9, 9)): baum(x, z, h)

def grabstein(x, z, rot, k):
    with bei(x, z, rot, 0, rng.uniform(-4, 4)):
        h = rng.uniform(.8, 1.35); box((0, .09, 0), (.85, .2, .4), "stein", .03)
        if k % 4 == 0: box((0, h * .75, 0), (.14, h * 1.3, .12), "stein", .02); box((0, h * 1.0, 0), (.55, .14, .12), "stein", .02)
        elif k % 4 == 1: box((0, h / 2 + .15, 0), (.68, h, .18), "stein", .05); zyl((0, h + .15, 0), .34, .18, "stein", kipp=90)
        else: box((0, h / 2 + .15, 0), (.62 + (k % 3) * .1, h, .20), "stein", .04); box((0, h + .19, 0), (.78 + (k % 3) * .1, .10, .28), "stein", .03)
        box((0, h * .55 + .1, .105), (.4, .28, .006), "putz_dunkel", .002) if k % 4 else None


def rottmann():
    raum(-4, -3, 4, 3, h=3.0, boden="teppich", mat="putz_dunkel", oeff={"N": [(0, 7.7, .04, 2.9)], "S": [(0, 1.1, 0, 2.15)]}, stuck=False, sockel="schwarz", rosette=False)
    with gruppe("himmel"): flaeche((0, 1.5, -26), 62, 26.6, "bild:stadt:1.0")
    with gruppe("scheibe"): flaeche((0, 1.47, -3.05), 7.7, 2.86, "glas")
    for i in range(6): box((-3.85 + i * 1.54, 1.47, -3.05), (.055, 2.9, .10), "stahl_dunkel", .006)
    for y in (.05, 2.88): box((0, y, -3.05), (7.7, .06, .12), "stahl_dunkel", .006)
    with bei(0, 3, 180): box((0, 1.07, -.08), (1.08, 2.15, .04), "stahl", .004); box((0, 1.07, -.055), (.01, 2.15, .01), "schwarz", 0); [box((s * .59, 1.10, .015), (.08, 2.2, .06), "stahl_dunkel", .006) for s in (-1, 1)]; box((0, 2.2, .015), (1.26, .08, .06), "stahl_dunkel", .006); box((.8, 1.12, .01), (.08, .14, .02), "stahl", .004); zyl((.8, 1.12, .024), .014, .01, "leucht_warm", kipp=90)
    # Glasschreibtisch
    with bei(0, -1.6):
        with gruppe("glas"): box((0, .755, 0), (2.4, .022, 1.1), "glas", .004)
        for s in (-1, 1): box((s * 1.0, .37, 0), (.05, .74, .95), "chrom", .006); box((s * 1.0, .02, 0), (.12, .03, 1.0), "chrom", .006); kollision(s * 1.0, 0, .1, 1.0)
        box((0, .70, 0), (1.95, .03, .04), "chrom", .004)
        monitor(-.75, .05, 160, .766, .6); papierstapel(.15, .766, .1, 3, rot=3); box((.62, .775, .12), (.34, .02, .25), "leder_schwarz", .004); schreibtischlampe(.85, -.2, 215, .766)
    with teil("pen"): rohr([(.52, .795, -1.45), (.66, .795, -1.40)], .009, "stoff_blau", 12); box((.78, .782, -1.38), (.06, .02, .03), "stoff_rot", .004)
    with teil("glaeser"): glas(-.75, .767, -1.28, 1); glas(-.38, .767, -1.42, 0); [dreh((-.58, .767, -1.55), [(0, 0), (.062, 0), (.065, .02), (.065, .14), (.055, .17), (.018, .2), (.015, .28), (0, .28)], "gruenglas", 20)]
    with teil("papier"): box((1.6, .008, -.7), (.21, .002, .297), "papier", 0, rot=28)
    with teil("stuhl"): buerostuhl(0, -2.4, 0)
    # Architekturmodell
    with bei(-2.6, .6):
        box((0, .42, 0), (1.6, .84, 1.2), "schwarz", .01); box((0, .865, 0), (1.64, .05, 1.24), "holz_hell", .006); kollision(0, 0, 1.64, 1.24)
        for x, z, w, d, h in ((-.52, -.36, .26, .24, .30), (-.18, -.40, .28, .18, .22), (.20, -.36, .30, .24, .36), (.56, -.30, .20, .34, .26), (-.55, .10, .20, .36, .24), (.55, .16, .22, .30, .33), (-.30, .40, .34, .18, .20), (.16, .38, .38, .20, .28)):
            box((x, .89 + h / 2, z), (w, h, d), "leucht_modell", .003); [box((x, .89 + k * .055, z), (w + .012, .010, d + .012), "keramik", 0) for k in range(1, int(h / .055))]; box((x, .89 + h + .006, z), (w - .03, .012, d - .03), "laub", .002)
        [(zyl((x, .92, z), .004, .06, "holz_dunkel", seg=6), kugel((x, .965, z), .028, "laub", seg=8)) for x, z in ((0, 0), (-.12, .1), (.12, .05), (.02, -.14), (-.2, -.08), (.26, .06))]
    with bei(3.99, -1.5, -90):
        box((0, .5, .01), (.72, .72, .03), "stahl_dunkel", .008); box((0, .5, -.02), (.56, .56, .02), "schwarz", 0)
        with teil("tresor_zu"): box((0, .5, .035), (.58, .58, .03), "stahl", .01); zyl((.12, .5, .065), .055, .035, "stahl_dunkel", kipp=90); [rohr([(-.12, .5, .055), (-.12 + .08 * math.cos(a), .5 + .08 * math.sin(a), .075)], .008, "chrom") for a in (0, 2.09, 4.19)]
        with teil("tresor_auf"):
            with bei(-.29, .03, -105): box((.29, .5, 0), (.58, .58, .035), "stahl", .01); zyl((.41, .5, .035), .055, .035, "stahl_dunkel", kipp=90)
            box((.02, .26, .06), (.24, .004, .13), "papier", 0, rot=14); box((0, .5, .028), (.52, .52, .002), "schwarz", 0)
    for z in (.9, 2.1): sessel(3.2, z, -90, "leder_schwarz"); kollision(3.2, z, .7, .7)
    box((3.99, 1.9, 1.5), (.04, .9, 1.5), "schwarz", .01); flaeche((3.965, 1.9, 1.5), 1.42, .82, "bild:festung_klein", rot=-90); box((-3.98, 1.6, 0), (.04, 1.0, 2.0), "schwarz", .01) if False else None
    regal(-3.75, -1.6, 90, 1.8, 2.3, .40, 5, "schwarz", lambda j, b, h: buecherreihe(b, .26, .2, .35) if j % 2 else (dreh((0, 0, 0), [(0, 0), (.05, 0), (.08, .09), (.03, .2), (.04, .24)], "keramik")))
    for x in (-2.2, 0, 2.2): zyl((x, 2.99, 1.2), .06, .02, "leucht_weiss", seg=20)
    pflanze(3.5, -2.5, 1.5, 22, "schwarz")


def residenz():
    raum(-2.5, -2, 2.5, 2, h=2.8, boden="parkett", mat="tapete", oeff={"S": [(0, 1.0, 0, 2.12)], "N": [(-1.2, 1.4, .8, 2.3)]}, rosette=False)
    tuer(0, 2, 180, w=1.0, mat="holz_hell"); fenster(-1.2, -2, 0, 1.4, .8, 2.3, "bild:strasse_nacht:.3", vorhang="stoff_beige"); heizung(-1.2, -2, 0, 1.0, .5)
    bett(1.6, -.92, 0, 2.05, .98, "holz_hell", "stoff_weiss", True)
    with bei(.72, -1.72):
        box((0, .30, 0), (.46, .58, .42), "holz_hell", .012); [box((0, y, .215), (.42, .24, .014), "holz_hell", .006) for y in (.17, .44)]; [kugel((0, y, .232), .012, "messing", seg=10) for y in (.17, .44)]
        dreh((.10, .59, .05), [(0, 0), (.05, 0), (.095, .05), (.09, .05), (.045, .01), (0, .01)], "glas"); [kugel((.10 + .05 * math.cos(i), .615 + (i % 3) * .01, .05 + .05 * math.sin(i)), .017, "holz_dunkel", seg=8) for i in range(9)]
        dreh((-.11, .59, -.05), [(0, 0), (.055, 0), (.05, .015), (.012, .03), (.012, .16), (0, .16)], "messing"); dreh((-.11, .73, -.05), [(.115, 0), (.065, .15)], "schirm_warm", 30); kugel((-.11, .79, -.05), .025, "leucht_warm"); kollision(0, 0, .46, .42)
    bild_wand(-2.49, 1.45, .3, 90, .42, .54, "bild:hochzeit", "messing"); bild_wand(2.49, 1.6, -.9, -90, .7, .5, "bild:landschaft"); bild_wand(-1.55, 1.55, 1.99, 180, .5, .4, "bild:kartenrunde") if False else None
    with bei(-2.2, 1.25, 90): box((0, .42, 0), (1.0, .84, .44), "holz_hell", .012); [box((s * .25, y, .225), (.47, .24, .014), "holz_hell", .006) for s in (-1, 1) for y in (.16, .42, .68)]; box((-.25, .95, 0), (.30, .20, .14), "holz_dunkel", .02); zyl((-.32, .95, .072), .05, .006, "messing", kipp=90); dreh((.28, .84, 0), [(0, 0), (.05, 0), (.075, .1), (.04, .2), (.055, .24)], "keramik"); [kugel((.28 + .09 * math.cos(i * 1.3), 1.16 + .04 * math.sin(i * 2), .09 * math.sin(i * 1.3)), .045, "stoff_rot" if i % 2 else "keramik", seg=9) for i in range(9)]; kollision(0, 0, 1.0, .44)
    platte(-2.0, -1.2, .5, 1.0, .006, "stoff_beige"); tisch(-1.85, -1.35, .42, .42, .52, "holz_hell"); tasse(-1.85, .52, -1.35, unter=True)
    with bei(1.9, .85): rohr([(-.25, 0, -.2), (-.25, .85, .12), (.25, .85, .12), (.25, 0, -.2)], .014, "chrom"); rohr([(-.25, .5, 0), (.25, .5, 0)], .012, "chrom"); kollision(0, 0, .5, .4)


MAT["lack_auto"] = (None, (.10, .16, .20), .22, .2, 1, 0, 0)
MAT["leucht_modell"] = (None, (.86, .92, 1), .5, 0, 1, 1.0, 0)
SZENEN = {"sprechzimmer": sprechzimmer, "empfang": empfang, "labor": labor, "wenning_zimmer": wenning_zimmer, "keller": keller, "wohnung_sommer": wohnung,
          "pflegedienst": pflegedienst, "mainkai": mainkai, "friedhof": friedhof, "rottmann": rottmann, "residenz": residenz}
