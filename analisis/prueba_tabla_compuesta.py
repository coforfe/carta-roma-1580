"""Prueba 2 (carta de Roma de 1580): ¿una tabla por piezas, sacada de la propia carta, lee el tramo apartado D?

Uso:  python3 -I analisis/prueba_tabla_compuesta.py . calibrar | comprobar

Por qué (visto en la alineación de los tramos de ENTRENAMIENTO A-C, el 2026-12-28): cada grupo se compone de tres piezas,
número = consonante de arranque (24 t, 16 m, 15 l…), marca de detrás = vocal (+ a, . e, b i, e o…) y marca de encima =
consonante final (^ n, = s, v r…). La tabla grupo a grupo (analisis/prueba_tabla_propia.py) no llega: su control positivo no
supera a las barajadas (resultados/prueba2_tabla_propia_calibracion.txt). Esta prueba aprende las piezas por separado.

Método:
1. analisis/alinear_pares.py (EM) alinea los tramos de entrenamiento; de cada par grupo=valor con forma consonantes + vocal +
   consonantes se vota número -> arranque, marca de detrás -> vocal, marca de encima -> final (mayoría, 2 votos o más).
2. Lectura de un grupo: los grupos-palabra (tres cifras, cruz encima, letras) y los grupos sin marca de detrás toman su valor de
   la tabla EM si se vieron en el entrenamiento; los demás se componen: arranque + vocal + final («·» si falta el número).
   Variante «mixta»: un grupo visto en el entrenamiento toma su valor EM y solo los no vistos se componen. Se elige la variante
   con mejor «dejar uno fuera» en el entrenamiento, antes de sellar, y se usa sola en comprobar.
3. Medida: recuperado (como en Nájera). Control negativo: 200 lecturas con las piezas barajadas (arranques entre números,
   vocales entre marcas, finales entre marcas, valores EM entre grupos). Control positivo: tramos del Quijote del mismo largo,
   cifrados con una tabla por piezas inventada (las piezas aprendidas, repartidas al azar) y un 4 % de grupos cambiados;
   se aprende y se lee igual.
Datos: resultados/pares_prueba2.txt (A, B, C) y resultados/apartada_prueba2.txt (D), de analisis/partir_tramos.py.
"""
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

SEED = 20350002
N_BARAJADAS = 200
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
PRE = "prueba2_tabla_compuesta"
FASE = sys.argv[2]
rng = random.Random(SEED)
callar = lambda *a: None
DETRAS = "+.beys"
ENCIMA = "^v=':_"
VOC = "aeiou"


def piezas(g):
    """grupo -> (número, marca de detrás, marcas de encima) o None si no es número + marcas."""
    m = re.fullmatch(r"(\d+)([+.beys]?)(.*)", g)
    if not m or "*" in g:
        return None
    return m[1], m[2], "".join(sorted(c for c in m[3] if c in ENCIMA))


def partes(s):
    """valor -> (arranque, vocal, final) si es consonantes + vocal + consonantes; si no, None."""
    m = re.fullmatch(r"([^aeiou]*)([aeiou])([^aeiou]*)", s)
    return (m[1], m[2], m[3]) if m else None


def aprender(datos, tramos):
    tab, al = ap.entrenar(datos, tramos, decir=callar)
    va, vv, vf = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
    for t in tramos:
        for g, s in zip(datos[t][0], al[t]):
            p, q = piezas(g), partes(s.lstrip("#")) if s and not s.startswith("#") else None
            if p and q and p[1]:
                va[p[0]][q[0]] += 1
                vv[p[1]][q[1]] += 1
                vf[p[2]][q[2]] += 1
    may = lambda d: {k: c.most_common(1)[0][0] for k, c in d.items() if c.most_common(1)[0][1] >= 2}
    em = {g: c.most_common(1)[0][0].lstrip("#").replace(" ", "") for g, c in tab.items()}
    return {"A": may(va), "V": may(vv), "F": may(vf), "EM": em}


