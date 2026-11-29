# Originaali analüüs

## Detaili valik

| Kandidaat ja lähtefail | Kolm võrreldavat varianti | Koormus ja korratav katse | Materjal ja mõju jaamale |
| --- | --- | --- | --- |
| **Klaasi sisendhoidik v3**, Lab 2. [Fusion](../../lab2/glass-input-holder/src/glass-input-holder.f3d) · [STL](../../lab2/glass-input-holder/stl/glass-input-holder.stl) · [3MF](../../lab2/glass-input-holder/3mf/glass-input-holder.3mf) | Neli pesa ja jalad lukku. Muudatusruum on põhja ja jalgade vahel. Käsitsi ribid ning generatiivse keha ühendamine on teostatavad, kui ristlõige jätab piisava vaba tsooni. | Mõõda napa ja klaasi kaudu pesale mõjuv koormus. Rakis kasutab sama ruudustikku ja koormuspunkti. Lab 2-l on tõend nelja pesa kasutusest. | Madal 2 × 2 prindiala. Vahetus puudutab klaasi sisendit ja Andmehõive ringlust. Tööriista lahti võtta pole vaja. |
| **Väljundhoidik**, Lab 2. [Fusion](../../lab2/valjundhoidik/src/valjundhoidik.f3d) · [STL](../../lab2/valjundhoidik/stl/valjundhoidik.stl) · [3MF](../../lab2/valjundhoidik/3mf/valjundhoidik.3mf) | Neli pesa ja jalad fikseerida. Sarnane töömaht, veidi kõrgem 2 × 2 STL. | Lab 2-s tõendatud klaasi asetamine. Enne valikut fikseeri, kas tegelik vastasdetail on lahtine klaas või valmis koost, ja kinnita asjakohane koormus. | Puudutab väljundit ja Andmehõive sisendi-väljundi rollivahetust. Sobib varuvariandiks pärast rollide kontrolli. |
| **AtomS3 sisend ja töökoht/praagihoidik**, Lab 2. [AtomS3 Fusion](../../lab2/atoms3-input-holder/src/atoms3-input-holder.f3d) · [Töökoha Fusion](../../lab2/ready-parts-input-holder/src/ready-parts-input-holder.f3d) | Mõlemal on ka STL ja 3MF. Töökoha sügavad pesad annavad rohkem ümbertegemisruumi, kuid lisavad fikseeritavaid kokkupuutepindu. | Aku, AtomS3, klaasi ja töökoha eri koormused. Lab 2 kinnitas klaasi ülekande, ülejäänud automaatne koostamine vajab eraldi katset. | Töökoha kõrgem korpus tähendab suuremat eeldatavat kulu. Töökoht mõjutab mitut toimingut. |
| **Klapikinnitus**, Lab 3. [Õpetaja CAD-viide](../../lab3/README.md#õpetaja-cad-referentsid) · [meeskonna kaust](../../lab3/valve-mount/) | Õpetaja `.f3z` on referents. Meeskonna valmiskinnituse lähtefail, STL ja 3MF puuduvad. Esmalt tuvasta kaalutud prinditud kinnitus ja tema alggeomeetria. | 68,84 g on kogu kaalutud klapikoostu mass. Koormuseks on vaja asukohta, kinnitusi, mõõdetud liikumise kiirendust ja voolikute mõju. | Väike eraldi detail, kuid sama poltide, liitmike ja voolikute ligipääs. Paigutus võib mõjutada pneumaatikat ja liikuvat massi. |
| **Metcal 910B C-klamber**, Lab 3. [STEP](../../lab3/preprint-fit-tests-v2/STEP/02_Metcal_910B_Syringe_C_Clip_FIT_TEST.step) · [STL](../../lab3/preprint-fit-tests-v2/STL/02_Metcal_910B_Syringe_C_Clip_FIT_TEST.stl) · [3MF ja profiil](../../lab3/preprint-fit-tests-v2/bgcode/PRINT.md) | STEP-ist saab teha Fusioni lähtekeha. Originaal on kuivsobitusproov. Generatiivsel versioonil tuleb säilitada klambri kontakt ja elastne avamine. | Vajab süstla sisestus- ja eemaldusjõudu, korratavat istumissügavust ja vahetuskatset lõppkoostus. | Väike materjalikulu. Muutus mõjutab doseerimiskõrgust ja ühe käega vahetamist. Sobivusparandus võib kuuluda esmalt Lab 3 alla. |
| **Leitud süstlapäis ja muud Lab 3 proovid**. [Kuivsobitus](../../lab3/docs/test-procedure.md#kordusproov-ja-leitud-süstlapäis-15112026) · [proovikomplekt](../../lab3/preprint-fit-tests-v2/README_RU.md) | Leitud päise lähtefaili samasus on lahtine. Topsihoidikul, otsikupargil ja UV-kattel on STEP/STL ning ühine 3MF, nende lõpptöö kontrollid on lahtised. | Päise tugevus ja tihendus vajavad rõhu- ja lekkekatset. Otsikupargi korduv asend ja UV-katte valguskaitse vajavad veel Lab 3 kontrolli. | Väikesed või keskmised prindid. Katse sõltub vastavalt süstlale, topsile, otsikule või UV-koostule vastavatest osadest. |

**Esialgne soovitus meeskonnale** on v3 klaasi sisendhoidik ja lühem prindiaeg sama tugevuse juures. Kinnita valik pärast töökoormuse mõõtmist, korratavat originaali pilootkatset ja Fusion Generative Designi ligipääsu kontrolli. Vaata üle, kas liidesepindade all on materjali eemaldamiseks piisavalt ruumi. Ühine katse peab näitama, et kiirem versioon säilitab originaali tugevuse ning klaasi ja Gridfinity liidesed. [Katsejuhend](test-procedure.md) · [Fusioni ligipääs](generative_setup.md)

**KAARDISTA ISE.** Märgi kinnitamise kuupäev ja osalejad, valitud detail, üks mõõdik, põhjus ning koormuse mõõtelause. Kui originaal ei vasta v3-le või katse ei erista tugevust lubatud jõupiiris, kaalu väljundhoidikut või lepi sobiv meetod õppejõuga kokku enne ümberjoonistamist.

## Klaasihoidiku lähtegeomeetria ja print

| Tunnus | Olemasolev tõend | Lab 4 töö |
| --- | --- | --- |
| Gabariit | STL-i järgi 83,5 × 83,5 × 10,25 mm. Kohalik Z −4,75…5,5 mm. STL-i ja 3MF-i mudelivõrgus kattuvad kõigi 5244 kolmnurga tipud 0,0001 mm ümardusel. | Tuvasta töölaua originaal ja võrdle selle mõõte Fusioni arhiivi ja kontrollitud mudelivõrguga. |
| Liidesed | Gridfinity 2 × 2, samm 42 mm. Nelja pesa sirgseinte vahe on 30,6 × 30,6 mm, keskmed X/Y = ±21 mm, põhi kohalikul Z = 4 mm ja ülaserv Z = 5,5 mm. Klaasi nihikumõõt on 30 × 30 × 1,2 mm. [Lab 2 mõõtmine 13.11.2026](../../lab2/docs/measurements.md#13112026--atoms3-ja-klaas-nihikuga) | Mõõda kõigi nelja pesa ning jalgade tegelikud mõõdud, lõtk ja klaasi istumiskõrgus. 0,3 mm külgvaru on CAD-i ja klaasimõõdu põhjal arvutatud nimiväärtus. |
| Algne orientatsioon | 3MF-is `glass-input-holder-v3.stl`, pöördeta, jalad all. Prusa CORE One HF 0,4 mm, Prusament PLA, kiht 0,20 mm, 2 perimeetrit, täidis 15%. | Ava algne 3MF ja kontrolli profiili. Väike Z-kõrgus ning vahetult alusel olevad jalad on põhjendus, mida saab teiste orientatsioonidega võrrelda. |
| Prindiaeg | PrusaSlicer 2.9.7 ajahinnang algsest 3MF-ist 15.11 oli **41 min 58 s** (41,97 min, normal mode). | Salvesta katseseerias printeri tegelik aeg sama algus- ja lõpukriteeriumi järgi. |
| Mass ja tugi | PrusaSliceri hinnang algse 3MF-i põhjal oli **28,19 g** filamenti, **0 g** tuge ja **0 g** brim'i. Slaiser hoiatas pikkade sildade eest. | Vaata piloodis üle originaali sildade alapind. Kaalu puhastatud detail ja märgi kaalu eraldusvõime. Registreeri teistes asendites tugi ning brim eraldi. |
| Nõrk koht | Lab 2 protokoll kinnitab klaasi ülekannet ja hoidiku tagasipanekut. V3 purunemise või kulumise koht on kaardistamata. | Vaata üle valgeks tõmbunud alad, praod, jalgade juured, pesaõlad ja vaheseinad. Märgi, mida nägid ja milline on arvutuslik pingekoht. |
| Võimalik vähendamisruum | Suurim ristlõige on põhiplaadis (Z 0…4 mm). | Enne materjali eemaldamist kontrolli mõõdetud koormuse teed ja pingejaotust. |

Korda digitaalset hinnangut, avades seotud 3MF-i PrusaSlicer 2.9.7-s ja käivitades **Slice now** algse profiili ja paigutusega. Hinnang pärineb G-koodi väljadest `estimated printing time (normal mode)` ja `total filament used [g]`. Tegelik aeg ja mass selguvad katseseerias.

[Lab 2 CAD-mõõdud ja piirid](../../lab2/docs/cad-measurement-review.md) · [Lab 2 liinipaigutus](../../lab2/docs/layout.md)

## Ristlõiked mudeli Z-teljel

![V3 klaasi sisendhoidiku ristlõikepindala kohaliku Z järgi](original-cross-sections.png)

Lõikasin suletud v3 STL-võrku horisontaalselt 0,05 mm sammuga. Tabeli mahud sain pindala integreerimisel võrgutippude Z-tasemete vahel. Summa **59,45 cm³** kattus sõltumatu STL-i mahuarvutusega. See on täiskeha CAD-maht.

| Z (mm) | Geomeetria | Pindala näited (mm²) | Maht (cm³) |
| --- | --- | ---: | ---: |
| −4,75…0 | Gridfinity jalad | 5 124 (−4,65) → 6 776 (−0,10) | 27,46 |
| 0…4 | Põhiplaat | 6 960 | 27,84 |
| 4…5,5 | Pesaservad ja vaheseinad | 2 778 (4,10) → 2 720 (5,40) | 4,15 |

Jalgade ja põhiplaadi tsoonid annavad kokku ligikaudu 93% täiskeha mahust. Põhiplaat annab nelja millimeetri jooksul kõige suurema lõikepindala. Vaata sealt esmalt, kas pärast koormuse mõõtmist jääb liidestest ja jõuteest välja ruumi geomeetria muutmiseks. Prindiaeg sõltub ka perimeetritest, täitest, kiirusest ja tugedest.

Lukusta neli jala istu- ja külgpinda ning nelja pesa põrandad, külgseinad, sissejuhtivad servad ja keskmed. Jäta klaasi tõstmiseks ja väljavõtmiseks vaba ruum. Võimalikud pingekohad on jalgade juured, pesa sisemised nurgad ning vaheseina üleminek plaadiks. Need on geomeetriahüpoteesid. Lab 2 kinnitas 12/12 ülekannet, V3 rikkeviis ja -jõud ootavad pilooti. [Katsetabel](../../lab2/docs/refit_test.csv)

## Füüsilise originaali kanne

Lisa detaili foto koos märgistuse ja mõõtesuunaga, mõõtevahend, kuupäev, mass, pesade ning jalgade mõõdud, kulumisjäljed ja paigutuse viide. Kirjuta koormus ühes lauses kujul „[allikas] koormab [pinda] suunas [vektor või telg ja märk] jõuga [N], mõõdetud [vahendi ja mõõteasendiga]”. Seo originaali piloot [katsejuhendiga](test-procedure.md) ja kolm võrdluseksemplari [katsetabeliga](../data/test.csv).
