# Bausatz für die Schauplätze: Grundkörper und Möbel in Spielkoordinaten (x Osten, y Höhe, z Süden, Meter).
# Wird von schauplaetze.py benutzt. Läuft nur in Blender (blender -b -P ...).
import bpy, bmesh, json, math, os, random
from contextlib import contextmanager
from mathutils import Matrix, Vector

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, "produktion", "texturen")
G2B = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))  # Spiel -> Blender
rng = random.Random(7)

# Name: (Textur oder None, Farbe, Rauheit, Metall, Meter je Kachel, Leuchten, Relief)
MAT = {
    "putz": ("putz", (.62, .59, .53), .93, 0, 2.2, 0, .16), "putz_dunkel": ("putz", (.36, .34, .31), .93, 0, 2.2, 0, .16),
    "decke": ("putz", (.74, .72, .68), .95, 0, 2.6, 0, .12), "tapete": ("tapete", (.80, .74, .62), .92, 0, 1.2, 0, .3),
    "stuck": (None, (.70, .68, .63), .85, 0, 1, 0, 0), "lack_weiss": (None, (.66, .64, .59), .42, 0, 1, 0, 0),
    "linoleum": ("linoleum", (.62, .60, .54), .26, 0, 2.4, 0, .02), "parkett": ("parkett", (.60, .50, .42), .34, 0, 1.6, 0, .5),
    "dielen": ("dielen", (.62, .52, .44), .45, 0, 1.8, 0, .6), "holz_dunkel": ("nussbaum", (.55, .45, .40), .36, 0, 1.1, 0, .07),
    "holz_mittel": ("eiche", (.55, .42, .32), .42, 0, 1.2, 0, .07), "holz_hell": ("eiche", (.85, .74, .60), .5, 0, 1.2, 0, .07),
    "taefelung": ("nussbaum", (.62, .48, .38), .4, 0, 1.4, 0, .07),
    "leder": ("leder", (.42, .25, .15), .45, 0, .5, 0, .6), "leder_schwarz": ("leder", (.09, .09, .10), .4, 0, .5, 0, .6),
    "stoff_blau": ("stoff", (.19, .25, .33), .95, 0, .35, 0, .5), "stoff_grau": ("stoff", (.33, .33, .35), .95, 0, .35, 0, .5),
    "stoff_weiss": ("stoff", (.78, .76, .72), .95, 0, .5, 0, .5), "stoff_rot": ("stoff", (.32, .11, .09), .95, 0, .4, 0, .5),
    "stoff_gruen": ("stoff", (.16, .24, .18), .95, 0, .4, 0, .5), "stoff_beige": ("stoff", (.55, .47, .36), .95, 0, .4, 0, .5),
    "teppich": ("teppich_grau", (.30, .30, .33), 1, 0, .8, 0, .9), "karo": ("karo", (.8, .8, .8), 1, 0, .12, 0, .2),
    "ziegel": ("ziegel", (.62, .52, .46), .92, 0, 1.6, 0, 1), "beton": ("beton", (.50, .49, .47), .85, 0, 2, 0, .5),
    "pflaster": ("pflaster", (.42, .42, .44), .28, 0, 1.8, 0, 1.2), "kies": ("kies", (.55, .54, .51), .8, 0, 1.3, 0, 1.2),
    "gras": ("gras", (.30, .33, .24), 1, 0, 1.6, 0, 1), "stein": ("beton", (.48, .47, .44), .85, 0, 1.2, 0, 1),
    "rinde": ("rinde", (.30, .27, .24), .95, 0, .9, 0, 1), "laub": (None, (.06, .11, .06), .8, 0, 1, 0, 0),
    "stahl": (None, (.50, .51, .53), .3, .9, 1, 0, 0), "stahl_dunkel": (None, (.10, .10, .11), .4, .7, 1, 0, 0),
    "messing": (None, (.62, .43, .17), .28, .95, 1, 0, 0), "chrom": (None, (.78, .78, .80), .12, 1, 1, 0, 0),
    "kunststoff_dunkel": (None, (.05, .05, .055), .4, 0, 1, 0, 0), "kunststoff_hell": (None, (.62, .61, .57), .42, 0, 1, 0, 0),
    "kunststoff_grau": (None, (.26, .27, .28), .45, 0, 1, 0, 0), "papier": (None, (.80, .77, .69), .9, 0, 1, 0, 0),
    "pappe": ("beton", (.52, .38, .24), .9, 0, 1, 0, .2), "keramik": (None, (.80, .79, .75), .18, 0, 1, 0, 0),
    "glas_dunkel": (None, (.015, .018, .024), .06, 0, 1, 0, 0), "glas": (None, (.75, .82, .85), .05, 0, 1, 0, 0),
    "schwarz": (None, (.012, .012, .014), .6, 0, 1, 0, 0), "gruenglas": (None, (.02, .22, .11), .15, 0, 1, .25, 0),
    "leucht_warm": (None, (1, .72, .38), .5, 0, 1, 5, 0), "leucht_kalt": (None, (.80, .90, 1), .5, 0, 1, 4, 0),
    "leucht_weiss": (None, (1, .97, .92), .5, 0, 1, 2.4, 0), "leucht_rot": (None, (1, .07, .04), .5, 0, 1, 5, 0),
    "leucht_blau": (None, (.18, .62, 1), .5, 0, 1, 3, 0), "schirm_warm": (None, (1, .66, .34), .9, 0, 1, 1.1, 0),
    "bildschirm": (None, (.32, .46, .62), .2, 0, 1, .9, 0), "schlitz": (None, (1, .70, .36), .5, 0, 1, 3, 0),
}
COMPILED = {}


