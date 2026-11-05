from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

SRC       = "original.jpeg"
QR        = "qr_whatsapp.png"
PRECIO    = "PRECIO_AQUI"
CPU       = "AMD Ryzen 5 5600X AM4 3.7GHz"
COOLING   = "Líquida (AIO)"
UBICACION = "Entrega en Puebla, Pue."
VALIDO    = "Oferta válida hasta el 9 de noviembre"

W, H = 1080, 1920
NAVY, TEAL, YELLOW, INK = (15, 38, 56), (35, 110, 145), (255, 196, 0), (25, 35, 45)

def font(name, size):
    for p in (f"/System/Library/Fonts/Supplemental/{name}.ttf", f"/Library/Fonts/{name}.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def fit(d, text, name, size, maxw):
    while size > 14 and d.textlength(text, font=font(name, size)) > maxw:
        size -= 2
    return font(name, size)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

HH = 330
grad = Image.new("RGB", (W, HH))
gd = ImageDraw.Draw(grad)
for y in range(HH):
    t = y / HH
    gd.line([(0, y), (W, y)], fill=(int(30 + 30 * t), int(95 + 50 * t), int(130 + 40 * t)))
mask = Image.new("L", (W, HH), 0)
ImageDraw.Draw(mask).ellipse((-380, -900, W + 380, HH), fill=255)
img.paste(grad, (0, 0), mask)
d.text((W // 2, 115), "PC GAMER", font=font("Impact", 170), fill="white", anchor="mm")
d.text((W // 2, 232), "LISTA PARA EDITAR, RENDERIZAR Y JUGAR",
       font=fit(d, "LISTA PARA EDITAR, RENDERIZAR Y JUGAR", "Arial Bold", 36, 760),
       fill="white", anchor="mm")

photo = Image.open(SRC).convert("RGB").crop((50, 430, 1030, 1450))
ch = 760
cw = round(photo.width * ch / photo.height)
photo = photo.resize((cw, ch), Image.LANCZOS)
cx, cy = (W - cw) // 2, 285

sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((cx + 8, cy + 14, cx + cw + 8, cy + ch + 14), radius=36, fill=(0, 0, 0, 70))
sh = sh.filter(ImageFilter.GaussianBlur(14))
img.paste(sh, (0, 0), sh)

m = Image.new("L", (cw, ch), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=36, fill=255)
img.paste(photo, (cx, cy), m)
d = ImageDraw.Draw(img)
d.rounded_rectangle((cx, cy, cx + cw - 1, cy + ch - 1), radius=36, outline=TEAL, width=4)

d.rounded_rectangle((120, 925, 600, 1035), radius=30, fill=YELLOW, outline="white", width=6)
d.text((360, 962), "RECIBO OFERTAS", font=font("Impact", 46), fill=INK, anchor="mm")
d.text((360, 1006), "Escríbeme por WhatsApp", font=font("Arial Bold", 26), fill=INK, anchor="mm")

txt = "Ideal para DaVinci Resolve · Premiere · Blender · Unreal"
d.text((W // 2, 1085), txt, font=fit(d, txt, "Arial Bold", 34, 980), fill=TEAL, anchor="mm")

specs = [
    ("PROCESADOR", CPU),
    ("MEMORIA RAM", "32 GB"),
    ("ALMACENAMIENTO", "SSD 1 TB"),
    ("TARJETA GRÁFICA", "ASUS GeForce RTX 4060 · 8 GB"),
    ("REFRIGERACIÓN", COOLING),
    ("SISTEMA", "Windows 11 Pro"),
]
y = 1130
for i, (label, value) in enumerate(specs):
    if i % 2 == 0:
        d.rounded_rectangle((50, y, 1030, y + 66), radius=14, fill=(236, 245, 249))
    d.text((75, y + 33), label, font=font("Arial Bold", 24), fill=TEAL, anchor="lm")
    d.text((390, y + 33), value, font=fit(d, value, "Arial Bold", 38, 620), fill=INK, anchor="lm")
    y += 74

d.rectangle((0, 1600, W, H), fill=NAVY)
d.text((60, 1688), "ESCANEA Y PREGUNTA", font=fit(d, "ESCANEA Y PREGUNTA", "Impact", 58, 660), fill=YELLOW, anchor="lm")
d.text((60, 1750), "Respuesta directa por WhatsApp", font=font("Arial", 32), fill="white", anchor="lm")
d.text((60, 1815), VALIDO, font=fit(d, VALIDO, "Arial Bold", 32, 660), fill="white", anchor="lm")
d.text((60, 1862), UBICACION, font=font("Arial", 30), fill=(190, 210, 225), anchor="lm")

d.rounded_rectangle((750, 1625, 1030, 1905), radius=18, fill="white")
qr = Image.open(QR).convert("RGB").resize((250, 250), Image.NEAREST)
img.paste(qr, (765, 1640))

img.save("anuncio_pc_gamer.png")

LW, LH = 2550, 3300
page = Image.new("RGB", (LW, LH), "white")
big = img.resize((round(W * LH / H), LH), Image.LANCZOS)
page.paste(big, ((LW - big.width) // 2, 0))
page.save("anuncio_pc_gamer_carta.pdf", resolution=300)
print("Listo: anuncio_pc_gamer.png y anuncio_pc_gamer_carta.pdf")
