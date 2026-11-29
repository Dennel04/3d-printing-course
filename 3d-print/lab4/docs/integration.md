# Integratsioon Andmehõive ja Nutikate Lahendustega

## Detail ja liidesed

Muudatusettepanek puudutab klaasi sisendhoidikut `glass-input-holder` v3. Meeskonna otsus ja vahetus on ootel. Säilita 2 × 2 Gridfinity jalad ja 42 mm samm, nelja pesa keskmed, põhja ja serva kõrgus, kontaktpinnad, klaasi istumine ja napa vaba liikumisruum. Kui meeskond valib tööriistadetaili, fikseeri selle flantsi-, poldi-, vooliku- ja vastasdetaili liidesed [enne ümberjoonistamist](analysis_original.md).

[Lab 2 paigutus](../../lab2/docs/layout.md) annab lähtepunktid D−1, D−2, E−1, E−2, E+2 ja väljund D/E +3/+4. Eelmise tööriista puhul on dokumenteeritud R = 33°. Kontrolli tegelikku ruudustiku referentsi, kõigi nelja pesa X/Y keskpunkti, võtu- ja asetuskõrgusi, lähenemis- ja taganemiskõrgusi, J4/R-i, töökaugusi ja teekonda. Kui Andmehõive töövoog vahetab sisendi ja väljundi rollid, kontrolli mõlema suuna koordinaadid ja kinnita viienda klaasi jaoks tegelik paigutus. Lab 2 nelja pesa plaan üksi ei määra viienda klaasi asukohta.

Kui flantsi küljes tööriist vahetub, mõõda samast referentsist **iminapa keskpunkt**, **süstla otsiku tipp**, **UV-laigu keskpunkt** ja **kaamera pildi keskpunkt** tööpinnal. Märgi X/Y/Z, J4/R ja tööpind. Ainult lauahoidiku vahetuse korral kontrolli napa ulatust ja kinnita, milline tööriista ning nihkekomplekti versioon parasjagu kehtib. Vajaduse korral kontrolli ka kaamera vaatevälja ja tilgaplaadi kõrgust. [Lab 3 nihked](../../lab3/docs/tool_offsets.md) · [Kaksik](../../sim/README.md)

## Vahetuse ajastus

1. Lepi enne esimest Andmehõive kirjet kokku versioonitunnus ja selle sidumine tsükliga. Planeeri vahetus mõõteseeriate vahele. Säilita soovitusliku detaili korral lähteviide `glass-input-holder-v3`. Uue paigalduse versioon võiks olla `glass-input-holder-lab4-h-v1` või `glass-input-holder-lab4-g-v1`. Seo paigaldatud eksemplari ID Fusioni arhiivi, STL-i, 3MF-i ning kontrolltõendiga.
2. Lõpeta või peata käimasolev töövoog ning fikseeri vana versiooni viimane lõpetatud tsükkel. Kohalik operaator keelab roboti enne füüsilist vahetust ja hoiab operaatori luku kontrolli all. Märgi tegelik vahetuse hetk ISO 8601 kujul koos ajavööndi nihkega (Europe/Tallinn), jaama ning meeskonna tunnus ja vahetuse teinud isik. Kui tsükkel katkeb, märgi selle ID ja staatus.
3. Tee esmane kontroll aeglaselt, fikseeri katselised kontrolltsüklid ja leia uue versiooni esimene heaks kiidetud tsükkel pärast kontrolli. Lisa vahetuslogisse paigutuse, kalibreerimise, tööriista ja töövoo tunnused ning kõik muutunud koordinaadid. Jätka andmekogumist pärast osapoolte kinnitust.

## Andmehõive ja Nutikate Lahenduste ühine kirje

