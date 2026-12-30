# Carta en cifra del marqués de Alcañices a Felipe II, Roma, 1580: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1580).**

> **Estado:**
> - **La cifra se lee entera** y dice lo mismo que el descifrado que hizo la secretaría del Rey en 1580: coincide el 99,4 % de las letras.
> - **La clave no es nuestra.** Es la **Cp.30** de Felipe II, publicada por J. P. Devos y S. Tomokiyo. Hasta el 30 de diciembre de 2026 decíamos aquí
>   que la habíamos reconstruido nosotros, sin saber que estaba publicada.
> - Aviso en Cyphersolver: [aviso 4779](https://github.com/dbourdeau/cyphersolver/issues/4779); ficha [`targets/alcanices1580`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcanices1580).
>   **Falta** que lo revise una persona experta.

**La carta entera, comentada:** [español](lectura_carta_1580.md) · [English](lectura_carta_1580.en.md)

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) ·
[Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) ·
[Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

En el otoño de 1580 don **Álvaro de Borja, marqués de Alcañices**, escribió desde Roma a Felipe II una carta con dos páginas en cifra.
Se conserva en la Biblioteca Nacional de España, en el tomo de *Cartas dirigidas a Felipe II por diferentes personas* (MSS/18181,
h. 36-39), que la BNE publica en abierto. La cifra está en las hojas 36v y 38r. Entre las dos va una hoja suelta, la 37, con el texto
en claro que sacó la secretaría del Rey.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a este texto del siglo XVI.

![A la izquierda, renglones de números con marcas, como «38 17e 10y 23e 30+ 6.»; a la derecha, en letra corriente, «Acá no ay sombra de sentimiento acerca del tratamiento del legado…»](docs/img/carta_1580_cifra_y_descifrado.jpg)

*A la izquierda, el principio de la cifra (h. 36v); a la derecha, el principio del descifrado de la época (h. 37r). Foto: Biblioteca
Nacional de España, MSS/18181, imagen 41 del visor, CC BY 4.0; recortada.*

### Lo que sabemos

- **Quién y cuándo** (comprobado en la foto): firma «Don Álvaro de Borja»; el sobrescrito dice «Roma. A Su Mag.d. El Marq.s de
  Alcañizes, 3 de 8bre 1580. Rec.da en Badajoz a 6 de 9bre». La carta acaba «de Roma a 3 de Oct.e 1580», con una sola cifra; el
  trazo de encima es un adorno, como el del «30 de Agosto» de la h. 36r.
- **El descifrado de la época cubre las dos páginas de cifra** (inferido): acaba con la misma marca «ǂ» que cierra la cifra de 38r, y
  sus 1524 letras dan 2,1 letras por grupo de cifra.
- **Cada grupo se compone de tres piezas** (comprobado en las pruebas): un **número** para la consonante con que empieza la sílaba, una
  **marca detrás** para la vocal y, a veces, una **marca encima** para la consonante final. Así, «sentimiento» = 23.^ 24b 16b 3^ 24e.
- **La clave es la Cp.30 de Felipe II** (comprobado): lee los 704 grupos de la carta y da el mismo texto que el descifrado de la época.
- **No es la clave de Roma de 1573** (prueba 1), aunque el sistema se le parece: la de 1573 también da la consonante con el número y la
  vocal con una marca, pero con otros valores.

### Lo que no sabemos

- **Las palabras de un solo sitio.** Diez de los dieciséis grupos que valen una palabra entera salen una sola vez; su valor lo da el descifrado de la
  época. El signo de «Ingalaterra» se lee mal en la foto: «bam» o «bana».
- **Cuánto falla la transcripción.** La hizo un solo lector, un modelo de Claude.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En 1580 Felipe II se hizo rey de Portugal, y en otoño estaba en Badajoz. Su enviado en Roma le informa del trato dado al legado, de un pleito de jurisdicciones con el papa y de una propuesta del deán de Calahorra que había consultado con el virrey de Nápoles.

**Qué preocupaba.** No estropear el «camino que agora está abierto» para negociar con Gregorio XIII. Y el dinero: Jacobo Boncompagni, hijo del papa, le había propuesto a su padre ofrecer al Rey el subsidio para una «jornada a Ingalaterra». El papa respondió que, siendo ya rey de Portugal, Felipe no necesitaría tanta ayuda.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg"><img src="docs/img/retratos/1575_genova_felipe_ii.jpg" width="110" alt="Retrato de Felipe II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a">Felipe II</a></b><br>recibe la carta</sub></td>
</tr>
</table>

- *Escribe:* don **Álvaro de Borja, marqués de Alcañices**, en Roma por encargo de Felipe II (firma y sobrescrito).
- *Recibe:* **[Felipe II](https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a)**.
- *Se menciona a:* **[Gregorio XIII](https://es.wikipedia.org/wiki/Gregorio_XIII)**; su hijo **[Jacobo Boncompagni](https://es.wikipedia.org/wiki/Giacomo_Boncompagni)**; el virrey de Nápoles (por la fecha, Juan de Zúñiga; inferido); el deán de Calahorra, autor de una propuesta que el Rey había mandado estudiar; el cardenal de Como; el legado (NO VERIFICADO de quién se trata); y, en la parte en claro, **[Juan (João) Gómez de Silva](https://fuggerzeitungen.univie.ac.at/en/personen/gomes-da-silva-joao)**, embajador de Portugal en Roma, que fue a despedirse antes de ir a besar la mano al Rey; su pariente **[Ruy Gómez de Silva](https://es.wikipedia.org/wiki/Ruy_G%C3%B3mez_de_Silva)**, príncipe de Éboli, ya muerto; y **[don Antonio](https://es.wikipedia.org/wiki/Antonio,_prior_de_Crato)**, prior de Crato, el otro pretendiente a la corona de Portugal.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe II:** Sofonisba Anguissola, 1565. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg)

</details>

<!-- /contexto -->

## Qué dice, en español y en inglés

**La parte en claro** (h. 36r, final de 38r y 38v). Alcañices se alegra de la victoria de Lisboa y cuenta que el papa estaba en la Villa y él en cama,
con gota y calentura: otro tuvo que hacer la gestión. Al final recomienda al embajador de Portugal, Juan Gómez de Silva, que vuelve a dar la
obediencia al Rey y nunca quiso oír a don Antonio, el otro pretendiente.

**La parte en cifra.** Resumen del descifrado de la época (h. 37r-37v), que la clave Cp.30 lee igual:

- **El legado.** «Acá no hay sombra de sentimiento» por el trato que se le dio, «sino toda satisfación». Las quejas que había escrito eran solo por
  «el mismo negocio y comisión a que fue»; en lo demás, dicen, «muestra estar muy contento».
- **La propuesta del deán de Calahorra.** Alcañices consultó al virrey de Nápoles. El virrey le aconsejaba preguntar al cardenal de
  Como si el papa había hablado de ello con el deán; Alcañices no lo ve bien. El papa podría molestarse, el cardenal tendría que negarlo
  o decir que no se acordaba, y se perdería «este camino que agora está abierto», el más seguro para negociar.
- **El resentimiento por las jurisdicciones.** Por ahora no hay que tratarlo, porque el arreglo de las jurisdicciones sigue al paso de
  antes. El Rey da por hecho que el resentimiento se mostrará después de arreglarse las jurisdicciones.
- **Inglaterra y el subsidio.** Jacobo Boncompagni le escribió que había dicho al papa que era buena ocasión para animar al Rey a una
  «jornada a Ingalaterra» y ofrecerle el subsidio. El papa respondió que, siendo ya Felipe II rey de Portugal, no tendría tanta
  necesidad de ayuda. Otra vez, cuando se habló de ello, el papa había hecho «un gran ofrecimiento para esta empresa» y había hablado
  con mucho gusto, «aunque no le salió a nada en lo del subsidio».

**In English.** In Rome there was «no shadow of resentment» over the treatment of the legate, «but full satisfaction». Alcañices consulted the Viceroy of Naples about a
proposal of the Dean of Calahorra, but thinks that asking the Cardinal of Como would endanger «this road that is now open». Resentment over
the jurisdictions should wait until they are settled. Giacomo Boncompagni had told the Pope it was a good moment to urge the King to an
expedition against England and offer him the subsidy. The Pope answered that, now that Philip was King of Portugal, he would not need
so much help; on an earlier occasion he had made «a great offer for this enterprise», though nothing came of the subsidy.

<!-- clave -->
## La clave y el sistema de cifrado

**De quién es.** Es la **Cp.30**, una cifra general de Felipe II que publicó **J. P. Devos** y que **S. Tomokiyo** explica en su página *Cryptiana*.
Hemos usado la copia que **Brice Dudout** puso en Cyphersolver ([`targets/genova1580`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580));
no hemos visto ni el libro ni la página. **No es nuestra**, aunque aquí lo dijimos hasta el 30 de diciembre de 2026.

**Cómo llegamos a ella.** Primero sacamos una tabla de esta misma carta, casando la cifra con su descifrado de la época (prueba 2). Esa tabla leyó
después una [carta de Alejandro Farnesio](https://github.com/coforfe/carta-farnesio-1580) del mismo año, y al estudiarla encontramos la Cp.30. Las
dos tablas dan el mismo valor a 640 de los 700 grupos legibles de nuestra primera copia. A 30 no les habíamos dado valor; en casi todos los demás,
el signo estaba mal copiado o el valor nos había salido incompleto.

**El sistema.** Cada grupo es una sílaba hecha de hasta tres piezas:

| Pieza | Dónde va | Valores |
|:---:|:---:|:---|
| número o letra | base del grupo | la consonante con que empieza la sílaba |
| marca de detrás | pegada a la base | cruz = **a** · punto = **e** · lazo (b) = **i** · cola (e) = **o** · palito = **u** |
| marca de encima | sobre la base | ángulo = **n** · uve = **r** · raya = **s** · rasgo inclinado = **l** · al revés = **m** · dos puntos = letra doble |
| raya debajo | bajo la base | la r pasa a **l**: 35+ = pra, con raya = pla |

**Los números** que salen en esta carta:

| Número | Vale | Número | Vale | Número | Vale | Número | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 2 | f | 9, 10 | a | 18 | o | 28 | y |
| 3, 4 | e | 11 | g | 20 | p | 29 | z |
| 6 | d | 12 | h | 21 | qu | 30 | br |
| 7 | c | 14 | j | 22 | r | 31 | cr |
| 8 | b | 15 | l | 23 | s | 33 | fr |
| | | 16 | m | 24 | t | 34 | gr |
| | | 17 | n | 25, 27 | u, x | 35, 36 | pr, tr |

**Palabras enteras.** Las sacamos de esta carta, por el descifrado de la época; 145 con cruz ya estaba en la copia de Dudout. Entre paréntesis,
cuántas veces sale:

| Tipo | Palabras |
|:---:|:---|
| número con cruz encima | 62 resolución (1) · 72 rey de Portugal (1) · 76 satisfación (1) · 107 Su Santidad (3) · 137 virrey (2) · 145 Vuestra Majestad (6) |
| número sin cruz | 38 acá (1) · 42 agora (3) · 55 aquí (1) · 67 aunque (2) · 79 buena (1) · 89 cardenal (2) |
| en letras | sem negocio (1) · ral inconviniente (1) · num ocasión (1) · bam (?) Ingalaterra (1) |

**Una comprobación que no depende del texto:** en cada una de las dos listas de números, las palabras van por orden alfabético, sin ninguna
excepción. Al azar, cada lista saldría así una de cada 720 veces.

Ejemplo: 38 · 17e · 10 · y · 23e\` · 30+ · 6. · 23.^ · 24b · 16b · 3^ · 24e = acá · no · a · y · som · bra · de · sen · ti · mi · en · to.

Toda la carta, renglón a renglón, en [`resultados/edicion_v3.txt`](resultados/edicion_v3.txt); la tabla, en
[`analisis/tabla_cp30.py`](analisis/tabla_cp30.py).
<!-- /clave -->

## Cambios recientes y conclusiones

### La clave ya estaba publicada, y la primera frase decía otra cosa · 30 de diciembre de 2026

![Arriba, el primer renglón de la cifra: «38 17e 10 y 23e 30+ 6. 23. 24b 16b 3 24e»; abajo, en letra corriente, «Aca no ay sombra de sentimiento acerca del tratamiento del legado sino toda satisfacion»](docs/img/carta_1580_aca_no_ay_sombra.jpg)

*El primer renglón de la cifra (h. 36v) y, debajo, el del descifrado de la época (h. 37r). Foto: Biblioteca Nacional de España, MSS/18181, imagen 41 del
visor, CC BY 4.0; recortada.*

- **Corregimos de quién es la clave.** Es la Cp.30 de Felipe II, ya publicada; la tabla que sacamos de esta carta era una parte de ella. La encontramos
  al leer la [carta de Farnesio](https://github.com/coforfe/carta-farnesio-1580).
- **Los grupos que dimos por vacíos tienen valor.** Eran treinta: diecinueve son palabras enteras («Vuestra Majestad», «Su Santidad»,
  «agora», «aunque», «negocio», «acá»…) y once, sílabas, casi todas mal copiadas.
- **Corregimos el principio de la carta.** Leíamos «Acerca […] del sentimiento». Dice «**Acá no hay sombra de sentimiento** acerca del tratamiento del
  legado, sino toda satisfación». El error estaba en nuestra copia del descifrado, que ahí se lee mal; la cifra lo aclara.
- **Ya no quedan huecos en la parte en cifra.** También cambian otras palabras del descifrado, como «no tenía» (leíamos «no ternía») y «cuando su
  respuesta viniere» (leíamos «tuviere»).
- **Medida:** la copia antigua de la cifra, sin tocar, da el 88,4 % de las letras del descifrado; la repasada, el 99,4 %. El repaso se hizo con la
  clave y el descifrado delante: es edición, no una prueba.

### La carta entera, y un nombre corregido · 29 de diciembre de 2026

![Dos recortes de la letra de la carta: arriba, «Juo Gomez de Silua que es el que aqui residia por Embaxor de Portugal»; abajo, «es de los mas cercanos deudos que Ruy gomez dexo en Portu-»](docs/img/carta_1580_embajador.jpg)

*Los dos nombres, en la h. 38r y en la 38v: la primera letra no es la misma. Foto: Biblioteca Nacional de España, MSS/18181, imágenes 42 y 43 del visor,
CC BY 4.0; recortada.*

- **Copiadas enteras las partes en claro** (h. 36r, final de 38r y 38v), que faltaban. Con ellas la carta se lee seguida, en español y en inglés:
  [lectura](lectura_carta_1580.md).
- **Corregimos el nombre del embajador de Portugal.** No es Ruy Gómez de Silva, sino Juan (João) Gómez de Silva. Ruy Gómez es el pariente que la
  carta nombra después.
- **Corregimos otra cosa del informe.** Quien va a dar la obediencia al Rey es ese embajador, no Alcañices.
- El principio en claro explica una frase de la cifra: Jacobo Boncompagni escribe «desde la villa» porque el papa estaba en la Villa.

### La clave de la carta de 1580 está reconstruida: tres párrafos bastan para leer el cuarto · 28 de diciembre de 2026

![Renglones de números con marcas, cerrados con una raya y la marca «ǂ»; debajo, en letra corriente, «Juo Gomez de Silua que es el que aqui residia por Embaxor»](docs/img/carta_1580_fin_cifra.jpg)

*Final de la cifra de la h. 38r, cerrado con la marca «ǂ»; debajo sigue la carta en claro. Foto: Biblioteca Nacional de España,
MSS/18181, imagen 42 del visor, CC BY 4.0; recortada.*

- **La clave de Roma de 1573 no la lee** (prueba 1): recupera el 7,4 % del descifrado, como una tabla al azar.
- **Una tabla grupo a grupo no basta**: hay 182 grupos distintos para 714 signos.
- **La tabla por piezas sí.** Sacada de tres párrafos, recupera el 59,5 % de las letras del cuarto, que no había visto
  (prueba 2, p = 0,005). Con los cuatro párrafos, la lectura recupera el 87 % del descifrado de la época.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida | Umbral |
|:---:|:---|:---:|:---:|:---:|
| 1 | ¿Lee la carta la clave sellada de Roma de 1573? | No | 7,4 % del descifrado; barajadas p99 8,5 % | > p99 y ≥ 48,5 % |
| 2 | ¿Lee la tabla por piezas, sacada de tres párrafos, el cuarto? | Superada | 59,5 %; barajadas p99 16,5 % | > p99 y ≥ 56,2 % |
| — | Edición: tabla de los cuatro párrafos (sin sellar) | Casa | 86,8 % del descifrado | — |
| — | Edición con la clave publicada Cp.30 y la copia repasada (sin sellar) | Casa | 99,4 % del descifrado | — |

Detalle, predicciones selladas y límites en [`informe_zuniga.md`](informe_zuniga.md). Huellas de las predicciones, en
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Límites

- **Un solo lector.** Toda la transcripción la hizo un modelo de Claude. La primera copia de la cifra se guardó en git antes de leer el claro. La
  segunda, del 30 de diciembre, se hizo con la clave y el claro a la vista: cambia 48 lugares.
- **La medida es parcial.** Cuenta las letras del descifrado que salen en orden en la lectura; no dice que la lectura sea limpia. En la última edición no
  se tienen en cuenta la h, las letras dobles ni las parejas u/v e i/j/y.
- **La prueba 2 se diseñó mirando el entrenamiento.** El sistema por piezas se vio en la alineación de los tres párrafos de
  entrenamiento; el cuarto no se miró con ninguna tabla hasta sellar la predicción. La cifra y el claro del cuarto ya estaban copiados.
- **Lo que difiere del descifrado de la época** es casi todo ortografía («ofrecido» y «offrescido»). Además la cifra pone «en ella», y el
  descifrado, «en ello».
- **Búsqueda de lecturas anteriores.** El tomo y la carta no están en el catálogo ni en los leads de Cyphersolver (comprobado el 27 y el
  28 de diciembre de 2026). La clave sí estaba publicada, y no la encontramos entonces.

## Cómo reproducirlo

Los programas solo leen las transcripciones de esta carta y el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/`). Las fotos no van en el repositorio: se descargan de la BNE, como explica
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_clave_1573.py . comprobar
python3 -I analisis/partir_tramos.py .
python3 -I analisis/prueba_tabla_compuesta.py . comprobar
python3 -I analisis/edicion_1580_v2.py .
python3 -I analisis/edicion_1580_v3.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, MSS/18181, CC BY 4.0.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Clave Cp.30:** J. P. Devos y S. Tomokiyo; copia de Brice Dudout en Cyphersolver, CC BY 4.0.
- Transcripción, tabla y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
