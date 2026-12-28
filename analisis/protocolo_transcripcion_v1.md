# Protocolo de transcripción v1 (carta de Roma de 1580, BNE MSS/18181) · 2026-12-28

Un solo lector (Claude), a ojo, sobre las imágenes del PDF de la BNE (2205 × 1552 px por página doble; un renglón de cifra mide
unos 40 px de alto), ampliadas con `analisis/recorte.py`. **Cada signo puede estar mal leído.** Lo mal leído entra en las pruebas como
ruido; no se corrige a la vista del claro ni de ninguna clave.

## Dónde está cada cosa

| Hoja | Imagen | Contenido |
|:-:|:-:|:--|
| 36r | 40 dcha. | comienzo de la carta, en claro |
| 36v | 41 izda. | cifra, 25 renglones, sin nada entre líneas (lo que se ve entre líneas es la tinta del otro lado, del revés) |
| 37r-37v | 41 dcha., 42 izda. (mitad de arriba) | descifrado de la época, en hoja aparte; acaba con la marca «ǂ» |
| 38r | 42 dcha. | cifra, 22 renglones, cerrada con «ǂ» y una raya; después, la carta sigue en claro |
| 38v | 43 izda. | final en claro, fecha y firma (la cifra que se ve abajo es la de 38r, transparentada) |

## Archivos

- `resultados/cifra_v1.txt`: la cifra. Una línea por renglón: `C <tramo> <signos separados por espacios>`; tramo = hoja (`36v`, `38r`).
  Se escribe y se guarda en un commit **antes** de copiar el claro.
- `resultados/claro_v1.txt`: el descifrado de la época (37r-37v), líneas `G <tramo> texto`. Va después, en otro commit.
- Ningún archivo escrito se corrige: los cambios van en una versión nueva.

## Signos

Cada grupo es una base (número, o letras) con marcas detrás y encima. Se copia la base, luego la marca de detrás y luego la de encima.

| Se ve | Se copia | Nota |
|:--|:-:|:--|
| número (6, 10, 23, 38…) | el número | el 7 lleva a veces rasgo; el 9 tiene forma de y |
| letras (sem, ral, pe, pt, an, num, bana, ss) | en minúsculas | sílabas o palabras escritas con letras |
| cola en forma de e detrás | `e` | `17e`, `24e` |
| cruz detrás | `+` | `30+`, `24+` |
| punto detrás | `.` | `6.`, `21.` |
| lazo alto en forma de b o δ detrás | `b` | `24b`, `16b` |
| cola en forma de y detrás | `y` | `10y` |
| cola en forma de s detrás | `s` | `14s` |
| dos puntos (encima o detrás) | `:` | `23.:`, `22+:` |
| ángulo encima | `^` | `3^`, `23.^` |
| uve encima | `v` | `7.v`, `20ev` |
| raya encima | `=` | `15e=`, `4=` |
| rasgo inclinado encima o detrás | `'` | `6.'`, `4'` |
| cruz encima | `*` | `14s*`, `107*` |
| raya debajo | `_` | `35+_` |
| `H` pegada a un 1 (1 seguido de una cruz o de otro 1) | `1H` | forma dudosa, se copia tal cual |
| `te` pegada a un 1 | `1te` | forma dudosa, se copia tal cual |
| signo de fin de párrafo (palo con punto o coma) | `!` | |
| signo inicial de párrafo | `§` | |

- `?` detrás de un grupo: lectura dudosa. `?` solo: grupo ilegible. `?[…]`: signo descrito.
- Las rayas largas que cruzan la página en diagonal (marcas de la época) no se copian.
- La separación entre grupos sigue los espacios de la carta; un `9` suelto después de un grupo con `b` se copia como grupo aparte.
