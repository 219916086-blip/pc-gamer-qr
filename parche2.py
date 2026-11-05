s = open("build_ad.py", encoding="utf-8").read()
lineas = [l for l in s.split("\n")
          if not (l.startswith("d.text") and ("VALIDO" in l or "UBICACION" in l))]
s = "\n".join(lineas)
s = s.replace("(60, 1688)", "(60, 1720)").replace("(60, 1750)", "(60, 1795)")
open("build_ad.py", "w", encoding="utf-8").write(s)
print("Listo, textos eliminados")
