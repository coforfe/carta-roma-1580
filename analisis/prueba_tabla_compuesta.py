"""Prueba 2 (carta de Roma de 1580): ¿una tabla por piezas, sacada de la propia carta, lee el tramo apartado D?

Uso:  python3 -I analisis/prueba_tabla_compuesta.py . calibrar | comprobar

Por qué (visto en la alineación de los tramos de ENTRENAMIENTO A-C, el 2026-12-28): cada grupo se compone de tres piezas,
número = consonante de arranque, marca de detrás = vocal y marca de encima = consonante final. La tabla grupo a grupo no llega
(resultados/prueba2_tabla_propia_calibracion.txt); un primer borrador por votos tampoco
(resultados/prueba2_tabla_compuesta_calibracion_borrador1.txt).
Método: analisis/alinear_piezas.py (EM por piezas, arrancado de la alineación grupo a grupo, con saltos de 1-3 palabras del
claro para los huecos) aprende la tabla de los tramos de entrenamiento; la lectura compone arranque + vocal + final; los grupos
sin marca de detrás, de tres cifras, con cruz encima o de letras toman su valor grupo a grupo («·» si no se vieron).
Medida: recuperado (como en Nájera). Control negativo: 200 lecturas con las piezas barajadas (arranques entre números, vocales
entre marcas, finales entre marcas, valores grupo a grupo entre grupos). Control positivo: tramos del Quijote del mismo largo que
A, B, C y D, cifrados con una tabla por piezas inventada (arranques, vocales y finales aprendidos, repartidos al azar) y un 4 %
de grupos cambiados; se aprende de los tres primeros y se lee el cuarto igual.
Datos: resultados/pares_prueba2.txt (A, B, C) y resultados/apartada_prueba2.txt (D), de analisis/partir_tramos.py.
Regla de predicción: la de Nájera (P1 > p99 de las barajadas; P2 = dejar un tramo fuera menos 0,10).
"""
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_piezas as az

SEED = 20350002
N_BARAJADAS = 200
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
PRE = "prueba2_tabla_compuesta"
FASE = sys.argv[2]
rng = random.Random(SEED)
VOC = "aeiou"


def letras(p):
    return len("".join(p))


def agregado(pares):
    tot = sum(n for _, n in pares)
    return sum(x * n for x, n in pares) / max(1, tot)


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def barajar(T, r):
    B = {}
    for k in ("A", "V", "F", "EM"):
        ks, vs = sorted(T[k]), [T[k][x] for x in sorted(T[k])]
        r.shuffle(vs)
        B[k] = dict(zip(ks, vs))
    return B


def evalua(T, tramos, n_bar, semilla):
    real = agregado([(ap.comparar(az.leer(G, T), P), letras(P)) for G, P in tramos])
    r = random.Random(semilla)
    bar = []
    for _ in range(n_bar):
        B = barajar(T, r)
        bar.append(agregado([(ap.comparar(az.leer(G, B), P), letras(P)) for G, P in tramos]))
    return real, bar


