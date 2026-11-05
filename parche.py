import re
s = open("build_ad.py", encoding="utf-8").read()
inicio = s.index("bx, by, r = 255, 935, 118")
fin = s.index('txt = "Ideal para')
nuevo = '''d.rounded_rectangle((120, 925, 600, 1035), radius=30, fill=YELLOW, outline="white", width=6)
d.text((360, 962), "RECIBO OFERTAS", font=font("Impact", 46), fill=INK, anchor="mm")
d.text((360, 1006), "Escríbeme por WhatsApp", font=font("Arial Bold", 26), fill=INK, anchor="mm")

'''
open("build_ad.py", "w", encoding="utf-8").write(s[:inicio] + nuevo + s[fin:])
print("Listo, insignia reemplazada")
