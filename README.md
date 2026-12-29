# The Marquis of Alcañices to Philip II in cipher, Rome, 1580: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas#carta-1580).**

> **Status:**
> - **Key reconstructed and tested**, with the prediction sealed before looking: the piece-wise system drawn from three paragraphs
>   reads the fourth, held out, recovering 59.5 % of its letters (shuffled tables, 16.5 % at most).
> - **The letter already has its period decipherment**, on a separate sheet. What is new is the key and the system, not the content.
> - We have found no earlier reading of this key. Notice on Cyphersolver: [notice 4779](https://github.com/dbourdeau/cyphersolver/issues/4779); entry [`targets/alcanices1580`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcanices1580).
>   **Still needed:** review by an expert.

**The whole letter, with notes:** [English](lectura_carta_1580.en.md) · [español](lectura_carta_1580.md)

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-it-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) ·
[Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Limits](#limits) ·
[Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 29 December 2026.*

In the autumn of 1580 don **Álvaro de Borja, Marquis of Alcañices**, wrote from Rome to Philip II a letter with two pages in cipher.
It is kept at the Biblioteca Nacional de España, in the volume *Cartas dirigidas a Felipe II por diferentes personas* (MSS/18181,
ff. 36-39), which the BNE publishes openly. The cipher is on ff. 36v and 38r. Between them lies a loose sheet, f. 37, with the plain
text produced by the King's secretariat.

This is a historical and linguistic study. «Cipher», «key» and «decipher» refer only to this sixteenth-century text.

![On the left, lines of numbers with marks, such as «38 17e 10y 23e 30+ 6.»; on the right, in ordinary handwriting, «Acerca del sentimiento acerca del tratamiento del legado…»](docs/img/carta_1580_cifra_y_descifrado.jpg)

*Left, the beginning of the cipher (f. 36v); right, the beginning of the period decipherment (f. 37r). Photo: Biblioteca Nacional de
España, MSS/18181, viewer image 41, CC BY 4.0; cropped.*

### What we know

- **Who and when** (checked on the photo): signature «Don Álvaro de Borja»; the endorsement reads «Roma. A Su Mag.d. El Marq.s de
  Alcañizes, 3 de 8bre 1580. Rec.da en Badajoz a 6 de 9bre». The letter ends «de Roma a 3 de Oct.e 1580», with a single figure; the
  stroke above it is a flourish, like the one over «30 de Agosto» on f. 36r.
- **The period decipherment covers both cipher pages** (inferred): it ends with the same «ǂ» mark that closes the cipher on f. 38r,
  and its 1,524 letters give 2.1 letters per cipher group.
- **Each group is made of three pieces** (checked in the tests): a **number** for the consonant that opens the syllable, a **mark
  after it** for the vowel and, sometimes, a **mark above** for the closing consonant. Thus «sentimiento» = 23.^ 24b 16b 3^ 24e.
- **It is not the Rome key of 1573** (test 1), although the system is similar: the 1573 key also gives the consonant with the number and
  the vowel with a mark, but with other values.

### What we do not know

- **The rare values.** Numbers seen only a few times (3, 8, 27, 30, 33-38) and whole words seen only once are uncertain.
- **How much the transcription errs.** It was made by a single reader, a Claude model.

<!-- contexto -->
## Historical context and people

**Why it was written.** In 1580 Philip II became King of Portugal, and in the autumn he was at Badajoz. His envoy in Rome reports on the treatment of the legate, a dispute over jurisdictions with the pope, and a proposal of the Dean of Calahorra that he had discussed with the Viceroy of Naples.

**What was worrying them.** Not spoiling the “road that is now open” for negotiating with Gregory XIII. And money: Giacomo Boncompagni, the pope's son, had suggested to his father offering the King the subsidy for an expedition to England. The pope answered that, now that he was King of Portugal, Philip would not need so much help.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg"><img src="docs/img/retratos/1575_genova_felipe_ii.jpg" width="110" alt="Portrait of Philip II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_II_of_Spain">Philip II</a></b><br>recipient</sub></td>
</tr>
</table>

- *Writer:* don **Álvaro de Borja, Marquis of Alcañices**, in Rome on Philip II's business (signature and endorsement).
- *Recipient:* **[Philip II](https://en.wikipedia.org/wiki/Philip_II_of_Spain)**.
- *Mentioned:* **[Gregory XIII](https://en.wikipedia.org/wiki/Pope_Gregory_XIII)**; his son **[Giacomo Boncompagni](https://en.wikipedia.org/wiki/Giacomo_Boncompagni)**; the Viceroy of Naples (by the date, Juan de Zúñiga; inferred); the Dean of Calahorra, author of a proposal the King had ordered to be studied; the Cardinal of Como; the legate (NOT VERIFIED who he was); and, in the plain part, **[Juan (João) Gómez de Silva](https://fuggerzeitungen.univie.ac.at/en/personen/gomes-da-silva-joao)**, Portugal's ambassador in Rome, who came to take his leave before going to kiss the King's hand; his kinsman **[Ruy Gómez de Silva](https://en.wikipedia.org/wiki/Ruy_G%C3%B3mez_de_Silva,_1st_Prince_of_%C3%89boli)**, Prince of Éboli, already dead; and **[Don António](https://en.wikipedia.org/wiki/Ant%C3%B3nio,_Prior_of_Crato)**, Prior of Crato, the other claimant to the crown of Portugal.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip II:** Sofonisba Anguissola, 1565. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg)

</details>

<!-- /contexto -->

## What it says, in Spanish and English

**The part in clear** (f. 36r, end of 38r, and 38v). Alcañices rejoices at the victory of Lisbon and says that the Pope was at the Villa and he himself in
bed, with gout and fever: someone else had to deal with the Pope. At the end he commends the ambassador of Portugal, Juan Gómez de Silva, who is going
to give the King his obedience and never would listen to Don António, the other claimant.

**The part in cipher.** Summary of the period decipherment (ff. 37r-37v), which the reconstructed key reads at 87 %:

- **The legate.** There was «toda satisfación» about the treatment of the legate. The complaints that had been written about were
  only over the business itself, and as to the rest they say he is very pleased.
- **The Dean of Calahorra's proposal.** Alcañices consulted the Viceroy of Naples, who advised asking the Cardinal of Como whether the
  Pope had discussed it with the Dean. Alcañices thinks this unwise: the Pope might be displeased, the Cardinal would have to deny it or
  say he did not remember, and «este camino que agora está abierto», the safest channel for negotiating, would be lost.
- **Resentment over the jurisdictions.** It should not be raised for now, because the settlement of the jurisdictions is going at the
  same pace as before. The King takes it that the resentment will be shown after the jurisdictions are settled.
- **England and the subsidy.** Giacomo Boncompagni wrote that he had told the Pope it was a good moment to urge the King to a «jornada a
  Ingalaterra» and to offer him the subsidy. The Pope answered that, now that Philip II was King of Portugal, he would not need so much
  help. On an earlier occasion the Pope had made «un gran ofrecimiento para esta empresa» and spoken of it with much pleasure, «aunque
  no le salió a nada en lo del subsidio» (though nothing came of it as to the subsidy).

**En español.** Sobre el trato al legado hubo «toda satisfación». Alcañices consultó al virrey de Nápoles por la propuesta del deán de
Calahorra, pero cree que preguntar al cardenal de Como pondría en peligro «este camino que agora está abierto». El resentimiento por
las jurisdicciones debe esperar a que se arreglen. Jacobo Boncompagni había dicho al papa que era buena ocasión para animar al Rey a una
jornada contra Inglaterra y ofrecerle el subsidio; el papa respondió que, siendo ya rey de Portugal, no necesitaría tanta ayuda.

<!-- clave -->
## The key and the cipher system

**Origin.** We drew it ourselves from this letter, matching the cipher with its period decipherment by automatic alignment. It was first
fitted on three paragraphs and checked on the fourth, held out (test 2); the final table uses all four.

**The system.** Each group is a syllable made of three pieces:

| Piece | Where | Values |
|:---:|:---:|:---|
| number | body of the group | consonant that opens the syllable |
| mark after | attached to the number | vowel: e-shaped tail = **o**, cross = **a**, dot = **e**, loop (b) = **i** |
| mark above | over the number | closing consonant: angle = **n**, v = **r**, bar = **s**, slanted stroke = **l** |

**The numbers** (in brackets, how often each value appears in the final alignment):

| Number | Value | Number | Value | Number | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 6 | d (79) | 17 | n (20) | 24 | t (44) |
| 7 | c (35) | 20 | p (31) | 25 | v (20) |
| 8 | b (4) | 21 | qu (36) | 29 | z (8) |
| 15 | l (33) | 22 | r (26) | 35 | pr / pl (9) |
| 16 | m (26) | 23 | s (33) | 36 | tr (3) |

- **Bare numbers, without marks, for vowels:** 3 and 4 = e; 9 and 10 = a; 28 = i; 18 = o. With a mark above they make syllables:
  3^ = en, 3= = es, 9^ = an, 10' = al.
- **Whole words**, often with a cross above or written in letters: 72\* = Portugal, «bana» = Ingalaterra, 137\* = virrey (viceroy),
  76\* = satisfación, 62\* = resolución, 89 = cardenal. Each appears once or twice: they are uncertain.

Example: «tratamiento» = 36+ 24+ 16b 4^ 24e = tra · ta · mi · en · to.

The full table, with the weight of each value, is in [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt).
<!-- /clave -->

## Recent changes and conclusions

### The whole letter, and a name corrected · 29 December 2026

![Two crops of the letter's handwriting: above, «Juo Gomez de Silua que es el que aqui residia por Embaxor de Portugal»; below, «es de los mas cercanos deudos que Ruy gomez dexo en Portu-»](docs/img/carta_1580_embajador.jpg)

*The two names, on f. 38r and f. 38v: the first letter is not the same. Photo: Biblioteca Nacional de España, MSS/18181, viewer images 42 and 43, CC BY 4.0;
cropped.*

- **The parts in clear are now copied in full** (f. 36r, end of 38r, and 38v); they were missing. With them the letter can be read straight through, in
  Spanish and English: [reading](lectura_carta_1580.en.md).
- **We correct the name of the ambassador of Portugal.** He is not Ruy Gómez de Silva but Juan (João) Gómez de Silva. Ruy Gómez is the kinsman the letter
  names later.
- **We correct something else in the report.** The one who is going to give the King his obedience is that ambassador, not Alcañices.
- The opening in clear explains a phrase in the cipher: Giacomo Boncompagni writes «desde la villa», from the Villa, because the Pope was there.

### The key of the 1580 letter is reconstructed: three paragraphs are enough to read the fourth · 28 December 2026

![Lines of numbers with marks, closed with a line and the «ǂ» mark; below, in ordinary handwriting, «Juo Gomez de Silua que es el que aqui residia por Embaxor»](docs/img/carta_1580_fin_cifra.jpg)

*End of the cipher on f. 38r, closed with the «ǂ» mark; the letter goes on in plain text below. Photo: Biblioteca Nacional de España,
MSS/18181, viewer image 42, CC BY 4.0; cropped.*

- **The Rome key of 1573 does not read it** (test 1): it recovers 7.4 % of the decipherment, like a random table.
- **A group-by-group table is not enough**: there are 182 distinct groups for 714 signs.
- **The piece-wise table is.** Drawn from three paragraphs, it recovers 59.5 % of the letters of the fourth, which it had not seen
  (test 2, p = 0.005). With all four paragraphs, the reading recovers 87 % of the period decipherment.

## All tests, in order

| Test | Question | Result | Measure | Threshold |
|:---:|:---|:---:|:---:|:---:|
| 1 | Does the sealed Rome key of 1573 read the letter? | No | 7.4 % of the decipherment; shuffled p99 8.5 % | > p99 and ≥ 48.5 % |
| 2 | Does the piece-wise table, drawn from three paragraphs, read the fourth? | Passed | 59.5 %; shuffled p99 16.5 % | > p99 and ≥ 56.2 % |
| — | Edition: table from all four paragraphs (not sealed) | Matches | 86.8 % of the decipherment | — |

Details, sealed predictions and limits in [`informe_zuniga.md`](informe_zuniga.md) (in Spanish). Hashes of the predictions in
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Limits

- **A single reader.** The whole transcription was made by a Claude model. The cipher was copied and saved in git before the plain
  text was read.
- **The measure is partial.** It counts the letters of the decipherment that appear in order in the reading; it does not say the reading
  is clean.
- **Test 2 was designed looking at the training data.** The piece-wise system was seen in the alignment of the three training
  paragraphs; the fourth was not read with any table until the prediction was sealed. Its cipher and plain text had already been copied.
- **What differs from the period decipherment** is mostly words written with a group of their own that appears only once (V. M., Su
  Santidad, agora, aunque) and r/l and l/m confusions in small marks above.
- **Search for earlier readings.** The volume and the letter are not in Cyphersolver's catalogue or leads (checked on 27 and 28 December
  2026). We have found no earlier reading of this key.

## How to reproduce it

The programs only read the transcriptions of this letter and the text of *Don Quixote* (Project Gutenberg, book 2000, in
`datos/referencia/`). The photos are not in the repository: they are downloaded from the BNE, as explained in
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_clave_1573.py . comprobar
python3 -I analisis/partir_tramos.py .
python3 -I analisis/prueba_tabla_compuesta.py . comprobar
python3 -I analisis/edicion_1580_v2.py .
```

## Licence and credits

- **Photos:** Biblioteca Nacional de España, MSS/18181, CC BY 4.0.
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, table and reading made with Claude Code (Claude, by Anthropic), directed by the author.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
