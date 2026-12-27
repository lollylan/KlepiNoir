# Macht aus den Standbildern der Zwischensequenzen bewegte Einstellungen (MiniMax H3, lokal) und trägt sie in content/cutscenes ein.
#   PYTHONUTF8=1 $PY tools/clips.py rechnen [name …] [--seed 1] [--neu]     Standbild -> produktion/bilder/clips/<name>.mp4
#   PYTHONUTF8=1 $PY tools/clips.py eintragen                              -> assets/video, JSON ("video", "rate")
# Länge und Tempo richten sich nach den Aufnahmen der Sprechzeilen; deshalb erst nach der Vertonung laufen lassen.
import glob, itertools, json, os, subprocess, sys
import numpy as np
from bilder import h3, run, B, ROOT
from bilder_liste import CUT
ENDE = " The light, the colors, the darkness and all objects stay exactly as in the first frame, no new light sources appear, nothing new appears, nothing changes color. One single continuous shot without any cut. No music, no speech, no text."
CS = os.path.join(ROOT, "content", "cutscenes")

def dauer(f):
    import av
    c = av.open(f); s = c.streams.audio[0]; return float(s.duration * s.time_base) if s.duration else c.duration / 1e6

def bedarf():
    key = json.loads(subprocess.run(["node", "--input-type=module", "-e", "import {loadContent} from './tools/inhalt.mjs'; import {voicePath} from './src/game/script.js'; const o={}; for (const cs of Object.values(loadContent().cutscenes)) for (const s of cs.shots) if (s.image) o[s.image.split('/').pop().slice(0,-4)] = { dur: s.dur ?? 0, k: (s.lines ?? []).map((l) => [voicePath(l.speaker, l.text), l.text.length]) }; console.log(JSON.stringify(o))"], cwd=ROOT, capture_output=True, text=True, encoding="utf8").stdout)
    out = {}
    for n, v in key.items():
        t = 0
        for k, l in v["k"]: f = os.path.join(ROOT, "assets", "voice", k + ".mp3"); t += dauer(f) + .4 if os.path.exists(f) else 1.4 + l * .055
        out[n] = max(t, v["dur"], 3) + .3
    return out

def bilder(f):
    """Bilder eines Clips nacheinander, auf 1280 x 720 zugeschnitten."""
    import av, PIL.Image as I
    with av.open(f) as c:
        for x in c.decode(video=0):
            im = x.to_image(); h = round(im.width * 9 / 16); y = max(0, (im.height - h) // 2)
            yield np.asarray(im.crop((0, y, im.width, y + min(h, im.height))).resize((1280, 720), I.LANCZOS))

def noir(fr):
    """Das Videomodell färbt und erhellt Schwarzweißbilder mit der Zeit. Jedes Bild wird auf Farbigkeit und Helligkeit des ersten zurückgeführt."""
    W = np.array([.2126, .7152, .0722], np.float32); g = None
    for x in fr:
        x = x.astype(np.float32) / 255; y = x @ W; ch = x - y[..., None]; L, C = float(y.mean()) + 1e-3, float(np.abs(ch).mean()) + 1e-4
        if g is None: L0, C0, g, c = L, C, 1.0, 1.0
        g += (np.clip(L0 * 1.08 / L, .45, 1.0 if L > L0 else 1.15) - g) * .35; c += (min(1.0, C0 * 1.15 / (C * g)) - c) * .35
        y2 = np.where(y * g > .7, .7 + (y * g - .7) * .8, y * g); yield ((y2[..., None] + ch * g * c).clip(0, 1) * 255).astype(np.uint8)

def blinkt(f):
    """Die blinkende Eins: an und aus aus zwei Bildern des Clips, gleichmäßig statt dem Zufall überlassen."""
    b = list(bilder(f)); an, aus = b[0], min(b, key=lambda x: float(x[..., 0].mean())); return [an if i % 28 < 17 else aus for i in range(96)]

KURZ = {"anruf_4": 34, "fahrt_1": 27, "rettung_2": 66}  # nur so viele Bilder brauchbar, danach bleibt das letzte stehen

def schreibe(q, z, n):
    import av
    tmp = z[:-4] + ".teil.mp4"
    with av.open(tmp, "w", options={"movflags": "+faststart"}) as o:
        s = o.add_stream("libx264", rate=24); s.width, s.height, s.pix_fmt = 1280, 720, "yuv420p"; s.options = {"crf": "22", "preset": "medium", "g": "48"}
        for x in blinkt(q) if n == "anruf_6" else noir(itertools.islice(bilder(q), KURZ.get(n))):
            for p in s.encode(av.VideoFrame.from_ndarray(x, format="rgb24")): o.mux(p)
        for p in s.encode(None): o.mux(p)
    os.replace(tmp, z)

if __name__ == "__main__":
    a = sys.argv[1:]; art = a.pop(0); seed = int(a[a.index("--seed") + 1]) if "--seed" in a else 1; neu = "--neu" in a; ids = [x for x in a if x in CUT] or list(CUT); D = bedarf()
    if art == "rechnen":
        J = []
        for n in ids:
            f = B("clips", n + ".mp4")
            if os.path.exists(f) and not neu or not os.path.exists(B("cut", n + ".png")): continue
            J.append((h3(CUT[n][1] + ENDE, min(8, max(4, D.get(n, 5) * .9)), seed, B("cut", n + ".png")), f))
        print(len(J), "Clips"); run(J)
    else:
        import av
        os.makedirs(os.path.join(ROOT, "assets", "video"), exist_ok=True); R = {}
        aus = json.load(open(B("clips", "aus.json"))) if os.path.exists(B("clips", "aus.json")) else []  # misslungene Clips: dort bleibt das Standbild
        for n in CUT:
            q, z = B("clips", n + ".mp4"), os.path.join(ROOT, "assets", "video", n + ".mp4")
            if not os.path.exists(q) or n in aus: continue
            if not os.path.exists(z) or os.path.getmtime(q) > os.path.getmtime(z): schreibe(q, z, n); print(n, flush=True)
            with av.open(z) as c: bz = c.streams.video[0].frames
            R[n] = round(float(np.clip(bz / 24 / D.get(n, 5), .55, 1)), 3)
        for f in glob.glob(os.path.join(CS, "*.json")):
            t = open(f, encoding="utf8").read(); import re
            t = re.sub(r'"video": "[^"]*", "rate": [\d.]+,\s*', "", t)
            for n, r in R.items(): t = t.replace(f'"image": "assets/img/cut/{n}.jpg"', f'"video": "assets/video/{n}.mp4", "rate": {r}, "image": "assets/img/cut/{n}.jpg"')
            json.loads(t); open(f, "w", encoding="utf8", newline="\n").write(t)
        print(len(R), "Clips eingetragen")
