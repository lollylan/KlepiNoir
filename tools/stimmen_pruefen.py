# Hört alle Aufnahmen mit Whisper gegen und nennt auffällige (falscher Text, zu lang, zu kurz, Stille).
#   PYTHONUTF8=1 $PY tools/stimmen_pruefen.py [--loeschen]   schreibt produktion/stimmen/pruefung.json
# --loeschen entfernt auffällige Aufnahmen; danach stimmen.mjs und tts.py --seed N, bis nichts mehr auffällt.
import difflib, json, os, re, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = lambda *a: os.path.join(ROOT, *a)
os.environ["HF_HUB_OFFLINE"] = "1"

def main():
    lines = json.loads(subprocess.run(["node", "--input-type=module", "-e", "import {loadContent,allLines} from './tools/inhalt.mjs'; console.log(JSON.stringify(allLines(loadContent())))"], cwd=ROOT, capture_output=True, text=True, encoding="utf8").stdout)
    pf = P("produktion", "stimmen", "pruefung.json"); alt = json.load(open(pf, encoding="utf8")) if os.path.exists(pf) else {}
    import torch, av  # torch bringt die CUDA-Bibliotheken mit
    from faster_whisper import WhisperModel
    try: wm = WhisperModel("large-v3", device="cuda", compute_type="int8_float16", local_files_only=True); wm.transcribe(np.zeros(16000, np.float32), language="de")
    except Exception as e: print("ohne GPU:", e); wm = WhisperModel("large-v3", device="cpu", compute_type="int8", local_files_only=True)
    zahl = {"klehpi": "klepi", "kleppi": "klepi", "kläpi": "klepi", "klebi": "klepi", "clepi": "klepi", "ß": "ss", "ph": "f"}
    def nor(t):
        t = t.lower()
        for a, b in zahl.items(): t = t.replace(a, b)
        return re.sub(r"\W", "", t)
    bad = []
    for l in lines:
        f = P("assets", "voice", l["key"] + ".mp3")
        if not os.path.exists(f): continue
        st = os.stat(f); sig = f"{st.st_size}-{int(st.st_mtime)}"
        r = alt.get(l["key"])
        if not r or r["sig"] != sig:
            c = av.open(f); rs = av.AudioResampler("fltp", "mono", 16000); o = []
            for x in c.decode(audio=0): o += [y.to_ndarray() for y in rs.resample(x)]
            c.close(); y = np.concatenate(o, 1)[0].astype(np.float32); d = len(y) / 16000
            t = " ".join(x.text for x in wm.transcribe(y, language="de", beam_size=3, initial_prompt="Klepi, Doktor Brandis, Doktor Wenning, Henneberger, Mila, Engelhardt, Rottmann, Dana Kreß, Kilian, Pfeuffer, Dürr, Mainsteig.")[0]).strip()
            r = alt[l["key"]] = {"sig": sig, "dauer": round(d, 2), "gehoert": t, "treue": round(difflib.SequenceMatcher(None, nor(l["text"]), nor(t), autojunk=False).ratio(), 3)}
        n = len(l["text"]); r["text"] = l["text"]; soll = .5 + n / 14.5
        hat_zahl = bool(re.search(r"\d", r["gehoert"]))
        r["schlecht"] = bool(r["dauer"] > soll * 2.3 + .8 or r["dauer"] < n / 32 or (r["treue"] < (.8 if n > 25 else .62) and not (hat_zahl and r["treue"] > .15)))
        if r["schlecht"]: bad.append(l["key"]); print(l["key"], r["dauer"], r["treue"], "|", l["text"][:70], "|", r["gehoert"][:70], flush=True)
    json.dump(alt, open(pf, "w", encoding="utf8"), ensure_ascii=False, indent=0)
    print(len(lines), "Zeilen,", len(bad), "auffällig")
    if "--loeschen" in sys.argv:
        for k in bad: os.remove(P("assets", "voice", k + ".mp3"))

if __name__ == "__main__": main()