def material(name):
    if name in COMPILED: return COMPILED[name]
    img = None
    if name.startswith("bild:"):  # Bildfläche: bild:<datei>[:leuchten]
        parts = name.split(":"); tex, col, ro, me, _, em, rel = parts[1], (1, 1, 1), .7, 0, 1, float(parts[2]) if len(parts) > 2 else 0, 0
    else: tex, col, ro, me, _, em, rel = MAT[name]
    m = bpy.data.materials.new(name.replace(":", "_")); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = ro; b.inputs["Metallic"].default_value = me
    if tex:
        path = os.path.join(TEX, tex + ".jpg")
        if os.path.exists(path):
            img = nt.nodes.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(path, check_existing=True)
            uv = nt.nodes.new("ShaderNodeUVMap"); uv.uv_map = "UVMap"; nt.links.new(uv.outputs[0], img.inputs[0])
            if em and name.startswith("bild:"):
                b.inputs["Base Color"].default_value = (0, 0, 0, 1); nt.links.new(img.outputs[0], b.inputs["Emission Color"])
            elif name.startswith("bild:"): nt.links.new(img.outputs[0], b.inputs["Base Color"])
            else:
                mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs["Factor"].default_value = 1
                nt.links.new(img.outputs[0], mix.inputs[6]); mix.inputs[7].default_value = (*[min(1, c * 1.35) for c in col], 1); nt.links.new(mix.outputs[2], b.inputs["Base Color"])
            n = os.path.join(TEX, tex + "_n.jpg")
            if rel and os.path.exists(n):
                ni = nt.nodes.new("ShaderNodeTexImage"); ni.image = bpy.data.images.load(n, check_existing=True); ni.image.colorspace_settings.name = "Non-Color"
                nm = nt.nodes.new("ShaderNodeNormalMap"); nm.uv_map = "UVMap"; nm.inputs["Strength"].default_value = rel
                nt.links.new(uv.outputs[0], ni.inputs[0]); nt.links.new(ni.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    if name == "glas": b.inputs["Alpha"].default_value = .16; m.surface_render_method = "BLENDED"
    if em:
        if not (img and name.startswith("bild:")): b.inputs["Emission Color"].default_value = (*col, 1)
        b.inputs["Emission Strength"].default_value = em
    COMPILED[name] = m
    return m


# ---------- Sammeln: jede Gruppe wird ein Objekt ----------
class Gruppe:
    def __init__(s, name): s.name = name; s.bm = bmesh.new(); s.uv = s.bm.loops.layers.uv.new("UVMap"); s.mats = []
    def mat(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)

GR = {}; COL = []; EMPTY = []
_m = [Matrix()]; _g = ["raum"]


def reset():
    GR.clear(); COL.clear(); EMPTY.clear(); COMPILED.clear(); _m[:] = [Matrix()]; _g[:] = ["raum"]; rng.seed(7)

@contextmanager
def bei(x=0, z=0, rot=0, y=0, kipp=0, s=1):
    """Lokales Koordinatensystem: Position im Raum, Drehung um die Hochachse in Grad, kipp um die x-Achse."""
    _m.append(_m[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rot), 4, "Y") @ Matrix.Rotation(math.radians(kipp), 4, "X") @ Matrix.Scale(s, 4))
    try: yield
    finally: _m.pop()

@contextmanager
def teil(name):
    """Eigenes Objekt teil_<name>: im Szenen-JSON unter "parts" schaltbar, ohne Lichtkarte."""
    _g.append("teil_" + name)
    try: yield
    finally: _g.pop()

@contextmanager
def gruppe(name):
    _g.append(name)
    try: yield
    finally: _g.pop()


def _rein(bm, mat, smooth=False, uvmode="box", tile=None, keep_uv=False):
    g = GR.setdefault(_g[-1], None) or GR.__setitem__(_g[-1], Gruppe(_g[-1])) or GR[_g[-1]]
    mi = g.mat(mat)
    if tile is None: tile = 1 if mat.startswith("bild:") else MAT[mat][4]
    off = (rng.random(), rng.random()) if tile != 1 and not keep_uv else (0, 0)
    vs = [v.co for v in bm.verts]
    ext = [max(v[i] for v in vs) - min(v[i] for v in vs) for i in range(3)]
    src = bm.loops.layers.uv.active
    M = _m[-1]
    vm = {v: g.bm.verts.new(M @ v.co) for v in bm.verts}
    for f in bm.faces:
        try: nf = g.bm.faces.new([vm[v] for v in f.verts])
        except ValueError: continue
        nf.material_index = mi; nf.smooth = smooth if isinstance(smooth, bool) else smooth(f)
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i])); u, w = [(2, 1), (0, 2), (0, 1)][ax]
        if ext[u] > ext[w] * 1.3 and uvmode == "maser": u, w = w, u
        for l, nl in zip(f.loops, nf.loops):
            if keep_uv and src: nl[g.uv].uv = l[src].uv
            else: nl[g.uv].uv = (l.vert.co[u] / tile + off[0], l.vert.co[w] / tile + off[1])
    bm.free()


# ---------- Grundkörper ----------
def box(pos, size, mat, bevel=.006, rot=0, col=False, kipp=0, seg=None):
    seg = seg or (2 if max(size) > .5 and bevel > .004 else 1)
    if max(size) < .05: bevel = 0
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    b = min(bevel, min(size) * .45)
    if b > .0009: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, affect="EDGES", profile=.5)
    bm.normal_update()
    with bei(pos[0], pos[2], rot, pos[1], kipp):
        _rein(bm, mat, uvmode="maser", smooth=lambda f: b > .0009 and max(abs(c) for c in f.normal) < .999)
        if col: kollision(0, 0, size[0], size[2])

def zyl(pos, r, h, mat, r2=None, seg=24, rot=0, kipp=0, kappe=True, bevel=0, tile=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=kappe, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(-math.pi / 2, 3, "X"))
    if bevel: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and any(len(f.verts) > 4 for f in e.link_faces)], offset=bevel, segments=2, affect="EDGES")
    bm.normal_update()
    with bei(pos[0], pos[2], rot, pos[1], kipp): _rein(bm, mat, smooth=lambda f: len(f.verts) <= 4)

def kugel(pos, r, mat, sy=1, sx=1, sz=1, seg=20, halb=False):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2 + 2, radius=r)
    if halb: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
    bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(-math.pi / 2, 3, "X"))
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    bm.normal_update()
    with bei(pos[0], pos[2], 0, pos[1]): _rein(bm, mat, smooth=True)

