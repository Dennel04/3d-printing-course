# Võrreldav Fusioni simulatsioon

**TODO.** Kõigi kolme Static Stress uuringu tulemused ja printimiseelsed ennustused ootavad mõõdetud koormust, pilootkatset ja lõplikke mudeleid.

## Originaali esialgne 1 N arvutus

29.11.2026 tegin [avaldatud v3 STL-i](../../lab2/glass-input-holder/stl/glass-input-holder.stl) peal lokaalse lineaarse elastse FEA. **1 N on normaliseeriv jõud iga juhu kohta. Töökoormuse väärtus, lubatud jõud ja Fusioni uuringu tulemused on TODO.** Säilitasin v3 STL-i välispinna. TetGen 1.6.0 lõi algvõrgu. scikit-fem 12.0.2 tihendas võrku ja lahendas isotroopse mudeli esimese järgu tetraeedritega.

| Sisend | Kohalik katsearvutus |
| --- | --- |
| Teljestik | XY-null on hoidiku keskel, +Z jalgadest pesade poole. Põhiplaadi alumine pind Z = 0, pesapõhi Z = 4, jalgade tallad Z = −4,75 mm. Koormatud pesa keskpunkt on (+21, +21) mm. |
| Prusament PLA | Lineaarne isotroopne täiskeha. E = **2,30 GPa**, tootja horisontaalselt prinditud ISO 527-1 proovikeha; tihedus **1,24 g/cm³**. Poissoni tegur **0,35** on eeldus. Tootja 100% täitega proovikeha ja kohaliku mudeli jäikus ei kirjelda eraldi v3 15% täidet, perimeetreid ega kihisidemeid. Andmelehe horisontaalse proovikeha voolavuspiir on 51 ± 3 MPa. Kohalik arvutus kasutab ainult elastsust. Raskusjõud jäeti välja. [Prusament PLA andmeleht](https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf) |
| Z · paigaldus | 1 N suunas −Z ühtlaselt 10 × 10 mm ruudule (X ja Y 16…26 mm, Z = 4 mm). |
| X · külgkontakt | 1 N suunas +X kokku kahele X = 36,3 mm seinapinnale. Y 6,5…14,5 ja 27,5…35,5 mm ning Z 4,25…5,25 mm. Pindala kokku 16 mm². |
| A · jäik rakis | Keela X/Y/Z nihe neljal tasasel tallal. See kirjeldab jäiga kinnitusega võrdlusjuhtu. |
| B · Gridfinity harjade ja külgede tugi | Keela Z nihe valitud sisemistel istupindadel (78,42 mm² Z = 0 juures). Keela X või Y nihe vastavas suunas nelja jala vastavatel vertikaalsetel külgtasanditel (Z −3,95…−2,15 mm). Külgsuunad on kahepoolselt piiratud. Paremaks kontaktimudeliks mõõda piloodis mäng, tegelikud kandepinnad ja võimalik lahtitulek. |
| Võrk | Mõlemad võrgud säilitavad STL-i piiri ja 59 448,12 mm³ ruumala. Algmudelist viisin adaptiivse tihendamisega jämeda võrgu elemendi mahu kuni 4,0 mm³ ja serva kuni 8,0 mm. Tihedas võrgus olid piirid 1,5 mm³ ja 5,0 mm. Need piirid kuuluvad esialgsele kohalikule FEA-le. Võrdlusuuringu Fusioni võrgusammu algkandidaat on 0,50 mm. |

![Originaali von Misesi pinge ja nihke suurus kahe kinnituse ning kahe 1 N koormusjuhu korral](original-static-1n.png)

