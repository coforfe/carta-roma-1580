# Carta cifrada de Roma de 1580 (BNE, MSS/18181): informe

Estudio histórico, lingüístico y paleográfico de una carta al rey Felipe II escrita en Roma en octubre de 1580, con pasajes en la cifra
de números de la embajada y el descifrado de la época escrito entre líneas. Biblioteca Nacional de España, MSS/18181 (dominio público,
CC BY 4.0).

## Estado (2026-12-28)

- **Cómo va la carta (comprobado en las imágenes descargadas):** 36r en claro (imagen 40 dcha.); 36v, cifra de 25 renglones (41 izda.);
  37r-37v, descifrado de la época en hoja aparte (41 dcha., 42 izda.); 38r, cifra de 22 renglones cerrada con «ǂ» y luego claro
  (42 dcha.); 38v, final en claro, fecha y firma (43 izda.). Lo que se ve entre líneas en 36v y en 38v es la tinta del otro lado,
  transparentada del revés: no hay glosa entre líneas.
- **Transcripción v1 (2026-12-28):** cifra en `resultados/cifra_v1.txt` (714 grupos: 386 en 36v y 328 en 38r; 29 dudosos; 182 tipos
  distintos), guardada antes de leer el claro (commit 18ae8d5). Descifrado de la época en `resultados/claro_v1.txt` (40 renglones,
  1524 letras legibles). Un solo lector; reglas en `analisis/protocolo_transcripcion_v1.md`.
- **El descifrado de 37r-37v cubre los dos bloques de cifra (inferido):** acaba con la misma marca «ǂ» que la cifra de 38r, y da 2,1
  letras por grupo (con solo 36v serían 3,9), lo que cabe en una cifra por sílabas.
- **Asunto del pasaje cifrado (del descifrado de la época):** el legado y las jurisdicciones; la plática del deán de Calahorra con el
  virrey de Nápoles; el subsidio y una jornada a Inglaterra que Jacobo Boncompagni dijo haber propuesto al papa, ahora que Felipe II
  era rey de Portugal.
- **Fecha (comprobado en la imagen descargada):** «de Roma a [día] de Oct.e 1580»; el día parece 23 o 3 (NO VERIFICADO).
- **Firma:** «… de Borja» bajo «besa los pies de V. Mag. su menor criado» (comprobado); el nombre de pila, sin leer (¿Juan?,
  NO VERIFICADO). Quién era este Borja en Roma en 1580 está por mirar.
- **El sobrescrito de la imagen 40 (izda.)** es de la carta anterior: «Roma. A Su Mag.d. Fran.co de Vera a 19 de 7bre 1580».
- **Sistema a la vista (inferido):** número seguido de una marca (+, punto, «e», «ð»…), del mismo tipo que la cifra de Roma de 1573
  (número = consonante, marca = vocal). Que sea la misma tabla está por probar.
- **Las «descifradas» de la ficha** (h. 69-76v y 166; imágenes 72-79 y 172) son copias en claro de cartas de Olivares de 1582-1583, sin la
  cifra al lado: no sirven como pares.
- **Recorrido del tomo:** sin ver las imágenes 1-2, 109, 112, 116-128, 130-169, 171 y 173-177 (el visor dejó de cargar). Puede haber más
  cifra.
- **Descargas:** imágenes 40-43, con permiso (`datos/PROCEDENCIA.md`).

## Pruebas preparadas

**Prueba 2 · tabla sacada de la propia carta, comprobada en el tramo D (en calibración, sin sellar, 2026-12-28).**
- Tramos (`analisis/partir_tramos.py`, solo por longitudes): la cifra se corta en sus «!»; el claro, en sus párrafos.
  A = 96 grupos, B = 335, C = 97 (entrenamiento) y D = 179 (apartado: «Jacobo Boncompagni…» hasta «…subsidio»).
- **Grupo a grupo** (`analisis/prueba_tabla_propia.py`, alineador de Gondomar adaptado), descartado:
  - dejando un tramo fuera recupera 0,207 (barajadas, p99 0,192);
  - el control positivo no supera a las barajadas (`resultados/prueba2_tabla_propia_calibracion.txt`).
- **Visto en la alineación del tramo A (entrenamiento):** cada grupo se compone de tres piezas.
  - El número da la consonante: 24 t, 16 m, 15 l, 6 d, 7 c.
  - La marca de detrás da la vocal: + a, punto e, b i, cola o.
  - La marca de encima da la consonante final: ^ n, = s, v r.
  - Ejemplos: «sentimiento» = 23.^ 24b 16b 3^ 24e; «tratamiento» = 36+ 24+ 16b 4^ 24e.
- **Por piezas** (`analisis/prueba_tabla_compuesta.py`, `analisis/alinear_piezas.py`):
  - dejando un tramo fuera, 0,337 (barajadas, p99 0,144); está en `resultados/prueba2_tabla_compuesta_calibracion_borrador1.txt`;
  - pero el control positivo estaba mal construido (0,025), y el EM por piezas cae en soluciones con casi todo «e».
- Problema probable: el claro de B tiene huecos ([?]) que el alineador no puede saltar en mitad de un tramo. Sin resolver.
- No se ha mirado D con ninguna tabla.
claro de la época, con controles (tablas barajadas, *Quijote* cifrado), siguiendo el método de las cartas hermanas.

## Pruebas

### Prueba 1 · la clave sellada de Roma 1573, sin tocar (2026-12-28)

- **Scripts:** `analisis/prueba_clave_1573.py` (calibrar, comprobar); clave `analisis/tabla_roma_1573.py`, copia sin cambios de CartaRoma1573.
- **Semilla:** 20350001.
- **Orden:** cifra guardada (18ae8d5) → claro (57d43fc) → script y calibración (23341d9) → predicción sellada (c929bf3) → comprobar.
- **Resultados:** `resultados/prueba1_clave_1573_calibracion.txt`, `resultados/prueba1_clave_1573_resultado.txt`.
- **Predicción sellada:** commit c929bf3.

**Antes de mirar.** La pregunta era si la clave de 1573 lee la cifra de 36v y 38r, frente al descifrado de la época (37r-37v).
- Paso de marcas, decidido por la forma: + → e; punto → i; cola → a; lazo → o; rasgo → u. ^, v, = y _ se quitaban.
- Control positivo: el *Quijote* cifrado así, con un 4 % de errores, recupera 0,970.
- P1: superar el p99 de 200 tablas barajadas. P2: llegar a 0,485. Refuta: quedar en el p95 o por debajo.
- Esperado (inferido): refutada.

**Resultado (comprobado).**
- Solo el 47 % de los grupos tiene valor en la clave de 1573.
- Recupera 0,074 de las letras del claro. Las barajadas dan p95 0,070, p99 0,085 y máximo 0,086 (p = 0,035).
- P1 no se cumple; P2 tampoco (0,074 frente a 0,485).
- No cae en la zona de refutación por muy poco: queda entre el p95 y el p99.
- La lectura no se parece al castellano («paiaififedpafaatitiiadati…»).

**Límite.**
- Conclusión: **la clave de 1573 no lee esta carta.** La pequeña ventaja sobre las barajadas no es una lectura.
- Inferido: esa ventaja puede venir de que las marcas de vocal se escriben de forma parecida, sin que los números valgan lo mismo.
- Siguiente paso natural: sacar la tabla de esta misma carta alineando la cifra con su descifrado. Se aparta antes una parte sin mirar.