def leer(grupos, T, variante):
    out = []
    for g in grupos:
        p = piezas(g)
        if ap.clase(g) == "P" or not p or not p[1] or (variante == "mixta" and g in T["EM"]):
            out.append(T["EM"].get(g, "·"))
            continue
        a = T["A"].get(p[0])
        if a is None:
            out.append("·")
            continue
        out.append(a + T["V"].get(p[1], "") + T["F"].get(p[2], ""))
    return "".join(out)


def barajar(T, r):
    B = {}
    for k in ("A", "V", "F", "EM"):
        ks, vs = list(T[k]), list(T[k].values())
        r.shuffle(vs)
        B[k] = dict(zip(ks, vs))
    return B


def letras(p):
    return len("".join(p))


def agregado(pares):
    tot = sum(n for _, n in pares)
    return sum(x * n for x, n in pares) / max(1, tot)


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def evalua(T, tramos, variante, n_bar, semilla):
    real = agregado([(ap.comparar(leer(G, T, variante), P), letras(P)) for G, P in tramos])
    r = random.Random(semilla)
    bar = []
    for _ in range(n_bar):
        B = barajar(T, r)
        bar.append(agregado([(ap.comparar(leer(G, B, variante), P), letras(P)) for G, P in tramos]))
    return real, bar


def silabas(w, arranques):
    """Corta una palabra en arranque + vocal + final (el final solo si la consonante siguiente no abre sílaba)."""
    out, i = [], 0
    ars = sorted((a for a in arranques if a), key=len, reverse=True)
    while i < len(w):
        a = next((x for x in ars if w.startswith(x, i)), "")
        j = i + len(a)
        if j < len(w) and w[j] in VOC:
            v, k = w[j], j + 1
        elif a:
            out.append((a, "", ""))
            i = j
            continue
        else:
            i += 1
            continue
        f = ""
        if k < len(w) and w[k] not in VOC and (k + 1 >= len(w) or w[k + 1] not in VOC):
            f, k = w[k], k + 1
        out.append((a, v, f))
        i = k
    return out


def cifrar(palabras, T, r):
    inv_a, inv_v, inv_f = defaultdict(list), defaultdict(list), defaultdict(list)
    for k, v in sorted(T["A"].items()):
        inv_a[v].append(k)
    for k, v in sorted(T["V"].items()):
        inv_v[v].append(k)
    for k, v in sorted(T["F"].items()):
        inv_f[v].append(k)
    out = []
    for w in palabras:
        for a, v, f in silabas(w, inv_a):
            if a not in inv_a or (v and v not in inv_v):
                continue
            out.append(r.choice(inv_a[a]) + (r.choice(inv_v[v]) if v else "") + (r.choice(inv_f[f]) if f in inv_f else ""))
    tipos = sorted(set(out))
    return [r.choice(tipos) if r.random() < 0.04 else g for g in out]


def quijote(largo, r):
    txt = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    ws = ap.norm(txt[txt.find("En un lugar de la Mancha"):txt.find("SEGUNDA PARTE DEL INGENIOSO")])
    i = r.randrange(0, len(ws) - 400)
    p, j = [], i
    while letras(p) < largo:
        p.append(ws[j])
        j += 1
    return p


datos = ap.cargar(RES / "pares_prueba2.txt")
ENT = sorted(datos)

