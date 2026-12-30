# Procedencia de los datos

Los originales de `raw/` se guardan tal como llegaron y no se modifican, renombran ni sobrescriben.

## MSS/18181, imágenes 40 a 43 (2026-12-28)

- **Obra:** [Cartas dirigidas a Felipe II por diferentes personas], Biblioteca Nacional de España, MSS/18181. Ficha del catálogo:
  docid alma991037265829708606.
- **Visor:** `https://bnedigital.bne.es/bd/es/viewer?id=832ffed6-ebf2-4973-a27b-f1d34f5f0153&page=N` (N = número de imagen).
- **Derechos:** obra en dominio público. «Biblioteca Nacional de España, MSS/18181», CC BY 4.0 (lo indica el propio visor).
- **Permiso:** la persona usuaria autorizó estas cuatro descargas («Sí, las cuatro»), y ninguna más.
- **Cómo:** botón «Descargar» del visor → «PDF de esta página», de una en una. El servidor da a todos los archivos el mismo nombre
  (`Cartas-dirigidas-a-Felipe-II-por-diferentes-personas.pdf`), así que cada uno se renombró al llegar, antes de bajar el siguiente.
  Comprobado después, con una miniatura de cada uno, que cada archivo trae su página y que no hay repetidos.
- **Contenido:** cada PDF tiene una página con una imagen JPEG de 2205 × 1552 píxeles (página doble del tomo), de 1323 × 931,2 pt.

| Archivo | Imagen | Contenido | Bytes | SHA-256 |
|:-:|:-:|:--|:-:|:-:|
| `raw/mss18181_img040.pdf` | 40 | Comienzo de la carta, en claro (h. 36r, número a lápiz visible en la foto); a la izquierda, el sobrescrito de otra carta (Francisco de Vera, 19 de 7bre 1580) | 403012 | `8f3da31b2856667134185ca852bb393cbe56050c29009e78acaf6d7d8bb07923` |
| `raw/mss18181_img041.pdf` | 41 | Izda.: cifra (36v); dcha.: descifrado de la época (37r) | 463059 | `e5886d1f79da2d86382076d8da79b4e14b938b1765f73b3076333c5753b051a7` |
| `raw/mss18181_img042.pdf` | 42 | Izda.: descifrado de la época (37v); dcha.: cifra (38r) | 441224 | `34444462b21164a7113b018ad813c5a4bbd56f68e7cbfa6ed4a395493d77f50a` |
| `raw/mss18181_img043.pdf` | 43 | Izda.: final en claro (38v), fecha (Roma, 3 oct. 1580) y firma; dcha.: 39r, con el sobrescrito por transparencia | 368457 | `06801bfa600fa4640130bd649b061ffa2a25788a1947ceb08035e4113998c68e` |

- **Corrección (2026-12-29, a raíz de una pregunta de Cyphersolver en el issue 4779):** las descripciones de las imágenes 41 a 43
  decían «con el claro entre líneas». No es así: lo que se ve entre los renglones es tinta que se transparenta de la otra cara; el
  descifrado de la época está en la hoja suelta 37 (comprobado de nuevo en las fotos). Se han corregido las tres filas.

## Clave Cp.30 (consultada el 2026-12-30)

- **Fuente:** copia de Brice Dudout en Cyphersolver, [`targets/genova1580/key_frozen.tsv`](https://github.com/dbourdeau/cyphersolver/blob/main/targets/genova1580/key_frozen.tsv),
  CC BY 4.0; según su cabecera, de S. Tomokiyo, *Cryptiana*, y J. P. Devos. Leída en línea; no se guarda copia aquí.
- **Uso:** los valores de las sílabas están en `analisis/tabla_cp30.py`, con su crédito. Las palabras enteras son de esta carta.
