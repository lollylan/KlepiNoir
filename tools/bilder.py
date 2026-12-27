# Bild- und Clip-Bausteine für Klepi Noir über das lokale ComfyUI (Qwen-Image 2.1, MiniMax H3).
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/werbespot/scripts"))
import comfy
from comfy import G, inp, run
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = lambda *a: os.path.join(ROOT, "produktion", "bilder", *a)
KREF = os.path.expanduser("~/Documents/Werbespots/KlepiSpiel/film2/ref/")

def qwen(prompt, seed, refs=(), w=1536, h=864, steps=25):
    """w=0: Bearbeitung des ersten Referenzbildes in dessen Größe (sonst verschiebt sich der Ausschnitt)."""
    g = G(); m = g("UNETLoader", unet_name="qwen_image_2.1_int8_convrot.safetensors", weight_dtype="default")
    c = g("CLIPLoader", clip_name="qwen3vl_8b_int8_convrot.safetensors", type="qwen_image", device="default"); v = g("VAELoader", vae_name="qwen_image_2.1_vae_bf16.safetensors")
    im = {f"images.image_{i + 1}": g("LoadImage", image=inp(r))() for i, r in enumerate(refs)}
    e = g("TextEncodeQwenImage21", clip=c(), prompt=prompt, negative_prompt="", resolution=1024, vae=v(), **im)
    k = g("KSampler", model=m(), positive=e(0), negative=e(1), latent_image=e(2) if not w else g("EmptyLatentImage", width=w, height=h, batch_size=1)(), seed=seed, steps=steps, cfg=1, sampler_name="euler", scheduler="simple", denoise=1)
    g("SaveImage", images=g("VAEDecode", samples=k(), vae=v())(), filename_prefix="klepinoir/bild"); return g

def h3(prompt, sec, seed, first, w=1344, h=768):
    return comfy.h3(prompt, first, sec, seed, w, h)
