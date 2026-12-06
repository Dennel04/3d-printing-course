# 3D printimine ja CAD: Labor 3 — Tööriist: napp, süstal ja UV-lamp

**Maht:** 28 tundi | **Hindamine:** 20 punkti | **Meeskond:** 3 tudengit | **Välja antud:** 27.10.26 | **Tellimine:** 06.11.2026 | **Esimene kaitsmine:** 19.11.2026, veebis

See on meeskonna tööpäevik ja otsuste register. Kohalik [`assignment-EST.md`](assignment-EST.md) on 25.10.2026 kontrollitud koopia, Git blob `b15821c7c47bc22f1549b3aed6b7280a8cb4b651`. 28.11.2026 kontrollitud ametlik versioon (Git blob `fc4852601615cfdef52367908f47f92953a06fbf`) sisaldab 14.11 parandust Fusioni arhiivide kohta. Kaitsmisel kehtib ajakohane ülesanne. [Kaspar Kallase ametlik ülesanne](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/3D%20Printing%20%5BLab%203%5D%20EST.md).

## Eesmärk ja tööjärjekord

Uus MG400 tööriistahoidik kinnitub roboti nina külge ja kannab iminappa, Metcal 910-B 10 cc süstalt, 405 nm UV-lampi ning kaamerat. Uue hoidikuga õpetatakse punktid uuesti. Tööjärjekord on **doseerimine → klaasi tõstmine → kõvendamine → väljund**: üks pump kas puhub või imeb, mõlemat korraga ei tee.

Pneumaatika: **pump → Y-liitmik → iminapp / 3/2 klapp → süstal**. Napp on otse pumba harus; klapi kolmas ava on atmosfääri väljalase. Voolu all ühendab klapp süstla pumbaga, vooluta atmosfääriga. Rõhuandur ühendatakse teise Y-liitmikuga Andmehõive valitud kohta; võimalik nõelventiil napi harus tuleb skeemile märkida. Ühtegi pumba maksimaalset rõhku ei eeldata: see mõõdetakse.

MG400 ametlik **500 g** piir sisaldab kogu flantsi küljes olevat koostu suurima koormaga: **täis süstal ja klaas iminapa küljes korraga**. Kõik tegelikud massid ja varu on veel mõõta/arvutada. Selles laboris on süstal katsete ajal tühi; täis süstla massikontrolli korraldus tuleb õppejõuga kooskõlastada, mitte asendada vaikimisi tühimassiga.

**KAARDISTA ISE — eesmärk nii, nagu ta tegelikult välja tuli.**

TODO — kirjeldada pärast tegelikke meeskonna otsuseid.

## Kontrollnimekiri

Nimekirjas on 15 kohustuslikku punkti koos 14.11.2026 lisatud arhiivinõudega. Ühtegi füüsilist kriteeriumi ei loeta dokumentatsiooni uuendamisega tehtuks.