Jaam ja vastuvõtja kasutavad sama 27 välja validaatorit. Leping on `PROPOSED`: kõik osalevad meeskonnad peavad versiooni enne päristsükleid kinnitama. Andmehõive on avaldanud pildimõõtmise, tsükliadapteri, regressiooni ja tagasiside ning kontrollinud sünteetiliste kirjetega jaama validaatorit, puhvrit ja vastuvõtjat. Nutikate Lahenduste kodukatses jõudis vastuvõtjasse 500 unikaalset sünteetilist kirjet 501 saatmiskatsega ning töövoo taasesitus andis 20/20 sama tulemust. Need katsed katavad tarkvara. Füüsiline töövoog ja mõõteandmed on ootel. [Andmehõive integratsioon](https://github.com/Dennel04/data-acquisition-course/blob/4a89c508aaa0cf56a02cb4db1dc1b08145280d6c/data-acquisition/lab4/docs/integration.md) · [Nutikate Lahenduste tõendid](https://github.com/Dennel04/smart-solutions-course/blob/b0f22ef1e94f52304eb5b217d60ecf9f5c341f79/smart-solutions/lab4/evidence/home-tests.md)

| Kirje väli | Seos CAD-i vahetuslogiga |
| --- | --- |
| `team`, `station_id`, `cycle` | Püsiv tsüklivõti. Samas jaamas märgivad `last_old_cycle` ja `first_new_cycle` versioonipiiri, nende tuletamisel kasuta tsükli numbrit ja tegelikku algusaega. |
| `t` | Tsükli algus UTC-s, ISO 8601 lõputähisega `Z`. Teisenda vahetuse `changed_at` samale UTC ajajoonele. Kordussaatmine võib toimuda hiljem. |
| `cad_config_id` | Viide seansi konfiguratsioonile, mis kehtis selle tsükli ajal. Registreeri vana ja uus tunnus koos versiooni, eksemplari, tööriista, kaamera, paigutuse ja kalibratsiooniga. |
| `workflow_version` | Sama salvestatud töövoo versioon või commit, millele viitab logi `workflow_id`. `workflow_id` näitab töövoogu ja `workflow_version` selle kindlat revisjoni. |
| `schema_version` | Ühise kirje kokkulepitud versioon. Detaili vahetus üksi seda ei muuda. |

Kasuta identifikaatorites kuni 64 ASCII märki. Esimene on täht või number, ülejäänud võivad olla ka punkt, sidekriips või alakriips. Kinnita osapooltega tunnused ja seansi metaandmed enne päristsüklit. [Andmehõive kirje](https://github.com/Dennel04/data-acquisition-course/blob/4a89c508aaa0cf56a02cb4db1dc1b08145280d6c/data-acquisition/lab4/docs/record.md) · [Nutikate Lahenduste kirje](https://github.com/Dennel04/smart-solutions-course/blob/b0f22ef1e94f52304eb5b217d60ecf9f5c341f79/smart-solutions/lab4/docs/record.md) · [Validaator](https://github.com/Dennel04/smart-solutions-course/blob/b0f22ef1e94f52304eb5b217d60ecf9f5c341f79/smart-solutions/lab4/src/record.py)

### Vahetuslogi mall

Täida järgmine kanne pärast tegelikku vahetust. Väljad jäävad samaks. Lisa logi viidatud seansi metaandmetesse allpool toodud tunnused. Hoia kontroll- ja katkestatud tsüklid eraldi katseseeriast. [Nutikate Lahenduste integratsioon](https://github.com/Dennel04/smart-solutions-course/blob/b0f22ef1e94f52304eb5b217d60ecf9f5c341f79/smart-solutions/lab4/docs/integration.md)

| Väli | Sisu |
| --- | --- |
| `team`, `station_id`, `part_id` | Meeskond, jaam ja vahetatud osa püsitunnus |
| `old_revision`, `new_revision`, `sample_id` | Vana ja uus versioon ning paigaldatud eksemplar |
| `changed_at`, `operator` | Tegelik ISO 8601 vahetushetk koos Europe/Tallinn nihkega ja teostaja |
| `last_old_cycle`, `first_new_cycle`, `check_cycles` | Viimane vana ja esimene heaks kiidetud uus tsükkel ning kontrolli või katkestuse tsüklid koos olekuga |
| `workflow_id`, `layout_ref`, `offsets_ref`, `verification_ref` | Töövoo viide, kinnitatud paigutuse ja õpetatud punktide viide, nihkekirje ning kontrolltõend |

Seansi metaandmetesse märgi vana ja uus `cad_config_id`, kummagi detaili revisjon ja eksemplar, tööriista ja kaamera versioonid, `frame_id`, `layout_ref`, `calibration_id`, `offsets_ref` ning `workflow_id` ja sellele vastav `workflow_version`. Sama logikirje seob mõlema konfiguratsiooni oma tsüklipiiridega. `sim-transfer-v1.json` näitab väljade kuju (`frame_id`, `layout_ref`, `cad_config_id`, `calibration_id`, `version`). Selle `sim-only` konfiguratsioon ja poosid kuuluvad virtuaalsele jaamale. [Sünteetiline töövoog](https://github.com/Dennel04/smart-solutions-course/blob/b0f22ef1e94f52304eb5b217d60ecf9f5c341f79/smart-solutions/lab4/workflows/sim-transfer-v1.json)

## Viies klaas

Andmehõive viies klaas peab mahtuma ringlusse ka pärast sisendi ja väljundi rollivahetust. Lab 2 paigutuses on sisendil ja väljundil kummalgi neli sobivat pesa. Töökoht E+2 on kasutuses. Oranži hoidiku STL-i lõikes on aku/Atomi pesad 24,6 mm laiad, seega 30 mm klaas neisse ei mahu. `layout.json` seob hoidikutega 17 ruutu 70-st. Ülejäänud 53 on ruudustiku vabad kohad, mille kasutatavus sõltub rakisest ja liikumisteest. Lab 3 CAD kasutas F+2 ja F+3 topsi ning otsikupargi takistustena. [Lab 2 paigutus](../../lab2/docs/layout.md) · [Oranži hoidiku STL](../../lab2/ready-parts-input-holder/stl/ready-parts-input-holder.stl) · [Lab 3 kandidaat](../../lab3/tool/README.md#liikumine-kaksikus)

Olemasolev 1 × 1 kalibreerimiskast F−2 on ainus leitud lisapesa, mille 37 × 37 mm CAD-ava mahutab 30 × 30 mm klaasi. Sügavus, põhjarist ja asend võivad mõjutada napa ligipääsu ning klaasi stabiilsust. Ühest lisapesast ei piisa kahe viiekohalise suuna jaoks. Põhihoidikut ega tööpaigutust pole muudetud. [Kalibreerimiskasti STL](../../lab2/gridfinity-calibration/stl/gridfinity-calibration.stl)

**Avatud küsimus.** Kas laboris on kaks kasutatavat 1 × 1 37 mm kasti, millega teha kummalegi suunale lisapesa ilma kalibreerimist segamata? Kui on, kontrolli mõlemas kastis klaasi istumist, haaramist, kaameravaadet ja vaba liikumisteed enne töövoo ega koordinaatide muutmist.
