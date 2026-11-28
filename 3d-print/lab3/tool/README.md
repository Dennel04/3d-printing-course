# MG400 Lab 3 tööriista CAD-kandidaat v1

28.11.2026. Prototüübi koost ühendab senise imuriista, süstla C-klambri, UV-mooduli ja XIAO. Vaheplaat hoiab iminapa flantsi teljel. Süstla ja UV-mooduli teljed on flantsist külgsuunas nihutatud. XIAO jääb Lab 2 kinnitusega mootorikorpuse külge ja järgib J1 pööramist. Klapi võimalik asukoht on laual, kuni süstlaharu pikkus ja töökindlus on kinnitatud.

| Fail | Sisu |
|---|---|
| [mg400-tool-v1.step](mg400-tool-v1.step) | 13 nimega komponendiga B-rep-koost |
| [mg400-tool-v1.stl](stl/mg400-tool-v1.stl) | Koostu võrk vaatamiseks |
| [adapter-v1.step](adapter-v1.step) · [adapter-v1.stl](stl/adapter-v1.stl) | Ühekehaline vaheplaadi kandidaat |
| [uv-envelopes-v1.step](uv-envelopes-v1.step) | Samas koordinaadistikus algse LED-i ja diafragmaga piiratud otseste kiirte kehad |
| [geometry-v1.json](geometry-v1.json) | Flantsiava keskmed, mahulised lõiked, ligipääs, nihked ja massiarvutus |
| [motion-v1.json](motion-v1.json) | Kaksiku kontrollpunktid, iga lõigu proovide arv ning leitud konfliktid |
| [build.py](src/build.py) · [check_motion.py](src/check_motion.py) | Parameetriline koost ja võrgukontroll |
| [Fusioni skript](fusion/Lab3Tool/Lab3Tool.py) | STEP-import, jäigad As-Built Joint liited, interferentside aruanne ja F3D eksport |

## Geomeetria ja mõõduallikad

