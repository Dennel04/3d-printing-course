# MG400 Lab 3 tööriist v8 — süstlapea M4×12 kruvidele

05.12.2026, Raimo. Eelmine etapp: [v7](../v7/README.md). v8 muudab ainult süstlapead; kõik muu on v7.

## Miks

05.12 olid saadaval ainult **M4×12** kruvid ja M3 keermepuksid puudusid. `Bracket_v3` on juba prinditud ja paigaldatud, seega kronsteini uuesti ei prindita. Pea kinnitub samadesse sambaotsa aukudesse (2 × Ø4,0 × 6 mm, ±5,5 mm, tehtud M3 puksidele). M4 lõikab keerme ise PLA-sse.

## Mis muutus võrreldes `Head_v4`-ga

| | `Head_v4` (v7) | `Head_v5` (v8) |
|---|---|---|
| Kruvi | M3 + keermepuks | M4×12, keerab otse PLA-sse |
| Kõrvas kruvi all plasti | 17,5 mm | 6,5 mm |
| Süvend kõrva ülaservast | Ø6,2 × 3,5 mm | Ø8,2 × 14,5 mm |
| Läbiv ava | Ø3,4 | Ø4,5 |
| Kõrva laius piki sammast | 18 mm | 22 mm (süvendi sein 1,4 mm) |
| Kruvi sambas | — | 5,5 mm, ots 0,5 mm augu põhjast kõrgemal |
| PLA mass (täismaterjal) | 28,6 g | 30,1 g |

Süstla asend, tääkliide, O-rõnga kork, vooliku ava ja prindiasend on muutmata. Prinditakse nagu v4: lagi all, vooliku pistik laual.

Kõrv on 22 mm lai, aga sammas jääb 18 mm laiuseks, seega ulatub kõrv mõlemalt poolt 2 mm üle samba serva.

## Kontrollitud CAD-is (05.12)

[geometry-v8.json](geometry-v8.json): pea ei lõiku kronsteini, UV-hoidiku, raami, klapiadapteri, LED-i ja jahuti, napa, otsiku ega kaameraga. Kaamera vaateväli ja UV otsekiired on vabad. Tääk lukustub nagu v4-l: lukus süstal haakub 1 mm allatõmbel, lahtine tuleb välja. Õpetaja klapikinnituse poldipead on asendatud Ø8 × 6 mm silindritega.

Kontrollimata: õpetaja klapikinnitus, klamber ja klapi korpus, sest `Solenoid setup v4` STEP-i selles arvutis ei olnud.

## Kontrolli füüsiliselt

- Kas M4 haarab prinditud Ø4,0 augus. Prinditud auk tuleb tavaliselt veidi väiksem, aga see tuleb järele proovida. Kui kruvi pöörleb tühjalt, peab kronsteini uuesti printima Ø3,4 mm juhtaukudega: TODO — waiting for physical test.
  - 05.12.26 tulemus: pea on prinditud ja kinnitatud. M4×12 sai kronsteini aukudes pidama alles siis, kui auku pandi väikesed filamenditükid. Ilma nendeta Ø4,0 auk M4 jaoks ei sobi. Kui kronstein kunagi uuesti prinditakse, tee augud Ø3,4 mm juhtaukudeks.
- Kas kruvipea mahub Ø8,2 süvendisse ja kas võti ulatub 14,5 mm sügavusele: TODO — waiting for physical test.
- Pea kaal: TODO — waiting for physical measurement.

## Printimine

- 05.12.26: Raimo avas pea PrusaSlicer'is v7 profiiliga ja alustas printimist. Prindiasend on lagi all, vooliku pistik laual; kruvisüvendid avanevad laua poole. Toed on väljas. Käsurealt sama profiiliga lõigatud kontrollprint andis 15,5 g ja umbes 35 min. Raimo enda G-koodi repos ei ole.
- Prindi tulemus: TODO — waiting for physical test.
  - 05.12.26: pea prinditi ja kinnitati kronsteini külge (vt eespool, filamenditükid aukudes).

## Failid

| Fail | Sisu |
|---|---|
| [step/Head_v5.step](step/Head_v5.step) | Pea koostu koordinaadistikus |
| [stl/Head_v5.stl](stl/Head_v5.stl) | Pea prindiasendis (pööratud 180°, nagu `v7/stl/Head_v4.stl`) |
| [geometry-v8.json](geometry-v8.json) | Kruvi mõõdud, lõiked, tääk, massid |
| [src/build_v8.py](src/build_v8.py) | Kasutab v7 `build_v7.py` koodi ja muudab ainult pead |
| [src/Body1.stl](src/Body1.stl) | Raimo eksport Fusionist 05.12. Mõõdud ja ruumala on samad mis `Head_v5`-l (44,7 × 56,1 × 29 mm, 24 270 mm³), võrk on jämedam. |

Taasloomine (CadQuery 2.8, trimesh, shapely, networkx, scipy, rtree):

```
python src/build_v8.py <repo>/3d-print <repo>/3d-print/lab3/tool/v8
```

Õpetaja STEP-i pole vaja. 3MF-i ja G-koodi teeb Raimo PrusaSlicer'is v7 profiiliga ([coreone_hf04_pla_3per.ini](../v7/3mf/coreone_hf04_pla_3per.ini)).
