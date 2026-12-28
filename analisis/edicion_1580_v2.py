"""Edición (no es una prueba): tabla por piezas sacada de los cuatro tramos (A-D) y lectura de toda la cifra.
Uso: python3 -I analisis/edicion_1580.py .
Escribe resultados/edicion_v2.txt (lectura por tramo, recuperado frente al descifrado de la época, grupos sin leer, tabla)."""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_piezas_v2 as az

R = Path(sys.argv[1]).resolve() / "resultados"
d = {**ap.cargar(R / "pares_prueba2.txt"), **ap.cargar(R / "apartada_prueba2.txt")}
T = az.entrenar(d, sorted(d))
lin = ["# Edición v2 (alinear_piezas_v2): tabla por piezas de los tramos A-D (analisis/alinear_piezas.py); lectura literal de la clave.", ""]
tot = []
sin = Counter()
for t in sorted(d):
    G, P = d[t]
    r = az.leer(G, T)
    x = ap.comparar(r, P)
    tot.append((x, len("".join(P))))
    for g in G:
        q = az.piezas(g)
        if (q is None and g not in T["EM"]) or (q and q[0] not in T["A"]):
            sin[g] += 1
    lin += [f"## {t} · recuperado {x:.3f}", "lectura: " + r, "claro:   " + "".join(P),
            "grupo=valor: " + "  ".join(f"{g}={az.leer([g], T) or '∅'}" for g in G), ""]
ag = sum(a * n for a, n in tot) / sum(n for _, n in tot)
lin += [f"recuperado total {ag:.3f}", f"grupos sin valor: {sum(sin.values())} ({len(sin)} tipos): " + " ".join(f"{g}×{n}" for g, n in sin.most_common()), "",
        "## tabla por piezas (valor: peso)"]
for k, nombre in (("V", "vocal (marca de detrás)"), ("F", "final (marca de encima)"), ("A", "arranque (número)")):
    for c in sorted(T["cuentas"][k], key=lambda c: (len(c), c)):
        lin.append(f"{nombre} {c or '·'}: " + ", ".join(f"{v or '∅'}:{w:.0f}" for v, w in T["cuentas"][k][c].most_common(4)))
lin += ["", "## grupos leídos enteros (palabras, sin marca de detrás)"] + [f"{g}={v or '∅'}" for g, v in sorted(T["EM"].items())]
(R / "edicion_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(l for l in lin if l.startswith(("## ", "recuperado", "grupos sin"))))