- Flantsi alumise pinna keskkoht on nullpunkt ja +Z sihib J4 mootorit. X/Y suunad pärinevad Doboti võrgust. Lõik 3 mm flantsi pinna taga andis neli Ø2,5 mm avakeset ja 30 mm jaotusringi. Vaheplaadi neli läbivat Ø3,4 mm ava vastavad nendele keskustele. Lab 1 töös kasutati sellel liidesel nelja M3 kruvi. [Doboti flantsivõrk](../../sim/robot/meshes/mg400_end_flange.stl) · [Lab 1](../../lab1/README.md)
- Kontrollitud CAD-is on vaheplaat üks sidus keha ja Ø6 mm tööriista otsejuurdepääs alt kõigile neljale avale. Päris kruvipikkus, keermestussügavus, koostu indeksnurk, vaheplaadi tugevus ja ühendusimuriista tegelik pinna- ning avakuju vajavad kontrolli. Flantsi STEP-keha kujutab võrgust tuletatud nimigeomeetriat. Liikumiskatse kasutab Doboti võrku.
- C-klamber pärineb 15.11 prinditud proovikomplekti STEP-failist. UV-katte kandidaat kasutab proovikomplekti katust ja ava ning katte kogukõrgus on 18 mm (algselt 29 mm). Süstla mõõteümbrik kasutab 18,26 mm välisläbimõõtu, ligikaudset 15,75 mm siseläbimõõtu ja 128,35 mm pikkust koos otsikuga. Krae on gabariit 34,4 × 22,6 × 3,3 mm. Otsiku kuju ja päise ruumivaru on eeldused. Päise STEP-keha tähistab üksnes vaba ruumi. [Proovikomplekt](../preprint-fit-tests-v2/README_RU.md) · [15.11 mõõtmised](../docs/measurements.md#mõõtmised-15112026)
- Napa ja metallhoidiku kontuur kasutab Lab 2 referentsi, eraldi mõõdetud Ø22,25 × 13,8 mm kummi ning kaksiku hinnangulist pikkust. Vaheplaat lisab 5 mm. Läbimõõt ja kogupikkus tuleb kokkupandud eksemplaril üle mõõta. [Kaksiku lähteandmed](../../sim/README.md)
- XIAO tootja STEP sobitati Lab 2 paigutatud võrguga. CAD-i ja võrgu lähima tipu kauguse mediaan oli 0,012 mm. Kaamera nihe kasutab objektiivi esipinna keskpunkti projektsiooni risti sihttasapinnale. Tegelik pildi keskpunkt, vaateväli ja kaablivaru vajavad kontrolli. [XIAO STEP](../../models/xiao-esp32s3-sense/xiao-esp32s3-sense.step) · [Paigutatud STL](../../sim/scene/xiao-esp32s3-sense-in-mount-v2.stl)
- Staatilises koostus ei leitud üle 0,05 mm³ ruumalalõikeid. Vaheplaadi, C-klambri ja XIAO suhtes kontrolliti päise ruumivaru esimest 25 mm ja süstlakorpuse esimest 30 mm ülesliikumist 1 mm sammuga. Otsiku täielik väljatõmme, külgsisend, klambri paindumine, krae asendipiirik, diafragma kinnitus ning vooliku ja kaabli marsruut on lahtised. [CAD-aruanne](geometry-v1.json)

15.11 kuivas kordusproovis püsis süstlal sügavamal klambris tihe istuvus.
V1 töökoostus tuleb kontrollida ühe käega ligipääsu, fikseerimise
korratavust ja 20 vahetust. Viiel vahetusel tuleb mõõta vahetusaega ja
otsiku asendit enne ning pärast vahetust. Päise surve- ja lekkekatse on
lahtised. [15.11 kordusproov](../docs/test-procedure.md#kordusproov-ja-leitud-süstlapäis-15112026)

## UV lahendus

New Energy 405 nm LED-i andmelehel on täisnurk 130°. Ilma diafragmata kattus mudeli koonus nii metallhoidiku kui ka kumminapaga. LED-i telg on X = −55 mm ja LED-i esipinnast 24,4 mm allpool on Ø15 mm diafragma. Konservatiivne otseste kiirte ümbrik arvestab 2 mm lähteraadiust ning vastasserva läbivat kiirt. Mudelis on diafragma järel napp ja otsik valgusümbrikust väljas. LED-i keskme ja otsiku tipu kaugus on 112,85 mm. UV-tasandi arvutuslik ümbriku raadius on 21,13 mm.

Radiaator on väljaspool katet. Koostus on Würthi 24 × 24 × 9 mm gabariit. Katte ja diafragma mehaaniline fikseerimine, jahutus, hajusvalgus, valgusleke ja kõvendamiseks vajalik doosi jaotus on lahtised. Otsese kiire arvutus jätab valgusohutuse ja kõvenduskatse eraldi füüsiliseks tööks. [LED-i andmeleht](https://www.mouser.com/datasheet/2/810/NewEnergy_StarBoard_Horticulture_Luminus_DataSheet-2509530.pdf) · [Würthi kataloog](https://www.we-online.com/en/components/products/tm/thermal-heat-sinks)

## Liikumine kaksikus

Offline-kontroll kasutab MG400 pöördkinemaatikat, URDF-võrke, 13.11 Lab 2
ruudustikku ja olemasolevate hoidikute STL-e. Klapi, voolikute, juhtmete
ning LED-i jahutuse tegelik paigutus vajab eraldi kontrolli. Gridfinity
topsikuhoidiku katselahter on **F+2** ja otsikupargil **F+3**.
Need on takistused mudelis. Topsi ja parkimise tööliigutused on lahtised.

| Marsruut | Süstal, võtt, kõvendus, väljund | Tulemus kahel akukõrgusel |
|---|---|---|
| Lab 2 R33 võrdlus | E+2, D−1, E+2, D+3 | 476 ja 462 proovi. Päise ruumivaru tabas robotilüli. Otsiku ümbrik tabas Atomi, akut ja töökoha hoidikut. |
| Lab 3 R50 kandidaat | E+2, D−2, E+2, D+4 | 539 + 525 = 1064 diskreetset proovi. Proovides ei leitud kokkupõrkeid ega liigeste piiride ületusi. Kõvenduspoosides ei leitud otseste kiirte ümbrikus muid stseeni takistusi. |

R50 korral kõrvaldas UV-seeliku lühendamine töökoha hoidiku kokkupuute
klaasi võtmisel. Klaas paigutatakse mudelis esmalt Atomile, seejärel viiakse
UV-telg klaasi keskmesse ja klaas võetakse uuesti väljundisse. Doseerimispunkt
on 20 mm tööpinnast kõrgemal. Mudelis on klaasi võtmisel ja vabastusel
0,35 mm vahe ning klaasi olek vahetub arvutuslikult. Aku kõrgused 18,00
ja 21,97 mm käivad CAD-i ja mõõteallika kohta. Sirgliikumise proovivõtt
on kuni 2 mm, nominaalne ülekandekõrgus roboti koordinaadis on −70 mm.

Kontroll katab nimetatud lahtrid ja arvutuslikud liikumislõigud.
Füüsiline koormus, pidamine, kaamera nähtavus, tolerantsivaru, voolikute
paindumine, kontakti kõrgus ja ülejäänud pesad vajavad eraldi kontrolli.
Koordinaadid on kandidaatide arvutamiseks. Robotile tuleb punktid uuesti õpetada.
[Proovipunktid ja konfliktid](motion-v1.json) · [Kaksiku kirjeldus](../../sim/README.md)

## Arvutuslik massieelarve

Mõõdetud osade vahesumma on **54,11 g**. PLA-kehade täismaterjali
arvutus on **65,49 g** tihedusega 1,24 g/cm³. Lõpliku päise, täis
süstla, LED-i, radiaatori, kinnituste ja liikuvate juhtmete ning voolikute
massid on lahtised. Klapi koost 68,84 g on praeguses paigutuses laual
ja varem leitud päis 24,05 g jääb võrdlusdetailiks. Piir 500 g sisaldab
täis süstalt ja käes olevat klaasi. Kogu tööriista mass selgub eraldi
kaalumisest. [Massid ja mahud](geometry-v1.json) · [Mõõteleht](../docs/measurements.md#mõõtmised-15112026)

## Reprodutseerimine

Kontrollkeskkond oli Python 3.12.16, CadQuery 2.8.0, cadquery-ocp 7.9.3.1.1 ja NumPy 2.5.5. Käivita repo juurkaustast. [Pakettide loend](src/requirements.txt)

```sh
python3.12 -m venv /tmp/mg400-cad
/tmp/mg400-cad/bin/pip install -r 3d-print/lab3/tool/src/requirements.txt
out=$(mktemp -d)
/tmp/mg400-cad/bin/python 3d-print/lab3/tool/src/build.py --output "$out"
/tmp/mg400-cad/bin/python 3d-print/lab3/tool/src/check_motion.py --output "$out"
```

## Printimine ja Fusion

Vaheplaadi, diafragma ja uue tööriista printimise eel on vaja kinnitada
kinnitus, tolerantsid ja koostu ligipääs. V1 printimisfailid on lahtised.
15.11 katsetatud osade [3MF ja BGCODE](../preprint-fit-tests-v2/bgcode/PRINT.md)
on proovikomplekti juures.

### Fusion brauseris

1. Laadi `mg400-tool-v1.step` Fusion Teami projekti. Ava disain hariduskontoga Fusion Online'is. [Fusion Team](https://www.autodesk.com/fusion-team) · [Fusion Online](https://fusion.online.autodesk.com/)
2. Lisa MG400 ja Lab 2 hoidikud ning seo komponendid ja roboti flants **Joint**-liidetega. Kontrolli tööriista ja UV-keha `Exit_aperture_envelope` käsuga **Inspect → Interference**. Tee **Motion Study** sisendis, töökohas ja väljundis ning kõigi Lab 2 hoidikute kohal. [UV-kehad](uv-envelopes-v1.step)
3. Salvesta ja ekspordi **File → Export** kaudu iga Fusioni disain reposse `.f3d`-na või välisviidetega koost `.f3z`-na. Ava arhiiv kontrolliks uuesti. [Ülesande arhiivinõue](../README.md#kontrollnimekiri) · [Autodeski ekspordijuhend](https://help.autodesk.com/view/fusion360/ENU/?contextId=ASM-EXPORT-DESIGN)

Skript on ette valmistatud Fusioni **Scripts and Add-Ins** jaoks. See impordib STEP-koostu, lisab tööriista jäigad liited, kontrollib interferentse ja ekspordib F3D. XIAO jääb kontrollpoosis eraldi fikseerituks. Skripti käivitatavus brauseriseansis, Fusioni mõõte- ja liikumiskontroll ning tegelik arhiiv on kinnitamata.
