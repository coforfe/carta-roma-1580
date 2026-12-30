"""Edición v3 (no es una prueba): la cifra v2 leída con Cp.30 y comparada con el descifrado de la época v2.
También: cuánto coincide con Cp.30 la tabla que sacamos en la v2, los cambios de la copia y el orden de las palabras con número.
Uso: python3 -I analisis/edicion_1580_v3.py .   Escribe resultados/edicion_v3.txt."""
import difflib
import re
import sys
import unicodedata
from collections import Counter
from itertools import combinations
from math import factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tabla_cp30 as K

R = Path(sys.argv[1]).resolve() / "resultados"
PARR = ("al virrey de nap(ole)s escriui", "y en lo q", "jacobo boncompano")


def llana(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ñ", "n"))
    s = "".join(c for c in s if c.isalpha())
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("h", "")
    return re.sub(r"(.)\1", lambda m: m[0] if m[1] in "aeiou" else m[1], s)


def cifra(f):
    ren = [l.split()[1:] for l in (R / f).read_text(encoding="utf-8").splitlines() if l.startswith("C ")]
    seg, act = [], []
    for r in ren:
        for g in r[1:]:
            if g == "!":
                seg.append(act)
                act = []
            elif g != "§":
                act.append(g)
    assert len(seg) == 6 and not act
    return ren, {"A": seg[0], "B": seg[1] + seg[2] + seg[3], "C": seg[4], "D": seg[5]}


def claro(f, limpia):
    par = [[]]
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        if l.startswith("G "):
            t = l.split(" ", 2)[2].strip()
            if t.startswith(PARR):
                par.append([])
            par[-1].append(limpia(t))
    assert len(par) == 4
    return dict(zip("ABCD", ("".join(p for p in x) for x in par)))


def l2(t):
    return llana(re.sub(r"\[[^\]]*\]", " ", t))


def medir(cif, cla):
    out, tot, ig = {}, 0, 0
    for t in "ABCD":
        a, b = llana("".join(K.leer(g)[1] for g in cif[t])), cla[t]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        n = sum(m.size for m in sm.get_matching_blocks())
        dif = [(a[max(0, i - 6):i], a[i:j], b[k:l], a[j:j + 6]) for op, i, j, k, l in sm.get_opcodes() if op != "equal"]
        out[t] = (n / len(b), len(b), dif)
        tot += len(b)
        ig += n
    return ig / tot, tot, out


r1, c1 = cifra("cifra_v1.txt")
r2, c2 = cifra("cifra_v2.txt")
v2 = claro("claro_v2.txt", l2)
lin = ["# Edición v3 (analisis/edicion_1580_v3.py): cifra_v2.txt leída con Cp.30 (analisis/tabla_cp30.py). Es edición, no prueba: la copia v2 se hizo con la clave a la vista.", ""]
g2 = [g for t in "ABCD" for g in c2[t]]
cl = Counter(K.leer(g)[0] for g in g2)
lin += [f"grupos: {len(g2)}; sílabas {cl['S']}, palabras {cl['P']}, sin valor {cl['N']}; con duda de lectura: {sum('?' in g for g in g2)}", ""]
lin += ["## Letras del descifrado de la época que salen en su orden (claro_v2.txt; sin h, letras dobles, ni diferencia entre u/v, i/j/y)"]
for nom, cif in (("copia v1, sin tocar", c1), ("copia v2, repasada en la foto", c2)):
    x, n, d = medir(cif, v2)
    lin.append(f"{nom}: {x:.3f} de {n} letras  (" + ", ".join(f"{t} {d[t][0]:.3f}" for t in "ABCD") + ")")
lin += ["", "## Lo que aún difiere entre la cifra v2 y el descifrado (contexto · cifra → descifrado · contexto)"]
for t in "ABCD":
    lin += [f"{t}: {p}·{a or '∅'} → {b or '∅'}·{s}" for p, a, b, s in medir(c2, v2)[2][t][2]]

# la tabla de la v2 no se vuelve a sacar: se leen los valores que dejó escritos en edicion_v2.txt
viejo = [tuple(x.rsplit("=", 1)) for l in (R / "edicion_v2.txt").read_text(encoding="utf-8").splitlines() if l.startswith("grupo=valor: ")
         for x in l[len("grupo=valor: "):].split("  ") if x]
ALIAS = {"1te": "11e", "1H": "11+", "1H=": "11i=", "117.": "11i", "117=": "11i=", "117^": "11i^", "141": "14i", "167": "16i", "231": "23i", "71": "7i",
         "pt": "p+", "pe": "pe", "14s*": "145*", "ss.": "55."}
n = Counter()
dis = Counter()
palabras_sin = 0
for g, a in viejo:
    if g in ("?", "^", "con", "rasgo]"):       # ilegibles en la copia v1: no son grupos
        continue
    a = a.replace("∅", "")
    palabras_sin += not a and ALIAS.get(g, g) in K.PALABRAS
    k, b = K.leer(ALIAS.get(g, g))
    q = "=" if llana(a) == llana(b) else ("sin valor en la v2" if not a else "sin valor en Cp.30" if k == "N" else "distinto")
    n[q] += 1
    if q != "=":
        dis[f"{g}: v2 «{a or '∅'}», Cp.30 «{b or '∅'}»"] += 1
lin += ["", "## La tabla de la v2 (sacada de esta carta) frente a Cp.30, grupo a grupo, sobre la copia v1",
        f"mismo valor: {n['=']} de {sum(n.values())}; sin valor en la v2: {n['sin valor en la v2']}; sin valor en Cp.30: {n['sin valor en Cp.30']}; distinto: {n['distinto']}. De los que no tenían valor en la v2, {palabras_sin} son palabras enteras (sin contar los grupos ilegibles de la copia v1)"]
lin += [f"  {c}  {x}" for x, c in sorted(dis.items(), key=lambda z: (-z[1], z[0]))]

lin += ["", "## Palabras con número, en orden de número (alfabeto de la época: u = v, ç = c; Farnesio, tabla v3 de coforfe/carta-farnesio-1580)"]
FAR = {"52": "antes", "66": "aun", "82": "campana", "98": "cauallo", "6*": "pero", "7*": "persona", "11*": "placa", "12*": "platica", "21*": "porque", "38*": "prudencia",
       "41*": "qual", "44*": "quando", "58*": "remedio", "70*": "rey", "87*": "senor", "89*": "seruicio", "95*": "soldado", "113*": "tambien", "117*": "termino",
       "118*": "tiempo", "133*": "uerdad"}
ROMA = {k.rstrip(".+"): v for k, v in K.PALABRAS.items() if k[0].isdigit()}
ROMA["145*"], ROMA["137*"], ROMA["72*"] = "uuestra magestad", "uirrei", "rey de portugal"
for nom, cruz in (("sin cruz", False), ("con cruz", True)):
    for quien, dic in (("solo esta carta", ROMA), ("con las de Farnesio (EST,LEG,1416,225)", {**FAR, **ROMA})):
        s = sorted((int(k.rstrip("*")), v) for k, v in dic.items() if k.endswith("*") == cruz)
        pares = list(combinations(s, 2))
        ok = sum(a[1] < b[1] for a, b in pares)
        lin.append(f"{nom}, {quien}: {ok} de {len(pares)} parejas en orden; {len(s)} palabras" + (f", 1 orden posible de {factorial(len(s))}" if ok == len(pares) else ""))
        if "Farnesio" in quien:
            lin.append("   " + ", ".join(f"{a} {b}" for a, b in s))

lin += ["", "## Renglón a renglón (· separa grupos; {palabra} = grupo que vale una palabra)"]
c = Counter()
for r in r2:
    c[r[0]] += 1
    lin.append(f"{r[0]}.{c[r[0]]:02d}  " + "·".join(("{" + K.leer(g)[1] + "}") if K.leer(g)[0] == "P" else K.leer(g)[1] for g in r[1:] if g not in "§!"))
lin += ["", "## Cambios de la copia v1 a la v2, por renglón"]
c = Counter()
nc = 0
for a, b in zip(r1, r2):
    c[a[0]] += 1
    x, y = [g.replace("?", "") if g != "?" else g for g in a[1:]], [g.replace("?", "") for g in b[1:]]
    x = [ALIAS.get(g, g) for g in " ".join(x).replace("?[7 con rasgo]", "?").replace("[7 con rasgo]", "?").split()]
    cam = [f"{' '.join(x[i:j]) or '∅'} → {' '.join(y[k:l]) or '∅'}" for op, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes() if op != "equal"]
    nc += len(cam)
    if cam:
        lin.append(f"{a[0]}.{c[a[0]]:02d}  " + "; ".join(cam))
lin.insert(3, f"lugares cambiados de la copia v1 a la v2, sin contar los signos escritos de otra forma (11e por «1te», 16i por «167»…): {nc}")
(R / "edicion_v3.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
