"""v2 para la EDICIÓN (después de las pruebas; alinear_piezas.py, sellado con la prueba 2, no se toca). Cambio: «qu», «gu» y la «u»
consonante (v) delante de vocal cuentan como arranque, para que «que», «guer» o «vi» (normalizado «ui») tengan su número.

EM por piezas para la carta de Roma de 1580: el valor de un grupo es arranque(número) + vocal(marca de detrás) + final(marca
de encima). Decidido el 2026-12-28 con los tramos de entrenamiento A-C (la alineación grupo a grupo mostraba ese sistema en A).

Usa el retículo, la pasada hacia delante y la comparación de analisis/alinear_pares.py. Diferencias:
- un grupo «número + marca de detrás (+ marcas de encima)» solo puede valer consonantes + una vocal + consonantes (o nada, raro);
  su probabilidad es P(arranque | número) · P(vocal | marca de detrás) · P(final | marcas de encima), y el EM cuenta piezas;
- los demás grupos (sin marca de detrás, de tres cifras, con cruz encima, de letras, ilegibles) siguen el modelo grupo a grupo.
Solo trabaja con transcripciones de esta carta de 1580.
"""
import math
import re
from collections import Counter, defaultdict

import alinear_pares as ap

ARR = ["", "b", "c", "d", "f", "g", "h", "l", "ll", "m", "n", "ñ", "p", "qu", "r", "rr", "s", "t", "x", "z", "ch",
       "bl", "br", "cl", "cr", "dr", "fl", "fr", "gl", "gr", "pl", "pr", "tr", "gu", "g"]
ARR = sorted(set(ARR + ["u"]))
FIN = ["", "n", "s", "r", "l", "d", "z", "x", "c", "m", "t", "ns", "rs", "st"]
VOC = "aeiou"
ALFA = 4.0
P_HUECO = 0.003      # un grupo puede corresponder a 1-3 palabras del claro que no casan (hueco [?], mala lectura); no se cuenta


def reticulo(grupos, palabras):
    """El de alinear_pares, más saltos de 1 a 3 palabras enteras («~») desde cada límite de palabra."""
    E, m = ap.reticulo(grupos, palabras)
    lim = [0]
    for w in palabras:
        lim.append(lim[-1] + len(w))
    for i0, j in enumerate(lim[:-1]):
        for n in (1, 2, 3):
            if i0 + n < len(lim):
                E[j].append((lim[i0 + n], "~"))
    return E, m


def piezas(g):
    m = re.fullmatch(r"(\d+)([+.beys])(.*)", g)
    if not m or "*" in g or re.fullmatch(r"\d{3}.*", g):
        return None
    return m[1], m[2], "".join(sorted(c for c in m[3] if c in "^v=':_"))


def partes(s):
    m = re.fullmatch(r"(qu|gu|u(?=[aeiou])|[^aeiou]*)([aeiou])([^aeiou]*)", s)
    if not m or m[1] not in ARR or m[3] not in FIN:
        return None
    return m[1], m[2], m[3]


def _prior(k, x):
    if k == "A":
        return 0.02 if x == "" else 0.98 / (len(ARR) - 1)     # como en 1573, el número es casi siempre una consonante
    if k == "V":
        return 1 / 5
    return 0.55 if x == "" else 0.45 / (len(FIN) - 1)


def modelo(cuentas_grupo, cuentas_piezas):
    pg = ap.prob(cuentas_grupo)
    tot = {k: {c: sum(v.values()) for c, v in d.items()} for k, d in cuentas_piezas.items()}

    def pp(k, c, x):
        n = tot[k].get(c, 0)
        return (cuentas_piezas[k][c].get(x, 0) + ALFA * _prior(k, x)) / (n + ALFA)

    def p(g, s):
        if s == "~":
            return P_HUECO
        q = piezas(g)
        if q is None:
            return pg(g, s)
        if s == "":
            return ap.P_NULO
        if s.startswith("#"):
            return 0.0
        r = partes(s)
        if r is None:
            return 0.0
        return (1 - ap.P_NULO) * pp("A", q[0], r[0]) * pp("V", q[1], r[1]) * pp("F", q[2], r[2])
    return p


def entrenar(datos, tramos, vueltas=ap.VUELTAS):
    """Arranca de la alineación grupo a grupo de alinear_pares (sus cuentas, pasadas a piezas) y sigue con EM por piezas."""
    RET = {t: reticulo(*datos[t]) for t in tramos}
    tab0, _ = ap.entrenar(datos, tramos, decir=lambda *a: None)
    cg, cp = defaultdict(Counter), {k: defaultdict(Counter) for k in "AVF"}
    for g, c in tab0.items():
        q = piezas(g)
        for s, v in c.items():
            if q is None:
                cg[g][s] += v
            elif s and not s.startswith("#") and partes(s):
                r = partes(s)
                cp["A"][q[0]][r[0]] += v
                cp["V"][q[1]][r[1]] += v
                cp["F"][q[2]][r[2]] += v
    p = modelo(cg, cp)
    prev = None
    for it in range(vueltas):
        ng, npz = defaultdict(Counter), {k: defaultdict(Counter) for k in "AVF"}
        total = 0.0
        for t in tramos:
            grupos = datos[t][0]
            E, m = RET[t]
            F, W = ap._adelante(grupos, E, m, p)
            n = len(grupos)
            ls = math.log(ap.P_SALTO)
            fin = {k: (m - k) * ls for k in F[n]}
            Z = -math.inf
            for k, v in F[n].items():
                Z = ap.lse(Z, v + fin[k])
            total += Z
            B = [dict() for _ in range(n + 1)]
            B[n] = fin
            for i in range(n - 1, -1, -1):
                for j, k, s, lw in W[i]:
                    if k in B[i + 1]:
                        B[i][j] = ap.lse(B[i].get(j, -math.inf), lw + B[i + 1][k])
            for i in range(n):
                g = grupos[i]
                q = piezas(g)
                for j, k, s, lw in W[i]:
                    if k in B[i + 1]:
                        post = math.exp(F[i][j] + lw + B[i + 1][k] - Z)
                        if post <= 1e-4 or s == "~":
                            continue
                        if q is None:
                            ng[g][s] += post
                        elif s:
                            r = partes(s)
                            npz["A"][q[0]][r[0]] += post
                            npz["V"][q[1]][r[1]] += post
                            npz["F"][q[2]][r[2]] += post
        cg, cp = ng, npz
        p = modelo(cg, cp)
        if prev is not None and abs(total - prev) < 0.05:
            break
        prev = total
    tabla = {"A": {c: v.most_common(1)[0][0] for c, v in cp["A"].items()},
             "V": {c: v.most_common(1)[0][0] for c, v in cp["V"].items()},
             "F": {c: v.most_common(1)[0][0] for c, v in cp["F"].items()},
             "EM": {g: c.most_common(1)[0][0].lstrip("#").replace(" ", "") for g, c in cg.items()},
             "cuentas": cp}
    return tabla


def leer(grupos, T):
    out = []
    for g in grupos:
        q = piezas(g)
        if q is None:
            out.append(T["EM"].get(g, "·"))
        elif q[0] not in T["A"]:
            out.append("·")
        else:
            out.append(T["A"][q[0]] + T["V"].get(q[1], "") + T["F"].get(q[2], ""))
    return "".join(out)
