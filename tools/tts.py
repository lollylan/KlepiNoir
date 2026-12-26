# Vertont offene Sprechzeilen lokal mit Qwen3-TTS (Stimmklon je Figur).
#   PY=~/Documents/PraxisDefense-Werbung/tts-venv/Scripts/python.exe
#   node tools/stimmen.mjs && PYTHONUTF8=1 $PY tools/tts.py [stimme ...] [--seed 3] [--max 40] && node tools/stimmen.mjs
# Je Stimme braucht es produktion/stimmen/vorlagen/<stimme>.wav und .txt (5-15 s Sprechprobe mit genauem Wortlaut).
# Für "klepi" gilt ohne eigene Vorlage die feste Stimme aus dem Skill klepi-film.
# Aussprache: produktion/stimmen/aussprache.json, z. B. {"Klepi": "Klehpi"}; wird nur für die Vertonung ersetzt.
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
os.environ["HF_HUB_OFFLINE"] = "1"


def args():
    names, seed, limit = [], 1, None
    it = iter(sys.argv[1:])
    for a in it:
        if a == "--seed": seed = int(next(it))
        elif a == "--max": limit = int(next(it))
        else: names.append(a)
    return names, seed, limit


def vorlage(stimme):
    base = P("produktion", "stimmen", "vorlagen", stimme)
    if not os.path.exists(base + ".wav") and stimme == "klepi":
        base = os.path.expanduser("~/.claude/skills/klepi-film/assets/klepi/stimme")
    if not (os.path.exists(base + ".wav") and os.path.exists(base + ".txt")):
        return None
    return base + ".wav", open(base + ".txt", encoding="utf8").read().strip()


def mp3(path, audio, rate):
    import av, numpy as np
    os.makedirs(os.path.dirname(path), exist_ok=True)
    a = np.asarray(audio, dtype=np.float32)
    a = a / max(1e-6, float(np.abs(a).max())) * 0.89  # einheitlicher Spitzenpegel
    tmp = path + ".tmp"
    with av.open(tmp, "w", format="mp3") as out:
        st = out.add_stream("mp3", rate=rate)
        st.bit_rate = 96000
        frame = av.AudioFrame.from_ndarray((a * 32767).astype(np.int16)[None, :], format="s16", layout="mono")
        frame.sample_rate = rate
        for p in st.encode(frame): out.mux(p)
        for p in st.encode(None): out.mux(p)
    os.replace(tmp, path)


def main():
    names, seed, limit = args()
    todo = json.load(open(P("produktion", "stimmen", "offen.json"), encoding="utf8"))
    lex_path = P("produktion", "stimmen", "aussprache.json")
    lex = json.load(open(lex_path, encoding="utf8")) if os.path.exists(lex_path) else {}
    groups = {}
    for l in todo:
        if not names or l["voice"] in names: groups.setdefault(l["voice"], []).append(l)
    if not groups: return print("Nichts offen.")

    import torch
    from qwen_tts import Qwen3TTSModel
    snap = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-0.6B-Base/snapshots/*"))[0]
    cpu = bool(os.environ.get("KLEPI_CPU"))
    model = Qwen3TTSModel.from_pretrained(snap, device_map="cpu" if cpu else "cuda:0", dtype=torch.float32 if cpu else torch.bfloat16)

    for stimme, lines in groups.items():
        ref = vorlage(stimme)
        if not ref:
            print(f"{stimme}: keine Vorlage in produktion/stimmen/vorlagen, {len(lines)} Zeilen übersprungen"); continue
        prompt = model.create_voice_clone_prompt(ref_audio=ref[0], ref_text=ref[1])
        lines = lines[:limit] if limit else lines
        torch.manual_seed(seed)
        for k in range(0, len(lines), 8):
            part = lines[k:k + 8]
            texts = []
            for l in part:
                t = l["text"]
                for a, b in lex.items(): t = re.sub(rf"\b{re.escape(a)}\b", b, t)
                texts.append(t)
            wavs, rate = model.generate_voice_clone(text=texts, language=["German"] * len(part), voice_clone_prompt=prompt * len(part) if isinstance(prompt, list) else prompt)
            for l, w in zip(part, wavs):
                mp3(P("assets", "voice", l["key"] + ".mp3"), w, rate)
                print(l["key"], round(len(w) / rate, 2), "s", flush=True)


if __name__ == "__main__":
    main()
