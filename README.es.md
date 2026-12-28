# Carta en cifra del marqués de Alcañices a Felipe II, Roma, 1580: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **Clave reconstruida y probada**, con la predicción sellada antes de mirar: el sistema por piezas que sacamos de tres párrafos lee
>   el cuarto, apartado, con el 59,5 % de sus letras (tablas barajadas, 16,5 % como mucho).
> - **La carta ya tiene su descifrado de la época**, en hoja aparte. Lo nuevo es la clave y el sistema, no el contenido.
> - No hemos encontrado ninguna lectura anterior de esta clave. Aviso en Cyphersolver: [aviso 4779](https://github.com/dbourdeau/cyphersolver/issues/4779).
>   **Falta** que lo revise una persona experta.

**Ir a:** [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) ·
[Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) ·
[Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 28 de diciembre de 2026.*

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
  Alcañizes, 3 de 8bre 1580. Rec.da en Badajoz a 6 de 9bre».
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
- **El día exacto.** El sobrescrito dice 3 de octubre; en la línea de fecha de la carta el día se lee mal (¿3 o 23?).

## Contexto histórico y personajes

En 1580 Felipe II se hizo con el trono de Portugal; en otoño estaba en Badajoz, donde recibió esta carta. Desde Roma, Alcañices le
cuenta lo que trata con el papa Gregorio XIII y su entorno. En la parte en claro de 38r-38v cuenta que **Ruy Gómez de Silva**, que
residía en Roma como embajador de Portugal, fue a verle y a despedirse antes de ir a besar la mano al Rey.

Personas que salen en la parte cifrada:
- **Jacobo (Giacomo) Boncompagni**, hijo del papa Gregorio XIII.
- **El virrey de Nápoles.** Por la fecha sería Juan de Zúñiga (virrey de 1579 a 1582; inferido, NO VERIFICADO aquí).
- **El deán de Calahorra**, autor de una propuesta («plática») que el Rey había mandado estudiar.
- **El legado**, cuyo trato había molestado en la corte (NO VERIFICADO de quién se trata).

## Qué dice, en español y en inglés

Resumen del descifrado de la época (h. 37r-37v), que la clave reconstruida lee al 87 %:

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

### La clave de la carta de 1580 está reconstruida: tres párrafos bastan para leer el cuarto · 28 de diciembre de 2026

![Renglones de números con marcas, cerrados con una raya y la marca «ǂ»; debajo, en letra corriente, «Ruy Gómez de Silva que aquí residía por embaxador»](docs/img/carta_1580_fin_cifra.jpg)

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
