# Zettel, Pläne und Schilder, die im Spiel hängen: aus Schrift gesetzt statt vom Bildmodell. Ziel produktion/texturen.
# Übernimmt außerdem die Kulissenbilder aus produktion/bilder/kulisse als Texturen.
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = lambda n: os.path.join(ROOT, "produktion", "texturen", n)
W = "C:/Windows/Fonts/"; ft = lambda n, s: ImageFont.truetype(W + n, s); HAND, SAUBER, FETT = "segoepr.ttf", "segoeui.ttf", "segoeuib.ttf"
R = random.Random(4)
def blatt(w, h, c=(231, 224, 203)):
    im = Image.new("RGB", (w, h), c); n = Image.effect_noise((w, h), 14).convert("RGB"); return Image.blend(im, n, .05)
def sp(im, n, q=90): im.convert("RGB").save(T(n + ".jpg"), quality=q)

im = blatt(800, 1000); d = ImageDraw.Draw(im); d.text((40, 30), "Dienstplan  November", font=ft(FETT, 50), fill=(35, 32, 30)); T0 = ["Mo", "Di", "Mi", "Do", "Fr"]
for i, t in enumerate(T0): d.text((300 + i * 98, 120), t, font=ft(FETT, 36), fill=(35, 32, 30))
for r, (n, k) in enumerate((("Dr. Brandis", "xxxxx"), ("Dr. Wenning", " x x "), ("Fr. Henneberger", "xxxxx"), ("Mila", "xxxxB"), ("Labor", "x x x"), ("Hausbesuche", " W W "))):
    y = 190 + r * 105; d.line((30, y - 14, 770, y - 14), fill=(60, 55, 50), width=2); d.text((40, y + 10), n, font=ft(HAND, 32), fill=(30, 40, 90))
    for i, c in enumerate(k):
        if c != " ": d.text((312 + i * 98, y + 4), c if c != "x" else "X", font=ft(HAND, 40), fill=(30, 40, 90))
for i in range(6): d.line((285 + i * 98, 110, 285 + i * 98, 806), fill=(60, 55, 50), width=2)
d.text((40, 850), "Vor 7:15 Uhr ist niemand im Haus.", font=ft(HAND, 32), fill=(120, 30, 25)); d.text((40, 910), "G. Henneberger", font=ft(HAND, 34), fill=(30, 40, 90)); sp(im, "dienstplan")

im = blatt(1300, 860, (238, 240, 240)); d = ImageDraw.Draw(im); d.text((30, 18), "TOURENPLAN  SANDERAU", font=ft(FETT, 48), fill=(30, 30, 32)); N = ["Sommer", "Brückner", "Hofmann", "Seitz", "Endres", "Lutz", "Kolb", "Baumann", "Pfister", "Weigand"]
for i in range(8): d.line((30 + i * 176, 100, 30 + i * 176, 830), fill=(150, 150, 155), width=3)
for j in range(9): d.line((30, 100 + j * 91, 1262, 100 + j * 91), fill=(150, 150, 155), width=3)
for i, t in enumerate(["", "Mo", "Di", "Mi", "Do", "Fr", "Sa/So"]): d.text((60 + i * 176, 120), t, font=ft(FETT, 38), fill=(30, 30, 32))
for j in range(7):
    d.text((46, 208 + j * 91), ["6:20", "6:45", "7:15", "8:00", "12:00", "18:00", "19:30"][j], font=ft(FETT, 34), fill=(30, 30, 32))
    for i in range(6):
        if j == 0 or R.random() < .82: d.text((214 + i * 176, 204 + j * 91), "Sommer" if j == 0 else R.choice(N), font=ft(HAND, 28), fill=R.choice([(20, 40, 120), (150, 30, 25), (20, 90, 50)]))
sp(im, "tourenplan")

im = blatt(520, 760, (240, 234, 214)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 520, 120), fill=(120, 34, 26)); d.text((130, 24), "NOVEMBER", font=ft(FETT, 50), fill=(240, 234, 214)); d.text((150, 170), "18", font=ft(FETT, 230), fill=(35, 32, 30)); d.text((150, 480), "Mittwoch", font=ft(FETT, 52), fill=(35, 32, 30))
for k in range(9): x = 60 + k * 45; d.polygon([(x, 120), (x + 25, 120), (x + 14, 120 + R.randint(8, 22))], fill=(222, 214, 192))
g = Image.new("L", im.size, 0); ImageDraw.Draw(g).text((58, 600), "Dr. kommt halb neun", font=ft(HAND, 42), fill=60); im.paste((190, 180, 156), mask=g); sp(im, "kalender")

im = blatt(600, 850); d = ImageDraw.Draw(im); d.text((30, 24), "Rückgabe Medikamente", font=ft(FETT, 38), fill=(35, 32, 30)); d.text((30, 74), "Verstorbene, zur Entsorgung", font=ft(SAUBER, 28), fill=(35, 32, 30))
for j in range(12): d.line((25, 130 + j * 56, 575, 130 + j * 56), fill=(120, 112, 100), width=2)
for j, (a, b, c) in enumerate((("12.8.", "Tabletten", "3"), ("30.8.", "Tropfen", "1"), ("14.9.", "Salbe", "2"), ("22.9.", "Tabletten", "5"), ("9.10.", "Pflaster", "4"), ("2.11.", "Insulinpen", "2"))): d.text((30, 134 + j * 56), a, font=ft(HAND, 27), fill=(30, 40, 90)); d.text((150, 134 + j * 56), b, font=ft(HAND, 27), fill=(30, 40, 90)); d.text((420, 134 + j * 56), c, font=ft(HAND, 27), fill=(30, 40, 90)); d.text((490, 134 + j * 56), "GH", font=ft(HAND, 27), fill=(30, 40, 90))
sp(im, "liste")