if FASE == "calibrar":
    lin = [f"prueba 2 · calibrar · semilla {SEED} · tramos {ENT} · grupos {sum(len(datos[t][0]) for t in ENT)}"]
    res = {v: ([], defaultdict(list)) for v in ("compuesta", "mixta")}
    for k, c in enumerate(ENT):
        T = aprender(datos, [x for x in ENT if x != c])
        n = letras(datos[c][1])
        for v in res:
            r, bar = evalua(T, [datos[c]], v, N_BARAJADAS, SEED + 10 * k)
            res[v][0].append((r, n))
            for i, b in enumerate(bar):
                res[v][1][i].append((b, n))
            lin.append(f"  fuera el tramo {c} ({v}): recuperado {r:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}")
            print(lin[-1], flush=True)
    resumen = {}
    for v, (loo, lb) in res.items():
        ag, bag = agregado(loo), [agregado(x) for x in lb.values()]
        resumen[v] = (ag, pct(bag, .95), pct(bag, .99))
        lin.append(f"dejar uno fuera ({v}): {ag:.3f}; barajadas p95 {pct(bag, .95):.3f}, p99 {pct(bag, .99):.3f}")
    VAR = max(resumen, key=lambda v: resumen[v][0] - resumen[v][2])
    lin.append(f"variante elegida: {VAR} (mayor ventaja sobre el p99 de las barajadas)")
    T = aprender(datos, ENT)
    lin.append(f"tabla de entrenamiento: {len(T['A'])} números, vocales {T['V']}, finales {T['F']}")
    # control positivo: piezas aprendidas repartidas al azar, Quijote del mismo largo que cada tramo
    Tinv = barajar(T, rng)
    sint = {f"s{t}": None for t in ENT}
    for t in ENT:
        P = quijote(letras(datos[t][1]), rng)
        sint[f"s{t}"] = (cifrar(P, Tinv, rng), P)
    Ts = aprender(sint, sorted(sint))
    Pd = quijote(1100, rng)
    prueba_s = [(cifrar(Pd, Tinv, rng), Pd)]
    pos, pos_bar = evalua(Ts, prueba_s, VAR, N_BARAJADAS, SEED + 999)
    lin.append(f"control positivo (Quijote, tabla por piezas inventada, {VAR}): recuperado {pos:.3f}; "
               f"barajadas p95 {pct(pos_bar, .95):.3f}, p99 {pct(pos_bar, .99):.3f}")
    print("\n".join(lin[-5:]), flush=True)
    (RES / f"{PRE}_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    ag = resumen[VAR][0]
    pred = {
        "prueba": 2, "semilla": SEED, "fecha": "2026-12-28", "variante": VAR,
        "entrenamiento": ENT, "apartado": "tramo D (resultados/apartada_prueba2.txt)",
        "medida": "recuperado del claro de la época en la lectura con la tabla por piezas sacada de A, B y C",
        "calibracion": {"dejar_uno_fuera": round(ag, 3), "dejar_uno_fuera_barajadas_p99": round(resumen[VAR][2], 3),
                        "control_positivo": round(pos, 3), "control_positivo_barajadas_p99": round(pct(pos_bar, .99), 3)},
        "P1": "en D, el recuperado supera el percentil 99 de 200 lecturas con piezas barajadas (p < 0,01)",
        "P2": f"en D, el recuperado llega a {round(ag - 0.10, 3)} (dejar un tramo fuera menos 0,10)",
        "refuta": "recuperado menor o igual que el percentil 95 de las barajadas: la tabla por piezas no lee texto nuevo",
    }
    if not (RES / f"{PRE}_prediccion.json").exists():
        (RES / f"{PRE}_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n\n# ---- alinear_pares.py ----\n"
                                                      + (Path(__file__).parent / "alinear_pares.py").read_text(encoding="utf-8"), encoding="utf-8")

elif FASE == "comprobar":
    pred = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))
    VAR = pred["variante"]
    apa = ap.cargar(RES / "apartada_prueba2.txt")
    T = aprender(datos, ENT)
    tramos = [apa[t] for t in sorted(apa)]
    real, bar = evalua(T, tramos, VAR, N_BARAJADAS, SEED + 2000)
    p = (1 + sum(b >= real for b in bar)) / (1 + len(bar))
    umbral = float(re.search(r"llega a ([\d.]+)", pred["P2"]).group(1))
    lin = [f"prueba 2 · comprobar · semilla {SEED} · variante {VAR}"]
    for t in sorted(apa):
        G, P = apa[t]
        lin += [f"  {t}: lectura: {leer(G, T, VAR)}", f"  {t}: claro:   {''.join(P)}"]
    lin += [f"recuperado {real:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}; p = {p:.4f}",
            f"P1 (supera el p99 de las barajadas): {'se cumple' if real > pct(bar, .99) else 'no se cumple'}",
            f"P2 (llega a {umbral}): {'se cumple' if real >= umbral else 'no se cumple'}",
            f"refuta (≤ p95 de las barajadas): {'sí' if real <= pct(bar, .95) else 'no'}"]
    print("\n".join(lin))
    (RES / f"{PRE}_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
