# Bringt die gerechneten Bilder aus produktion/bilder in Spielform nach assets/img und trägt sie in die Inhalte ein.
#   PYTHONUTF8=1 $PY tools/medien.py
import json, os, sys, glob
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, label, binary_erosion, minimum_filter
from bilder_liste import KOERPER, HIN, POR, CUT, B, ROOT
A = lambda *a: os.path.join(ROOT, "assets", "img", *a)
def neu(q, z): return os.path.exists(q) and (not os.path.exists(z) or os.path.getmtime(q) > os.path.getmtime(z))
def jpg(q, z, box, qual=86):
    if not neu(q, z): return os.path.exists(z)
    os.makedirs(os.path.dirname(z), exist_ok=True); im = Image.open(q).convert("RGB"); im.thumbnail(box, Image.LANCZOS); im.save(z, quality=qual, optimize=True); return True

def freistellen(q, z, hoehe=1100):
    """Grün heraus, Grünstich an den Kanten weg, auf die Figur zugeschnitten. Gibt das Seitenverhältnis zurück."""
    a = np.asarray(Image.open(q).convert("RGB")).astype(np.float32) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    rand = np.concatenate([a[:12].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]); k = np.median(rand, 0); d = k[1] - max(k[0], k[2])
    s = g - np.maximum(r, b); m = 1 - np.clip((s - d * .18) / (d * .42), 0, 1)
    fest = m > .5; L, n = label(fest)
    if n > 1: gr = np.bincount(L.ravel()); gr[0] = 0; behalten = gr > gr.max() * .01; m = m * behalten[L] if True else m
    m = np.minimum(m, gaussian_filter(minimum_filter(m, 3), .8) * 1.15).clip(0, 1); g2 = np.minimum(g, np.maximum(r, b) * 1.02); out = np.stack([r, np.where(s > .01, g2, g), b], 2)
    # Farbe unter die durchsichtigen Ränder ziehen, sonst entstehen beim Verkleinern helle Säume
    w = (m > .9).astype(np.float32); f = out * w[..., None]
    for sg in (2, 6, 18): v = gaussian_filter(w, sg); c = np.stack([gaussian_filter(f[..., i], sg) for i in range(3)], 2) / np.maximum(v, 1e-4)[..., None]; t = (w < .5) & (v > .01); f[t] = c[t]; w[t] = 1
    y, x = np.where(m > .4); y0, y1, x0, x1 = y.min(), y.max() + 1, max(0, x.min() - 4), min(a.shape[1], x.max() + 5)
    im = Image.fromarray((np.dstack([f, m])[y0:y1, x0:x1] * 255).clip(0, 255).astype(np.uint8), "RGBA"); q2 = hoehe / max(im.size); im = im.resize((round(im.width * q2), round(im.height * q2)), Image.LANCZOS) if q2 < 1 else im
    os.makedirs(os.path.dirname(z), exist_ok=True); im.save(z, quality=84, method=6); return im.width / im.height

if __name__ == "__main__":
    ch_p, cl_p = os.path.join(ROOT, "content", "characters.json"), os.path.join(ROOT, "content", "clues.json"); ch = json.load(open(ch_p, encoding="utf8")); cl = json.load(open(cl_p, encoding="utf8"))
    for n in [*POR, "klepi"]:
        if jpg(B("portraet", n + ".png"), A("figuren", n + ".jpg"), (600, 800)): ch[n]["portrait"] = f"assets/img/figuren/{n}.jpg"
        for m in [m for m in POR.get(n, {"gedanke": 1}) if m]:
            if jpg(B("portraet", f"{n}_{m}.png"), A("figuren", f"{n}_{m}.jpg"), (600, 800)): ch[n].setdefault("portraits", {})[m] = f"assets/img/figuren/{n}_{m}.jpg"
    kp = A("figuren", "koerper.json"); K = json.load(open(kp)) if os.path.exists(kp) else {}
    for n, (_, h, _, _) in KOERPER.items():
        q, z = B("koerper", n + ".png"), A("figuren", "koerper", n + ".webp")
        if neu(q, z): K[n] = {"h": h, "aspekt": round(freistellen(q, z), 4)}
        elif n in K: K[n]["h"] = h
    os.makedirs(A("figuren"), exist_ok=True); json.dump(K, open(kp, "w"), indent=1)
    for f in glob.glob(B("cut", "*.png")): jpg(f, A("cut", os.path.basename(f)[:-4] + ".jpg"), (1536, 864), 88)
    for n, t in HIN.items():
        art, _, r = t.partition(":"); q = B(art, r + ".png") if art in ("cut", "kulisse") else B("hinweis", n + ".png")
        if jpg(q, A("hinweise", n + ".jpg"), (800, 600), 82): cl[n]["image"] = f"assets/img/hinweise/{n}.jpg"
    jpg(B("kulisse", "strasse_tag.png"), A("kulisse", "strasse_tag.jpg"), (1024, 1024)); jpg(B("kulisse", "titel.png"), A("titel.jpg"), (1920, 1080), 88)
    def d(x): return json.dumps(x, ensure_ascii=False)
    open(cl_p, "w", encoding="utf8", newline="\n").write("{\n" + ",\n".join(f"  {d(k)}: {d(v)}" for k, v in cl.items()) + "\n}\n")
    def fig(v): return "{ " + ",\n    ".join(f"{d(k)}: " + ("[\n      " + ",\n      ".join(d(x) for x in w) + "\n    ]" if k == "facts" else d(w)) for k, w in v.items()) + " }"
    open(ch_p, "w", encoding="utf8", newline="\n").write("{\n" + ",\n\n".join(f"  {d(k)}: {fig(v)}" for k, v in ch.items()) + "\n}\n")
    print(sum("portrait" in v for v in ch.values()), "Porträts,", len(K), "Körper,", len(glob.glob(A("cut", "*.jpg"))), "Standbilder,", sum("image" in v for v in cl.values()), "Hinweisbilder")
