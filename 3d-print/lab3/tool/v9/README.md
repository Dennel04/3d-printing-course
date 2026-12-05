# MG400 Lab 3 tööriist v9 — klapihoidik kõigi kolme avaga

05.12.2026, Raimo. Eelmised etapid: [v7](../v7/README.md) (kronstein, UV-hoidik), [v8](../v8/README.md) (süstlapea `Head_v5`). v9 lisab ühe uue prinditud osa, `Valve_holder_v1`. See asendab nii õpetaja klapikinnituse („mount“ failist `Solenoid setup v4`) kui ka v7 `Valve_adapter`'i. Kronstein jääb v7 omaks.

## Pneumaatika (Raimo otsus 05.12)

Klapi pordid loeti klapi korpuselt: R on mähise poolses otsas, P keskel, A kaugemas otsas (suurem ava).

```text
pump ──(4 mm)──→ A ┐
                   ├─ vooluta:   A ↔ R  → iminapp (pump imeb või puhub napi kaudu); süstal suletud
süstal ←(4 mm)── P ┤
                   └─ voolu all: P ↔ A  → pump süstlasse; napp suletud
iminapp ←(4 mm)─ R
```

- Doseerimine: klapp voolu all, pump puhub süstlasse.
- Tilga lõpp: klapp jääb voolu alla ja pump lülitub imemisele. Napi küljes ei ole siis midagi, ja süstla rõhk imetakse pumba kaudu ära.
- Klaasi tõstmine: klapp vooluta, pump imeb napi kaudu.

**Jääv risk (Raimo otsus):** süstla harul ei ole atmosfääri väljalaset. Kui vool kaob doseerimise ajal, jääb süstal rõhu alla ja tilk võib jätkuda. See erineb ülesande skeemist (napp Y-liitmikuga pumba voolikus, klapi kolmas ava atmosfääri). Kontrolli füüsiliselt, et klapp peab rõhku ka tagurpidi ühendatult: A-s on pumba rõhk või vaakum ja P-s süstla rõhk.

## `Valve_holder_v1`

- **Klapp** on täpselt v7 kohal: ripub tagurpidi plaadi all, mähis küünarvarrest eemal. v7 liikumiskontrolli asend jääb samaks.
- **Klapi kinnitus:** õpetaja seib (klamber), 3 × M4×40 pan head ja 3 × M4 mutrit, kõik õpetaja koostust. Pikemaid polte pole vaja. Mutrid lähevad plaadi pealt kuuskantpesadesse. Alumist suurt seibi enam ei kasutata, sest selle koht on nüüd täis.
- **Sammas:** ainult 2 × M4×12. Hoidiku seinal on kaks Ø4,0 × 9,5 mm tihvti, mis lähevad kronsteini samba olemasolevatesse Ø4,4 aukudesse väljastpoolt. M4×12 läheb samba sisemise süvendi poolt tihvti Ø3,2 juhtauku: 11,3 mm tihvti ja seina sisse. Kruvi lõikab keerme ja laiendab tihvti augus. Mutreid pole.
  - 05.12.26 parandus: sambal on **2 × M3×12**, juhtauk tihvtis Ø2,5. M4 keere (Ø4,0) oleks lõiganud Ø4,0 tihvti seina läbi. M3 jätab keerme ümber ~0,5 mm seina; kruvipea tõmbab hoidiku vastu sammast, tihvt ainult tsentreerib.
