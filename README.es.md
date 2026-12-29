# Carta en cifra del marqués de Alcañices a Felipe II, Roma, 1580: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1580).**

> **Estado:**
> - **Clave reconstruida y probada**, con la predicción sellada antes de mirar: el sistema por piezas que sacamos de tres párrafos lee
>   el cuarto, apartado, con el 59,5 % de sus letras (tablas barajadas, 16,5 % como mucho).
> - **La carta ya tiene su descifrado de la época**, en hoja aparte. Lo nuevo es la clave y el sistema, no el contenido.
> - No hemos encontrado ninguna lectura anterior de esta clave. Aviso en Cyphersolver: [aviso 4779](https://github.com/dbourdeau/cyphersolver/issues/4779); ficha [`targets/alcanices1580`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcanices1580).
>   **Falta** que lo revise una persona experta.

**La carta entera, comentada:** [español](lectura_carta_1580.md) · [English](lectura_carta_1580.en.md)

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) ·
[Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) ·
[Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

En el otoño de 1580 don **Álvaro de Borja, marqués de Alcañices**, escribió desde Roma a Felipe II una carta con dos páginas en cifra.
Se conserva en la Biblioteca Nacional de España, en el tomo de *Cartas dirigidas a Felipe II por diferentes personas* (MSS/18181,
h. 36-39), que la BNE publica en abierto. La cifra está en las hojas 36v y 38r. Entre las dos va una hoja suelta, la 37, con el texto
en claro que sacó la secretaría del Rey.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a este texto del siglo XVI.

![A la izquierda, renglones de números con marcas, como «38 17e 10y 23e 30+ 6.»; a la derecha, en letra corriente, «Acerca del sentimiento acerca del tratamiento del legado…»](docs/img/carta_1580_cifra_y_descifrado.jpg)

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
- **No es la clave de Roma de 1573** (prueba 1), aunque el sistema se le parece: la de 1573 también da la consonante con el número y la
  vocal con una marca, pero con otros valores.

### Lo que no sabemos

- **Los valores raros.** Los números que salen pocas veces (3, 8, 27, 30, 33-38) y las palabras enteras vistas una sola vez son
  inseguros.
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

**La parte en cifra.** Resumen del descifrado de la época (h. 37r-37v), que la clave reconstruida lee al 87 %:

- **El legado.** Sobre el trato al legado hubo «toda satisfación». Los descontentos de que se había escrito fueron solo por el negocio,
  y de lo demás dicen que está muy contento.
- **La propuesta del deán de Calahorra.** Alcañices consultó al virrey de Nápoles. El virrey le aconsejaba preguntar al cardenal de
  Como si el papa había hablado de ello con el deán; Alcañices no lo ve bien. El papa podría molestarse, el cardenal tendría que negarlo
  o decir que no se acordaba, y se perdería «este camino que agora está abierto», el más seguro para negociar.
- **El resentimiento por las jurisdicciones.** Por ahora no hay que tratarlo, porque el arreglo de las jurisdicciones sigue al paso de
  antes. El Rey da por hecho que el resentimiento se mostrará después de arreglarse las jurisdicciones.
- **Inglaterra y el subsidio.** Jacobo Boncompagni le escribió que había dicho al papa que era buena ocasión para animar al Rey a una
  «jornada a Ingalaterra» y ofrecerle el subsidio. El papa respondió que, siendo ya Felipe II rey de Portugal, no tendría tanta
  necesidad de ayuda. Otra vez, cuando se habló de ello, el papa había hecho «un gran ofrecimiento para esta empresa» y había hablado
  con mucho gusto, «aunque no le salió a nada en lo del subsidio».

**In English.** There was «full satisfaction» about the treatment of the legate. Alcañices consulted the Viceroy of Naples about a
proposal of the Dean of Calahorra, but thinks that asking the Cardinal of Como would endanger «this road that is now open». Resentment over
the jurisdictions should wait until they are settled. Giacomo Boncompagni had told the Pope it was a good moment to urge the King to an
expedition against England and offer him the subsidy. The Pope answered that, now that Philip was King of Portugal, he would not need
so much help; on an earlier occasion he had made «a great offer for this enterprise», though nothing came of the subsidy.

<!-- clave -->
## La clave y el sistema de cifrado

**Origen.** La sacamos nosotros de esta misma carta, casando la cifra con su descifrado de la época con un alineado automático. Primero
se buscó con tres párrafos y se comprobó en el cuarto, apartado (prueba 2); la tabla final usa los cuatro.

**El sistema.** Cada grupo es una sílaba hecha de tres piezas:

| Pieza | Dónde va | Valores |
|:---:|:---:|:---|
| número | base del grupo | consonante con que empieza la sílaba |
| marca de detrás | pegada al número | vocal: cola en forma de e = **o**, cruz = **a**, punto = **e**, lazo (b) = **i** |
| marca de encima | sobre el número | consonante final: ángulo = **n**, uve = **r**, raya = **s**, rasgo inclinado = **l** |

**Los números** (entre paréntesis, las veces que se ha visto cada valor en el alineado final):

| Número | Vale | Número | Vale | Número | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 6 | d (79) | 17 | n (20) | 24 | t (44) |
| 7 | c (35) | 20 | p (31) | 25 | v (20) |
| 8 | b (4) | 21 | qu (36) | 29 | z (8) |
| 15 | l (33) | 22 | r (26) | 35 | pr / pl (9) |
| 16 | m (26) | 23 | s (33) | 36 | tr (3) |

- **Números solos, sin marca, para vocales:** 3 y 4 = e; 9 y 10 = a; 28 = i; 18 = o. Con marca encima hacen sílabas: 3^ = en,
  3= = es, 9^ = an, 10' = al.
- **Palabras enteras**, a menudo con una cruz encima o en letras: 72\* = Portugal, «bana» = Ingalaterra, 137\* = virrey,
  76\* = satisfación, 62\* = resolución, 89 = cardenal. Cada una sale una o dos veces: son inseguras.

Ejemplo: «tratamiento» = 36+ 24+ 16b 4^ 24e = tra · ta · mi · en · to.

La tabla completa, con el peso de cada valor, está en [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt).
<!-- /clave -->

## Cambios recientes y conclusiones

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

Detalle, predicciones selladas y límites en [`informe_zuniga.md`](informe_zuniga.md). Huellas de las predicciones, en
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Límites

- **Un solo lector.** Toda la transcripción la hizo un modelo de Claude. La cifra se copió y se guardó en git antes de leer el claro.
- **La medida es parcial.** Cuenta las letras del descifrado que salen en orden en la lectura; no dice que la lectura sea limpia.
- **La prueba 2 se diseñó mirando el entrenamiento.** El sistema por piezas se vio en la alineación de los tres párrafos de
  entrenamiento; el cuarto no se miró con ninguna tabla hasta sellar la predicción. La cifra y el claro del cuarto ya estaban copiados.
- **Lo que difiere del descifrado de la época** son sobre todo palabras escritas con un grupo propio que sale una sola vez (V. M., Su
  Santidad, agora, aunque) y confusiones r/l y l/m en marcas de encima pequeñas.
- **Búsqueda de lecturas anteriores.** El tomo y la carta no están en el catálogo ni en los leads de Cyphersolver (comprobado el 27 y el
  28 de diciembre de 2026). No hemos encontrado ninguna lectura anterior de esta clave.

## Cómo reproducirlo

Los programas solo leen las transcripciones de esta carta y el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/`). Las fotos no van en el repositorio: se descargan de la BNE, como explica
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_clave_1573.py . comprobar
python3 -I analisis/partir_tramos.py .
python3 -I analisis/prueba_tabla_compuesta.py . comprobar
python3 -I analisis/edicion_1580_v2.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, MSS/18181, CC BY 4.0.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción, tabla y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
