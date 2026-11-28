# Tööriista nihked flantsi suhtes

Kõik nihked mõõdetakse valmis füüsiliselt tööriistalt ühe ja sama flantsi
referentsi suhtes. Ühik on millimeeter. CAD-i väärtust ei märgita mõõdetud
nihkeks.

Mõõdetakse neli nihet: napp, süstla tipp, UV-laik ja kaamera pildi keskpunkt.
Kaamera pildi keskpunkt tähendab valitud tööpinnal nähtavat keskpunkti, mitte
lihtsalt objektiivi mehaanilist keskpunkti. Märgi sihttasapind, töökaugus ja
J4/R asend; UV-laigu puhul ka valgustatud tasapind. Lab 2 vana napa
kalibreerimine R = 33° ei anna automaatselt uue tööriista nihkeid.

## CAD-kandidaadi v1 esialgsed nihked

Nullpunkt on Doboti flantsi alumise pinna keskkoht. +Z on mootori
suunas ja X/Y pärinevad flantsi CAD-koordinaadistikust.

| Arvutuslik punkt | X (mm) | Y (mm) | Z (mm) | Eeldus |
|---|---:|---:|---:|---|
| Iminapa tipu keskpunkt | 0,00 | 0,00 | −69,20 | Lab 2 kaksiku pikkus koos vaheplaadiga. |
| Süstla otsiku tipp | 51,00 | 24,00 | −53,00 | 15.11 pikkusest ja kandidaadi paigutusest. |
| UV-laigu telg | −55,00 | 0,00 | −82,00 | Otseste kiirte ümbriku telg kõvendustasapinnal. |
| Kaamera oletatav pildi keskpunkt | 36,85 | −7,12 | −82,00 | Objektiivi esipinna projektsioon oletatava ristsuunalise optilise teljega. Kehtib korpuse ja flantsi telgede joondusel. |

Napp, otsik ja UV-moodul pöörduvad flantsiga. XIAO jääb J4 korpusele ja
järgib J1. Kaksiku maailmakoordinaatides tuleb seetõttu kaamerat pöörata
J1 järgi ning ülejäänud nihkeid flantsi R järgi. Tegelik kaadri keskpunkt
ja kõik neli korduspaigalduse nihet on mõõtmata. [CAD-aruanne](../tool/geometry-v1.json).

## Koordinaatide kokkulepe ja ühine referents

- Flantsi nullpunkt: TODO — waiting for physical measurement
- +X suund: TODO — waiting for physical measurement
- +Y suund: TODO — waiting for physical measurement
- +Z suund: TODO — waiting for physical measurement
- Mõõtmismeetod ja kasutatud vahendid: TODO — waiting for physical test
- Tööriista versioon: TODO — waiting for physical test
- Mõõtmise kuupäev: TODO — waiting for physical test
- J4/R asend (°): TODO — waiting for physical measurement
- Sihttasapind, töökaugus (mm) ja kasutatud kaadrifail: TODO — waiting for physical test

## Nihked

| Referentspunkt | X (mm) | Y (mm) | Z (mm) | Mõõtmismeetod | Kuupäev | Tööriista versioon | Määramatus / kordustäpsus (mm) |
|---|---:|---:|---:|---|---|---|---|
| Iminapa tipu keskpunkt | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test |
| Süstla otsiku tipp | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test |
| UV-laigu keskpunkt | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test |
| Kaamera pildi keskpunkt | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test |

## Pärast tööriista eemaldamist ja tagasipanekut

| Referentspunkt | X (mm) | Y (mm) | Z (mm) | Erinevus enne/pärast (mm) | Märkus |
|---|---:|---:|---:|---:|---|
| Iminapa tipu keskpunkt | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical test | |
| Süstla otsiku tipp | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical measurement | TODO — waiting for physical test | |
| UV-laigu keskpunkt | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | |
| Kaamera pildi keskpunkt | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | TODO — waiting for physical test | |
