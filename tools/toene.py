# Kulisse und Geräusche, vollständig berechnet (keine fremden Aufnahmen): assets/ambience, assets/sfx.
#   PYTHONUTF8=1 $PY tools/toene.py [name ...]
import os, sys, zlib
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 44100
R = np.random.default_rng(3)
t = lambda s: np.arange(int(s * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo / (SR / 2), min(.99, hi / (SR / 2))], "band", output="sos"), x, axis=0)
def lp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), output="sos"), x, axis=0)
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), "high", output="sos"), x, axis=0)
def rausch(s, k=2): return R.standard_normal((int(s * SR), k)).astype(np.float32)
def rosa(s, k=2):
    n = int(s * SR); X = np.fft.rfft(R.standard_normal((n, k)), axis=0); f = np.maximum(np.fft.rfftfreq(n, 1 / SR), 20); x = np.fft.irfft(X / np.sqrt(f)[:, None], n, axis=0); return (x / x.std()).astype(np.float32)
def huelle(n, a, d): e = np.exp(-np.arange(n) / (d * SR)); m = int(a * SR); e[:m] *= np.linspace(0, 1, m); return e
def setz(x, y, s, g=1, pan=0):
    i = int(s * SR); y = y if y.ndim == 2 else np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1); n = min(len(y), len(x) - i)
    if n > 0: x[i:i + n] += y[:n] * g
def raum(x, dauer=.5, hell=3500, anteil=.25):
    ir = rausch(dauer) * np.exp(-t(dauer) * 6.9 / dauer)[:, None]; ir = lp(ir, hell); ir /= np.sqrt((ir ** 2).sum(0)); y = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1); y[:len(x)] += x * (1 / anteil - 1) * .5; return y * anteil * 2
def tropfen(f, d=.03, g=1): n = int(.12 * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * (f * tt + f * 1.8 * tt ** 2)) * np.exp(-tt / d) * g
def schleife(x, b=2.0): n = int(b * SR); w = np.linspace(0, 1, n)[:, None]; y = x[:-n].copy(); y[:n] = x[:n] * np.sqrt(w) + x[-n:] * np.sqrt(1 - w); return y
def schlag(f, d, n=.5, klick=.3): tt = t(n); return np.sin(2 * np.pi * f * tt * (1 - .15 * tt / n)) * np.exp(-tt / d) + klick * bp(R.standard_normal(len(tt)), 600, 4000) * np.exp(-tt / .008)

def regen(s, dichte, hell, tief=.5, tropf=(1500, 5200)):
    x = hp(lp(rosa(s), hell), 180) * .16; x *= 1 + .18 * np.interp(t(s), np.linspace(0, s, 14), R.uniform(-1, 1, 14))[:, None]; x += lp(rosa(s), 260) * tief * .1
    for _ in range(int(dichte * s)): setz(x, tropfen(R.uniform(*tropf), R.uniform(.004, .014)), R.uniform(0, s - .2), R.uniform(.01, .07), R.uniform(-.9, .9))
    return x
def ambience():
    s = 46; A = {}
    x = regen(s, 14, 1500, .8, (700, 1900)); 
    for _ in range(26): setz(x, tropfen(R.uniform(420, 800), .02), R.uniform(0, s - 1), R.uniform(.03, .09), R.uniform(-.8, .8))  # Tropfen aufs Fensterblech
    A["regen_innen"] = lp(x, 3200) * .8 + lp(rosa(s), 110) * .03
    A["regen_aussen"] = regen(s, 90, 7000, 1.0) * 1.1
    x = regen(s, 60, 3500, 1.4, (500, 2200)); x += lp(rosa(s), 160) * .16 + (np.sin(2 * np.pi * 47 * t(s)) * .02)[:, None]
    for i in range(int(s / 1.15)): setz(x, (bp(rausch(.55), 350, 1500) * np.sin(np.pi * t(.55) / .55)[:, None] ** 2), i * 1.15, .09)  # Wischer
    A["regen_auto"] = x
    x = lp(rosa(s), 420) * .035 + bp(rosa(s), 200, 900) * .012
    for _ in range(9): setz(x, raum(np.repeat(bp(R.standard_normal(int(.2 * SR)), 300, 1100)[:, None] * huelle(int(.2 * SR), .01, .05)[:, None], 2, 1), .6), R.uniform(0, s - 2), .10, 0)  # Husten, Stühle, fern
    for a in (7.0, 27.0):
        for k in range(12): setz(x, (bp(rausch(.22), 900, 3000) * (np.sin(2 * np.pi * 22 * t(.22)) > 0)[:, None]), a + k * .28, .02)  # Drucker
    for a in (16.0, 36.5):
        for k in range(2): tt = t(.9); setz(x, lp(np.repeat(((np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 554 * tt)) * (np.sin(2 * np.pi * 17 * tt) > 0) * .5)[:, None], 2, 1), 1500), a + k * 2.2, .022)  # Telefon nebenan
    A["praxis_betrieb"] = x
    x = lp(rosa(s), 500) * .05 + regen(s, 8, 1100, .4, (600, 1500)) * .5
    for a, d in ((5, 7), (20, 6), (33, 8)): n = int(d * SR); setz(x, lp(rosa(d), 700)[:n] * (np.sin(np.pi * np.arange(n) / n) ** 3)[:, None], a, .10)  # Autos vorbei
    A["strasse_innen"] = x + (np.sin(2 * np.pi * 100 * t(s)) * .008 + np.sin(2 * np.pi * 300 * t(s)) * .003)[:, None]
    A["buero_hoch"] = lp(rosa(s), 240) * .10 + bp(rosa(s), 500, 1400) * .010 + (np.sin(2 * np.pi * 60 * t(s)) * .008)[:, None]
    x = lp(rosa(s), 300) * .045
    for a in (9, 31): tt = t(1.2); setz(x, raum(np.repeat((np.sin(2 * np.pi * 620 * tt) * np.exp(-tt / .25))[:, None], 2, 1), 1.6, 2000), a, .035)
    for a in (18, 39):
        for k in range(6): setz(x, raum(np.repeat(schlag(120, .03, .2, .15)[:, None], 2, 1), 1.0, 1200), a + k * .62, .05)
    A["heim_flur"] = x
    x = lp(rosa(s), 170) * .06
    for _ in range(17): setz(x, raum(np.repeat(tropfen(R.uniform(500, 1100), .03)[:, None], 2, 1), 1.8, 2600, .5), R.uniform(0, s - 3), R.uniform(.08, .22), 0)
    A["keller_tropfen"] = x
    return {k: schleife(v) for k, v in A.items()}

