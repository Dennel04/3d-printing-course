# Prindisuunad ja analüüs Jupyteris

## Kolm mudelit, kolm orientatsiooni

Tee PrusaSliceris ühe eksemplariga projekt iga rea kohta. Kasuta sama printeri, otsiku, PLA, kihikõrguse, perimeetrite ja täidise profiili. Säilita algne O-A 3MF lähtepunktina. Tugi ja brim lisa vajaduse järgi sama reegli alusel ning märgi seade reale. Kontrolli tegelikke ekstrusiooniradu, esimest kihti ja tugede eemaldamise võimalust. Märgi ebaõnnestunud viilutus või sobimatu paigutus koos põhjusega. Originaali piloot kasutab olemasolevat detaili või algsest 3MF-ist tehtud asendust. Võrdlusseerias säilita O geomeetria ja vali kõigi kolme versiooni orientatsioon mõõdiku järgi. [Originaali profiil](../docs/analysis_original.md#klaasihoidiku-lähtegeomeetria-ja-print)

Klaasihoidiku asendite ettepanek on A = jalad all (mudeli +Z üles), B = külg all (+X üles), C = pesa servad all (−Z üles). Kontrolli kõigil mudelitel sama teljestikku. Salvesta vajadusel pöördenurk ja telg. Märgi kihtide suhe tegeliku koormuse ja kriitilise koha tõmbepingega. Vali iga versiooni jaoks kiireim lubatud orientatsioon, mis jääb prinditavuse, liideste ja [tugevusprognoosi](../docs/simulation.md) piiridesse. Füüsiline tugevus selgub katsega.

| Versioon | Orientatsioon | 3MF / profiili viide | Slaiseri ajahinnang (min) | Slaiseri filamendihinnang (g) | Slaiseri tugi / brim (g) | Kihid ja koormussuund | Valik või kõrvalejätmise põhjus |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| O | A · +Z | [Lab 2 algne 3MF](../../lab2/glass-input-holder/3mf/glass-input-holder.3mf) | 41,97 | 28,19 | 0 / 0 | | Originaali asend. Slaiser hoiatas pikkade sildade eest. |
| O | B · +X | [O-B 3MF](../glass-input-holder/3mf/glass-input-holder-v3-O-B.3mf) | 92,25 | 36,92 | 9,08 / 0,21 | Ootab koormussuunda | Külili. Kitsas esimene kiht, 5 mm välisbrim ja orgaanilised toed. |
| O | C · −Z | [O-C 3MF](../glass-input-holder/3mf/glass-input-holder-v3-O-C.3mf) | 64,33 | 31,36 | 3,61 / 0 | Ootab koormussuunda | Pesaservad all. Toed nelja pesa kohal. |
| H | A · +Z | | | | | | |
| H | B · +X | | | | | | |
| H | C · −Z | | | | | | |
| G | A · +Z | | | | | | |
| G | B · +X | | | | | | |
| G | C · −Z | | | | | | |

Lukusta üks seeria orientatsioon versiooni kohta ning kanna see enne printimist ennustusse ja proovide CSV-sse. Üheksa viilutust annavad asendivaliku. Üheksa füüsilist eksemplari on kolm kordust iga versiooni valitud asendis.

### Originaali viilutuse kontroll

29.11.2026. PrusaSlicer 2.9.7 kasutas algse 3MF-i CORE One HF 0,4 mm profiili, Prusament PLA-d, 0,20 mm kihti, kaht perimeetrit ja 15% täidet. O-B pöörasin Y ümber −90° ja O-C X ümber 180°.

- O-B toeta viilutuses hoiatas slaiser nõrga nakkumise ja pikkade sildade eest. Lisasin 5 mm välisbrim'i ja automaatsed orgaanilised toed alusplaadilt. Detaili esimene kontakt on ligikaudu 4,5 mm lai. Toed on külgedelt ligipääsetavad. Pärast eemaldamist kontrolli jalgu ja pesaääri.
- O-C toeta viilutuses hoiatas slaiser õhus olevate silla kinnituspunktide ja pikkade sildade eest. Lisasin samad orgaanilised toed. Esimene kiht toetub laialt servadele ja vaheseintele. Toed on ligipääsetavad nelja pesa avast. Pärast eemaldamist kontrolli pesapõhju ja servasid selleks, et klaas istuks tasaselt.
- Lõplikus viilutuses PrusaSlicer hoiatusi ei andnud. Ajad on **1 h 32 min 15 s** ja **1 h 4 min 20 s** normal mode'is. Kogukulu tuleb slaiserist. Toe ja brim'i massid arvutasin vastavate G-koodi radade ekstrusioonist PLA tihedusega 1,24 g/cm³. Eemaldamise ja nakkumise tegelik tulemus selgub prindil. Seeria asend on valimata.

## Notebook

Ava [analysis.ipynb](analysis.ipynb) Jupyteris ja käivita kõik lahtrid. Töövihik loeb [test.csv](../data/test.csv) ja [Fusioni printimiseelse prognoosi](../docs/simulation.md#ennustus-enne-printi). Täida `*_ok` väärtusega `yes` või `no`, `orientation_id` väärtusega A, B või C ja `tested_at` ISO 8601 ajana koos nihkega. Seo mõõduleht, rikkeviis, viimane läbitud jõuaste ning STL ja 3MF vastava proovi reaga. Töövihik kuvab mõõdetud rikkejõud ja jõupiirini jõudnud katsed eraldi.

29.11 jooksis töövihik Jupyteris läbi üheksa `planned` reaga. Ajutised sünteetilised andmed kontrollisid aja säästu, Fusioni vea ja jõu alampiiri arvutusi, istuvuse loendust, kolme graafikut ning seitsme vigase sisendi tõrjumist.
