# Fusion Generative Design

**TODO enne detaili valiku kinnitamist.** Kontrolli hariduslitsentsi, Generative Designi tööruumi ja uuringu lahendamise ligipääsu. Seadista uuring pärast [originaali mõõtmist ja pilooti](test-procedure.md#2-koormus-ja-originaali-piloot). Salvesta kasutatud Fusioni versioon, uuringu ID ja arhiiv.

29.11.2026 kontrollisime kohalikku keskkonda. Fusioni rakendust ei leitud. [Lab 3 Fusioni skript](../../lab3/tool/fusion/Lab3Tool/Lab3Tool.py) on olemas ja vajab Fusioni `adsk` käituskeskkonda. See impordib Lab 3 koostu. Lab 4 jaoks piisab olemasoleva F3D avamisest ja tööruumide käsitsi kontrollist. [Autodeski Scripts and Add-Ins juhend](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MANAGE-SCRIPTS-ADD-INS.htm)

| Sisend | Klaasihoidiku v3 seadistus |
| --- | --- |
| Teljestik | Kasuta originaali kohalikku teljestikku millimeetrites. XY-null on 2 × 2 hoidiku keskel. +Z suund on jalgadest pesade poole. Põhiplaadi alumine tasand on mudelis Z = 0 ja pesapõhi Z = 4 mm. Tähista rakise vastavad suunad piloodis. |
| Preserve Geometry | Säilita nelja pesa põrandad, seinte kontaktvööd ja sissejuhtivad servad ning kõigi jalgade kontaktpinnad. Jäta säilitatavale geomeetriale piisav materjalikiht ja piisav ühenduspind uue kehaga. Seo need [liidesemõõtudega](analysis_original.md#klaasihoidiku-lähtegeomeetria-ja-print). |
| Obstacle Geometry | Modelleeri klaaside täisümbrised koos paigalduseks vajaliku vaba ruumiga, iminapa liikumisümbris, ruudustiku soklid, naaberhoidikud ja ligipääs detaili väljatõstmiseks. Kui detailivalik muutub, lisa vastava tööriista süstla vahetustee, voolikud, UV-koonuse vaba ruum ja kaamera vaateväli. |
| Lubatud kuju | Kontrolli uuringu väljundeid originaali paigaldusümbrise suhtes ja kasuta vajaduse korral ümbrist piiravaid keelukehi. Lähtemahu võib teha originaali liideste vahelisest põhjast. |
| Kinnitused ja jõud | Kanna tegeliku koormuse vektorid ja kontaktalad säilitatavale geomeetriale. Seo piirangud ruudustiku kontaktide ja katses kasutatava rakisega. Kasuta igas koormusjuhus mõõdetud jõudu (N) ning seadista **Safety Factor = 2**. Märgi, kuidas varutegurit rakendasid. Sama mõõdetud jõu korrutamine kahega koos Safety Factor 2 seadistusega loeks varu kaks korda. |
| Materjal | Kasuta prindiga kooskõlas PLA omadusi. Kui Fusion pakub ainult sobivat lähendit, salvesta materjalikaart ja selle allikas ning kontrolli lõpptulemust ühises [simulatsioonis](simulation.md). |
| Tootmine | Vali **Additive**. Määra prindisuunad samas mudeli teljestikus kui viilutustabelis. Kasuta 45° esialgse üleulatuva nurga kandidaadina ja kontrolli seda tegeliku profiiliga. Vali väikseim paksus tegeliku ekstrusioonilaiuse, vajaliku perimeetrite arvu ja mõõdetud koormuse järgi. Algse 3MF-i perimeetrirada on 0,45 mm, kahe raja nimilaius on 0,90 mm. Kinnita valitud paksusega seinad PrusaSliceri rajavaates. |
| Eesmärk Fusionis | **Minimize Mass** on viis saada vähem materjali sisaldavaid kandidaate varuteguriga 2. Lab 4 mõõdik on **lühem prindiaeg sama tugevuse juures**. Vali nõuetele vastavate prinditavate kandidaatide seast viilutaja järgi kiireim. |

[Autodesk · säilitatav geomeetria](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-PRESERVE-GEOM.htm) · [Tootmispiirangud](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-ADDITIVE-REF.htm) · [Eesmärgid ja varutegur](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-OBJECTIVES.htm)

1. Salvesta seadistuse pilt koos liideste, keelualade, jõu noolte, kinnituste ja parameetritega. Kirjuta üles lahendi kuupäev ja saadud kandidaatide arv.
2. Jäta võrdlusse kandidaadid, mis mahuvad lubatud ümbrisesse, säilitavad liidesed ja vastavad uuringu tugevuspiirile. Kontrolli prinditavust, toe ligipääsu, pesade puhtust ja hinnangulist prindiaega. Kui tuge kulub massilt rohkem kui detailile, lükka tulemus tagasi.
3. Vali tingimustele vastav lühima hinnangulise prindiajaga tulemus. Märgi tulemi ID, võrdluse alused ja tagasilükatud kuju põhjused.
4. Ekspordi valitud tulemus Fusioni disainina. Viimistle liited ja tee tulemist prinditav keha. Kontrolli ristlõikeid ja liideseid ning käivita lõplik simulatsioon ja viilutus just sellel kehal. Salvesta lähteuuring, lõppkeha, STL, 3MF ja pildid.

**Täita pärast uuringut.** Kuupäev, uuringu ID, kandidaate kokku, valitud ID, prindiaeg ja tugi, kontrollitud liidesed, puhastamisel tehtud muudatused ning arhiivi ja piltide viited.

**Fusionis käsitsi.** Enne pilooti ava oma kontoga F3D ja kontrolli Simulationi, Generative Designi ning vajadusel `Utilities → Scripts and Add-Ins` akna saadavust. Pärast pilooti lukusta liidesed töökoopias, loo H ja G ning rakenda mõõdetud koormus ja ühine Static Stress seadistus. Kontrolli lahendamise õigust ja maksumust enne pilvelahenduse käivitamist. Ekspordi originaal koos H-ga ja G Fusioni arhiivina ning valitud tahkised STL-ina. [Disainide võrdlus](design_comparison.md) · [Ühine simulatsioon](simulation.md)