[Arvutuse ja kaardi lähtekood](../glass-input-holder/src/preliminary_static.py) · [scikit-fem · lineaarse elastsuse näide](https://github.com/kinnala/scikit-fem/blob/master/docs/examples/ex11.py) · [TetGen 1.6.0](https://github.com/TetGen/TetGen/releases/tag/v1.6.0)

Jämedam võrk sisaldas 71 203 ja tihedam 151 055 tetraeedrit. Tabeli P99 on ruumalaga kaalutud von Misesi pinge 99. protsentiil kogu tahkise kohta. Joonisel on tihedama võrgu pinnale ulatuvate elementide pinge ja pinnasõlmede nihke suurus.

| Kinnitus ja 1 N suund | Suurim nihe, jäme → tihe (µm) | Pinge P99, jäme → tihe (kPa) |
| --- | ---: | ---: |
| A · −Z | 0,0226 → 0,0236 | 3,63 → 3,97 |
| A · +X | 0,0647 → 0,0700 | 4,52 → 4,92 |
| B · −Z | 0,2302 → 0,2820 | 6,63 → 7,02 |
| B · +X | 0,1037 → 0,1323 | 4,16 → 4,85 |

−Z koormusega oli nihe B korral ligikaudu 12 korda suurem kui A korral. B mudelis kandus pinge sisemistele harjadele, jalgade juurtele ja nendevahelisele plaadile. +X puhul oli koormatud pesa pinge P95 tihedal võrgul A ja B korral ligikaudu 11 kPa. Kaitse selle seina ning plaadi ühendust. Koormatud pesast kaugemad välisserva piirkonnad olid vaadeldud juhtudel väiksema pingega. Jalgade vaheline plaat oli B korral koormatud, seega jäta harjade ja pesade vahelised jõuteed alles, kuni tegelik kontakt on mõõdetud. [H kontseptsioon](design_comparison.md#h-kontseptsioon)

Võrgu tihendamisel muutus suurim nihe juhtumiti 4–28% ja P99 6–17%. Üksikute elementide pingetipud kasvasid kuni ligikaudu 2,3 korda. Tulemused sobivad koormusteede esialgseks võrdluseks. Purunemiskoht, purunemisjõud ja lubatud kergendus jäävad TODO. Enne töömudeli prognoosi kontrolli kontakti, rakise elastsust, võimalikku ülespoole tõmmet, prinditud PLA omadusi ja võrgu koonduvust.

Kordamiseks käivita repo juurest `python 3d-print/lab4/glass-input-holder/src/preliminary_static.py --tetgen /tee/tetgen`. Kasutatud teegid olid scikit-fem 12.0.2, SciPy 1.18.1, trimesh 5.2.2, Shapely 2.2.0 ja Matplotlib. Skript kontrollib esmalt varda analüütilist tõmbelahendit ja seejärel igas juhus võrgu ruumala, jõu ja momendi tasakaalu ning deformatsioonienergia ja välise töö seost. Prinditud detaili materjali, füüsilise kontakti ja Fusioni tulemuste võrdlus tehakse pärast pilooti.

### Static Stress avamine Fusionis

1. Ava [originaal F3D](../../lab2/glass-input-holder/src/glass-input-holder.f3d) ja salvesta töökoopia. Vali **Simulation → New Study → Static Stress**. Kontrolli millimeetreid, telgi ning seda, et mudel on sama originaal v3.
2. Määra PLA materjalikaart. Harjutusjuhul vali tabeli A või B piirangud ja Z või X jõusuund. Lõika koormuspinnad vajadusel uuringukoopial käsuga **Split Face**. Vali **Structural Loads → Force** ja jaota X puhul 1 N kahe võrdse pinna vahel. Piloodi järel asenda harjutuse jõud, pind ja piirangud mõõdetud töökoormuse ning rakise andmetega.
3. Kinnita pärast pilooti ühine võrk ja kontaktid O, H ja G jaoks. Salvesta mõõdetud koormusega pinge, nihe, ohutustegur ja prognoos enne printi. Kontrolli kasutajakontol arvutuse ligipääsu ja hinda enne käivitamist. [Autodesk · uuringu loomine](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/GUID-F0FB2995-A50E-46D3-A500-72B46EBA7741.htm) · [Kinnitused](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/SIM-STRUCTURAL-CONSTRAINTS-CONCEPT.htm)

## Ühine seadistus

1. Too [piloodist](test-procedure.md#2-koormus-ja-originaali-piloot) mõõdetud töökoormus ja katses kasutatav jõusuund, pind, rakis ning tabamuspunkt. Kui töökoormuse ja võrdluskatse suund või kontakt erineb, tee kummalegi oma koormusjuht ja korda mõlemat kõigil kolmel mudelil.
2. Loo Fusionis kolm **Static Stress** uuringut. Kasuta sama materjalikaarti, koormuse väärtust ja suunda, kinnituste ja kontaktide tüüpi, samaväärseid pindu ning sama võrgusilma suurust millimeetrites. Märgi, millised ruudustiku pinnad takistavad liikumist ja kus kontakt võib lahti tulla. Kui võrgutundlikkuse kontroll nõuab tihedamat võrku, rakenda sama muudatus kõigis kolmes uuringus. [Autodesk · generatiivse tulemuse staatiline kontroll](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/GUID-D0947E92-01B7-47BC-ADD8-CB3745200228.htm)
3. Salvesta deformatsioon, pinge, ohutustegur ning eeldatav rikke koht. Kasuta kõrvutavatel piltidel võrdset vaadet ja skaalat. Lisa iga pildi juurde uuringu arhiivi viide. Lõpliku, puhastatud G-keha puhul kontrolli koormuse ja kinnituste ülekandumist.
4. Lineaarses piirkonnas võib hinnata piiri valemiga `F_piir = F_ref × (σ_piir / σ_ref)`, kus pinged käivad sama rikkemehhanismi kohta ja `F_ref` on vastava katse referentsjõud. Dokumenteeri, kas skaleerid materjali tugevuse või mõõdetava deformatsioonipiirini. Kui kontakt avaneb, plast deformeerub mittelineaarselt või tulemust juhib kinnituse pingesingulaarsus, lisa tundlikkuse hinnang ja ennustuse piirang. Suure läbipainde puhul ära esita lineaarset ekstrapolatsiooni täpse murdejõuna.

Ühise absoluutse võrgusilma algkandidaat on **0,50 mm**, mis annab 1,5 mm kõrguse pesaääre kohta ligikaudu kolm elementi. Kinnita suurus võrgu peenendamisega pärast lõppgeomeetria valmimist ja salvesta sama lõplik samm O, H ja G jaoks. Piloodis mõõda pesapõhja koormus mööda Z-telge ning vajadusel servakontakti X/Y komponendid. Salvesta tegelik märk, kontaktala ja jõu rakenduspunkt. Mudelis jaga jõud vastavale pinnale ning sea tugi ainult rakise tegelikele reaktsioonipindadele. Static Stress võrdlus kasutab mõõdetud jõudu. Generatiivse uuringu varutegur 2 rakenda ühe korra eesmärgi seadistuses.

## FDM ja Lab 1

[Lab 1 paindekatses](../../lab1/README.md#osad) taastus 1,2 / 1,5 / 2,0 mm PLA vastavalt 50 / 40 / 20 mm kõrvalekaldest. Püsiv deformatsioon algas vastavalt 60 / 50 / 25 mm juures. 2,0 mm proov murdus umbes 330° juures kitsas kesktsoonis. 29.11 kontrollitud failides ja Lab 1 ajaloos ei leitud mõõdetud jõude piki kihti ja kihtide vahel, roboti tõmbejõu mõõtmise meetodit ega lubatud jõupiiri. Läbipaindest ja nurgast jõusuhet ei arvutata.

**Küsimus meeskonnale või õppejõule.** Kas Lab 1-l on eraldi jõuprotokoll, milles on rakis, andur, lubatud tõmbejõud ning võrreldavad murdejõud mõlemas kihisuunas? Kui algandmeid ei ole, leppige enne pilooti kokku, kuidas puuduvat jõupiiri ja kihimõju käsitleda.

Märgi iga asendi kihi normaal ning ohtliku tsooni peamise tõmbepinge suund. Kõige nõrgem võib olla ühendus, mida tõmme avab risti kihtide tasapinnaga. Kontrolli seda ka siis, kui välisjõud on surve ja põhjustab detailis paindetõmmet. Kasuta mõõdetud suhet `F_kihtide_vahel / F_piki_kihti` piirjõu korrigeerimiseks ainult võrreldavates tingimustes ja selgita kihtide suunast sõltuvat rakendust. Ilma sobiva arvulise aluseta esita isotroopne hinnang koos põhjendatud määramatusega ja kvalitatiivne kihirisk. FDM perimeetrid, täidis ja ühendused mõjutavad ka lõpptulemust.

## Ennustus enne printi

Täida pärast [kolme orientatsiooni viilutamist iga mudeli jaoks](../notebooks/README.md), enne esimese võrdluseksemplari printi. Märgi uuringute ühine koormus, kinnitused, võrgusilm, materjalikaardi allikas ja versioon. Salvesta kuupäev koos ennustusega. Sisesta N veergu üks arv, kui põhjendatud punktprognoos on olemas. Kirjuta vahemik ja kihimõju alus viimasesse veergu. [Notebook](../notebooks/analysis.ipynb) loeb N veergu.

| Versioon | Kuupäev ja uuring | Prindisuund | Ennustatud rikkekoht ja -viis | Piirjõu hinnang (N) | Määramatus ja kihimõju alus |
| --- | --- | --- | --- | --- | --- |
| O | | | | | |
| H | | | | | |
| G | | | | | |

Pärast katset lisa [võrdlusse](design_comparison.md#tulemused) tegelik jõud või katsega tõendatud alampiir ja nähtud rikkekoht. Uuri prognoosivea puhul esmalt kihisuunda, rakise elastsust, koormuseasendit ning pingetipu asukohta.
