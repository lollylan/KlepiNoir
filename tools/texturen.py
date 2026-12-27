# Kachelbare Oberflächen für die Schauplätze: Krea 2 Turbo, Naht weggerechnet, dazu Relief (Normalenbild). Ziel: produktion/texturen.
import os, sys
import numpy as np
sys.path.insert(0, os.path.expanduser("~/.claude/skills/werbespot/scripts"))
import comfy
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = lambda *a: os.path.join(ROOT, "produktion", "texturen", *a)
S = " Seamless texture photograph taken exactly from the front, perfectly flat even lighting without shadows or vignette, uniform over the whole frame, no objects, no text."
L = {"putz": "Old painted plaster wall, off-white, fine roller texture, faint stains.", "tapete": "Old beige wallpaper with a very subtle small woven floral pattern, slightly yellowed.", "linoleum": "Old light grey-beige marbled linoleum floor, polished, faint scratches.",
 "parkett": "Old oak herringbone parquet floor, worn varnish.", "dielen": "Old wooden floorboards running vertically, worn varnish, narrow gaps.", "nussbaum": "Dark walnut wood veneer with fine straight vertical grain.", "eiche": "Oak wood veneer with fine straight vertical grain.",
 "leder": "Fine-grained smooth leather surface, light brown.", "stoff": "Plain light grey woven upholstery fabric, fine weave.", "teppich_grau": "Dense short-pile plush carpet, light grey.", "ziegel": "Old rough brick cellar wall with crumbling mortar, pale red-brown bricks, traces of whitewash.",
 "beton": "Smooth old light grey stone surface with fine pores and faint stains.", "pflaster": "Old worn square cobblestone pavement in rows seen from directly above, dark grey granite, wet joints.", "kies": "Fine grey gravel path seen from directly above, small pebbles.", "gras": "Short wet winter lawn with a few brown fallen leaves seen from directly above.", "rinde": "Rough dark tree bark."}

def naht(a, b=160):
    a = a.astype(np.float32); m = a.reshape(-1, 3).mean(0)
    from scipy.ndimage import gaussian_filter
    a = a - gaussian_filter(a, (120, 120, 0), mode="wrap") * .8 + m * .8  # grobe Helligkeitsverläufe entfernen
    for ax in (0, 1):
        a = np.moveaxis(a, ax, 0); n = a.shape[0] - b; t = np.linspace(0, 1, b)[:, None, None]; t = t * t * (3 - 2 * t)
        o = a[:n].copy(); w1, w2 = t, 1 - t; k = np.sqrt(w1 ** 2 + w2 ** 2); mm = a.reshape(-1, 3).mean(0)
        o[:b] = ((a[:b] - mm) * w1 + (a[n:] - mm) * w2) / k + mm; a = np.moveaxis(o, 0, ax)
    return np.clip(a, 0, 255).astype(np.uint8)

def relief(a, st=2.2):
    from scipy.ndimage import gaussian_filter
    h = a.astype(np.float32).mean(2) / 255; h = gaussian_filter(h, 1.2, mode="wrap") * .6 + gaussian_filter(h, 4, mode="wrap") * .8
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * st * 4; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * st * 4
    n = np.stack([-dx, dy, np.ones_like(h)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True); return ((n * .5 + .5) * 255).astype(np.uint8)

if __name__ == "__main__":
    comfy.run([(comfy.krea(v + S, 1, 1184, 1184), T("roh", k + ".png")) for k, v in L.items() if not os.path.exists(T("roh", k + ".png"))])
    for k in L:
        a = naht(np.asarray(Image.open(T("roh", k + ".png")).convert("RGB")))
        if k in ("stoff", "leder", "teppich_grau", "putz", "linoleum", "beton", "nussbaum", "eiche"):  # Ton neutral halten, Farbe kommt aus dem Material
            g = a.astype(np.float32); g = g / g.reshape(-1, 3).mean(0) * 176; a = np.clip(g, 0, 255).astype(np.uint8)
        if k == "linoleum": m = a.reshape(-1, 3).mean(0); a = (m + (a - m) * .38).astype(np.uint8)
        Image.fromarray(a).save(T(k + ".jpg"), quality=86); Image.fromarray(relief(a)).resize((512, 512)).save(T(k + "_n.jpg"), quality=88)
    x = np.indices((256, 256)); k = ((x[0] // 64) % 2 * 60 + (x[1] // 64) % 2 * 60 + 60).astype(np.uint8); c = np.stack([k, (k * .55).astype(np.uint8), (k * .45).astype(np.uint8)], 2); c[:, 30:34] = 170; c[30:34] = 170
    Image.fromarray(c).save(T("karo.jpg"), quality=90); Image.fromarray(relief(c, .3)).save(T("karo_n.jpg"), quality=90)
