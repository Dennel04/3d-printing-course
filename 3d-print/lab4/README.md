# 3D printimine ja CAD · Labor 4 — Üks detail paremaks, kolmel moel

**Maht** 30 tundi · **Hindamine** 20 punkti · **Ülesandel märgitud väljastamine** 17.11.2026 · **Tellimine** 27.11.2026 · **Esimene kaitsmine** 10.12.2026 veebis

Lühenda ühe kasutuses oleva prinditud detaili prindiaega või paranda üht teist ülesandes lubatud mõõdikut. Võrdle sama detaili originaali, käsitsi ümber tehtud versiooni ja Fusioni generatiivset versiooni. Kinnita valik meeskonnaga esimesel tööpäeval. [Kohalik ülesandekoopia](assignment-EST.md) · [Täielik ametlik ülesanne](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/3D%20Printing%20%5BLab%204%5D%20EST.md) · [Ametlik kokkuvõte](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/3D%20Printing%20%5BLabor%204%20kokkuv%C3%B5te%5D%20EST.md)

## Seis 29.11.2026

Kasutaja kinnitas ettevalmistuseks **Lab 2 klaasi 2 × 2 Gridfinity sisendhoidiku** (`glass-input-holder`, v3) ja mõõdiku **lühem prindiaeg sama tugevuse ja sobivuse juures**. Hoidikul on Fusioni lähtefail, STL ja PrusaSliceri projekt ning robot on nelja pesa kaudu klaasi teisaldanud. Meeskonna kinnitus, füüsilise v3 tuvastamine, töökoormuse mõõtmine, originaali piloot ja Fusionis uuringu lahendamise ligipääs on TODO. [Kandidaadid ja originaal](docs/analysis_original.md) · [Fusioni ligipääs](docs/generative_setup.md)

