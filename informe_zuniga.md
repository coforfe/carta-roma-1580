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
- **Autor y fecha (comprobado en 38v y en el sobrescrito, que se ve por transparencia en 39r):** firma «Don Álvaro de Borja»;
  sobrescrito «Roma. A Su Mag.d. El Marq.s de Alcañizes, 3 de 8bre 1580. Rec.da en Badajoz a 6 de 9bre». Inferido: Álvaro de Borja,
  marqués de Alcañices, en Roma por encargo de Felipe II. **Corregido el 2026-12-29:** decíamos que había ido a dar la obediencia por
  Portugal; leída entera la 38v, quien va «a besalle la mano y a darle la obediencia» al Rey es el embajador portugués.
- **Partes en claro copiadas enteras el 2026-12-29** (36r, 20 renglones; final de 38r, 3; 38v, 16, más la firma): `resultados/claro_36r_38v_v1.txt`.
  La carta seguida, con notas, en `lectura_carta_1580.md`. El embajador de Portugal es «Juo Gomez de Silua» (João Gomes da Silva), no Ruy Gómez de
  Silva, como decían los README: la J es la de «Jornada», y la R de «Ruy gomez», de la misma mano, es otra. Que Ruy Gómez sea
  el príncipe de Éboli es inferido.
- **Asunto del pasaje cifrado (del descifrado de la época):** el legado y las jurisdicciones; la plática del deán de Calahorra con el
  virrey de Nápoles; el subsidio y una jornada a Inglaterra que Jacobo Boncompagni dijo haber propuesto al papa, ahora que Felipe II
  era rey de Portugal.
- **Fecha (comprobado en la imagen descargada, revisado el 2026-12-29):** «de Roma a 3 de Oct.e 1580», una sola cifra; el trazo de
  encima es un adorno, como el del «30 de Agosto» de la h. 36r (imagen 40). Coincide con el sobrescrito («3 de 8bre»).
- **Firma:** «Don Álvaro de Borja» bajo «beso los pies de v magd su menor criado» (comprobado; ver arriba: es el marqués de
  Alcañices, inferido).
- **El sobrescrito de la imagen 40 (izda.)** es de la carta anterior: «Roma. A Su Mag.d. Fran.co de Vera a 19 de 7bre 1580».
- **Sistema a la vista (inferido):** número seguido de una marca (+, punto, «e», «ð»…), del mismo tipo que la cifra de Roma de 1573
  (número = consonante, marca = vocal). Que sea la misma tabla está por probar.
- **Las «descifradas» de la ficha** (h. 69-76v y 166; imágenes 72-79 y 172) son copias en claro de cartas de Olivares de 1582-1583, sin la
  cifra al lado: no sirven como pares.
- **Recorrido del tomo:** sin ver las imágenes 1-2, 109, 112, 116-128, 130-169, 171 y 173-177 (el visor dejó de cargar). Puede haber más
  cifra.
- **Descargas:** imágenes 40-43, con permiso (`datos/PROCEDENCIA.md`).

## Pruebas preparadas

Ninguna. (Las pruebas 1 y 2 ya están hechas: ver «Pruebas».)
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

### Prueba 2 · tabla por piezas sacada de la propia carta, en el tramo apartado (2026-12-28)

- **Scripts:** `analisis/prueba_tabla_compuesta.py`, `analisis/alinear_piezas.py`, `analisis/alinear_pares.py`, `analisis/partir_tramos.py`.
- **Semilla:** 20350002.
- **Orden:** tramos (d4fb599) → aligner por piezas y calibración (commit anterior a b53043b) → predicción sellada (b53043b) → comprobar.
- **Resultados:** `resultados/prueba2_tabla_compuesta_calibracion.txt`, `resultados/prueba2_tabla_compuesta_resultado.txt`
  (borradores descartados: `prueba2_tabla_propia_calibracion.txt`, `prueba2_tabla_compuesta_calibracion_borrador1.txt`).
- **Predicción sellada:** commit b53043b.

**Antes de mirar.**
- Tramos, cortados solo por longitudes: A, B y C para entrenar (528 grupos); D apartado (179 grupos, de «Jacobo Boncompagni…» a
  «…subsidio»).
- Lo visto en el entrenamiento: cada grupo = número (consonante de arranque) + marca de detrás (vocal) + marca de encima (final).
- El alineador aprende esas piezas por EM. Puede saltar 1-3 palabras del claro en mitad de un tramo, por los huecos [?].
- Calibración: dejando un tramo fuera, 0,662 (barajadas, p99 0,137); control positivo con el *Quijote*, 0,624 (p99 0,118).
- P1: en D, superar el p99 de 200 lecturas con las piezas barajadas. P2: llegar a 0,562. Refuta: quedar en el p95 o por debajo.

**Resultado (comprobado).**
- En D la tabla recupera **0,595** de las letras del descifrado de la época. Barajadas: p95 0,146, p99 0,165; p = 0,005.
- **P1 y P2 se cumplen.**
- La lectura de D sale casi corrida: «…coboboncolpanomeescriiodesdelaila·aidicoa…eelpapaleairespondido…tantanecesidadeca·daparala·nada…
  ofrecimientoparaestapresa…nolesalioanadaenlodelsu·sidio».

