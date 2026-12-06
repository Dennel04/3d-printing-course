# MG400 Lab 3 tööriist v11 — klapihoidik `Valve_holder_v4`

06.12.2026, Denys (Claude'iga). Eelmine etapp: [v10](../v10/README.md) (`Valve_holder_v3`, Raimo). v11 muudab ainult voolikute liidest ja seina kinnitust. Plaat, sein, tihvtid, M3×12, klapi poldid, mutripesad ja tsentreeriv serv on `Valve_holder_v3` omad: [src/build_v11.py](src/build_v11.py) impordib need `build_v9`/`build_v10` koodist ega kopeeri neid.

## Allikas: õpetaja `Solenoid setup v5 (1.5 bar)`

Õpetaja lisas 05.12 ([KKallas/Narva-subjects 94b9a66](https://github.com/KKallas/Narva-subjects/commit/94b9a66)) uue klapikoostu. Selles viivad kolm 4×2,5 voolikut otse klapi kolme avani, hambaorgid lukustavad voolikud ja silikoon tihendab. v11 kasutab seda põhimõtet.

v5 mudeli mõõdud (Fusionist loetud, mitte nihikuga mõõdetud):

- avad klapi pinnal: R Ø0,9 (y 7,3), P Ø0,9 (y 11,1), A Ø1,8 (y 14,9), samm 3,8 mm;
- v5 kinnituses on vooliku augud Ø4,2 sama 3,8 mm sammuga. Augud lõikuvad üksteisega (0,4 mm) ja moodustavad ühe pilu. Vooliku stopperite Ø3,2 vahele jääb 0,6 mm sein.

Õhuke sein on täpselt see koht, mis teisel meeskonnal rõhu all katki läks.

## Mis muutus

| | v10 (`Valve_holder_v3`) | v11 (`Valve_holder_v4`) |
|---|---|---|
| Voolik | pesa Ø4,15 × 10 mm plaadi peal | auk Ø4,2 × 18 mm, voolik läheb klapile 4 mm kaugusele |
| Õhk prindis | kanal ~12 mm, 18–32° | ainult 4 mm „lehvik“ avast vooliku otsani (1 mm otse, siis kuni 45°) |
| Voolikute vahe | pesad 11,3 mm vahega | augud reas 6,2 mm sammuga, **sein 2,0 mm** (pinnal 0,3 mm faasi juures 1,4 mm) |
| Seinad klapi pinnal | P–A 1,8 mm | R–P 2,2 mm, P–A 2,0 mm |
| Vooliku lukk | hermeetikurõngad pesas | 2 hambaorki Ø2,2, nagu v5-s (x ±2,7, surub voolikut 0,4 mm), + silikoon sissepääsu juures |
| Sein samba juurde | 0,6 mm pilu klapiploki kõrval, sein seotud ainult plaadiga | pilu täidetud, ploki all 4 → 0 mm kiil |

Hambaorgid lähevad sisse mähise poolt (nagu v5-s). Murra need pärast paigaldust pinnaga tasa, et klapi pistik mahuks.

## Kontrollitud CAD-is (06.12)

[geometry-v11.json](geometry-v11.json):

- Hoidik on üks korrektne keha, 29,6 g tahke PLA-na.
- Hoidik, voolikud ja hambaorgid ei lõiku klapi, klambri, seibi, poltide, kronsteini, `Head_v5`, UV-osade, napa, otsiku ega kaameraga. Kaamera vaateväli ja UV otsekiired on vabad.
- Kõik kolm õhuteed on avast voolikuni lahti (punktikontroll piki telge).
- Õhemad seinad lõigete vahel: augud pinnal 1,4 mm (faas), kanal–kanal 2,0 mm, kanal–naaberauk 2,05 mm, polt–auk 2,15 mm.

## Tugevusarvutus (FEA, 06.12)

[src/fea_v11.py](src/fea_v11.py), sama meetod mis [v7 fea.py](../v7/src/fea.py): gmsh + scikit-fem, P2 tetraeedrid (72 589), PLA isotroopne E 3500 MPa, ν 0,35. Sein ja tihvtid on samba poolt kinni. Kihtide nõrkust hinnatakse kihte lahti tõmbava pinge σzz järgi (kihid on horisontaalsed). Võrdlus: PLA tõmbetugevus piki kihti ~50–58 MPa, üle kihtide ~20–30 MPa ([Fayazbakhsh 2019](https://www.torontomu.ca/content/dam/frames/publications/Fayazbakhsh_Movahedi_Kalman_2019.pdf)). Tulemused: [fea-v11.json](fea-v11.json).

| Koormus | max von Mises, MPa | max σzz üle kihtide, MPa | Hinnang |
|---|---|---|---|
| Poltide eelpinge 3 × 300 N (~0,25 N·m) | 11,6 (mutripesa nurk) | 8,1 (99 %: 1,1) | varu üle kihtide ~2,5; **pinguta kergelt**, 600 N juures oleks σzz ~16 MPa |
| Klapp 100 g × 5 g kiirendus | 1,8 | 0,4 | väga väike |
| Voolikust tõmme 20 N küljele | 4,9 | 0,9 | väike |
| Vooliku väljatõmme 20 N (hambaorgid) | 7,0 | 2,8 | varu ~7 |
| Rõhk 1,5 bar aukudes | 1,5 | 0,4 | tugevus pole probleem; probleem on leke läbi kihtide (lekkekatse) |

Piirangud: lineaarne ja isotroopne mudel, kontakte ei modelleerita, tipud on teravates nurkades (vaata 99 % väärtust). Füüsiliselt kontrollimata. PLA roomab poldi all: kontrolli poltide pingutust 24 h pärast.

06.12 leitud viga: v7 `fea.py` arvutab koormuse pindala valemiga `LinearForm(lambda v, w: 1.0 + 0 * v[0])`, mis annab P2 elemendil ~10× suurema pindala (ühikkuubi tahk: 10 mitte 1). Õige on `lambda v, w: v`. Seega olid v7 koormused tegelikult ~10× väiksemad kui kirjas (50 N asemel ~5 N). v11 kasutab õiget valemit.

## Printimine

**Prinditav projekt:** [3mf/Valve_holder_v4_trees-sliced.3mf](3mf/Valve_holder_v4_trees-sliced.3mf) + [bgcode](gcode/Valve_holder_v4_trees_0.4n_0.2mm_PLA_COREONE_56m.bgcode) (06.12 USB-le): CORE One HF0.4, Prusament PLA, 0,2 mm, 5 perimeetrit, 20 % gyroid, **brim 5 mm**, orgaanilised toed ainult tihvtide all (SupportEnforcer y > 129 mm, automaattoed väljas), 21,5 g, ~56 min. Automaatsed puutoed kasvaksid mutripesadesse ja voolikuaukudesse. Ilma tugedeta variant: [3mf/Valve_holder_v4_5per_20gyroid_brim5.3mf](3mf/Valve_holder_v4_5per_20gyroid_brim5.3mf) (53 min).

- Ilma brim'ita annab PrusaSlicer v3 ja v4 kohta hoiatuse „Low bed adhesion“. 5 mm brim'iga hoiatust pole.
- Prindiasendis on sein samba juurde 6 × 20 mm „uim“, mis ulatub 19 mm üle ülejäänud detaili, ülemine tihvt sellest küljele. 06.12 läks prindis plastik keerdu ja detail jäi pooleli. Täpne kõrgus ja põhjus pole veel teada (TODO — foto ja kõrgus). v11 seob uime klapiplokiga, et see ei vabiseks.

## Kontrolli füüsiliselt

- Kas 4 mm voolik läheb Ø4,2 auku 18 mm sügavusele ja kas hambaork lukustab ta: TODO — waiting for physical test.
- Lekkekatse kõigil kolmel voolikul ja klapi pinnal (seebivesi), enne ja pärast sadat lülitust: TODO — waiting for physical test.
- Kas Ø1,6/2,0 kaldkanalid prinditakse lahti (vaata läbi, puhu läbi): TODO — waiting for physical test.
- Klapi avade asukoht on võetud õpetaja v5 mudelist, mitte mõõdetud. Mõõda klapp enne kokkupanekut nihikuga: TODO — waiting for physical measurement.
- v9 pneumaatika (A = pump, P = süstal, R = napp) ja selle jääv risk kehtivad edasi: vt [v9](../v9/README.md#pneumaatika-raimo-otsus-0512).

## Failid

| Fail | Sisu |
|---|---|
| [stl/Valve_holder_v4.stl](stl/Valve_holder_v4.stl) | **Prinditav**, prindiasendis |
| [step/Valve_holder_v4.step](step/Valve_holder_v4.step) | Hoidik koostu koordinaadistikus |
| [step/mg400-tool-v11.step](step/mg400-tool-v11.step) | Koost: hoidik, v5 klapp, klamber, poldid, mutrid, voolikud, hambaorgid, kronstein, `Head_v5`, UV-osad, napp, kaamera |
| [3mf/](3mf/), [gcode/](gcode/) | PrusaSlicer projekt ja bgcode |
| [geometry-v11.json](geometry-v11.json) | Lõiked, seinad, õhutee, lõikumised, mass |
| [src/build_v11.py](src/build_v11.py) | Kasutab v9/v10 koodi ja õpetaja v5 STEP-i |

```
python src/build_v11.py <repo>/3d-print <repo>/3d-print/lab3/tool/v11 "<Solenoid setup v5 (1.5 bar)>.step"
```

v5 STEP eksporditakse Fusionist (`.f3z` laaditakse esmalt pilve, sest lokaalne import jooksutas Fusioni kokku). Õpetaja faili reposse ei kopeerita.

## Kokkupanek ja pneumaatika parandus (06.12.2026 õhtu)

- Poldid: 3 × M4×40 altpoolt läbi õpetaja klambri ja seibi, mööda klappi läbi hoidiku; M4 mutrid kukuvad ülevalt
  kuuskantpesadesse (pesa põhi ~7,6 mm pealispinnast allpool), poldi ots jääb mutrist ~1,9 mm üle ja pinnast ~2,5 mm alla.
  [Lõige](docs/v11_section.png) · [3D-vaade](docs/v11_3d.png) (koostust `step/mg400-tool-v11.step`).
- **v9 pneumaatika (A pump, P süstal, R napp) ei tööta:** klapp vastab Amisco 15 mm pilootklapile
  ([andmeleht](https://svww.b-cdn.net/assets/uploads/15mm-pneumatic-valve.pdf)): R = port 3 väljalase, P = port 2
  väljund, A = port 1 toide; vooluta 2 ↔ 3, voolu all 1 ↔ 2. Vooluta A ja R ei ole ühendatud — napp ei hoidnud klaasi.
- **Kontrollitud õige skeem (ülesande järgi):** pump → Y → napp + **A**; **P** → süstal (+ Y rõhuandurile); **R lahti**.
  Füüsiliselt kontrollitud 06.12 MG400-l: klaas hoiab, süstal saab voolu all rõhu ja vooluta õhutub R kaudu.
  Mõõtmised: Data Acquisition repo `data-acquisition/lab3/data/bench_2026-12-06/README.md`. Raimoga kokku leppida.