Originaali kolme asendi viilutused, [Z-ristlõiked](docs/analysis_original.md#ristlõiked-mudeli-z-teljel) ja [analüüsi töövihik](notebooks/analysis.ipynb) on olemas. H ja G kuut viilutust saab teha pärast pilooti ja disainide valmimist. Füüsilised mõõtmised, koormus, Fusioni ligipääs, seeria orientatsioonid, simulatsioonid ja vahetus on ootel. Ühine 27-väljaline kirje on tarkvaras teostatud ja ootab osapoolte lõplikku kinnitust. [Viilutused](notebooks/README.md) · [Integratsioon](docs/integration.md)

Simulatsiooni ettevalmistuses on olemas [originaali 1 N võrdlus](docs/simulation.md#originaali-esialgne-1-n-arvutus), [H kontseptsioon](docs/design_comparison.md#h-kontseptsioon) ja [Generative Designi abikehad ning seadistus](docs/generative_setup.md). H ja G mudelid valmivad pärast pilooti.

## Kontrollnimekiri

Täida punktid koos kuupäeva ja tõendiviitega. Allolevad 14 punkti järgivad [ametlikku kontrollnimekirja](assignment-EST.md#kontrollnimekiri).

- [ ] Vali esimesel päeval detail ja üks mõõdik, põhjenda valikut. Kirjelda ühes lauses mõõdetud jõu päritolu, suunda ja suurust.
- [ ] Analüüsi originaali prindiaega, kaalu, tugesid, orientatsiooni ja selle põhjendust, nõrka kohta ning materjali, mis koormust ei kanna. [Originaali analüüs](docs/analysis_original.md)
- [ ] Proovi enne ümberjoonistamist katse originaalil läbi. Fikseeri rakis, jõu suund, roboti kiirus ja rikke või tolerantsist väljumise piir. [Katsejuhend](docs/test-procedure.md)
- [ ] Tee käsitsi versioon originaaliga samas Fusioni failis ja kontrolli kõiki liidesemõõte. [Disainide võrdlus](docs/design_comparison.md)
- [ ] Seadista generatiivse uuringu kinnitused, keelualad, koormus ja tootmispiirangud. Vali mõõdiku järgi üks tulemus, puhasta see prinditavaks kehaks ja kontrolli tugede vajadust. [Fusioni uuring](docs/generative_setup.md)
- [ ] Simuleeri kolme versiooni sama koormuse, kinnituste ja võrgusilmaga. Salvesta kuupäevaga ennustus enne võrdlusseeria printi. [Simulatsioon](docs/simulation.md)
- [ ] Viiluta iga versioon kolmes orientatsioonis, täida üheksa rida ja põhjenda asendivalikut mõõdiku järgi. [Orientatsioonitabel](notebooks/README.md)
- [ ] Prindi samal printeril ja sama filamendiga igast versioonist kolm eksemplari. Kaalu ja mõõda kõik üheksa.
- [ ] Katseta kõik üheksa eksemplari läbisegi, arvuta versioonide keskmised ja vahemikud. [Katsetabel](data/test.csv)
- [ ] Võrdle prindiaega, massi, tugesid ja katsetulemust, kõrvuta ennustust mõõtmisega. [Võrdlustabel](docs/design_comparison.md#tulemused)
- [ ] Paigalda võitja ja kontrolli sõltuvaid liideseid, hoidiku asendit, roboti punkte ning vastavalt valitud detailile tööriista nihkeid ja süstlavahetust. [Integratsioon](docs/integration.md)
- [ ] Märgi 27.11 tellimus või kinnitatud nullvajadus BOM-i. [Komponendid](docs/bom.md)
- [ ] Ekspordi kõik Fusioni disainid repos avatavate `.f3d` arhiividena või lingitud osadega disaini puhul `.f3z` arhiividena. Lisa iga prindi STL ja 3MF.
- [ ] Täida README ja arenduspäevik, kontrolli AGENTS.md ning lisa esitamise ajal tag `3d-print-lab4`. Valmista kaitsmiseks ette kolm detaili, võrdlustabel, üks roboti katse ja selgitus, miks käsitsi või generatiivne variant võitis.

## Mida varasematest laboritest kasutada

| Allikas | Kasuta otse | Täienda | Mõõda või valmista uuesti |
| --- | --- | --- | --- |
| [Lab 1 lõtk ja PLA paindekatse](../lab1/README.md#osad) · [paindekehade 3MF](../lab1/flex-piece/3mf/flex-piece-thickness-test.3mf) | 0,2 mm juures kiilus, 0,4 mm juures liikus. 1,2 / 1,5 / 2,0 mm PLA paindekehad näitavad paksuse mõju paindumisele. | Otsi meeskonnalt või õppejõult arvuline piki kihti ja kihtide vahelise tugevuse suhe ning tõmberakise meetod ja jõupiir. Olemasolev paindetabel annab paindevaatlused, jõusuhe ja roboti tõmbepiir puuduvad. | Kui mõõtandmeid pole, lepi kokku ühine jõumõõtmine ja vajaduse korral suunakatse eraldi PLA-proovidel. |
| [Lab 2 mõõdud 13.11.2026](../lab2/docs/measurements.md#13112026--atoms3-ja-klaas-nihikuga) · [paigutus](../lab2/docs/layout.md) · [sobituskatse CSV](../lab2/docs/refit_test.csv) | Gridfinity samm 42 mm, nihikuga mõõdetud klaas 30 × 30 × 1,2 mm ja õpetatud punktid. 12/12 klaasiülekannet kolmes toimivuskatses, sh 13.11 viimases ringis 4/4 pärast hoidikute tagasipanekut ja punkte ümber õpetamata. | Tuvasta tegelik detailiversioon ja rakis. Lab 2-l jäid ringid 4–5, 42 mm füüsiline ümberpaigutus ja tagasipaneku arvuline viga lahtiseks. | Füüsiline pesade, jalgade ja istumiskõrguse mõõt, koormus ning originaali piloot. Tugevuse kohta annab andmed Lab 4 jõukatse. Korda toimivuskontrolli valitud võitjaga. |
| [Lab 3 mõõtmised 15.11](../lab3/docs/measurements.md#mõõtmised-15112026) · [kuivsobitus](../lab3/docs/test-procedure.md#kordusproov-ja-leitud-süstlapäis-15112026) · [kaalueelarve](../lab3/docs/tool_layout.md) | Mõõdetud on klapi koost 68,84 g, tühi süstlakorpus 6,33 g, klaas 1,70 g, napa koost 42,03 g ja XIAO moodul 4,05 g. C-klamber hoidis sügavamal istuvat süstalt kordusproovis, eemaldamisel oli jõudu vaja. Leitud 24,05 g süstlapäis sobis kuivalt referentsiks. | Seo iga mass tegeliku tööriistaversiooni ja koostisega. Verbatim on laual eraldi postil. Klambri korduvus, vahetusjõud ja päise hermeetilisus on veel lahtised. | Kaalu lõplik liikuv tööriist suurima koormaga. Tööriistadetaili valikul mõõda mõjutatud koormus ja neli nihet ning tee asjakohased Lab 3 korduskontrollid. |
| [MG400 digitaalne kaksik](../sim/README.md) · [Station Hub](../hub/README.md) · [Lab 2 salvestatud simulatsioon](../lab2/docs/sim_dry_run_full.txt) | Kasuta olemasolevat URDF-i, ruudustikku, kalibreerimist ja paigutust ulatuse, teekonna ning kokkupõrke eelkontrolliks. | Lisa tegelik detailiümbris, rakis ja tööriistaversioon siis, kui mõõdud on käes. 15.11 Hubi Jog-täiendus puudutab tööala õpetamist. | Tõenda sobivus, haare, jõud ja koordinaadid päris jaamas. Digitaalne kaksik annab geomeetrilise kontrolli ja Fusion annab tugevuse prognoosi. |

## Tööjärjekord

1. **Enne ümberjoonistamist.** Tuvasta füüsiline originaal v3 ning kaalu ja mõõda selle liidesed. Kinnita mõõdik, Fusioni ligipääs, lubatud katsejõud ja töökorras rakis. Enne robotiga katsetamist kinnita kogu liikuv mass suurima koormaga (≤500 g). Mõõda töökoormuse väärtus, suund ja rakenduskoht. Tee originaalil pilootkatse ning kinnita rikke ja jääkdeformatsiooni piir. Kontrolli varusid ning 27.11 tellimuse seisu. [Katse](docs/test-procedure.md) · [BOM](docs/bom.md)
2. **Pärast pilooti.** Tee Fusionis H ja G samade liidestega. Lõpeta üheksa viilutuse võrdlus, vali kolm seeria asendit ning salvesta võrreldavad simulatsioonid ja kuupäevaga ennustused enne põhiseeria printi. Valmista Fusioni arhiivid, STL-id ja 3MF-id. [Disainid](docs/design_comparison.md) · [Analüüs](notebooks/README.md)
3. **Võrdlusseeria ja paigaldus.** Prindi, kaalu, mõõda ja katseta samas rakises 3 × O, 3 × H ja 3 × G. Originaali piloot ja kolme O-proovi tulemused on eraldi tõendid. Võrdle ennustust mõõtmisega, vali võitja ja kontrolli selle istuvust, liideseid ning koordinaate. Paigalda võitja katsete vahel ja edasta konfiguratsioon Andmehõive ning Nutikate Lahenduste meeskonnale. [Integratsioon](docs/integration.md)
4. **Kaitsmine.** Lisa allikfailid, viilutusprojektid ja pildid. Lingi skeemi või simulatsioonipildi juurest muudetava lähtefailini. Näita 15 minuti jooksul kolme versiooni ja tee üks katse robotil.

Ühenda Lab 3-ga tegeliku tööriista maksimaalse liikuva massi, nelja nihke, kaamera vaatevälja ja lähenemistee kontroll, kui mõlemad katsed kasutavad sama paigaldatud koostu. Kui Lab 4 jõurakis lisab liikuvat massi või muudab asendit, kontrolli selle konfiguratsiooni eraldi. Lab 3 v1 R50 marsruudi 1064 diskreetset punkti on CAD-i kontroll. Füüsilised punktid ja koormus selguvad jaamas. [Lab 3 CAD-kandidaat](../lab3/tool/README.md#liikumine-kaksikus)

## Tulemused

**KAARDISTA ISE.** Lisa kinnitatud valik, koormus N ja suund, kuupäevadega katse- ning ennustusviited, võitja või otsuse edasilükkamise põhjus ja uuesti kontrollitud liidesed. Kaitsmise eel lisa repo ja tag, üks lõik käsitsi ning generatiivse variandi erinevusest, töö käigus õpitu ja järgmise labori sisend. [Võrdlustabel](docs/design_comparison.md#tulemused)

## Arenduspäevik

Lisa iga töösessiooni järel uus sissekanne koos kuupäeva, osalejate, töö, arvude, otsuste ja järgmiste sammudega.

**15.11.2026 · dokumentatsiooni ettevalmistus (Codex)**

- Kontrollisime GitHubi `main` seisu `7f92370`, kohalikke tööfaile ja ülesande täisteksti. Ülesandekoopia Git blob on `30e3f5eac2c95b3277d42cbb1466d2e65b3e4729`.
- Panime kirja v3 klaasihoidiku soovituse ja üheksa proovikeha katseplaani. Algse 3MF-i viilutus andis hinnanguks 41 min 58 s ja 28,19 g ning hoiatuse pikkade sildade kohta. Ülejäänud kaheksa orientatsiooni ootavad viilutamist.
- Järgmine samm on meeskonna otsus ja labori piloot. Fikseerida mõõdetud koormus, jõupiir, vastuvõtupiirid ning riiuli jääk enne tellimist.

**15.11.2026 · avaldamiseelne audit (Codex)**

- Võrdlesin 14 kontrollpunkti õppejõu täistekstiga ja täpsustasin Fusioni ligipääsu kontrolli, viilutuse hinnangute ning lõpetamata tööde seisu.

**29.11.2026 · kodune ettevalmistus (Codex)**

- Arvutasin originaali ristlõiked ning säilitasin uued O-B ja O-C PrusaSliceri projektid. Ajahinnangud on 1 h 32 min 15 s ja 1 h 4 min 20 s.
- Lisatud on üheksa eksemplari analüüsi notebook ja avaldatud 27-väljalise kirje põhjal täpsustatud CAD-i vahetuslogi. Viienda klaasi jaoks on teada üks geomeetriliselt võimalik kalibreerimiskast. Teise suuna lisapesa ja mõlema füüsiline sobivus vajavad kinnitamist.
- Ootel on töökoormuse mõõtmine ja originaali piloot. H ja G tulevad pärast pilooti. [Ristlõiked](docs/analysis_original.md#ristlõiked-mudeli-z-teljel) · [Viilutused ja notebook](notebooks/README.md) · [Vahetuslogi](docs/integration.md)

**29.11.2026 · simulatsiooni ettevalmistus (Codex)**

- Kasutaja kinnitas v3 ja prindiaja kriteeriumi ettevalmistuseks. Töölaua originaal ja töökoormus ootavad endiselt kontrolli.
- Tegin nelja 1 N koormuse ja kinnituse kombinatsiooniga [originaali lokaalse FEA](docs/simulation.md#originaali-esialgne-1-n-arvutus). Lisasin [käsitsi kergendamise skeemi](docs/design_comparison.md#h-kontseptsioon) ja eksportisin [viis Preserve- ning üheksa Obstacle-keha](docs/generative_setup.md#step-abikehad). Fusioni uuringud, H ja G geomeetria ning füüsilised katsed on TODO.
