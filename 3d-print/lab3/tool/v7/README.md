# MG400 Lab 3 tööriist v7

04.12.2026, Raimo. Eelmine etapp: [CAD-kandidaat v1](../README.md). Versioonid v2–v6 olid vaheetapid ja neid repos pole. v7 sisaldab nende muudatusi.

## Mis muutus võrreldes v1-ga

- **Süstlapea `Head_v4`:** ühes tükis, tääkliide kahe riiuliga. Süstla sõrmeääred lähevad võtmeavast läbi ja jäävad veerandpöördega riiulitele. Laes on O-rõnga kork (soon 11 × 2,5 rõnga jaoks) ja 4 mm vooliku pistik- ja liimiava. Prinditakse lagi all.
  - 05.12.26 parandus: M3 keermepukse ega pikemaid kruvisid polnud, ainult M4×12. Pea asendati `Head_v5`-ga M4×12 kruvidele, mis keeravad otse kronsteini; vt [v8](../v8/README.md). Kronstein jääb v7 omaks.
- **Kronstein `Bracket_v3`:** flantsiplaat, süstla alumine juhik ja sammas, mille külge kinnituvad pea ja klapp. Prinditakse lapiti. UV-haru keskel on Ø32 mm ava, mis vähendab massi.
- **Klapp:** kasutatakse õpetaja koostu `Solenoidklapi kinnitus.f3z`, mis ripub `Valve_adapter` plaadi all tagurpidi. Poldid on tõmbes ja prinditud osad surves. Teistes mõõtudes on poldid M4×40 asemel **M4×45**. Mutripesad on ISO 4032 M4 mutrile (7 mm võtmeava). Klapi mähis on suunatud väljapoole, sest teistpidi tabaks see roboti küünarvart. Adapter kinnitub sambale 2 × M4×16 poldiga. Õpetaja kinnitus ja klamber prinditakse tema failist, neid siin pole.
  - 05.12.26 parandus: klapi kõik kolm ava on nüüd kasutusel (A pump, P süstal, R iminapp). Õpetaja kinnitus ja `Valve_adapter` asendati ühe osaga `Valve_holder_v1`, mis kasutab õpetaja M4×40 polte ja sambal 2 × M4×12; vt [v9](../v9/README.md).
    - 05.12.26 parandus: sambal on 2 × M3×12, mitte M4×12.
- **UV-lambi hoidik `UV_lamp_holder_v3` ja kinnitusraam `UV_lamp_keeper`:** must PLA.
  - LED New Energy LST1-01G01-UV04-00 on 405 nm, plaat Ø19,9 mm.
  - Plaat on liimitud Würth 40905112092424 jahutile (24 × 24 × 9 mm). Kõrgus koos plaadiga on 12,4 mm.
  - Plaat toetub kitsale rõngale. Jahuti jääb katte kohale õhu kätte, raam hoiab seda 0,5 mm vahega.
  - Hoidik ripub kolmel postil, iga post on kinnitatud M3 kruviga.
- **Nõel:** 38 mm Luer-krae otsast tipuni (mõõtis Raimo). Tipp on z = −54,05 mm flantsi alumisest pinnast.

## Failid