**Límite.**
- Un solo lector transcribió la cifra y el claro.
- La tabla de entrenamiento es esta (inferido de A-C; comprobado que lee D):
  - vocales: cola = o, + = a, punto = e, b = i;
  - finales: ^ = n, v = r, ' = l, = = s;
  - arranques: 6 d, 7 c, 8 b, 10 c, 15 l, 16 m, 17 n, 20 p, 22 r, 23 s, 24 t, 29 z, 36 tr…
- Varios números siguen inseguros (3, 12, 21, 25, 28 salen sin consonante; 35 y 38 salen los dos «pr»).
- Las palabras enteras (137*, 107*, 14s*…) solo se conocen si salen en el entrenamiento.
- La carta ya tiene su descifrado de la época: lo nuevo es la clave reconstruida, no el contenido.

## Edición (después de las pruebas, 2026-12-28)

- `analisis/edicion_1580_v2.py` con `analisis/alinear_piezas_v2.py` (copia del alineador sellado con «qu», «gu» y la «v» como
  arranques; el sellado no se toca). Tabla de los cuatro tramos; lectura literal de la clave en `resultados/edicion_v2.txt`.
- **Recupera 0,868 del descifrado de la época** (A 0,896; B 0,873; C 0,907; D 0,822). Todo grupo tiene valor.
- Cotejo letra a letra: las diferencias son sobre todo palabras que la cifra escribe con un grupo propio que sale una sola vez
  (umd, susd, agora, aunque) y confusiones r/l y l/m en marcas de encima pequeñas (inferido: lectura dudosa de la marca).

## Corrección: la clave es Cp.30, y la copia repasada (2026-12-30)

- **De quién es la clave (comprobado).** La tabla que sacamos en la prueba 2 es una parte de **Cp.30**, cifra general de Felipe II publicada por
  J. P. Devos y S. Tomokiyo (*Cryptiana*). La vimos en la copia de Brice Dudout (Cyphersolver, `targets/genova1580/key_frozen.tsv`), al leer la carta
  de Farnesio de 1580 (`coforfe/carta-farnesio-1580`). No hemos consultado el libro ni la página. Lo dicho antes en este informe («lo nuevo es la clave
  reconstruida») queda corregido por este apartado; las pruebas 1 y 2 y sus archivos no se tocan.
- **Comparación grupo a grupo, sobre la copia v1:** 640 de 700 grupos legibles tienen el mismo valor en las dos tablas. De los otros, 30 no tenían valor
  en la nuestra (19 palabras enteras y 11 sílabas), 23 tenían otro y 7 no se forman con las piezas de Cp.30 tal como los copiamos.
- **Copia repasada** (`resultados/cifra_v2.txt`, `resultados/claro_v2.txt`): todos los renglones, mirados otra vez en las imágenes 41 y 42, con la clave y
  el descifrado a la vista. Cambian 48 lugares de la cifra; la lista, en `resultados/edicion_v3.txt`. **Es edición, no prueba.**
- **El error más visible era del descifrado, no de la clave:** el primer renglón de la h. 37r dice «Aca no ay sombra de sentimiento», y lo habíamos copiado
  como «[acerca tachado] acerca [?] del sentimiento». También: «negocio y comission a q fue», «que muestra estar», «y aduierta de lo q se deue
  hazer», «viniere» y «no tenia».
- **Resultado:** los 704 grupos tienen valor. Con la copia v1 sin tocar, Cp.30 y las palabras dan 0,884 de las letras del descifrado; con la v2, 0,994.
  Lo que difiere es ortografía («offrescido», «jurisdictiones»), «escreui» por «escriui» (dudoso en la foto), «pratica» por «platica» (falta la raya
  de debajo) y «en ella» por «en ello».
- **Palabras nuevas** (de esta carta, por el descifrado): 38 acá, 42 agora, 55 aquí, 67 aunque, 79 buena, 107* Su Santidad, 145* Vuestra Majestad
  (copiado antes «14s*»: el 5 de esta mano parece una s), sem negocio, ral inconviniente, num ocasión. 72* es «rey de Portugal», no solo «Portugal».
  «bam» o «bana» (Ingalaterra): dudoso.
- **Orden alfabético (comprobado):** los seis números sin cruz van en orden (15 de 15 parejas) y los seis con cruz, también (15 de 15); al azar, una vez de
  cada 720 cada lista. Sus valores salen del descifrado, sin mirar el orden. Juntas con las palabras de Farnesio siguen en orden, pero allí
  dos (plaza y pero) se corrigieron por el orden mismo: esa cuenta no se usa como prueba.
- **Límite:** un solo lector. Las palabras de un solo sitio (diez de dieciséis) dependen de ese sitio.

## Publicación (2026-12-28)

- Repositorio público: https://github.com/coforfe/carta-roma-1580 (con la autorización permanente para lecturas que han pasado su prueba).
- Aviso en Cyphersolver: https://github.com/dbourdeau/cyphersolver/issues/4779. Índice de la serie actualizado (`cartas-cifradas`).

