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

**Prueba 1 · la clave sellada de Roma 1573, sin tocar (preparada y sellada el 2026-12-28, sin hacer).**
- Script `analisis/prueba_clave_1573.py` (semilla 20350001); clave copiada sin cambios de CartaRoma1573 (`analisis/tabla_roma_1573.py`).
- Paso de notación decidido por la forma del trazo antes de aplicar la clave: + → e; punto → i (el palito de 1573); cola e/s → a;
  lazo b → o; rasgo ' → u; ^, v, = y _ se quitan (lo más favorable a la clave). Los grupos sin valor en 1573 se saltan.
- Medida: «recuperado» frente al descifrado de la época (37r-37v). Control positivo (Quijote cifrado con la clave de 1573 y un 4 % de
  grupos cambiados): 0,970; sus barajadas, p99 0,149. Control negativo: 200 tablas barajadas.
- Predicción sellada en el commit c929bf3: P1, supera el p99 de las barajadas; P2, llega a 0,485; refuta, ≤ p95.
- Esperado (inferido antes de mirar): refutada, porque esta cifra usa números del 23 al 38 y más, que la clave de 1573 no tiene.
claro de la época, con controles (tablas barajadas, *Quijote* cifrado), siguiendo el método de las cartas hermanas.

## Pruebas

Ninguna hecha.