| Kaust/fail | Sisu |
|---|---|
| [step/mg400-tool-v7.step](step/mg400-tool-v7.step) | Koost: prinditud osad, õpetaja klapikoost, süstal, voolikud, napp, kaamera |
| [fusion/mg400-tool-v7.f3d](fusion/mg400-tool-v7.f3d) | Fusioni arhiiv: STEP-koost imporditud Fusionisse, 22 komponenti ([eelvaade](fusion/mg400-tool-v7.png)) |
| `step/*.step` | Iga prinditud osa eraldi (koostu koordinaadistikus) |
| `stl/*.stl` | Prinditud osad **prindiasendis** (pea ja adapter pööratud 180°) |
| [3mf/Lab3_tool_orange.3mf](3mf/Lab3_tool_orange.3mf) | Oranž PLA: kronstein, pea, klapiadapter |
| [3mf/Lab3_tool_black.3mf](3mf/Lab3_tool_black.3mf) | Must PLA: UV-lambi hoidik ja raam |
| `3mf/coreone_hf04_pla_3per.ini` | Prusa CORE One HF0.4 profiil: 0,20 mm BALANCED, 3 perimeetrit, toed väljas, Prusament PLA |
| `gcode/` | Raimo PrusaSlicer'is üle vaadatud G-kood: oranž 53,9 g / 2 h 20 min, must 14,4 g / 38 min |
| [geometry-v7.json](geometry-v7.json) | Lõiked, vahed, UV koonus, nõel, massid |
| [motion-v7.json](motion-v7.json) | Kaksiku liikumiskontroll (`check_motion.py`) |
| [fea-v6b.json](fea-v6b.json) | Kronsteini ja pea lineaarne FEA. Prinditud osad on v6-st muutmata. |
| [src/build_v7.py](src/build_v7.py) | Parameetriline koost. Kasutab [v1 `build.py`](../src/build.py) |
| [src/fea.py](src/fea.py) | gmsh + scikit-fem P2 FEA |
| [src/resolve_profile.py](src/resolve_profile.py) | Koostab Prusa tarnija profiilist ühe `.ini` faili |

Taasloomine: Pythonis peavad olema CadQuery, trimesh, shapely, gmsh, scikit-fem ja pyamg.

```
python src/build_v7.py <repo>/3d-print <väljund> <setup.step> -1
python src/fea.py <väljund> <fea-kaust> 3.0
```

`setup.step` eksporditakse Fusionist: kujundus „Solenoid setup v4“ failist `Solenoidklapi kinnitus.f3z`. Õpetaja binaarfaili ei kopeeritud. Viimane argument `-1` määrab klapi mähise suuna: see suund jätab mähise roboti küünarvarrest eemale.

## Kontrollitud CAD-is (04.12)

- Staatilises koostus on prinditud osade, riistvara ja klapi vahel 0 lõiget.
- Kaamera vaateväli ja UV-kiirte tee on vabad.
- UV koonus jääb otsiku tipust 91,2 mm kaugusele. LED-i ja tipu vahe on 113,1 mm.
- Tipp on napa alumisest servast 15,15 mm kõrgemal.
- Vooliku väikseim painderaadius on 14,9 mm.
- Vahed jahuti ümber: hoidik 0,3 mm, raam 0,5 mm, kronstein 6,9 mm.
- Liikumine yaw 50° juures: 0 kokkupõrget mõlemal akukõrgusel.
- Liikumine yaw 33° juures: tipp tabab AtomS3, töökoha hoidikut ja akut. AtomS3 kokkupõrkeid on 16 ja 20 (enne 14 ja 18). **Kasutada yaw 50°.**
- FEA tulemused:
  - Koormus 50 N üles: pea nihe 0,03 mm.
  - 99. protsentiili pinge on kuni ≈2 MPa.
  - Kõrgemad tipud tulevad teravatest juhikunurkadest (singulaarsused).

## Lahtine

- [ ] Prinditud, kaalutud ja koostu sobivus kontrollitud (CAD-is arvutatud kogumass ≈230 g / 500 g).
- [ ] O-rõnga mõõt komplektist ja soone kontroll (praegu 11 × 2,5).
- [ ] LED-plaadi paksus (CAD-is 1,7 mm) ja LED-i ning jahuti mass.
- [ ] Klapi avade tähistus kontrollitud: 2 → süstal, 1 → toide, 3 → väljalase.
- [x] Fusioni arhiiv (`.f3d`) STEP-koostust.
  - 04.12.2026: [fusion/mg400-tool-v7.f3d](fusion/mg400-tool-v7.f3d). STEP imporditi Fusionisse, mis tegi 22 komponenti. Kehad on lihtsad, ajalugu ega parameetreid neil pole. Muutmine käib `src/build_v7.py` kaudu.
