"""Prueba 1 (carta de Roma de 1580): ¿la clave sellada de Roma 1573, sin tocar, lee la cifra de 36v y 38r?

Uso:  python3 -I analisis/prueba_clave_1573.py . calibrar | comprobar

Datos: resultados/cifra_v1.txt (commit 18ae8d5) y resultados/claro_v1.txt (descifrado de la época, h. 37r-37v).
Clave: analisis/tabla_roma_1573.py, copia sin cambios de CartaRoma1573 (commit 4250a0f, SHA-256 3c593830…3761).

Paso de la notación de esta carta a la de 1573 (decidido por la forma del trazo, ANTES de aplicar la clave a esta cifra):
- marca detrás: «+» cruz → «+» (e); «.» punto → «-» palito corto (i); «e» cola y «s» cola alta → «s» cola larga (a);
  «b» lazo → «b» (o); «y» cola de y → sin marca.
- marca encima: «'» rasgo inclinado → «'» (u); «*» cruz y «:» dos puntos se quedan (1573 los usa en nulos y palabras);
  «^», «v», «=» y «_» no existen en 1573: se quitan (es lo que más ayuda a la clave: el grupo se lee con su número y su marca).
- letras en minúscula (pe, pt, sem…) pasan tal cual; «1H», «1te», «?», «§», «!» y lo ilegible no tienen valor.
- un grupo sin valor en 1573 se salta, como en la prueba 2 de CartaRoma1573.
Medida: «recuperado» (método de CartasNajera1521): parte de las letras del claro de la época que salen en orden en la lectura,
en trozos de 2 letras o más; las dos cadenas pasan antes por la misma normalización (v=u, y=j=i, ss=s, sin h salvo en «ch»).
Control negativo: 200 tablas barajadas (los valores de 1573 repartidos al azar entre los grupos de esta cifra).
Control positivo: un pasaje del Quijote del mismo largo que el claro, cifrado con la clave de 1573, con un 4 % de grupos
cambiados por otros al azar (la parte de grupos dudosos de esta transcripción), leído con la misma clave.
"""
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT / "analisis"))
import tabla_roma_1573 as T

SEED = 20350001
N_BARAJADAS = 200
RES = ROOT / "resultados"
PRE = "prueba1_clave_1573"
FASE = sys.argv[2]


