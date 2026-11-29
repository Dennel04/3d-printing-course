# Võrreldav Fusioni simulatsioon

**TODO.** Kõigi kolme Static Stress uuringu tulemused ja printimiseelsed ennustused ootavad mõõdetud koormust, pilootkatset ja lõplikke mudeleid.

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
