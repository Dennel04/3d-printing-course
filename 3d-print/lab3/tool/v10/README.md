# MG400 Lab 3 tööriist v10 — klapihoidik õpetaja klapipinnaga

06.12.2026, Raimo. Eelmine etapp: [v9](../v9/README.md) (`Valve_holder_v1`). v10 teeb ühe uue osa, `Valve_holder_v2`, mis asendab `Valve_holder_v1`. Muutunud on ainult klapi vastu tulev pind. Plaat, sein, tihvtid, M3×12, kanalid, voolikupesad, mutripesad ja tähed on samad mis v1-l.

## Miks

v1 täitis õpetaja kinnituse („mount“ failist `Solenoid setup v4`) avasüvendid ja jättis klapi alla täiesti tasase pinna. Raimo 06.12: hoidikul peab olema samasugune sobituv pind nagu õpetaja kinnituse alumisel osal.

## Klapipind (õpetaja frame'is z −15,9)

- **P ja A:** süvend Ø3,2 × 0,6 mm, täpselt nagu õpetaja kinnituses (seal lõppesid 4 mm voolikud 0,6 mm pinnast allpool).
- **R:** süvend Ø2,4 × 0,6 mm, õpetaja R-väljalaske läbimõõt.
- Süvenditesse mahuvad klapi avade kraed või tihendid, ja hermeetik ei satu 0,9/1,8 mm avadesse. Vahesein: R–P 1,0 mm, P–A 0,6 mm (sama mis õpetajal).
- **Tsentreeriv serv:** 1,0 mm kõrge, 1,2 mm sein, 0,25 mm vahe klapi ümber (klapp + mähis 15,0 mm laiad, korpuse ots y 19,5). Serv on lõigatud kinnituse kontuuri järgi, nii et mähise poolel lõpeb see kinnituse servas (y −4,5) enne mähise astet (y −5,0). Serv hoiab avad süvendite kohal, kuigi M4 poltidel on lõtku.
- Kanalid algavad süvendi põhjast, nagu v1-s.

**06.12.26 parandus (Raimo otsus): prindiks on `Valve_holder_v3`, tsentreeriv serv ilma avasüvenditeta.** Klapipind tihendatakse hermeetikuga, nii väikseid O-rõngaid pole. Õpetaja kinnituses olid Ø3,2 avad lihtsalt ühendus vooliku otsa ja klapi ava vahel. Meie hoidikus viivad õhu kanalid, nii et süvendid ainult vähendaksid tihenduspinda ava ümber (P–A vahel jääks 0,6 mm). v3 on avade ümber tasane nagu v1, serv on sama mis v2-l. Kontrollid: [geometry-v10-flat.json](geometry-v10-flat.json), lõikeid pole, keha on korrektne, mass 29,4 g. v2 failid jäävad alles (`build_v10.py ... recess`).

## Kontrollitud CAD-is (06.12)

[geometry-v10.json](geometry-v10.json): hoidik on üks korrektne keha. Hoidik ei lõiku klapi, klambri, seibi, poltide, kronsteini, `Head_v5`, UV-osade, napa, otsiku ega kaameraga. Kaamera vaateväli ja UV otsekiired on vabad. Vahe servast klapini on 0,25 mm ja poltideni 1,65 mm. Tahke PLA massiks on arvutatud 29,4 g (v1: 29,3 g).

## Kontrolli füüsiliselt

- Kas klapp läheb servade vahele ja istub tasaselt (kõik kolm avasüvendit avade all): TODO — waiting for physical test.
- Kas klapi põhjas on avade ümber kraed või tihendid ja kas need mahuvad Ø3,2/Ø2,4 süvenditesse: TODO — waiting for physical check.
  - 06.12.26 parandus: [x] otsustatud: O-rõngaid ei kasutata, tihendatakse hermeetikuga; prinditakse v3 (süvenditeta).
- Lekkekatse ja v9 ülejäänud füüsilised kontrollid kehtivad edasi: vt [v9](../v9/README.md#kontrolli-füüsiliselt).

## Printimine

Samamoodi nagu v1: plaadi pealispind laual, 5 perimeetrit, 20 % gyroid, toed väljas. Serv ja süvendid jäävad prindi kõige ülemisse kihti, seega uusi üleulatusi ei teki.

## Failid

| Fail | Sisu |
|---|---|
| [step/Valve_holder_v2.step](step/Valve_holder_v2.step) | Hoidik koostu koordinaadistikus |
| [stl/Valve_holder_v2.stl](stl/Valve_holder_v2.stl) | Hoidik prindiasendis |
| [stl/Valve_holder_v3.stl](stl/Valve_holder_v3.stl) | **Prinditav:** serv, avasüvenditeta (06.12.26) |
| [step/Valve_holder_v3.step](step/Valve_holder_v3.step), [step/mg400-tool-v10-flat.step](step/mg400-tool-v10-flat.step) | v3 osa ja koost |
| [step/mg400-tool-v10.step](step/mg400-tool-v10.step) | Koost nagu v9, `Valve_holder_v2`-ga |
| [geometry-v10.json](geometry-v10.json) | Lõiked, serv, süvendid, mass |
| [src/build_v10.py](src/build_v10.py) | Kasutab v9 koodi ja õpetaja `Solenoid setup v4` STEP-i |

```
python src/build_v10.py <repo>/3d-print <repo>/3d-print/lab3/tool/v10 <setup.step>
```