def sfx():
    S = {}
    def klingel(n): x = np.zeros((int(n * SR), 2), np.float32); return x
    x = np.zeros((int(5.2 * SR), 2), np.float32); tt = t(1.0)
    for a in (0, 2.6): ton = np.where((tt * 16 % 1) < .5, np.sin(2 * np.pi * 1180 * tt) + .4 * np.sin(2 * np.pi * 2360 * tt), np.sin(2 * np.pi * 940 * tt) + .4 * np.sin(2 * np.pi * 1880 * tt)) * np.minimum(1, (1 - tt) * 20); setz(x, bp(ton, 500, 5000), a, .4)
    S["telefon"] = raum(x, .9, 3000, .3)
    def schritt(schleif=False, weich=False):
        n = int(.5 * SR); y = schlag(74 if weich else 95, .035, .5, .12 if weich else .4) * .9; y[int(.09 * SR):] += (schlag(140, .018, .5, .5 if not weich else .1) * .35)[:n - int(.09 * SR)]
        if schleif: k = int(.42 * SR); z = bp(R.standard_normal(k), 500 if weich else 900, 2600 if weich else 5200) * np.sin(np.pi * np.arange(k) / k) ** 1.4 * .28; y = np.concatenate([z, y * .55])
        return y
    x = np.zeros((int(5.0 * SR), 2), np.float32); [setz(x, schritt(i % 2 == 1), .05 + i * .60, .5 + i * .04 if i < 5 else .7 - (i - 5) * .15, -.4 + i * .1) for i in range(8)]; S["schritte"] = raum(x, .8, 2600, .35)
    x = np.zeros((int(5.4 * SR), 2), np.float32); [setz(x, schritt(i % 2 == 1), .05 + i * .82, .35 + i * .09, .3 - i * .1) for i in range(6)]; S["schritt_wenning"] = raum(x, .9, 2400, .35)
    x = np.zeros((int(1.6 * SR), 2), np.float32); setz(x, bp(R.standard_normal(int(.05 * SR)), 1500, 5000) * huelle(int(.05 * SR), .001, .008), 0, .3); setz(x, schlag(62, .11, .9, .5), .16, 1.0); setz(x, bp(R.standard_normal(int(.06 * SR)), 1200, 6000) * huelle(int(.06 * SR), .001, .010), .20, .5); S["tuer"] = raum(x, 1.2, 2200, .4)
    def lift(offen): 
        x = np.zeros((int(2.6 * SR), 2), np.float32); tt = t(.9); setz(x, np.sin(2 * np.pi * 830 * tt) * np.exp(-tt / .28), 0, .22); n = int(1.3 * SR); setz(x, (bp(R.standard_normal(n), 200, 1100) * .5 + np.sin(2 * np.pi * 92 * np.arange(n) / SR) * .25) * np.sin(np.pi * np.arange(n) / n) ** .7, .5, .22); setz(x, schlag(80, .06, .4, .3), 1.78, .5); return raum(x, .7, 2500, .3)
    S["aufzug_tuer"] = lift(1); n = int(4 * SR); x = np.zeros((int(5 * SR), 2), np.float32); setz(x, (lp(R.standard_normal(n), 220) * 1.2 + np.sin(2 * np.pi * 55 * np.arange(n) / SR) * .3) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / SR), 0, .3); setz(x, schlag(66, .1, .6, .4), 3.95, .7); S["aufzug"] = raum(x, .9, 1800, .35)
    x = np.zeros((int(2.6 * SR), 2), np.float32); D = {"0": (941, 1336), "9": (852, 1477), "3": (697, 1477), "1": (697, 1209), "4": (770, 1209), "5": (770, 1336), "7": (852, 1209)}
    for i, z in enumerate("0931457"): tt = t(.11); a, b = D[z]; setz(x, (np.sin(2 * np.pi * a * tt) + np.sin(2 * np.pi * b * tt)) * np.minimum(1, np.minimum(tt, .11 - tt) * 300), .05 + i * .19, .13)
    tt = t(.9); setz(x, np.sin(2 * np.pi * 425 * tt) * np.minimum(1, np.minimum(tt, .9 - tt) * 100), 1.6, .12); S["waehlen"] = bp(x, 350, 3400)
    x = np.zeros((int(.7 * SR), 2), np.float32); setz(x, bp(R.standard_normal(int(.04 * SR)), 700, 3500) * huelle(int(.04 * SR), .001, .007), .02, .7); setz(x, bp(R.standard_normal(int(.5 * SR)), 500, 3000), .1, .02); setz(x, schlag(210, .012, .1, .5), .3, .4); S["ab_ansage"] = x
    tt = t(.75); y = np.sin(2 * np.pi * 1000 * tt) * np.minimum(1, np.minimum(tt, .75 - tt) * 200); S["piep"] = bp(np.stack([y, y], 1) * .3, 400, 3200)
    x = np.zeros((int(2.3 * SR), 2), np.float32); setz(x, schlag(190, .015, .1, .8), .02, .7)
    for i in range(4): tt = t(.24); setz(x, np.sin(2 * np.pi * 425 * tt) * np.minimum(1, np.minimum(tt, .24 - tt) * 200), .35 + i * .48, .16)
    S["aufgelegt"] = bp(x, 300, 3400)
    x = np.zeros((int(.5 * SR), 2), np.float32); setz(x, schlag(420, .008, .1, .9), .01, .5); setz(x, schlag(300, .010, .1, .7), .05, .35); S["lichtschalter"] = raum(x, .9, 3000, .35)
    s = 7; f = np.where((t(s) / .5 % 2) < 1, 440, 585); f = lp(f - 440.0, 30, 1) + 440; ph = 2 * np.pi * np.cumsum(f) / SR; y = (np.sin(ph) + .4 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * np.interp(t(s), [0, 3.4, 5, 7], [.12, .8, .75, 0]); S["martinshorn"] = raum(lp(np.stack([y, y], 1) * .3, 2300), 1.6, 1800, .5)
    x = np.zeros((int(1.1 * SR), 2), np.float32)
    for a, d in ((.03, .28), (.42, .4)): n = int(d * SR); setz(x, bp(R.standard_normal(n), 1800, 7000) * np.abs(np.interp(np.arange(n), np.linspace(0, n, 9), R.uniform(0, 1, 9))) * np.sin(np.pi * np.arange(n) / n), a, .16)
    S["papier"] = x
    s = 2.4; tt = t(s); y = (np.sin(2 * np.pi * 128 * tt + .6 * np.sin(2 * np.pi * 7 * tt)) * .35 + np.sin(2 * np.pi * 257 * tt) * .16 + bp(R.standard_normal(len(tt)), 250, 900) * .22); S["rollen"] = schleife(np.stack([y, y], 1) * .22, .4)
    return S

# Zielpegel der Kulissen in dB (Effektivwert): Sie liegen unter der Sprache (etwa -20 dB) und dürfen sie nie verdecken.
LEISE = {"regen_innen": -33, "regen_aussen": -27, "regen_auto": -29, "praxis_betrieb": -35, "strasse_innen": -34, "buero_hoch": -39, "heim_flur": -39, "keller_tropfen": -35}

def schreib(p, x, rate=128000, roh=False):
    import av
    x = np.asarray(x, np.float32); g = np.abs(x).max(); n = os.path.basename(p)[:-4]; x = x if roh else x / max(g, 1e-6) * .85 if n not in LEISE else np.tanh(x / np.sqrt((x ** 2).mean()) * 10 ** (LEISE[n] / 20) * 1.02); os.makedirs(os.path.dirname(p), exist_ok=True)
    with av.open(p, "w", format="mp3") as o:
        st = o.add_stream("mp3", rate=SR); st.bit_rate = rate; st.layout = "stereo"
        f = av.AudioFrame.from_ndarray((np.clip(x, -1, 1) * 32767).astype(np.int16).reshape(1, -1), format="s16", layout="stereo"); f.sample_rate = SR
        for q in st.encode(f): o.mux(q)
        for q in st.encode(None): o.mux(q)

if __name__ == "__main__":
    nur = set(sys.argv[1:])
    for ordner, M in (("ambience", ambience()), ("sfx", sfx())):
        for k, x in M.items():
            if nur and k not in nur: continue
            schreib(os.path.join(ROOT, "assets", ordner, k + ".mp3"), x); print(ordner, k, f"{len(x) / SR:.1f} s")
