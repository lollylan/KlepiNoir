# Entwirft die Stimmvorlagen der Figuren mit Qwen3-TTS VoiceDesign (lokal) aus einer Beschreibung.
#   PYTHONUTF8=1 $PY tools/stimmvorlagen.py [figur ...] [--seeds 1,2,3,4,5,6]
# Schreibt produktion/stimmen/proben/<figur>_<seed>.wav und misst Stimmlage, Länge und Texttreue.
# Der beste Durchgang wird nach produktion/stimmen/vorlagen/<figur>.wav/.txt kopiert (Wahl in wahl.json, von Hand änderbar).
import difflib, glob, json, os, re, shutil, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, "produktion", "stimmen", *a)
os.environ["HF_HUB_OFFLINE"] = "1"

# Zielstimmlage in Hz (Median), Beschreibung, Probetext in der Tonlage der Figur
F = {
 "brandis": (115, "Männliche Stimme, Mitte vierzig, mittlere Lage, warm, aber heiser vor Müdigkeit. Ein erschöpfter Hausarzt mit trockener, müder Ironie. Spricht zügig, natürlich, leise und nah, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Klepi, ich habe vier Stunden geschlafen. Vierundachtzig, Herzschwäche, friedlich im Bett. Wenn ich da jedes Mal die Kripo rufe, mache ich nichts anderes mehr."),
 "wenning": (92, "Männliche Stimme, Anfang siebzig, tiefer weicher Bariton, warm und beruhigend, langsam, altmodisch höflich, gütiger alter Arzt mit Autorität. Ruhige lange Bögen, nah am Mikrofon, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Sehen Sie, mein Lieber, die meisten wollen es gar nicht so genau wissen. Sie wollen, dass einer da ist. Der Till ist müde. Müde Leute machen Fehler."),
 "mila": (225, "Weibliche Stimme, zwanzig Jahre alt, hell, klar, direkt und schnell, natürlich und lebendig, junge Auszubildende, nicht niedlich, ernsthaft, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Du halluzinierst nicht. Du merkst dir, wer seinen Kaffee mit Hafermilch trinkt. Ich trage dich da jetzt rein. Wenn einer fragt, bist du ein Blutdruckgerät."),
 "dana": (175, "Weibliche Stimme, Ende dreißig, rau und tief, etwas kratzig wie von Zigaretten, schnell, abwehrend und erschöpft, Altenpflegerin, bodenständig, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ich habe sie gefunden, mehr nicht. Ich finde sie immer. Das ist mein Beruf. Fünfhundert Euro. Für einen Namen und eine Telefonnummer."),
 "engelhardt": (165, "Weibliche Stimme, Anfang fünfzig, tiefe ruhige Altstimme, trocken, knapp, wenig Melodie, sehr sicher, Kriminalkommissarin. Jedes Wort sitzt, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ein Roboter hat etwas gehört. Das schreibe ich so nicht in eine Akte. Auf dem Schein steht natürlich. Auf dem Schein stand schon einmal natürlich."),
 "rottmann": (125, "Männliche Stimme, Mitte fünfzig, heller glatter Bariton, verbindlich, lächelnd, geschmeidig, selbstzufriedener Immobilienkaufmann, mittleres Tempo, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ich kaufe Wohnungen. Menschen sterben. Das ist kein Geschäftsmodell, das ist Biologie. Ihr Doktor ist ein anständiger Mann. Anständige Männer sind schlechte Mieter."),
 "henneberger": (205, "Weibliche Stimme, Ende fünfzig, hell und fest, streng, knapp und korrekt, zügig, Praxismanagerin, die Anweisungen gibt, keine Wärme, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ich führe diese Liste seit neunzehnhunderteinundneunzig. Da fehlt nichts. Da hat noch nie etwas gefehlt. Und jetzt fährst du aus dem Weg, hier wird gewischt."),
 "sommer": (195, "Weibliche Stimme einer sehr alten Dame, Mitte achtzig, dünn, leicht brüchig und zittrig, aber deutlich, langsam, höflich und sorgfältig in der Aussprache, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ich will Ihnen nicht die Zeit stehlen, Herr Klepi. Donnerstags haben wir Karten gespielt, zu viert. Jetzt bin ich der ganze Tisch."),
 "brueckner": (130, "Männliche Stimme eines sehr alten Herrn, Ende siebzig, brüchig, freundlich, gemächlich, etwas hoch und dünn, langsam erzählend, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Ich sehe Sie nicht, junger Mann. Aber Sie surren. Die Margarete hat gesagt: Herr Doktor, dass Sie noch kommen. Sie hat sich gefreut."),
 "helga": (215, "Weibliche Stimme, Anfang siebzig, weich, hoch, verträumt und abwesend, langsam, freundlich, leise, eine demente alte Dame, wie in einem Kinofilm, akzentfreies Hochdeutsch.",
  "Sind Sie das Radio? Sie sind aber leise heute. Der nette Herr kommt jeden Abend. Er weint im Auto. Er denkt, ich sehe es nicht."),
}

