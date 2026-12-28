"""Parte la cifra y el descifrado de la época en cuatro tramos para la prueba 2. Uso: python3 -I analisis/partir_tramos.py .

Regla (decidida el 2026-12-28 solo con longitudes, sin alinear nada):
- la cifra se corta en sus marcas de fin de párrafo «!»; el claro, en sus párrafos (sangrías de 37r-37v);
- los segmentos de cifra 1 | 2-4 | 5 | 6 (96 | 335 | 97 | 179 grupos) casan con los párrafos del claro 1 | 2-3 | 4 | 5
  (86 | 339 | 105 | 185 grupos esperados a 2,13 letras por grupo): tramos A, B, C y D;
- en el claro, la abreviatura «q» se escribe «que» y «aunq», «aunque» (la cifra va por sílabas y no abrevia, inferido);
  lo que está entre corchetes ([?], [illmo?], [acerca tachado]) se quita;
- «§» y «!» no son signos de cifra y no entran.
Escribe resultados/pares_prueba2.txt (A, B, C: entrenamiento) y resultados/apartada_prueba2.txt (D: apartado).
"""
import re
import sys
from pathlib import Path

R = Path(sys.argv[1]).resolve() / "resultados"
gs = []
for ln in (R / "cifra_v1.txt").read_text(encoding="utf-8").splitlines():
    if ln.startswith("C "):
        gs += ln.split()[2:]
segs = [[]]
for g in gs:
    if g == "!":
        segs.append([])
    elif g != "§":
        segs[-1].append(g)
segs = [s for s in segs if s]
assert [len(s) for s in segs] == [96, 106, 72, 157, 97, 179]
cif = {"A": segs[0], "B": segs[1] + segs[2] + segs[3], "C": segs[4], "D": segs[5]}
G = [ln.split(" ", 2)[2].strip() for ln in (R / "claro_v1.txt").read_text(encoding="utf-8").splitlines() if ln.startswith("G ")]
par = [[]]
for l in G:
    if l.startswith(("al virrey de naples escriui", "y en lo q toca", "jacobo boncompano")):
        par.append([])
    par[-1].append(l)
assert len(par) == 4


def limpia(l):
    l = re.sub(r"\[[^\]]*\]", " ", l)
    l = re.sub(r"\baunq\b", "aunque", l)
    return re.sub(r"\bq\b", "que", l)


cla = dict(zip("ABCD", par))
for nombre, tramos in (("pares_prueba2.txt", "ABC"), ("apartada_prueba2.txt", "D")):
    out = [f"# Generado por analisis/partir_tramos.py desde cifra_v1.txt y claro_v1.txt. Tramos {', '.join(tramos)}."]
    for t in tramos:
        g = cif[t]
        out += [f"C {t} " + " ".join(g[i:i + 20]) for i in range(0, len(g), 20)]
        out += [f"G {t} {limpia(l)}" for l in cla[t]]
    (R / nombre).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(nombre, {t: len(cif[t]) for t in tramos})