- [ ] Kõik osad mõõdetud nihikuga ja Fusionis kehadena olemas: klapp koos kinnitusega, süstal, süstla otsikud, UV LED jahutusradiaatoril, napp, kaameramoodul.
- [ ] Õhu teekond skeemina ja kaalueelarve tabelina failis `docs/tool_layout.md`.
- [ ] Klapi kinnitus süsteemi küljes: prinditud ja kokku pandud failist `Solenoidklapi kinnitus.f3z`, voolik hambaorgiga lukus ja silikooniga tihendatud, voolikud ei murdu.
- [ ] Tööriist roboti küljes: napp, süstal, UV-lamp ja kaamera. Kaal alla 500 g suurima koormaga: täis süstal ja klaas napa küljes korraga.
- [ ] Süstal vahetub ühe käega, ilma tööriistadeta. 20 vahetust järjest, klamber terve.
- [ ] UV-lambi koonus tabab liimi kohta ja läheb süstla otsikust mööda. Kontrollitud Fusionis ja valge paberiga laual.
- [ ] Valgustamine käib musta katte all: valgus ei paista välja, kontrollitud valge paberiga.
- [ ] Iga otsiku nihe flantsi suhtes mõõdetud ja kirjas failis `docs/tool_offsets.md`.
- [ ] Süstla päis lõpuni tehtud: O-rõngas komplektist, soon arvutatud, päis peab vastu pumba suurima rõhu.
- [ ] Lekkekatse: süstla haru hoiab rõhku 5 minutit, iga liitekoht seebiveega üle käidud. Tulemus failis `docs/leak_test.csv`.
- [ ] Prügitopsi hoidik ja otsiku parkimiskoht ruudustikus.
- [ ] Kuiv läbijooks: mine doseerimise kohta, tõsta klaas, mine kõvendamise kohta, 20 korda. Miski ei haagi. Tulemus failis `docs/cycle_test.csv`.
- [ ] Tellimus 06.11 failis `docs/bom.md`.
- [ ] Iga Fusioni disaini avamiseks on repos Fusioni arhiiv (`.f3d` või lingitud osadega disainil `.f3z`).
- [ ] Repo ja arenduspäevik täidetud, tag `3d-print-lab3`.

## Tööplaan ja dokumenteeritavad tõendid

1. **Mõõda ja paiguta:** mõõda kõik päris osad, klaas ja süstal tühjana ning kavandatud täisolekus; koosta [mõõteleht](docs/measurements.md), [õhuskeem ja kaalueelarve](docs/tool_layout.md). LED-i saab enne saabumist esitada andmelehe mõõtudega eraldi märgistatud CAD-kehana; pärast saabumist mõõda üle.
2. **Klapi kinnitus:** kasuta õpetaja valmis Fusioni koostu `Solenoidklapi kinnitus.f3z`: klapp, kaks prinditud tükki, seibid, kolm M4 polti mutritega. Hambaork lukustab vooliku ja silikoon tihendab. Meeskond valmistab valitud asukoha jaoks hoidiku/adapteri. Kui adapter vajab sisseprinditud mutrit, tee esmalt väike taskukatse ning salvesta paus 3MF-is.
3. **Uus tööriist:** iga osa eraldi Fusioni komponent; ühenda osad omavahel ja roboti ninaga tööriistaga **Joint**, kontrolli **Motion Study** abil sisendit, töökohta, väljundit ja kõiki hoidikuid ning tee **Interference**-kontroll. CAD-kontroll ei tõenda füüsilist sobivust.
4. **Süstal ja päis:** kasuta Metcal 910-B 10 cc päris süstalt. `Süstla päis poolik.f3z` on lõpetamata ja tihendita; vali komplektist O-rõngas, arvuta soone kokkusurumine, venitus ja täitumine ning katseta väikest proovikeha. Õpetaja koostu rõngas ja lõtk pole kinnitatud disainivalik. Päis peab taluma pumba mõõdetud suurimat rõhku.
5. **Süstlavahetus:** 20 järjestikust ühe käega tööriistadeta vahetust; lisa iga tõrge/deformatsioon. Mõõda viiel vahetusel aeg ja otsiku asend enne/pärast ning põhjenda klambri paindumist Lab 1 tulemusega.
6. **UV:** lamp peab olema otsikust vähemalt 30 mm kaugusel (ülesande nõue, mitte mõõtetulemus); kontrolli koonuse möödumist otsikust Fusionis ja valge paberiga. Kõvendamine ja paberikatse käivad **musta PLA-katte all**; radiaator jääb katte välja õhu kätte. Kirjuta katte seina paksus, perimeetrid ja täidis; kontrolli valgusleket pimedas ruumis helendava paberi või kleebisega katte ümber. Mõõda radiaatori temperatuur kavandatud kõvendusaja järel.
7. **Neli nihet:** mõõda samast flantsi referentsist iminapa keskpunkt, süstla otsiku tipp, UV-laigu keskpunkt ja **kaamera pildi keskpunkt**; korda pärast tööriista eemaldamist/tagasipanekut. Kirjuta [nihete lehele](docs/tool_offsets.md).
8. **Rõhk ja leke:** otsik suletud, napi haru suletud, klapp voolu all; survekatse pumba täisvõimsusel kuni rõhk stabiliseerub. Eraldi viieminutisel lekkekatsel pump peatub, **klapp jääb kogu katseks voolu alla**. Kontrolli iga liidet seebiveega ja korda lekkekatset pärast 100 klapilülitust. Säilita ebaõnnestumised ja parandused [CSV-s](docs/leak_test.csv).
9. **Abikohad ja kuivkatse:** planeeri prügitops ja pime otsikupark Lab 2 paigutuse kõrvale; asukohad on valimata. Tee 20 tsüklit järjekorras doseerimine → tõstmine → kõvendamine → väljund, tühi süstal ja LED väljas. Esimene jooks on 20 % kiirusel, otsikud 20 mm kõrgemal õhus. Tulemused lähevad [CSV-sse](docs/cycle_test.csv).
10. **Tellimus ja kaitsmine:** LED-i ja draiveri valib meeskond, õppejõud ostab Mouserist; kinnitatud valiku juurde tuleb Mouseri tootekood ja põhjendus [BOM-is](docs/bom.md). Tellimus 06.11.2026, esimene kaitsmine 19.11.2026 veebis. Tag lisatakse alles eraldi esitamisotsusega.

