# Rechnet die gebackenen Lichtkarten (produktion/licht/*.npy) in JPG um und trägt den Maßstab ins Szenen-JSON ein.
import glob, json, os, re, sys
import numpy as np
from PIL import Image
from scipy.ndimage import median_filter, gaussian_filter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in sorted(glob.glob(os.path.join(ROOT, "produktion", "licht", "*.npy"))):
    n = os.path.basename(f)[:-4]
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    a = np.nan_to_num(np.load(f).astype(np.float32)); h = a.max(2)
    med = np.stack([median_filter(a[..., i], 5) for i in range(3)], 2); a = np.where((h > med.max(2) * 1.6 + .02)[..., None], med, a)  # Glühwürmchen weg
    a = a * .35 + np.stack([gaussian_filter(a[..., i], .9) for i in range(3)], 2) * .65
    m = float(np.percentile(a.max(2), 99.7)) or 1; q = np.clip(a / m, 0, 1) ** (1 / 2.2)
    out = f"assets/models/schauplaetze/{n}_licht.jpg"; Image.fromarray((q * 255 + np.random.rand(*q.shape) * .8).clip(0, 255).astype(np.uint8)).save(os.path.join(ROOT, out), quality=88)
    p = os.path.join(ROOT, "content", "scenes", n + ".json"); t = open(p, encoding="utf8").read(); z = f'"lightmap": {{"map":"{out}","scale":{m * np.pi:.4f}}}'
    t = re.sub(r'(?m)^  "lightmap": \{[^}]*\}', lambda _: "  " + z, t) if '\n  "lightmap"' in t else t.replace('  "model":', f'  {z},\n  "model":', 1); json.loads(t); open(p, "w", encoding="utf8", newline="\n").write(t)
    print(n, "Maßstab", round(m, 3), "Mittel", a.mean().round(4))