# Das Modell trifft Geschlecht und Alter mit englischer Beschreibung zuverlässiger; Durchgänge ab 5 benutzen diese.
EN = {
 "brandis": "Adult male voice, a man in his mid-forties, medium-low pitch, warm but hoarse with exhaustion, tired doctor with dry irony, quick natural pace, close to the microphone, calm movie acting, native German speaker.",
 "wenning": "Old male voice, a man in his early seventies, deep soft baritone, warm, soothing, slow, old-fashioned politeness, kind authority, calm movie acting, native German speaker.",
 "mila": "Young female voice, a twenty-year-old woman, clear bright high pitch, quick, direct, lively but serious, natural movie acting, native German speaker.",
 "dana": "Female voice, a woman in her late thirties, raspy smoker's voice, low female pitch, quick, defensive, exhausted working-class nurse, natural movie acting, native German speaker.",
 "engelhardt": "Mature female voice, a woman in her early fifties, low alto female pitch, dry, calm, laconic, authoritative police detective, little melody, natural movie acting, native German speaker.",
 "rottmann": "Adult male voice, a man in his mid-fifties, smooth light baritone, polished, smiling salesman, self-satisfied, medium pace, natural movie acting, native German speaker.",
 "henneberger": "Mature female voice, a woman in her late fifties, high firm female pitch, strict, clipped, correct, brisk, cold office manager, natural movie acting, native German speaker.",
 "sommer": "Very old female voice, a frail woman in her mid-eighties, thin, slightly trembling high female pitch, slow, polite, careful pronunciation, natural movie acting, native German speaker.",
 "brueckner": "Very old male voice, a man in his late seventies, frail, brittle, friendly, slow storyteller, natural movie acting, native German speaker.",
 "helga": "Old female voice, a woman in her early seventies, soft, high, dreamy, absent-minded, gentle and slow, slightly childlike, natural movie acting, native German speaker.",
}

def f0(y, sr):
    """Median der Grundfrequenz mit YIN (kumulierte normierte Differenz), nur stimmhafte Stellen."""
    if sr != 16000:  # grob auf 16 kHz
        n = int(len(y) * 16000 / sr); y = np.interp(np.arange(n) * sr / 16000, np.arange(len(y)), np.convolve(y, np.ones(2) / 2, "same")); sr = 16000
    W, lo, hi = 640, sr // 420, sr // 62; out = []; g = np.abs(y).max()
    for i in range(0, len(y) - W - hi, 320):
        x = y[i:i + W + hi]
        if np.sqrt((x ** 2).mean()) < .06 * g: continue
        d = np.array([((x[:W] - x[t:t + W]) ** 2).sum() for t in range(hi)]); c = np.ones(hi); c[1:] = d[1:] * np.arange(1, hi) / np.maximum(np.cumsum(d[1:]), 1e-9)
        k = next((t for t in range(lo, hi - 1) if c[t] < .15 and c[t] <= c[t + 1]), None)
        if k: out.append(sr / k)
    return float(np.median(out)) if len(out) > 5 else 0

def main():
    names = [a for a in sys.argv[1:] if a in F] or list(F)
    seeds = [int(x) for x in (sys.argv[sys.argv.index("--seeds") + 1] if "--seeds" in sys.argv else "1,2,3,4,5,6").split(",")]
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    os.makedirs(P("proben"), exist_ok=True); os.makedirs(P("vorlagen"), exist_ok=True)
    m = Qwen3TTSModel.from_pretrained(glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-VoiceDesign/snapshots/*"))[0], device_map="cuda:0", dtype=torch.bfloat16)
    for n in names:
        for s in seeds:
            f = P("proben", f"{n}_{s}.wav")
            if os.path.exists(f): continue
            torch.manual_seed(s); w, sr = m.generate_voice_design(text=F[n][2], language="German", instruct=EN[n] if s >= 5 else F[n][1]); sf.write(f, w[0], sr)
    del m; torch.cuda.empty_cache()
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3", device="cuda", compute_type="int8_float16", local_files_only=True) if torch.cuda.is_available() else WhisperModel("large-v3", device="cpu", compute_type="int8", local_files_only=True)
    wahl_p = P("proben", "wahl.json"); wahl = json.load(open(wahl_p)) if os.path.exists(wahl_p) else {}
    nor = lambda t: re.sub(r"\W", "", t.lower())
    for n in names:
        best = None
        for s in sorted(int(re.search(r"_(\d+)\.wav$", x)[1]) for x in glob.glob(P("proben", n + "_*.wav"))):
            f = P("proben", f"{n}_{s}.wav"); y, sr = sf.read(f); h = f0(y, sr); L = len(y) / sr
            import librosa; t = " ".join(x.text for x in wm.transcribe(librosa.resample(y.astype(np.float32), orig_sr=sr, target_sr=16000), language="de")[0]); q = difflib.SequenceMatcher(None, nor(F[n][2]), nor(t), autojunk=False).ratio()
            score = q * 3 - abs(np.log2(max(h, 1) / F[n][0])) * 2.5 - max(0, L - len(F[n][2]) / 11) * .15
            print(f"{n} {s}: {L:.1f}s {h:.0f} Hz (Ziel {F[n][0]}) Text {q:.2f} Punkte {score:.2f}", flush=True)
            if best is None or score > best[0]: best = (score, s)
        s = wahl[n] if "--wahl" in sys.argv and n in wahl else best[1]; wahl[n] = s
        shutil.copy(P("proben", f"{n}_{s}.wav"), P("vorlagen", n + ".wav")); open(P("vorlagen", n + ".txt"), "w", encoding="utf8").write(F[n][2])
        print(n, "->", s, flush=True)
    json.dump(wahl, open(wahl_p, "w"), indent=1)

if __name__ == "__main__": main()