15.11 mõõdeti osa tööriista komponente ja tehti kuivsobituskatseid. Lõppkoostu mõõdud, kogumass ja sobivus ning rõhu-, UV-, süstlavahetus- ja robotikatsed on lahtised.

## Varasemate laborite lähteandmed ja piirangud

- Lab 1: `0,4 mm` lõtk liikus vabalt, `0,2 mm` kiilus, `0,3 mm` pole füüsiliselt testitud. Paindekatse tulemused on [Lab 1 README-s](../lab1/README.md); neid ei kanta automaatselt teise geomeetriaga klambrile.
- Lab 2 [13.11 nihikumõõt](../lab2/docs/measurements.md#13112026--atoms3-ja-klaas-nihikuga) andis klaasi gabariidiks `30 × 30 × 1,2 mm`. `30 × 30 × 2 mm` oli 23.10 lähteväärtus. 15.11 kaalutud klaas oli `1,70 g`. Lab 2-s mõõdeti eraldi kummist napa läbimõõduks `22,25 mm` ja kõrguseks `13,80 mm`. Selle samasus robotil olnud napaga on kinnitamata. 15.11 kaalutud napa koostu andmed on [mõõtelehel](docs/measurements.md#mõõtmised-15112026).
- [Lab 2 paigutus](../lab2/docs/layout.md) ja [katsetabel](../lab2/docs/refit_test.csv) dokumenteerivad kolm füüsilist klaasiülekande ringi (12/12). Lab 3 doseerimis-, UV- ja 20 tsükli katsed on lahtised.
- [Kasutatav Lab 2 kalibreerimine](../lab2/calibration/cells.py) pärineb 13.11 kahe ruudu F−2 ja C+4 sobitusest `R = 33°` juures. Napp oli ligikaudu flantsi keskel ning sobituse jääkviga oli 0,47 mm punkti kohta. Pärast uue tööriista paigaldamist mõõda neli nihet ja kontrolli roboti punkte füüsiliselt. [Mõõteregister](../lab2/docs/measurements.md#kalibreerimine-13112026)
- [Ühine digitaalne kaksik](../sim/README.md) ja [Slot Picker](../lab2/slot-picker/README.md) katavad Lab 2 geomeetria ja klaasitsükli. Lab 3 tööriist ja pneumaatika vajavad eraldi kontrolli.
- Andmehõivega kooskõlastada rõhuanduri asukoht, rõhuandmete kalibreerimine, süstlaharu lubatud pikkus ja võimalik nõelventiil; Nutikate Lahendustega nelja nihke kasutamine.

## Õpetaja CAD-referentsid

Failid asuvad [ametlikus kaustas](https://github.com/KKallas/Narva-subjects/tree/main/EST/2026-27/3D%20printing). Allpool on 25.10.2026 kontrollitud blob SHA-d; binaarfaile meeskonna reposse ei kopeeritud. Mudelid ja andmelehe mõõdud on CAD-referentsid, mitte füüsilised mõõtmised.

| Fail | Git blob SHA |
|---|---|
| [Solenoidklapi kinnitus.f3z](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/Solenoidklapi%20kinnitus.f3z) | 47725dade20f2d89db92c7ad3aa95b0140030110 |
| [Süstla päis poolik.f3z](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/S%C3%BCstla%20p%C3%A4is%20poolik.f3z) | 6e97b1e0e1479f38be063089150a0e316151f9fb |
| [Süstla päis ja süstal 10cc.f3d](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/S%C3%BCstla%20p%C3%A4is%20ja%20s%C3%BCstal%2010cc.f3d) | ff33802ee4826f57b7ad9ac992932d0b076f6f6e |
| [Metcal 910 süstal 10cc.f3d](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/Metcal%20910%20s%C3%BCstal%2010cc.f3d) | 1b2f915bcb28ea7942ca613f2bd27b48f61b7d3b |
| [Metcal 910-N süstal 10cc.f3d](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/Metcal%20910-N%20s%C3%BCstal%2010cc.f3d) | 41777aa8cf7f65f7ac4d31c961179478e34b4558 |
| [Metcal 910-WW kolb 10cc.f3d](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/Metcal%20910-WW%20kolb%2010cc.f3d) | 5c091e776f37aa382d2e44a456cfd23f8b80e55c |
| [Metcal 910-3RHB.f3d](https://github.com/KKallas/Narva-subjects/blob/main/EST/2026-27/3D%20printing/Metcal%20910-3RHB.f3d) | ec965efc7e5c3bafc33fdb226304c93ec218cfe2 |

`Süstla päis poolik.f3z` on õpetaja uuendatud fail; vana kohalik koopia ei tõenda ajakohasust. Enne CAD-tööd võrdle allikafaili blob SHA-d tabeliga. Parameetriline süstlamudel sisaldab ka hinnangulisi mõõte; Metcali süstla-, kolvi- ja päisemudelid on võrdluseks, mitte tihendi sobivuse tõend.

## Tööfailid

- [`assignment-EST.md`](assignment-EST.md) — 25.10 kontrollitud ülesandekoopia. 14.11 arhiivinõue on ülal kontrollnimekirjas.
- [`docs/measurements.md`](docs/measurements.md) — mõõtmised, O-rõnga arvutuse ja UV-katte väljad.
- [`docs/test-procedure.md`](docs/test-procedure.md) — mõõtmise, CAD-kontrolli ja füüsiliste katsete juhend.
- [`docs/tool_layout.md`](docs/tool_layout.md) — õhuskeem, kaalueelarve, klapi ja abikohtade asukoha otsus.
- [`docs/tool_offsets.md`](docs/tool_offsets.md) — neli nihet flantsi suhtes.
- [`docs/leak_test.csv`](docs/leak_test.csv) — surve- ja lekkekatsete kirjed.
- [`docs/cycle_test.csv`](docs/cycle_test.csv) — 20 tühja kuivtsükli rida.
- [`docs/bom.md`](docs/bom.md) — inventuur ja põhjendatud tellimisvajadus.
- [15.11 mõõtmised](docs/measurements.md#mõõtmised-15112026) · [Prooviprindi ja kuivsobituse tulemused](docs/test-procedure.md#prooviprint-ja-kuivsobitus-15112026) · [Proovikomplekti printimisjuhend](preprint-fit-tests-v2/bgcode/PRINT.md).

## CAD-failide tulevane hoidmine

Iga füüsiline iteratsioon säilitatakse eraldi versioonina koos lähtefaili ja ekspordiga. [MG400 tööriista CAD-kandidaat v1](tool/README.md) sisaldab STEP-koostu, STL-e, parameetrilist lähtekoodi ja kaksiku aruannet. Kaustad `nut-pocket-test/`, `valve-mount/`, `purge-cup-holder/` ja `nozzle-park/` on eraldi detailide arenduseks.

- 04.12.2026: [tööriista v7](tool/v7/README.md) — õpetaja klapikinnitus adapteriga, avatud jahutiga UV-lambi hoidik ja 38 mm nõel; lähtekood, STEP, prindiasendis STL-id, PrusaSlicer 3MF ja G-kood (Raimo).

## Andmehõive Lab 3 tilgaplaadid ja AtomS3R maketid

- **Oranž V1:** 80 × 80 × 2,4 mm, oranž PLA. Klaasitoed ja Gridfinity liides puuduvad. Originaalfailid: [Fusion](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/tilgaplaat_Lab3_v1.f3d), [STEP](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/tilgaplaat_Lab3_v1.step), [STL](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/tilgaplaat_Lab3_v1.stl), [3MF](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/tilgaplaat_Lab3_v1.3mf), [OpenSCAD](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/tilgaplaat_Lab3_v1.scad).
- **Valge V2, esimene eksemplar:** 167,5 × 167,5 mm, jalgadega ≈9 mm. Kolm mõõdetud klaasituge olid igaüks 0,6 mm kõrgused. Plaat istus Gridfinity ruudustikus stabiilselt. Failid: [ühine Fusioni mudel](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/src/da-lab3-tilgaplaat-atoms3-mudel.f3d), [plaadi STL](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/stl/tilgaplaat.stl), [3MF-projektid](https://github.com/Dennel04/data-acquisition-course/tree/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/3mf), [BGCODE-failid](https://github.com/Dennel04/data-acquisition-course/tree/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/bgcode). Teine valge V2 oli 14.11.2026 viimase kinnitatud teate järgi veel printimisel. [Printimise seis](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/PRINT.md).
- **Valge AtomS3R ekraanipoole makett:** mõõdetud eksemplar oli 24 × 24 × 12,9 mm, ekraanisüvend ≈1,2 mm ja istuvus stabiilne. CAD-kõrgus on 12,8 mm, vahe +0,1 mm. Makett on ühises Fusioni mudelis ning saadaval [STL-ina](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/atoms3-mudel/stl/atoms3-mudel.stl) ja [koos V2 plaadiga 3MF-is](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/3mf/tilgaplaat-atoms3-mudel.3mf).

[Füüsilised mõõtmised](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/measurements.md) · [Fotod](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/photos/README.md) · [V1 ja V2 võrdlusfoto](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/v1/photos/2026-11-14-v1-v2-comparison.jpg).

## Ohutus

Järgi [ametliku ülesande ohutusosa](assignment-EST.md#ohutus) ja [katsejuhendit](docs/test-procedure.md). Hoidikud ja süstal vahetatakse keelatud robotiga; hädastopp jääb käeulatusse. LED-i kasutamisel on kõigil 405 nm kaitseprillid, valgustamine katte all; LED-i ei vaadata ega kätt/nahka katte alla panda. Survestatud süstal on hoidikus; enne eemaldamist vii klapp vooluta olekusse ning kinnita süstlaharu rõhu vabanemine. Mutri prindipausil kasuta pintsette.

## Arenduspäevik

Lisa iga töökorra lõppu uus sissekanne; ära kirjuta varasemaid sissekandeid ümber.

**PP.KK.AA — kes olid kohal**
- Tegime:
- Juhtus (numbrid):
- Otsustasime, ja miks:
- Lahti järgmiseks korraks:

**11.10.26 — osalejad teadmata**
- Tegime: koostasime esimese füüsilise töökorra jaoks mõõtmislehe ja samm-sammulise katsejuhendi; täiendasime lekkekatse, 20 tsükli kuivkatse, tööriista paigutuse, nihete ja inventuuri/tellimuse tühje vorme.
- Probleemid ja ebaõnnestunud katsed: füüsilistele komponentidele, printerile ega robotile puudus selle ettevalmistuse ajal ligipääs; füüsilisi katseid ei tehtud.
- Parandused: eraldasime ametliku `500 g` koormuspiiri mõõdetavatest massidest ning märkisime kõik mõõtmist või füüsilist kinnitamist nõudvad väljad olekuga `TODO — waiting for physical measurement` või `TODO — waiting for physical test`.
- Mõõdud ja parameetrid: uusi füüsilisi mõõte ega testitulemusi ei lisatud. Lab 1 kinnitatud lähteinfo jääb muutmata: `0,4 mm` lõtk liikus vabalt, `0,2 mm` kiilus ja `0,3 mm` ei ole füüsiliselt kontrollitud.
- Oodatav tulemus: esimesel Lab 3 töökorral saab meeskond alustada inventuurist ja nihikuga mõõtmisest ning liikuda väikeste kontrollprintide ja kuivkatseteni ühtse juhendi järgi.
- Tegelik tulemus: dokumentatsiooni ettevalmistus valmis; `TODO — waiting for physical test`.
- Otsustasime, ja miks: Lab 3 CAD-i ei alustata enne tegelike komponentide mõõtmist; klapi asukohta tööriistal või laual ei valita ilma massi-, vooliku- ja liikumisandmeteta.
- Failid: `docs/measurements.md`, `docs/test-procedure.md`, `docs/leak_test.csv`, `docs/cycle_test.csv`, `docs/tool_layout.md`, `docs/tool_offsets.md`, `docs/bom.md`, `README.md`, juurkausta `AGENTS.md`.
- Lahti järgmiseks korraks: teha inventuur, mõõta päris detailid nihiku ja kaaluga ning dokumenteerida tulemused enne Fusion 360 CAD-i alustamist.

**25.10.2026 — dokumentatsiooni sünkroonimine; füüsilist sessiooni ei toimunud**
- Tegime: sünkroonisime puhta töökoopia fast-forward abil seisule `235ee8e56f3e903308ceda1c8d0c58c9a6d86496`, kontrollisime ametlikku Lab 3 ülesannet ja uuendasime README ning seitse abidokumenti.
- Allikas ja parameetrid: ametliku faili Git blob SHA `b15821c7c47bc22f1549b3aed6b7280a8cb4b651`; 14 kontrollpunkti kopeeriti sõna-sõnalt. Tähtajad: tellimus 06.11.2026, esimene kaitsmine 19.11.2026.
- Probleem ja parandus: varasem tööversioon kasutas vananenud õhuskeemi, tööjärjekorda ja kolme nihet. Kehtiv alus on Y-haruga napp, süstla atmosfääri tühjendav klapp, doseerimine enne klaasi võtmist ning neli nihet koos kaamera pildi keskpunktiga.
- Tegelik tulemus: ainult dokumentatsioon uuendatud; CAD-i, füüsilisi mõõtmisi ega katseid ei tehtud ja uusi tulemusi ei lisatud. Kõik Lab 3 füüsilised katsed: `TODO — waiting for physical test`.
- Otsused ja põhjused: Lab 2 mõõtmised, ühe ringi tulemus ning kalibreerimise piirangud säilitati viidetena; need ei kinnita uut tööriista. Õpetaja seitse CAD-allikat on viidatud koos blob SHA-ga, binaarfaile ei kopeeritud.
- Failid: `assignment-EST.md`, `README.md`, `docs/tool_layout.md`, `docs/measurements.md`, `docs/tool_offsets.md`, `docs/test-procedure.md`, `docs/leak_test.csv`, `docs/cycle_test.csv`, `docs/bom.md`, juurkausta `AGENTS.md`.
- Oodatav tulemus ja järgmine tegevus: inventuur, päris Metcal 910-B mõõtmine, komponentide kaalumine ning rõhuanduri asukoha kooskõlastus; seejärel õpetaja mudelite ülevaatus ja LED-i/draiveri põhjendatud valik.

**07.11.2026: dokumentatsiooni ülevaatus (Codex)**
- Võrdlesin GitHubi `main`-haru, 3D ja Andmehõive Lab 3 BOM-e, õppejõu tellimistabelit ning komponentide andmelehti. Lugesin üle ka 11.10 ja 25.10 päevikukirjed.
- Lisasin [BOM-i](docs/bom.md#uv-komponentide-valik-ja-tellimisolek) LED-i ja draiveri mudelid, Mouseri koodid ning tellimisolekud. Eristasin LED-i andmelehe võrdlusvoolu, draiveri nimiväljundi ja relee kontaktide nimikoormuse. Lisasin selle sissekande README-sse; varasemad kirjed jäid samaks.
- Ost ja kättesaamine vajavad kinnitust. Elektrilise sobivuse arvutus, füüsilised mõõtmised ja katsed on TODO. Seadmeid ei kasutanud.

**14.11.2026 — tilgaplaatide CAD, printimine ja mõõtmised**
- Andmehõive repos avaldati oranži V1 algfailid ning koondati Denysi varem avaldatud valge V2 ja AtomS3R ekraanipoole maketi CAD-, ekspordi- ja prindifailide viited. [Andmehõive kommit](https://github.com/Dennel04/data-acquisition-course/commit/9acedccc57e2071129754852e6df119f9962c7be) · [Mudelid ja prindifailid](#andmehõive-lab-3-tilgaplaadid-ja-atoms3r-maketid).
- Esimene valge V2 ja kuus AtomS3R maketti olid prinditud. Mõõdeti oranži V1, esimest valget V2 ja üht valget maketti ning dokumenteeriti V2 ja maketi istuvus. [Mõõtmised](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/measurements.md) · [Fotod](https://github.com/Dennel04/data-acquisition-course/blob/9acedccc57e2071129754852e6df119f9962c7be/data-acquisition/lab3/tilgaplaat/photos/README.md).
- Teine V2 oli viimase kinnituse järgi veel printimisel. Uue MG400 tööriista valmimine, tilkade doseerimine, UV-katsed ja robotitsüklid on TODO. Lab 3 kontrollnimekirja olek jäi samaks.

**15.11.2026 — komponentide mõõtmine, prooviprint ja kuivsobitus**
- Kaaluti klapi koost, läbipaistev süstlakorpus, klaas, napa koost ja kaks kaamerat. Mõõdeti süstla gabariidid ja takistus klapi klemmide vahel. [Mõõtmised](docs/measurements.md#mõõtmised-15112026) · [Kaalueelarve](docs/tool_layout.md#kaalueelarve).
- Prusa CORE One'il prinditi kõik viis proovikomplekti detaili. C-klamber hoidis süstalt radiaalselt, kuid süstal võis pöörduda ja telgsuunas nihkuda. Mõlemad Gridfinity detailid istusid tasaselt, kuid roosa otsik ei püsinud pargis stabiilselt. UV-kate läbis visuaalse ülevaatuse. O-rõnga proovikeha prinditi ja rõngast laboris ei leitud. [Prooviprindi ja kuivsobituse tulemused](docs/test-procedure.md#prooviprint-ja-kuivsobitus-15112026).
- Lahtised on klapi lülitus, topsi sobivus, süstla korratav fikseerimine ja 20 vahetust töökoostus, otsikupargi stabiilsus, UV-katsed, valmis päis ja lekkekatse, lõppkoostu kaalumine, neli nihet ning 20 robotitsüklit.

**15.11.2026 — täiendus pärast korduvat kuivsobitust**
- Süstal istus sügavamale C-klambrisse asetatuna tihedalt. Vaba pöörlemist ega iseeneslikku telgnihkumist ei täheldatud. Eemaldamiseks tuli jõudu rakendada. Istuvuse korratavus ja 20 vahetust töökoostus on kontrollimata. [Kordusproov](docs/test-procedure.md#kordusproov-ja-leitud-süstlapäis-15112026).
- Laboris leitud must päis kaalus 24,05 g. Süstla pöördkinnitus ja õhuvooliku mehaaniline püsimine said kuivalt kontrollitud. Leitud päist saab kasutada CAD-i võrdlusdetailina. Meeskonna enda prinditud O-rõngaga päis ning surve- ja lekkekatse on veel teha. [Mõõtmine](docs/measurements.md#mõõtmised-15112026) · [Kuivsobitus](docs/test-procedure.md#kordusproov-ja-leitud-süstlapäis-15112026).

**28.11.2026 — tööriista CAD-kandidaat ja kaksiku kontroll**
- Koostati CadQuery ja OpenCascade'iga flantsi vaheplaat ning imuriista, C-klambri, UV-mooduli ja XIAO koost. Kontrolliti flantsi avakeskmeid, ligipääsu, keha lõikeid ning UV otseste kiirte ümbrikku. Diafragma lahutas otseste kiirte ümbriku imuriistast. [CAD-kandidaat](tool/README.md) · [Geomeetriaaruanne](tool/geometry-v1.json).
- MG400 kaksikus kontrolliti doseerimise, klaasi võtmise, töökohta paneku, kõvendamise ja väljundi poose. Paigutust muudeti pärast esimesi kokkupõrkeid. [Liikumisaruanne](tool/motion-v1.json).
- Valmisid lähtekood, STEP, STL, arvutuslikud nihked ja Fusioni impordiskript. Füüsiline koost, kaalumine, valgusohutus, Fusioni kontroll ja uue koostu printimine jäävad järgmisse etappi.

**28.11.2026 — v1 ülevaatus enne vahekommiti**
- Võrreldi STEP-i, STL-i, lähtekoodi ja aruandeid. R50 tulemus hõlmab 1064 diskreetset proovi kahel akukõrgusel valitud marsruudil. Ametliku ülesande 14.11 arhiivinõue lisati kontrollnimekirja. [V1 ülevaatus ja Fusioni toimingud](tool/README.md).


**29.11.2026 — jaama tarkvaralised turvapiirid**

- Hub käivitub iga kord simulatsioonis ning vana `.mode` ei mõjuta
  käivitust. Pärisrežiim vajab ühist MG400 lüüsi ja uut kohalikku luba;
  tavakäivitus jääb simulatsiooni. J1–J3 hoidekäsk on pärisrežiimis
  keelatud. Eraldiseisva valija ja kalibreerimisskripti otserajad on lukus.
- Hub teenindab Three.js mooduleid [kohalikest failidest](../hub/static/vendor/three/LICENSE)
  ja piirab JSON-päringut. Tarkvaratestid kasutavad simulaatorit või
  kohalikku võltsrobotit. Enne päriskatset on vaja füüsilist hädastoppi,
  seiskumise ja ühenduse kao kontrolli ning kinnitatud tööriista koostu.


**04.12.2026 — tööriista v7 prindifailid**

- Raimo: süstlapea v4 (ühes tükis tääkliide, 4 mm vooliku liimiava), õpetaja `Solenoidklapi kinnitus.f3z` klapikoost adapteriga sambal (M4×45 poldid, mähis väljapoole), UV-lambi hoidik v3 (LED-plaat Ø19,9 mm, jahuti 24 × 24 × 9 mm õhu käes) ja süstla nõel 38 mm krae otsast. Failid ja kontrollid: [tool/v7](tool/v7/README.md).
- Kontrollid CAD-is: staatilises koostus 0 lõiget; UV koonus jääb otsikust 91 mm kaugusele; yaw 50° marsruudil 0 kokkupõrget. Lineaarne FEA (PLA, 50 N üles) andis pea nihkeks 0,03 mm.
- Viilutatud CORE One HF0.4, 0,20 mm, 3 perimeetrit, toed puuduvad: oranž plaat 53,9 g / 2 h 20 min, must plaat 14,4 g / 38 min. Printimine, kaalumine ja koostu kontroll on lahtised.
