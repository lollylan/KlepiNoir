# Baut Schauplätze, exportiert GLB und backt die Lichtkarten.
#   "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup -P tools/blender/baue.py -- empfang [labor …] [--ohne-licht] [--nur-licht] [--proben 256] [--groesse 2048]
# Licht steht in content/scenes/*.json: "build" (kind point/spot/blinds) sind echte Lampen im Spiel, von ihnen wird nur das
# Streulicht gebacken. "backen": { "lichter": […], "welt": […], "teile": […] } gibt es nur in der Lichtkarte.
# Danach tools/lichtkarten.py laufen lassen (rechnet die Rohdaten in JPG um).
import bpy, sys, os, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Vector
import bausatz as B, schauplaetze as S

A = sys.argv[sys.argv.index("--") + 1:]
val = lambda k, d: type(d)(A[A.index(k) + 1]) if k in A else d
PROBEN, GR = val("--proben", 256), val("--groesse", 2048)
namen = [a for a in A if a in S.SZENEN]
OUT = os.path.join(B.ROOT, "assets", "models", "schauplaetze"); ROH = os.path.join(B.ROOT, "produktion", "licht"); os.makedirs(ROH, exist_ok=True)
hexc = lambda h: [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)]
v = lambda p: Vector((p[0], -p[2], p[1]))


def lampe(it, nr):
    k = it.get("kind"); I = it.get("intensity", 10)
    if k in ("ambient", "hemi"): return None
    if k == "flaeche": L = bpy.data.lights.new(f"L{nr}", "AREA"); L.shape = "RECTANGLE"; L.size, L.size_y = it["size"]; L.energy = I * math.pi * 1.0 * L.size * L.size_y
    elif k == "point": L = bpy.data.lights.new(f"L{nr}", "POINT"); L.energy = I * 4 * math.pi; L.shadow_soft_size = it.get("r", .05)
    else: L = bpy.data.lights.new(f"L{nr}", "SPOT"); L.energy = I * 4 * math.pi * (.5 if k == "blinds" else 1); L.spot_size = math.radians(min(170, it.get("angle", 35) * 2)); L.spot_blend = it.get("soft", .5); L.shadow_soft_size = .05
    L.color = hexc(it.get("color", "#ffd9a0")); o = bpy.data.objects.new(L.name, L); o.location = v(it["pos"])
    if k != "point": o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (v(it.get("target", [it["pos"][0], 0, it["pos"][2]])) - o.location).to_track_quat("-Z", "Y")
    bpy.context.scene.collection.objects.link(o); return o


def baue(name):
    t = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); B.reset(); S.SZENEN[name](); B.objekte(); sc = bpy.context.scene
    raum = bpy.data.objects["raum"]; bpy.context.view_layer.objects.active = raum
    for o in bpy.data.objects: o.select_set(o == raum)
    uv = raum.data.uv_layers.new(name="UVLicht"); raum.data.uv_layers.active = uv
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0009, area_weight=0, correct_aspect=False, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode="OBJECT"); raum.data.uv_layers["UVMap"].active_render = True
    tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p in o.data.polygons)
    if "--nur-licht" not in A:
        os.makedirs(OUT, exist_ok=True); raum.data.uv_layers.active = raum.data.uv_layers["UVMap"]
        bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + ".glb"), export_format="GLB", export_image_format="JPEG", export_jpeg_quality=82, export_yup=True, export_apply=True, export_animations=False, export_lights=False, export_cameras=False)
    print(f"BAU {name}: {tris} Dreiecke, {os.path.getsize(os.path.join(OUT, name + '.glb')) / 1e6:.1f} MB, {time.time() - t:.0f} s", flush=True)
    if "--ohne-licht" not in A:
        for var in varianten(name): backe(name, var, raum, sc)


def varianten(name):
    d = os.path.join(B.ROOT, "content", "scenes")
    return [f[:-5] for f in sorted(os.listdir(d)) if json.load(open(os.path.join(d, f), encoding="utf8")).get("model", "").endswith(f"/{name}.glb")]


def backe(name, var, raum, sc):
    t = time.time(); J = json.load(open(os.path.join(B.ROOT, "content", "scenes", var + ".json"), encoding="utf8")); bk = J.get("backen", {})
    sc.render.engine = "CYCLES"; p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
    for d in p.devices: d.use = d.type == "OPTIX"
    sc.cycles.device = "GPU"; sc.cycles.samples = PROBEN; sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 5; sc.cycles.sample_clamp_indirect = 6; sc.cycles.use_adaptive_sampling = False
    for o in bpy.data.objects:
        o.hide_render = o.name.startswith(("col_", "sicht_", "himmel")) or o.name.startswith("teil_") and o.name[5:] not in bk.get("teile", []) or o.name == "glas"
    w = sc.world or bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    img = bpy.data.images.new("licht", GR, GR, float_buffer=True, alpha=False); img.colorspace_settings.name = "Non-Color"
    for m in raum.data.materials:
        n = m.node_tree.nodes.get("LICHT") or m.node_tree.nodes.new("ShaderNodeTexImage"); n.name = "LICHT"; n.image = img
        uvn = m.node_tree.nodes.get("LICHTUV") or m.node_tree.nodes.new("ShaderNodeUVMap"); uvn.name = "LICHTUV"; uvn.uv_map = "UVLicht"; m.node_tree.links.new(uvn.outputs[0], n.inputs[0]); m.node_tree.nodes.active = n
    raum.data.uv_layers.active = raum.data.uv_layers["UVLicht"]
    for o in bpy.data.objects: o.select_set(o == raum)
    bpy.context.view_layer.objects.active = raum
    base = {m.name: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value for m in bpy.data.materials if m.use_nodes and m.node_tree.nodes.get("Principled BSDF")}
    def glow(f):
        for n, e in base.items(): bpy.data.materials[n].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = e * f * J.get("material", {}).get(n, {}).get("glow", 1)
    summe = np.zeros(GR * GR * 4, np.float32); buf = np.empty_like(summe)
    for lichter, em, welt, filt in ((bk.get("lichter", []), 1, bk.get("welt"), {"DIRECT", "INDIRECT"}), ([l for l in J.get("build", []) if l["type"] == "light" and not l.get("if")], 0, None, {"INDIRECT"})):
        if filt == {"INDIRECT"} and not lichter: continue
        L = [x for x in (lampe(l, i) for i, l in enumerate(lichter)) if x]; glow(em)
        bg.inputs[0].default_value = (*hexc(welt[0]), 1) if welt else (0, 0, 0, 1); bg.inputs[1].default_value = welt[1] if welt else 0
        bpy.ops.object.bake(type="DIFFUSE", pass_filter=filt, margin=6, use_clear=True, uv_layer="UVLicht"); img.pixels.foreach_get(buf); summe += buf
        for x in L: bpy.data.objects.remove(x)
    glow(1); np.save(os.path.join(ROH, var + ".npy"), summe.reshape(GR, GR, 4)[::-1, :, :3].astype(np.float16)); bpy.data.images.remove(img)
    print(f"LICHT {var}: {time.time() - t:.0f} s, Mittel {summe.reshape(-1, 4)[:, :3].mean():.3f}", flush=True)


for n in namen: baue(n)