- **Kanalid:** klapi pinnal on kolm ava 3,8 mm vahedega: R ja P Ø1,6, A Ø2,0. Iga ava läheb 2 mm otse ja siis 18–32° nurga all oma pesani. Kanalid ei välju osast mujalt; vahesein klapi pinnal on 1,8–2,2 mm.
- **Voolikupesad:** kolm 4 mm vooliku pesa plaadi peal, iga Ø4,15 × 10 mm. Pesas on vooliku stopper, kaks hermeetikurõngast ja Ø5,6 × 2 mm sissepääsusüvend Loctite'i või silikooni jaoks. Pesad on klapi poltide vahelistes vabades sektorites: R 270°, P 150°, A 30°, 6,5 mm keskmest. Pesade vahe on 11,3 mm ja kaugus mutripesast ~12,6 mm. Tähed R, P, A on graveeritud plaadi pinnale.
- **Klapi pind** on tasane ja tihendatakse hermeetikuga. Õhuke kiht, et hermeetik ei sulgeks 0,9 mm avasid ega ühendaks naaberavasid.
- **Printimine:** plaadi pealispind laual, nagu v7 adapter. Toed on väljas. Üle 45° üleulatusi on 313 mm²: mutri-, sissepääsu- ja pesade laed (4–8 mm sillad), tihvtide tilgakujulised alumised servad ja juhtaukude laed. v7 profiiliga lõigatud: 15,6 g, umbes 47 min.
  - 05.12.26 parandus: prinditakse **5 perimeetri ja 20 % gyroid täidisega**: 20,2 g, umbes 59 min. 100 % täidis andis 29,5 g. Õhk puutub ainult kanalite ja pesade seinu, ning 5 perimeetrit (~2,2 mm) teeb need täiesti tahkeks; täidis on õhust eemal. Gyroid on jäik igas suunas. Hermeetilisuse otsustavad klapi pinna ja pesade tihendus ning lekkekatse.

## Kontrollitud CAD-is (05.12)

[geometry-v9.json](geometry-v9.json):

- Hoidik ei lõiku kronsteini, `Head_v5`, UV-hoidiku ja raami, LED-i ja jahuti, klapi, klambri, ülemise seibi, M4×40 poltide, napa, otsiku ega kaameraga.
- Kaamera vaateväli ja UV otsekiired on vabad.
- Tihvtide tilgaserva nurgad on raadiusel 2,14 mm, samba auk on R 2,2 mm.
- M4×40 ots jääb mutri peale 1,85 mm üle (mutter z 67,8–71,0, poldi ots 72,85, plaadi pind 75,35).
- Voolikud: P → süstlapea ja A, R lühikese otsana üles. Need ei lõiku millegagi.
- Kontrollimata: R-vooliku tegelik tee napini ning klapi korpuse muud avad. Õpetaja mudel on lihtsustatud. Kontrolli puhudes, et R ei välju klapist mujalt.

## Kontrolli füüsiliselt

- Kas klapp peab tagurpidi ühendatult, A rõhu/vaakumiga: TODO — waiting for physical test.
- Lekkekatse kõigil kolmel pesal ja klapi pinnal (seebivesi): TODO — waiting for physical test.
- Tihvtide sobivus samba aukudesse ja M4×12 pidamine: TODO — waiting for physical test.
  - 05.12.26 parandus: kruvid on M3×12 (vt ülal).
- Tilga lõpp imemisega: kas tilk katkeb puhtalt ja kas otsik imeb õhku: TODO — waiting for physical test.
- Hoidiku kaal: TODO — waiting for physical measurement.

## Failid

| Fail | Sisu |
|---|---|
| [step/Valve_holder_v1.step](step/Valve_holder_v1.step) | Hoidik koostu koordinaadistikus |
| [stl/Valve_holder_v1.stl](stl/Valve_holder_v1.stl) | Hoidik prindiasendis (pööratud 180°, plaadi pealispind laual) |
| [3mf/Valve_holder_v1_5per_20gyroid.3mf](3mf/Valve_holder_v1_5per_20gyroid.3mf) | PrusaSlicer projekt: v7 profiil + 5 perimeetrit, 20 % gyroid, toed väljas |
| [step/mg400-tool-v9.step](step/mg400-tool-v9.step) | Koost: hoidik, klapp, õpetaja klamber, poldid, mutrid, M4×12, voolikud, kronstein, `Head_v5`, UV-osad, napp, kaamera |
| [geometry-v9.json](geometry-v9.json) | Lõiked, seinapaksused, kanalid, poldid, tihvt, mass |
| [src/build_v9.py](src/build_v9.py) | Kasutab v7 ja v8 koodi ning õpetaja `Solenoid setup v4` STEP-i |

Taasloomine: `Solenoid setup v4` eksporditakse Fusionist STEP-iks. 05.12 eksportis Claude selle Raimo Fusioni projektist „Assets“; õpetaja faili ei kopeeritud reposse.

```
python src/build_v9.py <repo>/3d-print <repo>/3d-print/lab3/tool/v9 <setup.step>
```
