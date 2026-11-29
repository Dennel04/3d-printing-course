# Fusion Generative Design

**TODO.** Kontrolli hariduslitsentsi, Simulationi ja Generative Designi tööruume ning uuringute lahendamise ligipääsu. Salvesta pärast [originaali mõõtmist ja pilooti](test-procedure.md#2-koormus-ja-originaali-piloot) Fusioni versioon, uuringu ID ja arhiiv.

29.11.2026 leidsin töötava CadQuery 2.8.0 keskkonna. Fusioni rakendust, kohalikku `adsk` käituskeskkonda ega töötavat Fusioni ühendust kohapeal ei leitud. Autodesk dokumenteerib STEP-i importi `ImportManager.createSTEPImportOptions` ja `importToTarget` kaudu. Uuringute seadistamiseks kasuta allpool Fusioni tööruume. [Autodesk · importimise API näide](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ImportManager_Sample.htm) · [Scripts and Add-Ins](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MANAGE-SCRIPTS-ADD-INS.htm)

## STEP-abikehad

| Fail | Sisu ja kasutus |
| --- | --- |
| [Preserve STEP](../glass-input-holder/src/v3-preserve-draft.step) | Viis tahkist. Neli `Pocket_…` keha on algse STL-i pesapõrandad, seinad ja sissejuhikud, kärbitud 37 mm ruutudesse. `Gridfinity_feet_and_seating_ridges` hoiab kõik neli jalga, põhja istupinnad ja kuni Z = 0,90 mm pideva ühenduskihi. Pesa all on 0,90 mm ühendusvaru. |
| [Obstacle STEP](../glass-input-holder/src/v3-obstacles-draft.step) | Üheksa tahkist. Neli `Glass_and_cup_…` keha sisaldavad 30 × 30 × 1,2 mm klaasi ja selle vertikaalse tee (ruut 30,30 mm, Z = 4…20 mm) ning Ø26,25 mm napa liikumisümbrise Z = 5,2…72 mm. Teised kehad piiravad Gridfinity sokleid, 2 × 2 ala välispinda ja kolme lähimat naabrit (AtomS3 hoidik, töökoht, kalibreerimiskast). |

Napa lähte-Ø22,25 mm on [Lab 2 eraldi napa nihikumõõt](../../lab2/docs/measurements.md#eraldi-kummist-iminapp--measured). Ümbrisele lisasin 2 mm radiaalvaru. Kõrguse 72 mm alus on avaldatud 52 mm vahe võtu- ja transporditasandi vahel, v3 istumiskõrgus ja 13,8 mm kummiosa. Klaasi 0,15 mm külgvaru ja puhas vertikaalne liikumine on esialgsed. Mõõda kogu tööriista koost, nihked ning tegelik paigaldus- ja tõstetee. Naabrite risttahukad on [Lab 2 paigutuse ja STL-ide](../../lab2/slot-picker/layout.json) ümbrised. Gridfinity piir lähtub [rakise soklite CAD-profiilist](../../../fusion-tutor/shared/knowledge/gridfinity-socket.md). Laua füüsiline ümbrus vajab kinnitamist.

[CadQuery lähtekood](../glass-input-holder/src/build_study_geometry.py) õmbleb originaali STL-i tahkiseks ja kärbib Preserve-kehad otse sellest. Ümarad pinnad järgivad STL-i tahke. STEP-i taasimport Open CASCADE-is andis viis ja üheksa kehtivat tahkist. Iga Obstacle-keha kontrollisime v3 suhtes ruumala kattuvuse tolerantsiga 0,01 mm³. Lubatud pinnakontakt jääb klaasipõranda ja Gridfinity harjade juurde. Kontrolli Fusionis STEP-i paigutust ja liideseid natiivse F3D suhtes, eriti ümarusi ja valitavate pindade piire.

## Uuringu seadistus

| Sisend | Klaasihoidiku v3 seadistus |
| --- | --- |
| Teljestik | Kasuta originaali kohalikku teljestikku millimeetrites. XY-null on 2 × 2 hoidiku keskel. +Z suund on jalgadest pesade poole. Põhiplaadi alumine tasand on mudelis Z = 0 ja pesapõhi Z = 4 mm. Tähista rakise vastavad suunad piloodis. |
| Preserve Geometry | Säilita nelja pesa põrandad, seinte kontaktvööd ja sissejuhtivad servad ning kõigi jalgade kontaktpinnad. Jäta säilitatavale geomeetriale piisav materjalikiht ja piisav ühenduspind uue kehaga. Seo need [liidesemõõtudega](analysis_original.md#klaasihoidiku-lähtegeomeetria-ja-print). |
| Obstacle Geometry | Modelleeri klaaside täisümbrised koos paigalduseks vajaliku vaba ruumiga, iminapa liikumisümbris, ruudustiku soklid, naaberhoidikud ja ligipääs detaili väljatõstmiseks. Kui detailivalik muutub, lisa vastava tööriista süstla vahetustee, voolikud, UV-koonuse vaba ruum ja kaamera vaateväli. |
| Lubatud kuju | Kontrolli uuringu väljundeid originaali paigaldusümbrise suhtes ja kasuta vajaduse korral ümbrist piiravaid keelukehi. Lähtemahu võib teha originaali liideste vahelisest põhjast. |
| Kinnitused ja jõud | Mustandjuhud on −Z surve pesapõhjale ning +X surve kaheosalisele siseseinale. Kanna piloodis kinnitatud koormuse vektorid ja kontaktalad säilitatavale geomeetriale. Seo piirangud ruudustiku kontaktide ja katses kasutatava rakisega. Kasuta igas koormusjuhus mõõdetud jõudu (N) ning seadista **Safety Factor = 2**. Märgi, kuidas varutegurit rakendasid. Sama mõõdetud jõu korrutamine kahega koos Safety Factor 2 seadistusega loeks varu kaks korda. |
| Materjal | Vali PLA. Kontrolli teguri 2 aluseks olevat voolavuspiiri, prindisuunda ja materjalikaardi allikat. Kohaliku 1 N arvutuse elastsusmoodul ning materjali piirangud on [simulatsiooni kirjelduses](simulation.md#originaali-esialgne-1-n-arvutus). |
| Tootmine | Vali **Additive** ja arvesta FDM-i, PLA ning 0,4 mm düüsiga. Suunakandidaadid on +Z, +X ja −Z. Esialgne **Overhang Angle** on 45°. Algse 3MF-i 0,45 mm perimeetriraja järgi on **Minimum Thickness** algkandidaat 0,90 mm (kaks rada). Kinnita suurus mõõdetud koormuse, perimeetrite ja tegeliku rajavaate järgi. |
| Eesmärk Fusionis | **Minimize Mass** on viis saada vähem materjali sisaldavaid kandidaate varuteguriga 2. Lab 4 mõõdik on **lühem prindiaeg sama tugevuse juures**. Vali nõuetele vastavate prinditavate kandidaatide seast viilutaja järgi kiireim. |

[Autodesk · säilitatav geomeetria](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-PRESERVE-GEOM.htm) · [Tootmispiirangud](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-ADDITIVE-REF.htm) · [Eesmärgid ja varutegur](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-OBJECTIVES.htm)

1. Salvesta seadistuse pilt koos liideste, keelualade, jõu noolte, kinnituste ja parameetritega. Kirjuta üles lahendi kuupäev ja saadud kandidaatide arv.
2. Jäta võrdlusse kandidaadid, mis mahuvad lubatud ümbrisesse, säilitavad liidesed ja vastavad uuringu tugevuspiirile. Kontrolli prinditavust, toe ligipääsu, pesade puhtust ja hinnangulist prindiaega. Kui tuge kulub massilt rohkem kui detailile, lükka tulemus tagasi.
3. Vali tingimustele vastav lühima hinnangulise prindiajaga tulemus. Märgi tulemi ID, võrdluse alused ja tagasilükatud kuju põhjused.
4. Ekspordi valitud tulemus Fusioni disainina. Viimistle liited ja tee tulemist prinditav keha. Kontrolli ristlõikeid ja liideseid ning käivita lõplik simulatsioon ja viilutus just sellel kehal. Salvesta lähteuuring, lõppkeha, STL, 3MF ja pildid.

**Täita pärast uuringut.** Kuupäev, uuringu ID, kandidaate kokku, valitud ID, prindiaeg ja tugi, kontrollitud liidesed, puhastamisel tehtud muudatused ning arhiivi ja piltide viited.

## Fusionis avamine ja lõpetamine

1. Ava [v3 F3D](../../lab2/glass-input-holder/src/glass-input-holder.f3d), salvesta Lab 4 töökoopia ja jäta O eraldi komponendina. Valikuline ligipääsukontroll on `Utilities → Add-Ins → Scripts and Add-Ins`. Ava kaks STEP-i, lisa need töökoopiasse ühise nullpunktiga ja kontrolli millimeetreid, pesakeskmeid X/Y = ±21 ja põranda Z = 4 mm. Kui kasutad Data Paneli **Insert into Current Design**, katkesta abikomponentide välislink enne nende muutmist.
2. Hoia v3 keha võrdlusviitena. Ava **Generative Design → Define**. Määra viis rohelist Preserve-keha ja üheksa punast Obstacle-keha vastavate nimekirjade kaudu ning kontrolli üle võimalikud kontaktid. Kui vajad **Starting Shape**-i, tee see originaali töökoopiast pärast pilooti.
3. Pärast pilooti märgi säilitatavatel pindadel mõõdetud rakise piirangud ja jõud. Rakised ja kontaktipinnad peavad piirama jäiga keha liikumise. Sea **Minimize Mass**, **Safety Factor 2** ja **Additive**. Kontrolli eelvaates keelualasid, jõunooli ja väljundsuunda. Salvesta enne lahendamist seadistus ning kontrolli kontol lahendusõigust ja hinda.
4. Pärast lubatud lahendamist vali G, kontrolli liideseid ja tee [O, H ning G võrdlev Static Stress uuring](simulation.md). Ekspordi H koos O-ga ja G eraldi Fusioni arhiivina. [Autodesk · koormusjuhud](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-DESIGN-CONDITIONS.htm) · [Disainide võrdlus](design_comparison.md)