def plano(s):
    s = unicodedata.normalize("NFD", s.replace("ñ", "n~").replace("ç", "z"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("n~", "ñ").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("ph", "f")
    s = re.sub(r"[^a-zñ]", "", s)
    s = re.sub(r"(?<!c)h", "", s)
    return re.sub(r"s+", "s", s)


def comparar(texto, claro):
    import difflib
    sm = difflib.SequenceMatcher(None, texto, claro, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks() if b.size >= 2) / max(1, len(claro))


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def a_1573(g):
    """Grupo de esta carta -> grupo en la notación de 1573 (o None si no tiene equivalente)."""
    g = g.replace("?", "")
    if not g or g.startswith("[") or g in ("§", "!") or g.startswith("1H") or g.startswith("1te"):
        return None
    if re.fullmatch(r"[a-z]+", g):
        return g
    m = re.fullmatch(r"(\d+)([e+.bys]?)([:]?)([\^v=']*)([*]?)([_]?)", g)
    if not m:
        m2 = re.fullmatch(r"(\d+)(.*)", g)
        if not m2:
            return None
        num, resto = m2[1], m2[2]
        det = next((c for c in resto if c in "e+.bys"), "")
        enc = "'" if "'" in resto else ""
        dos = ":" if ":" in resto else ""
        cruz = "*" if "*" in resto else ""
    else:
        num, det, dos, enc, cruz = m[1], m[2], m[3], ("'" if "'" in m[4] else ""), m[5]
    det = {"+": "+", ".": "-", "e": "s", "s": "s", "b": "b", "y": "", "": ""}[det]
    return num + det + enc + cruz + dos


def leer(grupos, val):
    return "".join(v for v in (val(g) for g in grupos) if v and "¿" not in v)


def cifra():
    gs = []
    for ln in (RES / "cifra_v1.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("C "):
            gs += ln.split()[2:]
    return gs


def claro():
    txt = " ".join(ln.split(" ", 2)[2] for ln in (RES / "claro_v1.txt").read_text(encoding="utf-8").splitlines() if ln.startswith("G "))
    return plano(re.sub(r"\[[^\]]*\]", " ", txt))


def barajadas(tipos, grupos, ref, n, semilla):
    r = random.Random(semilla)
    vals = [T.valor(t) for t in tipos]
    out = []
    for _ in range(n):
        v = vals[:]
        r.shuffle(v)
        d = dict(zip(tipos, v))
        out.append(comparar(plano(leer(grupos, d.get)), ref))
    return out


def cifrar_1573(texto, r):
    """Cifra un texto llano con la clave de 1573: consonante + vocal en un grupo; vocal suelta; consonante suelta."""
    inv_c = {v: k for k, v in sorted(T.BASE.items()) if k not in ("g",)}
    inv_v = {"a": "3", "e": "6", "o": "16", "i": "g", "u": "22"}
    marca = {"a": "s", "e": "+", "i": "-", "o": "b", "": ""}
    out, i = [], 0
    cons = sorted(inv_c, key=len, reverse=True)
    while i < len(texto):
        c = next((c for c in cons if texto.startswith(c, i)), None)
        if c:
            j = i + len(c)
            v = texto[j] if j < len(texto) and texto[j] in "aeiou" else ""
            if v == "u" and c != "qu":
                out.append(inv_c[c] + "'")
            else:
                out.append(inv_c[c] + marca[v] if v != "u" else inv_c[c])
            i = j + (1 if v else 0)
        elif texto[i] in inv_v:
            out.append(inv_v[texto[i]])
            i += 1
        else:
            i += 1
    return out


def quijote(largo, r):
    txt = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    a, b = txt.find("En un lugar de la Mancha"), txt.find("SEGUNDA PARTE DEL INGENIOSO")
    s = plano(txt[a:b]).replace("ñ", "n")
    i = r.randrange(0, len(s) - largo - 1)
    return s[i:i + largo]


rng = random.Random(SEED)
REF = claro()
GR = [a_1573(g) for g in cifra()]
GR = [g for g in GR if g]

if FASE == "calibrar":
    lin = [f"prueba 1 · calibrar · semilla {SEED} · grupos de la cifra con forma traducible {len(GR)} · letras del claro {len(REF)}"]
    pos, pos_bar = [], []
    for k in range(5):
        p = quijote(len(REF), rng)
        G = cifrar_1573(p, rng)
        tipos_q = sorted(set(G))
        G = [rng.choice(tipos_q) if rng.random() < 0.04 else g for g in G]
        r_pos = comparar(plano(leer(G, T.valor)), p)
        bar = barajadas(sorted(set(G)), G, p, 40, SEED + 100 + k)
        pos.append(r_pos)
        pos_bar += bar
        lin.append(f"  control positivo {k + 1}: recuperado {r_pos:.3f}; barajadas p99 {pct(bar, .99):.3f}")
    mpos = sum(pos) / len(pos)
    lin.append(f"control positivo, media: {mpos:.3f}; barajadas (5 x 40) p95 {pct(pos_bar, .95):.3f}, p99 {pct(pos_bar, .99):.3f}")
    print("\n".join(lin))
    (RES / f"{PRE}_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    pred = {
        "prueba": 1, "semilla": SEED, "fecha": "2026-12-28",
        "datos": "resultados/cifra_v1.txt (36v y 38r) frente a resultados/claro_v1.txt (37r-37v)",
        "clave": "analisis/tabla_roma_1573.py, sin cambios",
        "medida": "recuperado: parte de las letras del claro que salen en orden en la lectura, en trozos de 2+ letras",
        "calibracion": {"control_positivo": round(mpos, 3), "control_positivo_barajadas_p99": round(pct(pos_bar, .99), 3)},
        "P1": "el recuperado de la cifra real supera el percentil 99 de 200 tablas barajadas (p < 0,01)",
        "P2": f"el recuperado de la cifra real llega a {round(mpos / 2, 3)} (la mitad del control positivo)",
        "refuta": "recuperado menor o igual que el percentil 95 de las barajadas: la clave de 1573 no es la de esta carta",
        "esperado": "inferido antes de mirar: refutada; esta cifra usa números del 23 al 38 y mayores, que la clave de 1573 no tiene",
    }
    if not (RES / f"{PRE}_prediccion.json").exists():
        (RES / f"{PRE}_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8"), encoding="utf-8")

elif FASE == "comprobar":
    pred = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))
    lectura = plano(leer(GR, T.valor))
    real = comparar(lectura, REF)
    tipos = sorted(set(GR))
    bar = barajadas(tipos, GR, REF, N_BARAJADAS, SEED + 2000)
    p = (1 + sum(b >= real for b in bar)) / (1 + len(bar))
    con_valor = sum(1 for g in GR if "¿" not in (T.valor(g) or "¿")) / len(GR)
    umbral = float(re.search(r"llega a ([\d.]+)", pred["P2"]).group(1))
    lin = [f"prueba 1 · comprobar · semilla {SEED}",
           f"grupos traducibles {len(GR)}; con valor en la clave de 1573 {con_valor:.2f}",
           f"recuperado {real:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}, máx {max(bar):.3f}; p = {p:.4f}",
           f"P1 (supera el p99 de las barajadas): {'se cumple' if real > pct(bar, .99) else 'no se cumple'}",
           f"P2 (llega a {umbral}): {'se cumple' if real >= umbral else 'no se cumple'}",
           f"refuta (≤ p95 de las barajadas): {'sí' if real <= pct(bar, .95) else 'no'}",
           f"lectura (primeras 300 letras): {lectura[:300]}",
           f"claro   (primeras 300 letras): {REF[:300]}"]
    print("\n".join(lin))
    (RES / f"{PRE}_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