def dreh(pos, profil, mat, seg=28):
    """Drehkörper: Profil [(radius, höhe), …] von unten nach oben."""
    bm = bmesh.new(); rings = []
    for r, y in profil: rings.append([bm.verts.new((max(r, .0004) * math.cos(2 * math.pi * i / seg), y, max(r, .0004) * math.sin(2 * math.pi * i / seg))) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((a[i], b[i], b[(i + 1) % seg], a[(i + 1) % seg]))
    bm.normal_update()
    with bei(pos[0], pos[2], 0, pos[1]): _rein(bm, mat, smooth=True)

def rohr(punkte, r, mat, seg=8):
    """Rohr durch Punkte (Stuhlgestelle, Kabel, Griffe)."""
    P = [Vector(p) for p in punkte]; bm = bmesh.new(); rings = []; a = None
    for i, p in enumerate(P):
        t = ((P[min(i + 1, len(P) - 1)] - p).normalized() + (p - P[max(i - 1, 0)]).normalized()); t = t.normalized() if t.length > 1e-6 else Vector((0, 1, 0))
        # Querachse vom vorigen Punkt mitführen, sonst verdreht sich das Rohr am Knick und schnürt sich ein
        q = a - t * a.dot(t) if a else Vector((0, 0, 0))
        a = q.normalized() if q.length > 1e-3 else t.cross(Vector((0, 1, 0)) if abs(t.y) < .95 else Vector((1, 0, 0))).normalized(); b = t.cross(a)
        rings.append([bm.verts.new(p + (a * math.cos(2 * math.pi * k / seg) + b * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)])
    for x, y in zip(rings, rings[1:]):
        for k in range(seg): bm.faces.new((x[k], x[(k + 1) % seg], y[(k + 1) % seg], y[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    _rein(bm, mat, smooth=lambda f: len(f.verts) == 4)

def bogen(p0, p1, hang, n=10):
    a, b = Vector(p0), Vector(p1)
    return [tuple(a.lerp(b, i / n) - Vector((0, hang * 4 * (i / n) * (1 - i / n), 0))) for i in range(n + 1)]

def flaeche(pos, w, h, mat, rot=0, kipp=0, uv=(0, 0, 1, 1), beidseitig=False):
    """Bildfläche, Blickrichtung +z (bei rot 0), aufrecht. kipp -90 legt sie auf den Boden."""
    for k in (0, 180) if beidseitig else (0,):
        bm = bmesh.new(); L = bm.loops.layers.uv.new("UVMap")
        vs = [bm.verts.new(c) for c in ((-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0))]
        f = bm.faces.new(vs)
        for l, c in zip(f.loops, ((uv[0], uv[1]), (uv[2], uv[1]), (uv[2], uv[3]), (uv[0], uv[3]))): l[L].uv = c
        bm.normal_update()
        with bei(pos[0], pos[2], rot, pos[1], kipp):
            with bei(rot=k): _rein(bm, mat, keep_uv=mat.startswith("bild:"))

def kissen(pos, size, mat, rot=0, kipp=0, rund=.5, hart=2):
    """Weicher Körper: unterteilter Quader, aufgeblasen."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=7, use_grid_fill=True)
    for v in bm.verts:
        c = v.co * 2; e = 2 + hart * 2; l = (abs(c.x) ** e + abs(c.y) ** e + abs(c.z) ** e) ** (1 / e); s = c / max(l, 1e-6) * max(abs(c.x), abs(c.y), abs(c.z))
        c = c.lerp(s, rund + .4); v.co = Vector((c.x * size[0] / 2, c.y * size[1] / 2, c.z * size[2] / 2))
    bm.normal_update()
    with bei(pos[0], pos[2], rot, pos[1], kipp): _rein(bm, mat, smooth=True)

def kollision(x, z, w, d, h=1.0, y=0, name=None):
    COL.append((name or (_g[-1] if _g[-1].startswith("teil_") else ""), _m[-1].copy(), (x, y + h / 2, z), (w, h, d)))

def sicht(pos, size): EMPTY.append(("sicht", _m[-1].copy(), pos, size))  # unsichtbare Wand, der die Kamera ausweicht


# ---------- Architektur ----------
def _wandstuecke(l, h, oeff):
    """Wandfläche ohne Öffnungen: [(mitte, breite, y0, y1)] mit oeff = [(mitte, breite, y0, y1)] entlang der Wand."""
    out = []; xs = sorted({-l / 2, l / 2, *[o[0] - o[1] / 2 for o in oeff], *[o[0] + o[1] / 2 for o in oeff]})
    for a, b in zip(xs, xs[1:]):
        c = (a + b) / 2; hit = [o for o in oeff if abs(c - o[0]) < o[1] / 2]
        ys = [(0, h)] if not hit else [(0, hit[0][2]), (hit[0][3], h)]
        out += [(c, b - a, y0, y1) for y0, y1 in ys if y1 - y0 > .01 and b - a > .001]
    return out

def wand(x0, z0, x1, z1, mat="putz", h=3.4, oeff=(), sockel="lack_weiss", stuck=True, taefel=0, dicke=.24, koll=True):
    """Wand von (x0,z0) nach (x1,z1); Innenseite links der Laufrichtung gesehen von oben gegen den Uhrzeigersinn.
    oeff: [(abstand vom Anfang, breite, y0, y1)] für Fenster und Türen."""
    l = math.hypot(x1 - x0, z1 - z0); rot = -math.degrees(math.atan2(z1 - z0, x1 - x0)); O = [(a - l / 2, b, c, d) for a, b, c, d in oeff]
    with bei((x0 + x1) / 2, (z0 + z1) / 2, rot):
        for c, b, y0, y1 in _wandstuecke(l, h, O):
            bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((c - b / 2, y0, 0), (c + b / 2, y0, 0), (c + b / 2, y1, 0), (c - b / 2, y1, 0))]; bm.faces.new(vs); bm.normal_update(); _rein(bm, mat)
            box((c, (y0 + y1) / 2, -dicke / 2 - .01), (b + .02, y1 - y0, dicke), "putz_dunkel", 0)
            if y0 == 0 and sockel and not taefel: box((c, .06, .011), (b, .12, .022), sockel, .006)
            if taefel and y0 < taefel:
                t1 = min(taefel, y1); n = max(1, round(b / .62)); [box((c - b / 2 + (i + .5) * b / n, (y0 + t1) / 2, .008), (b / n, t1 - y0, .016), "taefelung", 0) for i in range(n)]
                if y0 == 0: box((c, .08, .03), (b, .16, .05), "taefelung", .01)
                if t1 == taefel: box((c, taefel, .035), (b, .06, .07), "taefelung", .012)
                for i in range(n):
                    u = c - b / 2 + (i + .5) * b / n; w2 = b / n - .13
                    for a0, a1 in ((max(y0, .16) + .07, min(t1, 1.0) - .05), (max(y0, 1.0) + .05, t1 - .09)):
                        if a1 - a0 > .15 and w2 > .08:
                            hh = a1 - a0; m = (a0 + a1) / 2
                            for sx in (-1, 1): box((u + sx * w2 / 2, m, .024), (.022, hh, .024), "taefelung", .008)
                            for y in (a0, a1): box((u, y, .024), (w2, .022, .024), "taefelung", .008)
        if stuck:
            for i, (dy, dz) in enumerate(((.02, .16), (.06, .11), (.11, .06), (.16, .03))): box((0, h - dy, dz / 2), (l, .045, dz), "stuck", .012)
        if koll:
            for c, b, y0, y1 in _wandstuecke(l, h, O):
                if y0 < .5: kollision(c, -dicke / 2, b, dicke)
        sicht((0, h / 2, -dicke / 2), (l, h, dicke))

def raum(x0, z0, x1, z1, h=3.4, boden="linoleum", mat="putz", oeff=None, decke="decke", rosette=True, **k):
    """Rechteckiger Raum. oeff: {"N"|"S"|"W"|"O": [(koordinate, breite, y0, y1)]} in Raumkoordinaten (x bei N/S, z bei W/O)."""
    o = oeff or {}; f = lambda s, fn: [(fn(a), b, c, d) for a, b, c, d in o.get(s, [])]
    wand(x0, z0, x1, z0, mat, h, f("N", lambda a: a - x0), **k); wand(x1, z1, x0, z1, mat, h, f("S", lambda a: x1 - a), **k)
    wand(x0, z1, x0, z0, mat, h, f("W", lambda a: z1 - a), **k); wand(x1, z0, x1, z1, mat, h, f("O", lambda a: a - z0), **k)
    platte(x0 - .3, z0 - .3, x1 + .3, z1 + .3, 0, boden)
    if decke:
        platte(x0 - .3, z0 - .3, x1 + .3, z1 + .3, h, decke, unten=True)
        if rosette:
            with bei((x0 + x1) / 2, (z0 + z1) / 2, 0, h): dreh((0, -.07, 0), [(.0, .0), (.10, .0), (.13, .02), (.26, .025), (.30, .045), (.42, .05), (.46, .07)], "stuck", 40)

def platte(x0, z0, x1, z1, y, mat, unten=False, n=1):
    bm = bmesh.new()
    for i in range(n):
        for j in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; c, d = z0 + (z1 - z0) * j / n, z0 + (z1 - z0) * (j + 1) / n
            q = [(a, y, d), (b, y, d), (b, y, c), (a, y, c)]; bm.faces.new([bm.verts.new(p) for p in (q[::-1] if unten else q)])
    bm.normal_update(); _rein(bm, mat)

def tuer(x, z, rot, offen=0, w=.95, h=2.12, mat="lack_weiss", dunkel=True, licht=None, glas=False, blatt=True):
    """Tür in einer Wandöffnung; Blick aus dem Raum in +z der eigenen Achse. offen in Grad (in den Nebenraum)."""
    with bei(x, z, rot):
        for s in (-1, 1): box((s * (w / 2 + .05), h / 2 + .03, .02), (.12, h + .06, .07), mat, .012)
        box((0, h + .08, .02), (w + .26, .14, .08), mat, .012); box((0, h + .17, .035), (w + .32, .035, .12), mat, .012)
        for s in (-1, 1): box((s * (w / 2 + .005), h / 2, -.12), (.03, h, .24), mat, .004)
        box((0, h + .005, -.12), (w, .03, .24), mat, .004); box((0, .006, -.10), (w, .012, .22), "holz_dunkel", .004)
        if dunkel: box((0, h / 2, -1.25), (w + 1.2, h + .6, .02), licht or "schwarz", 0)
        if dunkel and not licht:
            for s in (-1, 1): box((s * (w / 2 + .25), h / 2, -.74), (.02, h + .3, 1.0), "schwarz", 0)
        if blatt:
            with bei(-w / 2 + .01, -.05, offen):
                with bei(w / 2 - .01, 0):
                    box((0, h / 2, 0), (w - .02, h - .015, .042), mat, .004)
                    for y0, y1 in ((.18, .86), (1.02, h - .16)):
                        if glas and y0 > 1: box((0, (y0 + y1) / 2, .003), (w * .66, y1 - y0, .046), "glas_dunkel", .002)
                        for sx in (-1, 1): box((sx * w * .33, (y0 + y1) / 2, .023), (.028, y1 - y0, .02), mat, .008)
                        for y in (y0, y1): box((0, y, .023), (w * .66 + .028, .028, .02), mat, .008)
                    for sz in (1, -1):
                        box((w / 2 - .075, 1.05, sz * .026), (.042, .22, .008), "messing", .003); zyl((w / 2 - .075, 1.09, sz * .045), .009, .04, "messing", kipp=90, seg=10)
                        rohr([(w / 2 - .075, 1.09, sz * .065), (w / 2 - .13, 1.092, sz * .067), (w / 2 - .20, 1.085, sz * .062)], .0095, "messing")

def fenster(x, z, rot, w, y0, y1, bild=None, fluegel=2, bank=True, jalousie=None, vorhang=None, mat="lack_weiss"):
    """Fenster in einer Wandöffnung. bild: Material dahinter. jalousie: Anteil herabgelassen 0..1."""
    h = y1 - y0
    with bei(x, z, rot, y0):
        for s in (-1, 1): box((s * (w / 2 - .02), h / 2, -.1), (.05, h, .2), mat, .006); box((s * (w / 2 + .05), h / 2, .015), (.10, h + .1, .05), mat, .01)
        box((0, h - .02, -.1), (w, .05, .2), mat, .006); box((0, .02, -.1), (w, .05, .2), mat, .006); box((0, h + .06, .02), (w + .24, .12, .06), mat, .01)
        fw = (w - .06) / fluegel
        for i in range(fluegel):
            c = -w / 2 + .03 + fw * (i + .5)
            for s in (-1, 1): box((c + s * (fw / 2 - .025), h / 2, -.14), (.05, h - .06, .045), mat, .008)
            for y in (.055, h * .72, h - .055): box((c, y, -.14), (fw, .05 if y != h * .72 else .035, .045), mat, .008)
        with gruppe("scheibe"): flaeche((0, h / 2, -.145), w - .05, h - .05, "glas_dunkel" if not bild else bild)
        if bank: box((0, -.02, .09), (w + .2, .035, .24), "lack_weiss" if mat == "lack_weiss" else mat, .008)
        if jalousie is not None:
            n = int(h * jalousie / .05)
            box((0, h - .03, .02), (w - .06, .045, .05), "kunststoff_hell", .005)
            for i in range(n): box((0, h - .08 - i * .05, .02), (w - .08, .0025, .046), "kunststoff_hell", 0, kipp=6)
            for s in (-.36, .36): rohr([(s * w, h - .04, .02), (s * w, h - .08 - n * .05, .02)], .0018, "kunststoff_hell", 5)
        if vorhang:
            for s in (-1, 1): stoffbahn(s * (w / 2 + .12), .1, .42, -y0 + .04, h + .22, vorhang)
            rohr([(-w / 2 - .5, h + .25, .1), (w / 2 + .5, h + .25, .1)], .014, "messing")

def stoffbahn(x, z, w, y0, y1, mat, wellen=5, tiefe=.035):
    bm = bmesh.new(); n = wellen * 8; m = 8; V = []
    for j in range(m + 1):
        V.append([bm.verts.new((x - w / 2 + w * i / n, y0 + (y1 - y0) * j / m, z + math.sin(i / n * wellen * 2 * math.pi) * tiefe * (1.15 - .4 * j / m) + math.sin(j * 1.3 + i * .2) * .004)) for i in range(n + 1)])
    for j in range(m):
        for i in range(n): bm.faces.new((V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]))
    bm.normal_update(); _rein(bm, mat, smooth=True)

def heizung(x, z, rot, w=1.1, h=.6, y=.12):
    with bei(x, z, rot):
        n = int(w / .062)
        for i in range(n):
            u = -w / 2 + (i + .5) * w / n; box((u, y + h / 2, .09), (.045, h, .12), "lack_weiss", .02, seg=3)
        for yy in (y + .06, y + h - .06): rohr([(-w / 2 - .02, yy, .09), (w / 2 + .02, yy, .09)], .017, "lack_weiss")
        rohr([(w / 2, y + .06, .09), (w / 2 + .06, y + .06, .09), (w / 2 + .06, 0, .09)], .011, "lack_weiss")
        kollision(0, .09, w, .16)


# ---------- Möbel und Dinge ----------
def schreibtisch(x, z, rot, w=1.8, d=.9, h=.76, mat="holz_mittel", front=True, griff="messing"):
    with bei(x, z, rot):
        box((0, h - .02, 0), (w, .04, d), mat, .008); box((0, h - .055, 0), (w - .08, .03, d - .08), mat, .004)
        for s in (-1, 1):
            c = s * (w / 2 - .25); box((c, h / 2 - .02, 0), (.42, h - .10, d - .12), mat, .006); box((c, .03, 0), (.38, .06, d - .18), "schwarz", 0)
            for i in range(3):
                y = .17 + i * .19; box((c, y, -d / 2 + .055), (.38, .175, .02), mat, .006); rohr([(c - .05, y, -d / 2 + .04), (c - .05, y, -d / 2 + .02), (c + .05, y, -d / 2 + .02), (c + .05, y, -d / 2 + .04)], .005, griff, 6)
        if front: box((0, h / 2 + .06, d / 2 - .10), (w - .9, h - .30, .02), mat, .004)
        for s in (-1, 1): kollision(s * (w / 2 - .25), 0, .44, d - .1)
        if front: kollision(0, d / 2 - .1, w - .8, .1)

def wartestuhl(x, z, rot, mat="stoff_blau", y=0, koll=True):
    with bei(x, z, rot, y):
        for s in (-1, 1):
            rohr([(s * .205, 0, .20), (s * .195, .435, .17), (s * .195, .445, -.19), (s * .195, .86, -.275)], .011, "chrom"); rohr([(s * .195, .445, -.12), (s * .205, 0, -.24)], .011, "chrom")
        for z in (.15, -.14): rohr([(-.195, .437, z), (.195, .437, z)], .011, "chrom")  # Querstreben unter dem Sitz
        kissen((0, .46, .01), (.45, .06, .44), mat, rund=.55); kissen((0, .72, -.235), (.43, .30, .045), mat, kipp=-12, rund=.55)
        if koll: kollision(0, 0, .48, .5)

def buerostuhl(x, z, rot, mat="leder_schwarz", hoch=True):
    with bei(x, z, rot):
        for i in range(5):
            a = i * 2 * math.pi / 5; rohr([(0, .10, 0), (.30 * math.cos(a), .065, .30 * math.sin(a))], .018, "stahl_dunkel"); zyl((.30 * math.cos(a), .03, .30 * math.sin(a)), .03, .045, "kunststoff_dunkel", kipp=90, rot=math.degrees(-a), seg=14)
        zyl((0, .27, 0), .026, .34, "chrom"); kissen((0, .48, 0), (.52, .11, .50), mat); H = .78 if hoch else .5
        kissen((0, .56 + H / 2, -.24), (.50, H, .11), mat, kipp=-9)
        rohr([(0, .45, -.12), (0, .45, -.30), (0, .80, -.29)], .02, "stahl_dunkel")  # hält die Lehne am Sitz
        for s in (-1, 1): rohr([(s * .25, .46, .05), (s * .31, .56, .05), (s * .31, .68, .0)], .013, "stahl_dunkel"); kissen((s * .31, .70, .0), (.07, .04, .28), mat)
        kollision(0, 0, .5, .5)

def liege(x, z, rot, l=1.9, w=.68):
    with bei(x, z, rot):
        kissen((0, .66, -.18), (w, .10, l - .4), "leder_schwarz", rund=.35, hart=5); kissen((0, .75, l / 2 - .22), (w, .10, .52), "leder_schwarz", kipp=22, rund=.35, hart=5)
        box((0, .585, 0), (w - .06, .05, l - .06), "stahl", .01); box((0, .725, -.2), (w * .86, .012, l - .5), "papier", .004)
        for sx in (-1, 1):
            for sz in (-1, 1): rohr([(sx * (w / 2 - .06), .57, sz * (l / 2 - .14)), (sx * (w / 2 - .06), .02, sz * (l / 2 - .14))], .019, "chrom")
        for sx in (-1, 1): rohr([(sx * (w / 2 - .06), .20, -(l / 2 - .14)), (sx * (w / 2 - .06), .20, l / 2 - .14)], .012, "chrom")
        zyl((0, .66, -l / 2 + .02), .065, w - .16, "papier", kipp=0, rot=0, seg=18) if False else rohr([(-w / 2 + .08, .70, -l / 2 - .02), (w / 2 - .08, .70, -l / 2 - .02)], .06, "papier", 16)
        kollision(0, 0, w, l); sicht((0, .4, 0), (w, .8, l))

def monitor(x, z, rot, y=.76, w=.52, an=True, bild=None):
    with bei(x, z, rot, y):
        box((0, .008, -.02), (.22, .016, .17), "kunststoff_dunkel", .005); box((0, .12, -.05), (.05, .22, .03), "kunststoff_dunkel", .006); box((0, .31, -.02), (w, w * .60, .035), "kunststoff_dunkel", .006)
        flaeche((0, .312, -.0015), w - .03, w * .60 - .035, bild or ("bildschirm" if an else "glas_dunkel"))

def tastatur(x, z, rot, y=.76):
    with bei(x, z, rot, y):
        box((0, .009, 0), (.42, .016, .14), "kunststoff_dunkel", .004)
        for r in range(5):
            for c in range(14): box((-.185 + c * .0285, .021, -.05 + r * .025), (.023, .009, .02), "kunststoff_grau", .0025, seg=1)
        kissen((.29, .017, .02), (.062, .034, .10), "kunststoff_dunkel")

def schreibtischlampe(x, z, rot, y=.76, mat="stahl_dunkel", an=True):
    with bei(x, z, rot, y):
        dreh((0, 0, 0), [(.0, 0), (.095, 0), (.095, .012), (.02, .03), (.0, .03)], mat); rohr([(0, .02, 0), (0, .24, -.12), (0, .44, .06)], .007, mat)
        with bei(0, .10, 0, .42, 28):
            dreh((0, -.06, 0), [(.098, 0), (.092, .03), (.06, .09), (.03, .125), (0, .13)], mat); dreh((0, -.06, 0), [(.0, .124), (.028, .12), (.057, .088), (.089, .028), (.096, 0)], "stuck")
            kugel((0, -.02, 0), .03, "leucht_warm" if an else "keramik")

def bankerlampe(x, z, rot, y=.76, an=True):
    with bei(x, z, rot, y):
        dreh((0, 0, 0), [(0, 0), (.085, 0), (.085, .012), (.05, .025), (.014, .035), (.011, .16), (.018, .18), (.010, .2), (.010, .3), (0, .3)], "messing")
        rohr([(-.11, .30, 0), (.11, .30, 0)], .006, "messing")
        with bei(y=.27):
            bm = bmesh.new(); V = []
            for i in range(9):
                a = math.pi * (.06 + .88 * i / 8); V.append([bm.verts.new((u, math.sin(a) * .085, math.cos(a) * .10)) for u in (-.15, -.147, .147, .15)])
            for a, b in zip(V, V[1:]):
                for k in range(3): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
            bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); _rein(bm, "gruenglas" if an else "glas_dunkel", smooth=True)
        if an: rohr([(-.09, .30, 0), (.09, .30, 0)], .016, "leucht_warm")

def stehlampe(x, z, h=1.55, fransen=True, an=True, schirm=True):
    with bei(x, z):
        dreh((0, 0, 0), [(0, 0), (.15, 0), (.15, .02), (.06, .05), (.018, .08), (.014, h * .45), (.028, h * .47), (.014, h * .5), (.013, h - .2), (0, h - .2)], "holz_dunkel")
        if schirm:
            with bei(y=h - .28):
                dreh((0, 0, 0), [(.235, 0), (.225, .06), (.17, .22), (.12, .30)], "schirm_warm" if an else "stoff_beige", 40)
                for yy, r in ((0, .237), (.30, .122)): rohr([(r * math.cos(a * math.pi / 16), yy, r * math.sin(a * math.pi / 16)) for a in range(33)], .006, "stoff_beige", 5)
                if fransen:
                    for i in range(72): a = i * math.pi / 36; box((.236 * math.cos(a), -.045, .236 * math.sin(a)), (.005, .085, .003), "stoff_beige", 0, rot=-math.degrees(a) + 90)
        kugel((0, h - .16, 0), .035, "leucht_warm" if an else "keramik"); kollision(0, 0, .26, .26)

def buecherreihe(l, h=.24, d=.17, dicht=1, stehend=True):
    """Bücher entlang der x-Achse, Rücken nach +z, von -l/2 bis l/2, unten auf y=0."""
    u = -l / 2; F = ["leder", "stoff_rot", "stoff_gruen", "stoff_blau", "leder_schwarz", "stoff_beige", "papier", "stoff_grau"]
    while u < l / 2 - .02:
        if rng.random() > dicht: u += rng.uniform(.05, .16); continue
        b = min(rng.uniform(.018, .055), l / 2 - u); hh = h * rng.uniform(.72, 1); dd = d * rng.uniform(.8, 1); box((u + b / 2, hh / 2, dd / 2 - d / 2), (b - .0015, hh, dd), rng.choice(F), .003, seg=1, kipp=0); u += b

def ordnerreihe(l, mat=None, n=None):
    u = -l / 2 + .04
    while u < l / 2 - .03: box((u, .16, 0), (.074, .32, .28), mat or rng.choice(["kunststoff_grau", "kunststoff_dunkel", "stoff_blau", "kunststoff_grau"]), .003, seg=1); flaeche((u, .20, .1415), .05, .14, "papier"); zyl((u, .07, .142), .013, .004, "chrom", kipp=90, seg=12); u += .08

def regal(x, z, rot, w=3.0, h=2.2, d=.42, boeden=6, mat="holz_dunkel", fuellen=None, koll=True, rueck=True):
    """fuellen(i, breite): stellt etwas auf Boden i, lokale Koordinaten, Front +z."""
    with bei(x, z, rot):
        felder = max(1, round(w / 1.0))
        for i in range(felder + 1): box((-w / 2 + w * i / felder, h / 2, 0), (.032, h, d), mat, .004)
        for j in range(boeden + 1):
            y = .06 + (h - .09) * j / boeden; box((0, y, 0), (w, .028, d), mat, .004)
            if fuellen and j < boeden:
                for i in range(felder):
                    with bei(-w / 2 + w * (i + .5) / felder, 0, 0, y + .015): fuellen(j, w / felder - .06, (h - .09) / boeden - .03)
        if rueck: box((0, h / 2, -d / 2 + .008), (w, h, .012), mat, 0)
        if mat != "stahl": box((0, h + .02, .01), (w + .05, .05, d + .05), mat, .012)
        if koll: kollision(0, 0, w, d)
        if h > 1.2: sicht((0, h / 2, 0), (w, h, d))

def karteikasten(w=.42, h=.20, d=.34, mat="holz_mittel"):
    box((0, h / 2, 0), (w, h, d), mat, .005); box((0, h / 2, d / 2 + .004), (w - .03, h - .03, .012), mat, .004)
    box((0, h * .62, d / 2 + .012), (.12, .045, .004), "messing", .002); box((0, h * .62, d / 2 + .0145), (.10, .03, .002), "papier", 0); rohr([(-.035, h * .30, d / 2 + .01), (-.03, h * .27, d / 2 + .03), (.03, h * .27, d / 2 + .03), (.035, h * .30, d / 2 + .01)], .004, "messing", 6)

def bild_wand(x, y, z, rot, w, h, bild, rahmen="holz_dunkel", passe=True):
    with bei(x, z, rot, y):
        for s in (-1, 1): box((s * (w / 2 + .014), 0, .012), (.03, h + .058, .026), rahmen, .006); box((0, s * (h / 2 + .014), .012), (w + .058, .03, .026), rahmen, .006)
        if passe: box((0, 0, .004), (w, h, .004), "papier", 0); flaeche((0, 0, .0075), w - .07, h - .07, bild)
        else: flaeche((0, 0, .0075), w, h, bild)

def papierstapel(x, y, z, n=6, w=.21, d=.297, rot=0):
    with bei(x, z, rot, y):
        for i in range(n): box((rng.uniform(-.006, .006), .0015 + i * .003, rng.uniform(-.006, .006)), (w, .0026, d), "papier", 0, rot=rng.uniform(-5, 5))

def tasse(x, y, z, mat="keramik", unter=False, rot=0):
    with bei(x, z, rot, y):
        if unter: dreh((0, 0, 0), [(0, .003), (.04, .003), (.075, .014), (.075, .017), (.03, .007), (0, .007)], mat)
        dreh((0, .006 if unter else 0, 0), [(0, 0), (.03, 0), (.038, .03), (.04, .085), (.037, .085), (.034, .02), (0, .01)], mat); rohr([(.038, .07, 0), (.062, .065, 0), (.062, .03, 0), (.036, .022, 0)], .005, mat, 6); zyl((0, .07, 0), .036, .002, "holz_dunkel", seg=18)

def glas(x, y, z, voll=0, wein=True):
    with bei(x, z, 0, y), gruppe(_g[-1] if _g[-1].startswith("teil_") else "glas"):
        dreh((0, 0, 0), [(0, 0), (.036, 0), (.034, .004), (.005, .008), (.004, .085), (.012, .095), (.036, .125), (.040, .16), (.034, .20)] if wein else [(0, 0), (.032, 0), (.036, .11)], "glas")
        if voll: dreh((0, .095, 0), [(.008, .002), (.034, .03), (.0385, .03 + .065 * voll), (0, .03 + .065 * voll)], "messing")

def papierkorb(x, z, r=.15, h=.34, mat="stahl_dunkel"):
    with bei(x, z):
        dreh((0, 0, 0), [(0, .004), (r * .8, .004), (r, h), (r - .008, h), (r * .8 - .008, .012), (0, .012)], mat)
        for i in range(6): kugel((rng.uniform(-.06, .06), h * .75 + rng.uniform(-.04, .05), rng.uniform(-.06, .06)), rng.uniform(.035, .05), "papier", sy=.8, seg=7)
        kollision(0, 0, r * 2, r * 2)

def schirmstaender(x, z):
    with bei(x, z):
        dreh((0, 0, 0), [(0, .0), (.125, .0), (.13, .015), (.13, .56), (.137, .57), (.124, .57), (.12, .03), (0, .03)], "stahl_dunkel"); zyl((0, .35, 0), .133, .018, "messing"); kollision(0, 0, .26, .26)

def stockschirm(x, z, y=0, kipp=6, rot=0, l=.95):
    with bei(x, z, rot, y, kipp):
        dreh((0, 0, 0), [(.003, 0), (.006, .06), (.012, .08), (.034, .30), (.030, .62), (.016, .70), (.009, .71), (.009, l - .1)], "schwarz", 16); rohr([(0, l - .12, 0), (0, l, 0), (.012, l + .035, 0), (.045, l + .055, 0), (.078, l + .035, 0), (.088, l - .01, 0)], .012, "holz_mittel", 10)

def pflanze(x, z, h=1.1, n=16, topf="keramik"):
    with bei(x, z):
        dreh((0, 0, 0), [(0, 0), (.13, 0), (.17, .30), (.18, .32), (.155, .32), (.14, .27), (0, .27)], topf)
        for i in range(n):
            a = i * 2.4; l = h * rng.uniform(.5, .95); k = rng.uniform(.2, .5); bm = bmesh.new(); V = []
            for j in range(7):
                t = j / 6; w = .055 * math.sin(math.pi * (t * .85 + .12)); r = k * l * t * t; y = .27 + l * t * (1 - .28 * t); c, s = math.cos(a), math.sin(a); V.append((bm.verts.new((r * c - w * s, y, r * s + w * c)), bm.verts.new((r * c, y - .012, r * s)), bm.verts.new((r * c + w * s, y, r * s - w * c))))
            for p, q in zip(V, V[1:]): bm.faces.new((p[0], p[1], q[1], q[0])); bm.faces.new((p[1], p[2], q[2], q[1]))
            for f in bm.faces[:]:
                pass
            bm.normal_update(); _rein(bm, "laub", smooth=True)
        kollision(0, 0, .34, .34)

def deckenleuchte(x, z, y, w=1.2, d=.30, an=True, kalt=True):
    with bei(x, z, 0, y):
        box((0, -.045, 0), (w, .07, d), "lack_weiss", .008); flaeche((0, -.082, 0), w - .04, d - .04, ("leucht_kalt" if kalt else "leucht_weiss") if an else "kunststoff_hell", kipp=90)

def pendelleuchte(x, z, y, laenge=1.0, r=.2, an=True):
    with bei(x, z, 0, y):
        rohr([(0, 0, 0), (0, -laenge, 0)], .004, "schwarz", 6); dreh((0, -laenge - .16, 0), [(r, 0), (r * .92, .04), (r * .45, .12), (.03, .16), (0, .165)], "stahl_dunkel"); kugel((0, -laenge - .11, 0), .04, "leucht_warm" if an else "keramik")

def tasche(x, z, rot, offen=True, y=0):
    with bei(x, z, rot, y):
        kissen((0, .14, 0), (.44, .27, .21), "leder", rund=.35, hart=4); box((0, .012, 0), (.42, .02, .20), "leder_schwarz", .008)
        for s in (-1, 1): box((0, .285, s * (.05 if offen else .012)), (.40, .035, .018), "leder", .006); rohr([(-.10, .29, s * .05), (-.09, .37, s * .055), (.09, .37, s * .055), (.10, .29, s * .05)], .009, "leder")
        box((0, .22, .108), (.05, .06, .012), "messing", .004)
        for sx in (-1, 1): box((sx * .13, .19, .106), (.028, .17, .008), "leder_schwarz", .003)
        kollision(0, 0, .46, .24)

def sessel(x, z, rot, mat="stoff_gruen"):
    with bei(x, z, rot):
        kissen((0, .30, .02), (.62, .22, .62), mat, hart=4); kissen((0, .44, .05), (.54, .14, .56), mat); kissen((0, .78, -.28), (.64, .86, .18), mat, kipp=-9)
        for s in (-1, 1): kissen((s * .36, .42, .02), (.15, .46, .66), mat, hart=3); kissen((s * .31, .98, -.18), (.12, .42, .24), mat, kipp=-9); zyl((s * .26, .12, .24), .022, .24, "holz_dunkel", r2=.034); zyl((s * .26, .12, -.20), .022, .24, "holz_dunkel", r2=.034)  # Füße reichen bis ins Polster

def bett(x, z, rot, l=2.0, w=1.0, mat="holz_mittel", decke="stoff_weiss", pflege=False):
    with bei(x, z, rot):
        for s, h in ((-1, 1.0), (1, .62)): box((0, h / 2 + .05, s * (l / 2)), (w + .06, h - .1 if s > 0 else h - .1, .05), mat, .014)
        for sx in (-1, 1): box((sx * (w / 2 + .01), .32, 0), (.035, .18, l - .04), mat, .01); [box((sx * (w / 2 - .01), .12, sz * (l / 2)), (.06, .24, .06), mat, .01) for sz in (-1, 1)]
        kissen((0, .43, 0), (w - .04, .20, l - .08), "stoff_weiss", rund=.2, hart=8); kissen((0, .57, -l / 2 + .30), (w * .74, .15, .44), "stoff_weiss", kipp=-10, hart=1); kissen((0, .54, .26), (w + .05, .15, l - .62), decke, rund=.3, hart=5)
        if pflege:
            for sx in (-1, 1): rohr([(sx * (w / 2 + .05), .5, -.6), (sx * (w / 2 + .05), .78, -.55), (sx * (w / 2 + .05), .78, .3), (sx * (w / 2 + .05), .5, .35)], .014, "chrom")
        kollision(0, 0, w + .06, l + .06); sicht((0, .32, 0), (w, .64, l))

def kuechenstuhl(x, z, rot, mat="holz_mittel", koll=True):
    with bei(x, z, rot):
        for sx in (-1, 1): rohr([(sx * .19, 0, .19), (sx * .175, .455, .175)], .017, mat); rohr([(sx * .19, 0, -.20), (sx * .175, .45, -.18), (sx * .17, .88, -.25)], .017, mat)
        kissen((0, .455, 0), (.42, .035, .42), mat, hart=5, rund=.3)
        for y in (.58, .70, .84): box((0, y, -.195 - (y - .45) * .13), (.33, .05, .016), mat, .006)
        if koll: kollision(0, 0, .42, .42)

def tisch(x, z, w, d, h=.74, mat="holz_mittel", rot=0, koll=True):
    with bei(x, z, rot):
        box((0, h - .015, 0), (w, .03, d), mat, .008); box((0, h - .075, 0), (w - .14, .09, d - .14), mat, .004)
        for sx in (-1, 1):
            for sz in (-1, 1): box((sx * (w / 2 - .07), h / 2 - .02, sz * (d / 2 - .07)), (.055, h - .04, .055), mat, .008)
        if koll:
            for sx in (-1, 1):
                for sz in (-1, 1): kollision(sx * (w / 2 - .07), sz * (d / 2 - .07), .08, .08)

def karton(x, z, rot=0, w=.5, h=.4, d=.38, y=0, offen=False):
    with bei(x, z, rot, y):
        box((0, h / 2, 0), (w, h, d), "pappe", .006); box((0, h + .001, 0), (.05, .002, d + .002), "papier", 0); flaeche((0, h * .55, d / 2 + .002), w * .62, h * .34, "bild:aufkleber_raeumung")
        if offen: box((w / 2 + .09, h + .02, 0), (.20, .005, d), "pappe", 0, kipp=0)

def pantoffeln(x, z, rot=0, mat="karo"):
    with bei(x, z, rot):
        for s in (-1, 1): kissen((s * .075, .018, 0), (.09, .03, .25), "stoff_grau", hart=1.2); kissen((s * .075, .045, .055), (.095, .065, .14), mat, hart=1)


# ---------- Ausgabe ----------
def objekte():
    """Baut aus den Gruppen Blender-Objekte. Gibt die Objekte mit Lichtkarte zurück."""
    base = []
    col = bpy.context.scene.collection
    for name, g in GR.items():
        me = bpy.data.meshes.new(name)
        bmesh.ops.transform(g.bm, matrix=G2B, verts=g.bm.verts)
        g.bm.to_mesh(me); g.bm.free()
        for m in g.mats: me.materials.append(material(m))
        o = bpy.data.objects.new(name, me); col.objects.link(o)
        if not name.startswith("teil_") and name not in ("glas",): base.append(o)
    for i, (name, M, p, s) in enumerate(COL):
        me = bpy.data.meshes.new("c"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.transform(bm, matrix=G2B @ M @ Matrix.Translation(p) @ Matrix.Diagonal((*s, 1)), verts=bm.verts); bm.to_mesh(me); bm.free()
        col.objects.link(bpy.data.objects.new(f"col_{name + '__' if name else ''}{i}", me))
    for i, (_, M, p, s) in enumerate(EMPTY):
        me = bpy.data.meshes.new("s"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.transform(bm, matrix=G2B @ M @ Matrix.Translation(p) @ Matrix.Diagonal((*s, 1)), verts=bm.verts); bm.to_mesh(me); bm.free()
        col.objects.link(bpy.data.objects.new(f"sicht_{i}", me))
    return base
