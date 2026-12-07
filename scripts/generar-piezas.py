#!/usr/bin/env python3
"""Genera las piezas gráficas con QR: tarjeta, post y story de Instagram. Uso: python3 scripts/generar-piezas.py [URL]  (requiere: pip install segno pillow)"""
import sys, io, segno
from PIL import Image, ImageDraw, ImageFont, ImageFilter
URL = sys.argv[1] if len(sys.argv) > 1 else "https://luisvidel2012-ship-it.github.io/APP-CITA-DRA-KARINA-CASTILLO/"
F = "assets/fonts/ttf/"
serif = lambda s: ImageFont.truetype(F + "dm-serif-display-400.ttf", s)
sans = lambda s, w=700: ImageFont.truetype(F + f"nunito-sans-{w}.ttf", s)
CIR, ROSA, SUAVE = (56,16,72), (210,60,114), (110,74,108)
logo = Image.open("assets/img/logo-kc-transparente.png").convert("RGBA")
hojas = Image.open("assets/img/hojas-lavanda.png").convert("RGBA")
foto = Image.open("assets/img/dra-karina-castillo.jpg").convert("RGB")

def fondo(w, h):
    g = Image.new("RGB", (w, h)); px = g.load()
    top, mid, bot = (252,228,236), (251,217,230), (250,206,223)
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(top[i]+(mid[i]-top[i])*t/.55) if t < .55 else int(mid[i]+(bot[i]-mid[i])*(t-.55)/.45) for i in range(3))
        for x in range(w): px[x, y] = c
    return g.convert("RGBA")

def qr_img(size):
    buf = io.BytesIO(); segno.make(URL, error="h").save(buf, kind="png", scale=20, dark="#381048", light="#ffffff", border=0)
    return Image.open(buf).convert("RGB").resize((size, size), Image.NEAREST)

def tarjeta_qr(canvas, x, y, size, pad):
    sh = Image.new("RGBA", canvas.size, (0,0,0,0)); d = ImageDraw.Draw(sh)
    d.rounded_rectangle((x+4, y+14, x+size+2*pad, y+size+2*pad+14), 36, fill=(122,28,84,70))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(canvas); d.rounded_rectangle((x, y, x+size+2*pad, y+size+2*pad), 36, fill="white")
    canvas.paste(qr_img(size), (x+pad, y+pad))

def hoja(canvas, w, x, y, ang, op=.55):
    h = hojas.resize((w, int(hojas.height*w/hojas.width))).rotate(ang, expand=True, resample=Image.BICUBIC)
    a = h.getchannel("A").point(lambda v: int(v*op)); h.putalpha(a); canvas.alpha_composite(h, (x, y))

def pegar_logo(canvas, w, x, y):
    l = logo.resize((w, int(logo.height*w/logo.width)), Image.LANCZOS); canvas.alpha_composite(l, (x, y)); return l.height

def centrado(d, y, texto, f, fill, W):
    d.text(((W - d.textlength(texto, font=f))/2, y), texto, font=f, fill=fill)

# ---- Tarjeta (horizontal 3,5×2 in a 300 dpi → 1050×600)
def tarjeta():
    W, H = 1050, 600; c = fondo(W, H)
    hoja(c, 150, 860, -40, 20); hoja(c, 120, -30, 470, -150)
    pegar_logo(c, 400, 60, 50)
    d = ImageDraw.Draw(c)
    d.text((60, 215), "Agenda tu", font=serif(66), fill=CIR)
    d.text((60, 285), "evaluación", font=serif(66), fill=ROSA)
    d.text((60, 385), "Ginecología · Fertilidad", font=sans(28, 700), fill=SUAVE)
    d.text((60, 425), "Cirugía Mínimamente Invasiva", font=sans(28, 700), fill=SUAVE)
    d.text((60, 500), "Antofagasta · Escanea para pedir hora", font=sans(24, 400), fill=ROSA)
    tarjeta_qr(c, 640, 110, 300, 28)
    d.text((640+164-d.textlength("Escanea aquí", font=sans(26,800))/2, 480), "Escanea aquí", font=sans(26, 800), fill=CIR)
    c.convert("RGB").save("compartir/tarjeta-qr.png", dpi=(300,300))
    c.convert("RGB").save("compartir/tarjeta-qr.pdf", resolution=300)

# ---- Instagram (post 4:5 y story 9:16)
def insta(W, H, nombre, story):
    c = fondo(W, H); d = ImageDraw.Draw(c)
    hoja(c, 330, W-250, -90, 18); hoja(c, 280, -90, H-520, -150)
    top = 150 if story else 70
    lh = pegar_logo(c, 560, (W-560)//2, top)
    y = top + lh + (70 if story else 40)
    for t, col in (("Cuidarte", CIR), ("empieza por ser", ROSA), ("escuchada.", ROSA)):
        centrado(d, y, t, serif(112 if story else 94), col, W); y += 128 if story else 108
    y += 20
    for t in ("Sin prisa y sin juicios.", "Una consulta ginecológica cercana, pensada para ti."):
        centrado(d, y, t, sans(38 if t.startswith("Sin") else 33, 800 if t.startswith("Sin") else 700), CIR, W); y += 52
    y += 26
    q = 420 if story else 380; pad = 34
    tarjeta_qr(c, (W-q-2*pad)//2, y, q, pad); y += q + 2*pad + 28
    centrado(d, y, "Escanea para agendar tu hora", sans(38, 800), CIR, W); y += 56
    centrado(d, y, "Ginecología · Fertilidad · Cirugía Mínimamente Invasiva", sans(27, 400), SUAVE, W)
    if story:
        centrado(d, H-210, "Antofagasta", sans(34, 800), ROSA, W)
    c.convert("RGB").save(f"compartir/{nombre}.png")

tarjeta(); insta(1080, 1350, "instagram-post-qr", False); insta(1080, 1920, "instagram-story-qr", True)
print("Piezas generadas para", URL)