def inventada(T, r):
    """Tabla por piezas del mismo tamaño que la aprendida: arranques distintos repartidos al azar entre los números, las cinco
    vocales entre las marcas de detrás, los finales entre las marcas de encima."""
    nums = sorted(T["A"], key=int)
    ars = sorted({v for v in T["A"].values() if v})
    ars = (ars * (len(nums) // max(1, len(ars)) + 1))[:len(nums)]
    r.shuffle(ars)
    marcas = sorted(T["V"])
    vs = list(VOC) + [""] * max(0, len(marcas) - 5)
    vs = vs[:len(marcas)] if len(marcas) >= 5 else vs[:len(marcas)]
    r.shuffle(vs)
    encima = sorted(T["F"])
    fs = ["", "n", "s", "r", "l", "d", "z"][:len(encima)]
    r.shuffle(fs)
    return {"A": dict(zip(nums, ars)), "V": {m: v for m, v in zip(marcas, vs) if v}, "F": dict(zip(encima, fs))}


def silabas(w, arranques):
    out, i = [], 0
    ars = sorted((a for a in arranques if a), key=len, reverse=True)
    while i < len(w):
        a = next((x for x in ars if w.startswith(x, i)), "")
        j = i + len(a)
        if j < len(w) and w[j] in VOC:
            v, k = w[j], j + 1
            f = ""
            if k < len(w) and w[k] not in VOC and (k + 1 >= len(w) or w[k + 1] not in VOC):
                f, k = w[k], k + 1
            out.append((a, v, f))
            i = k
        else:
            i = j + 1 if not a else j    # consonante sin vocal detrás: se pierde
    return out


def cifrar(palabras, I, r):
    inv = {k: defaultdict(list) for k in "AVF"}
    for k in "AVF":
        for c, v in sorted(I[k].items()):
            inv[k][v].append(c)
    out = []
    for w in palabras:
        for a, v, f in silabas(w, inv["A"]):
            if a not in inv["A"] or v not in inv["V"]:
                continue
            out.append(r.choice(inv["A"][a]) + r.choice(inv["V"][v]) + (r.choice(inv["F"][f]) if f in inv["F"] else ""))
    tipos = sorted(set(out))
    return [r.choice(tipos) if r.random() < 0.04 else g for g in out]


def quijote(largo, r):
    txt = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    ws = ap.norm(txt[txt.find("En un lugar de la Mancha"):txt.find("SEGUNDA PARTE DEL INGENIOSO")])
    i = r.randrange(0, len(ws) - 600)
    p, j = [], i
    while letras(p) < largo:
        p.append(ws[j])
        j += 1
    return p


datos = ap.cargar(RES / "pares_prueba2.txt")
ENT = sorted(datos)

if FASE == "calibrar":
    lin = [f"prueba 2 · calibrar · semilla {SEED} · tramos {ENT} · grupos {sum(len(datos[t][0]) for t in ENT)}"]
    loo, lb = [], defaultdict(list)
    for k, c in enumerate(ENT):
        T = az.entrenar(datos, [x for x in ENT if x != c])
        n = letras(datos[c][1])
        r, bar = evalua(T, [datos[c]], N_BARAJADAS, SEED + 10 * k)
        loo.append((r, n))
        for i, b in enumerate(bar):
            lb[i].append((b, n))
        lin.append(f"  fuera el tramo {c}: recuperado {r:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}")
        print(lin[-1], flush=True)
    ag, bag = agregado(loo), [agregado(x) for x in lb.values()]
    lin.append(f"dejar uno fuera: {ag:.3f}; barajadas p95 {pct(bag, .95):.3f}, p99 {pct(bag, .99):.3f}")
    T = az.entrenar(datos, ENT)
    lin.append(f"tabla de entrenamiento: vocales {T['V']}; finales {T['F']}; arranques {dict(sorted(T['A'].items(), key=lambda x: int(x[0])))}")
    I = inventada(T, rng)
    sint = {}
    for t in ENT:
        P = quijote(letras(datos[t][1]), rng)
        sint[f"s{t}"] = (cifrar(P, I, rng), P)
    Ts = az.entrenar(sint, sorted(sint))
    Pd = quijote(990, rng)
    pos, pos_bar = evalua(Ts, [(cifrar(Pd, I, rng), Pd)], N_BARAJADAS, SEED + 999)
    lin.append(f"control positivo (Quijote, tabla por piezas inventada): recuperado {pos:.3f}; "
               f"barajadas p95 {pct(pos_bar, .95):.3f}, p99 {pct(pos_bar, .99):.3f}")
    print("\n".join(lin[-3:]), flush=True)
    (RES / f"{PRE}_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    pred = {
        "prueba": 2, "semilla": SEED, "fecha": "2026-12-28",
        "entrenamiento": ENT, "apartado": "tramo D (resultados/apartada_prueba2.txt)",
        "medida": "recuperado del claro de la época en la lectura con la tabla por piezas sacada de A, B y C",
        "calibracion": {"dejar_uno_fuera": round(ag, 3), "dejar_uno_fuera_barajadas_p99": round(pct(bag, .99), 3),
                        "control_positivo": round(pos, 3), "control_positivo_barajadas_p99": round(pct(pos_bar, .99), 3)},
        "P1": "en D, el recuperado supera el percentil 99 de 200 lecturas con piezas barajadas (p < 0,01)",
        "P2": f"en D, el recuperado llega a {round(ag - 0.10, 3)} (dejar un tramo fuera menos 0,10)",
        "refuta": "recuperado menor o igual que el percentil 95 de las barajadas: la tabla por piezas no lee texto nuevo",
    }
    if not (RES / f"{PRE}_prediccion.json").exists():
        (RES / f"{PRE}_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / f"{PRE}_al_registrar.py.txt").write_text(
            Path(__file__).read_text(encoding="utf-8")
            + "\n\n# ---- alinear_piezas.py ----\n" + (Path(__file__).parent / "alinear_piezas.py").read_text(encoding="utf-8")
            + "\n\n# ---- alinear_pares.py ----\n" + (Path(__file__).parent / "alinear_pares.py").read_text(encoding="utf-8"),
            encoding="utf-8")

elif FASE == "comprobar":
    pred = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))
    apa = ap.cargar(RES / "apartada_prueba2.txt")
    T = az.entrenar(datos, ENT)
    tramos = [apa[t] for t in sorted(apa)]
    real, bar = evalua(T, tramos, N_BARAJADAS, SEED + 2000)
    p = (1 + sum(b >= real for b in bar)) / (1 + len(bar))
    umbral = float(re.search(r"llega a ([\d.]+)", pred["P2"]).group(1))
    lin = [f"prueba 2 · comprobar · semilla {SEED}"]
    for t in sorted(apa):
        G, P = apa[t]
        lin += [f"  {t}: lectura: {az.leer(G, T)}", f"  {t}: claro:   {''.join(P)}"]
    lin += [f"recuperado {real:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}; p = {p:.4f}",
            f"P1 (supera el p99 de las barajadas): {'se cumple' if real > pct(bar, .99) else 'no se cumple'}",
            f"P2 (llega a {umbral}): {'se cumple' if real >= umbral else 'no se cumple'}",
            f"refuta (≤ p95 de las barajadas): {'sí' if real <= pct(bar, .95) else 'no'}"]
    print("\n".join(lin))
    (RES / f"{PRE}_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
