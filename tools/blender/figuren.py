"""Personen aus Meshy für den Browser verkleinern.

Liest produktion/figuren3d/<name>_idle.glb (mit Skelett und Bewegung) oder <name>_roh.glb (feste Haltung),
verkleinert die Textur, speichert als WebP und legt assets/models/figuren/<name>.glb ab.

blender -b --factory-startup --python tools/blender/figuren.py -- mila_jacke brandis_sitz [--textur 1024]
"""
import sys
from pathlib import Path
import bpy

ROOT = Path(__file__).resolve().parents[2]
args = sys.argv[sys.argv.index('--') + 1:]
kante = 1024
if '--textur' in args:
    i = args.index('--textur'); kante = int(args[i + 1]); del args[i:i + 2]
ziel = ROOT / 'assets/models/figuren'; ziel.mkdir(parents=True, exist_ok=True)


def schirmkappe(ob):
    """Die Schirme von Dana und Rottmann haben von Meshy ein Loch: von oben abtasten, wo kein Stoff ist, und dort eine Kappe auflegen."""
    import math
    import bmesh
    from mathutils import Vector
    me = ob.data; m = ob.matrix_world.copy(); inv = m.inverted(); punkte = [m @ v.co for v in me.vertices]
    oben = max(p.z for p in punkte); hoch = oben - min(p.z for p in punkte)
    ab = (inv.to_3x3() @ Vector((0, 0, -1))).normalized()
    def dach(x, y):  # Höhe des Stoffs, None im Loch
        ok, ort, _, _ = ob.ray_cast(inv @ Vector((x, y, oben + 1)), ab)
        z = (m @ ort).z if ok else -9
        return z if z > oben - hoch * 0.13 else None
    n = [i * hoch * 0.004 for i in range(-25, 26)]
    loch = [(x, y) for x in n for y in n if dach(x, y) is None and math.hypot(x, y) < hoch * 0.1]
    cx, cy = sum(p[0] for p in loch) / len(loch), sum(p[1] for p in loch) / len(loch)
    r = max(math.hypot(x - cx, y - cy) for x, y in loch) + hoch * 0.03
    print('LOCH', len(loch), round(cx, 3), round(cy, 3), round(r, 3))
    ring = []
    for i in range(16):
        x, y = cx + math.cos(i * math.pi / 8) * r, cy + math.sin(i * math.pi / 8) * r
        ring.append(Vector((x, y, (dach(x, y) or oben - hoch * 0.05) + hoch * 0.002)))
    bm = bmesh.new(); bm.from_mesh(me); uv = bm.loops.layers.uv.active
    stoff = min((v for v in bm.verts if v.link_loops), key=lambda v: ((m @ v.co) - ring[0]).length).link_loops[0][uv].uv.copy()
    rand = [bm.verts.new(inv @ p) for p in ring]
    spitze = bm.verts.new(inv @ (sum(ring, Vector()) / 16 + Vector((0, 0, hoch * 0.008))))
    for i in range(16):
        fl = bm.faces.new((spitze, rand[i], rand[(i + 1) % 16])); fl.smooth = True
        for l in fl.loops: l[uv].uv = stoff
    bm.to_mesh(me); bm.free()


for name in args:
    quelle = next(p for p in (ROOT / f'produktion/figuren3d/{name}_{art}.glb' for art in ('idle', 'roh')) if p.exists())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(quelle))
    for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('Icosphere')]:
        bpy.data.objects.remove(o)  # Hilfsform des Importers für Knochen
    if name in ('dana_trauer', 'rottmann'): schirmkappe(next(o for o in bpy.data.objects if o.type == 'MESH'))
    for bild in bpy.data.images:
        if max(bild.size) > kante:
            f = kante / max(bild.size); bild.scale(round(bild.size[0] * f), round(bild.size[1] * f))
    out = ziel / f'{name}.glb'
    bpy.ops.export_scene.gltf(filepath=str(out), export_format='GLB', export_image_format='WEBP', export_image_quality=86,
                              export_animations=True, export_optimize_animation_size=True, export_yup=True)
    dreiecke = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == 'MESH' for p in o.data.polygons)
    print(f'FERTIG {name}: {dreiecke} Dreiecke, {out.stat().st_size / 1024:.0f} KB, Bewegungen {[a.name for a in bpy.data.actions]}')
