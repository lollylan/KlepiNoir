# Vorlagen für 3D-Personen: Ganzkörperbild in voller Auflösung freistellen und auf neutrales Grau setzen (Meshy, siehe docs/PRODUKTION.md).
#   PYTHONUTF8=1 $PY tools/figuren_vorlage.py <look> [...]
import os, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from bilder_liste import B, ROOT
from medien import freistellen

def mache(n):
    tmp = os.path.join(tempfile.gettempdir(), f"vorlage_{n}.webp")
    freistellen(B("koerper", n + ".png"), tmp, 4000)
    im = Image.open(tmp).convert("RGBA"); m = 80
    b = Image.new("RGB", (im.width + 2 * m, im.height + 2 * m), (128, 128, 128)); b.paste(im, (m, m), im)
    b.save(os.path.join(ROOT, "produktion", "figuren3d", n + "_vorlage.png")); os.remove(tmp); return n, b.size

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: print(*ex.map(mache, sys.argv[1:]))
