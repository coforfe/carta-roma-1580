"""Cifra Cp.30 de Felipe II: sílabas y palabras, para leer la carta de Roma de 1580 (BNE MSS/18181).

LA CLAVE NO ES NUESTRA. Las sílabas son las de Cp.30, publicada por J. P. Devos y explicada por S. Tomokiyo (Cryptiana); se toman de la copia de
Brice Dudout en Cyphersolver (targets/genova1580/key_frozen.tsv, CC BY 4.0). No se ha consultado el libro ni la página.
Las palabras salen de esta carta, comparando la cifra con el descifrado de la época; 145* y 89* ya estaban en aquella copia (89*, con cruz, es otra).
"""
import re

BASE = {"10": "a", "9": "a", "8": "b", "7": "c", "6": "d", "3": "e", "4": "e", "2": "f", "11": "g", "12": "h", "14": "j", "15": "l", "16": "m",
        "17": "n", "18": "o", "20": "p", "p": "p", "21": "qu", "22": "r", "23": "s", "24": "t", "25": "u", "27": "x", "28": "y", "y": "y", "29": "z",
        "30": "br", "31": "cr", "33": "fr", "34": "gr", "35": "pr", "36": "tr"}
DETRAS = {"": "", "+": "a", ".": "e", "b": "i", "e": "o", "i": "u"}
ENCIMA = {"'": "l", "`": "m", "^": "n", "v": "r", "=": "s"}
# valor, y en cuántos sitios de esta carta
PALABRAS = {"38": "aca", "42": "agora", "55.": "aqui", "67": "aunque", "79+": "buena", "89": "cardenal", "62*": "resolucion", "72*": "rey de portugal",
            "76*": "satisfacion", "107*": "su santidad", "137*": "virrey", "145*": "v majestad", "sem": "negocio", "ral": "inconuiniente",
            "num": "occasion", "bam": "ingalaterra"}


def silaba(g):
    """Sílaba de Cp.30, o None si el grupo no está hecho de sus piezas."""
    m = re.fullmatch(r"(\d{1,2}|[py])([+.bei]?)([:_\^=v'`]*)", g)
    if not m or m[1] not in BASE:
        return None
    b, d, f = m.groups()
    c = BASE[b]
    if ":" in f:
        c = {"n": "ñ", "fr": "ffr"}.get(c, c * 2 if len(c) == 1 else c)
    if "_" in f:
        c = c.replace("r", "l")
    if b == "21" and not d:
        return "que" + "".join(ENCIMA.get(x, "") for x in f)      # «21» sin punto: «que» (inferido)
    return c + DETRAS[d] + "".join(ENCIMA.get(x, "") for x in f)


def leer(g):
    """(clase, valor): P palabra, S sílaba, N sin valor."""
    g = g.replace("?", "")
    if g in PALABRAS:
        return "P", PALABRAS[g]
    s = silaba(g)
    return ("S", s) if s is not None else ("N", "")
