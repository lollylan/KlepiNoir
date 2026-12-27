# Musik mit ACE Music V1 Flash (lokal in ComfyUI). Rohfassungen nach produktion/musik, Auswahl nach Messwerten, Schleife nach assets/music.
#   PYTHONUTF8=1 $PY tools/musik.py rechnen [id …] [--seeds 1,2]   danach   … tools/musik.py schneiden [id …]
# Eine andere Fassung wählen: produktion/musik/wahl.json, dann nur "schneiden".
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.expanduser("~/.claude/skills/werbespot/scripts"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = lambda *a: os.path.join(ROOT, "produktion", "musik", *a); SR = 44100
O = " Fully instrumental, no vocals, no choir, no spoken words. Production: intimate close-miked small room, warm analog tape, dark, spacious, film noir detective score. Even energy, no big build-up, loops as background music, no fade-out."
S = {  # id: (Sekunden, Zielpegel dB, Beschreibung)
 "titel": (110, -24, "Main theme of a film noir detective game, 66 BPM, 4/4, D minor. Instrumentation: a lonely harmon-muted trumpet plays a memorable slow four-note melody over soft upright piano chords, double bass, brushed drums and distant vibraphone."),
 "thema": (110, -27, "Slow narrating film noir theme, 60 BPM, 4/4, D minor. Instrumentation: upright piano plays a memorable slow four-note melody, double bass pizzicato, soft strings, a distant muted trumpet answers."),
 "praxis_tag": (100, -31, "Sparse curious daytime detective underscore, 84 BPM, 4/4, D minor. Instrumentation: ticking muted pizzicato like clockwork, soft felt piano, warm clarinet phrases, light double bass."),
 "praxis_nacht": (110, -32, "Very sparse nocturnal film noir underscore, 54 BPM, 4/4, D minor. Instrumentation: single low felt piano notes with long pauses, deep bowed double bass, faint vibraphone, lots of silence."),
 "altes_zimmer": (110, -29, "Warm slow nostalgic chamber piece, 58 BPM, 3/4, F major with D minor shadows. Instrumentation: mellow solo cello plays a tender slow four-note melody, soft old upright piano, like an old gramophone memory."),
 "erinnerung": (90, -33, "Extremely quiet memory music, 50 BPM, 3/4, D minor. Instrumentation: solo felt piano only, simple slow four-note melody, soft pedal noise, long reverb."),
 "fahrt": (80, -28, "Night drive in the rain, 92 BPM, 4/4, D minor. Instrumentation: steady brushed snare like windscreen wipers, walking double bass, cool vibraphone, muted trumpet far away."),
 "wohnung": (100, -33, "Still empty apartment underscore, 60 BPM, 4/4, A minor. Instrumentation: soft celesta notes exactly on the beat like a ticking clock, held quiet strings, single piano notes."),
 "pflegedienst": (90, -31, "Nervous thin underscore, 100 BPM, 4/4, E minor. Instrumentation: dry plucked muted strings, sparse prepared piano, low pulsing bass clarinet, uneasy."),
 "mainkai": (120, -26, "Classic film noir ballad at a rainy river quay at night, 56 BPM, 4/4, C minor. Instrumentation: breathy lonely tenor saxophone lead melody, brushed drums, double bass, smoky piano chords."),
 "friedhof": (100, -29, "Solemn funeral music, 48 BPM, 4/4, D minor. Instrumentation: low string quartet, slow church-like harmonies, a single distant bell-like vibraphone note, restrained grief."),
 "rottmann": (100, -31, "Smooth cold too pleasant luxury lounge music, 88 BPM, 4/4, B flat minor. Instrumentation: polished electric piano, soft electronic pulse, sterile vibraphone, slick upright bass, slightly unsettling."),
 "festnahme": (80, -27, "Broken tragic variation of a noir theme, 52 BPM, 4/4, D minor. Instrumentation: detuned upright piano plays a slow falling four-note melody with gaps, tense low strings tremolo, one lonely trumpet note."),
 "rettung": (70, -27, "Urgent pulse for a medical emergency, 112 BPM, 4/4, D minor. Instrumentation: heartbeat-like low drum pulse, tense staccato strings, ticking percussion, no melody."),
 "keller": (90, -35, "Almost nothing, dark cellar drone, no pulse, D. Instrumentation: very low bowed double bass drone, distant metallic resonances, rare single low piano note."),
 "residenz": (90, -33, "A music box far away in a nursing home at night, 60 BPM, 3/4, F major. Instrumentation: slightly out-of-tune music box plays a simple slow lullaby, soft distant strings, sad and tender."),
}
def lies(f):
    import av
    c = av.open(f); r = av.AudioResampler("fltp", "stereo", SR); o = []
    for x in c.decode(audio=0): o += [y.to_ndarray() for y in r.resample(x)]
    return np.concatenate(o + [y.to_ndarray() for y in r.resample(None)], 1).T.astype(np.float32)
def note(x, soll):
    """Kurze Durchgänge, Löcher und Sprünge abwerten."""
    p = np.array([np.sqrt((x[i:i + SR * 3] ** 2).mean()) for i in range(0, len(x) - SR * 3, SR * 3)]); d = 20 * np.log10(p + 1e-6); m = np.median(d); L = len(x) / SR
    return min(1, L / soll) * 3 - (d < m - 14).mean() * 2 - d.std() * .08, L, d.round().astype(int)
def schneide(x):
    """Beste Nahtstelle: Anfang und Ende mit ähnlichem Klang suchen, 2,5 s überblenden."""
    y = np.abs(x).max(1); on = np.where(y > y.max() * .02)[0]; x = x[max(0, on[0] - 400):on[-1]]; b = int(2.5 * SR)
    def bild(i): s = np.abs(np.fft.rfft(x[i:i + b].mean(1) * np.hanning(b)))[60:12000]; s = s.reshape(-1, 30).mean(1); return s / (np.linalg.norm(s) + 1e-9)
    A = [(i, bild(i)) for i in range(0, min(len(x) // 3, 14 * SR), SR // 2)]; E = [(i, bild(i)) for i in range(int(len(x) * .72), len(x) - b - SR * 2, SR // 2)]
    lv = lambda i: np.sqrt((x[i:i + b] ** 2).mean()); q, i, j = max((float(a @ e) - abs(np.log(lv(i) / (lv(j) + 1e-6) + 1e-6)) * .15 + (j - i) / len(x) * .3, i, j) for i, a in A for j, e in E)
    w = np.linspace(0, 1, b)[:, None]; y = x[i:j].copy(); y[:b] = x[i:i + b] * np.sqrt(w) + x[j:j + b] * np.sqrt(1 - w); return y

if __name__ == "__main__":
    art = sys.argv[1]; sd = [int(v) for v in (sys.argv[sys.argv.index("--seeds") + 1] if "--seeds" in sys.argv else "1,2").split(",")]; ids = [a for a in sys.argv[2:] if a in S] or list(S); os.makedirs(M(), exist_ok=True)
    if art == "rechnen":
        import comfy; comfy.run([(comfy.music(S[k][2] + O, "", S[k][0], n), M(f"{k}_{n}.flac")) for k in ids for n in sd if not os.path.exists(M(f"{k}_{n}.flac"))])
    else:
        import glob; from toene import schreib; wahl = json.load(open(M("wahl.json"))) if os.path.exists(M("wahl.json")) else {}
        for k in ids:
            T = []
            for f in sorted(glob.glob(M(k + "_*.flac"))): n = int(f[:-5].rsplit("_", 1)[1]); x = lies(f); q, L, d = note(x, S[k][0]); T.append((q, n, x)); print(f"  {k} {n}: {L:.0f} s Note {q:.2f} Pegel {list(d)}")
            if not T: continue
            q, n, x = next((z for z in T if z[1] == wahl.get(k)), max(T, key=lambda z: z[0])); y = schneide(x); y = y / np.sqrt((y ** 2).mean()) * 10 ** ((S[k][1] + 7) / 20); y = np.tanh(y)  # +7 dB: im Spiel kommen Regler (0,54) und Absenkung unter Sprache dazu
            schreib(os.path.join(ROOT, "assets", "music", k + ".mp3"), y / np.abs(y).max() if False else y, 160000, roh=True); print(k, "Fassung", n, f"{len(y) / SR:.0f} s", flush=True)