im = blatt(700, 1000, (242, 240, 232)); d = ImageDraw.Draw(im); y = 60
for z, s in (("E", 200), ("F P", 150), ("T O Z", 112), ("L P E D", 84), ("P E C F D", 62), ("E D F C Z P", 46), ("F E L O P Z D", 34)): f = ft(FETT, s); b = d.textlength(z, font=f); d.text((350 - b / 2, y), z, font=f, fill=(25, 25, 25)); y += int(s * 1.12) + 14
sp(im, "sehtafel")

im = blatt(700, 320, (236, 234, 226)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 700, 84), fill=(24, 44, 78)); d.text((24, 14), "MAINBLICK WOHNWERT", font=ft(FETT, 44), fill=(240, 240, 236)); d.text((24, 120), "Räumung", font=ft(FETT, 84), fill=(24, 24, 26)); d.text((24, 238), "Am Mainsteig 11, 3. OG", font=ft(SAUBER, 38), fill=(24, 24, 26)); sp(im, "aufkleber_raeumung")
im = blatt(300, 100, (240, 232, 205)); d = ImageDraw.Draw(im); d.text((52, 18), "K bis S", font=ft(HAND, 46), fill=(20, 80, 50)); sp(im, "k_bis_s")
im = blatt(140, 400, (240, 238, 230)); t = Image.new("RGB", (400, 140), (240, 238, 230)); ImageDraw.Draw(t).text((70, 34), "ABGÄNGE", font=ft(FETT, 54), fill=(25, 25, 28)); sp(t.rotate(90, expand=True), "abgaenge")
im = blatt(560, 380, (240, 232, 214)); d = ImageDraw.Draw(im); [d.text((26, 40 + k * 62), z, font=ft(HAND, 27), fill=(30, 40, 90)) for k, z in enumerate(("Ich bin wieder wach. Sag dem Kleinen:", "Zweiunddreißig war knapp.", "Ich gehe zur Polizei,", "sobald ich laufen kann.", "Dana"))]; sp(im, "karte_epilog")
im = blatt(420, 600, (238, 236, 222)); d = ImageDraw.Draw(im)
for i in range(0, 420, 20): d.line((i, 0, i, 600), fill=(196, 206, 214))
for i in range(0, 600, 20): d.line((0, i, 420, i), fill=(196, 206, 214))
for j, z in enumerate(("Irmgard, März", "Der Doktor war gerade da.", "Sie ist so müde.", "", "Montag", "Herr von Mainblick.", "Irmgard hat verkauft?")): d.text((26, 40 + j * 60), z, font=ft(HAND, 26), fill=(30, 40, 90))
sp(im, "telefonheft")
im = Image.new("RGB", (640, 440), (10, 22, 34)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 640, 54), fill=(28, 72, 104)); d.text((20, 8), "Anamnese", font=ft(FETT, 32), fill=(220, 235, 245))
for j in range(8): d.rectangle((24, 84 + j * 42, 24 + 120, 98 + j * 42), fill=(66, 104, 130)); d.rectangle((170, 84 + j * 42, 170 + R.randint(140, 420), 98 + j * 42), fill=(130, 170, 196))
sp(im, "akte")
im = Image.new("RGB", (920, 580), (240, 246, 255)); v = Image.new("L", im.size, 0); ImageDraw.Draw(v).rectangle((24, 24, 896, 556), fill=255); v = v.filter(ImageFilter.GaussianBlur(26)); im = Image.composite(im, Image.new("RGB", im.size, (150, 168, 196)), v); d = ImageDraw.Draw(im); d.line((460, 0, 460, 580), fill=(150, 160, 176), width=4); sp(im, "roentgen")

K = os.path.join(ROOT, "produktion", "bilder", "kulisse")
for n in os.listdir(K) if os.path.isdir(K) else []:
    im = Image.open(os.path.join(K, n)).convert("RGB"); n = n[:-4]
    if n == "titel": continue
    if n == "perser": w, h = im.size; im = im.crop((int(w * .014), int(h * .016), int(w * .986), int(h * .984)))
    if n in ("festung", "stadt", "mainufer"):  # Himmel oben ins Schwarze auslaufen lassen
        w, h = im.size; m = Image.new("L", (1, h)); m.putdata([int(min(1, max(0, (y / h - .02) / .30)) * 255) for y in range(h)]); im = Image.composite(im, Image.new("RGB", im.size, (2, 3, 9)), m.resize(im.size))
    sp(im, n, 88)
    if n == "festung": w, h = im.size; sp(im.crop((w // 2 - h * 2 // 3, 0, w // 2 + h * 2 // 3, h)).resize((720, 540)), "festung_klein")
