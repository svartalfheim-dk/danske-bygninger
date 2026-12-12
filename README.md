# Bygningsatlas

Vælg en bygning i galleriet eller på Danmarkskortet. Tryk på **Skil ad** på kortet for at se et udsnit af modellen i adskilt tilstand. **Åbn i 3D** fortsætter i samme tilstand. Prøv også at søge på *Riddersalen* eller *klokkespil*.

**Historie og kilder** samler en tidslinje, opslag, tegninger, kildehenvisninger og en sammenligning af model og kort. Under **Fortællinger** fører hvert opslag hen til den del, som teksten handler om. Rummene er studier med udvalgte ståsteder. De to modeller har forskellig detaljeringsgrad.

## Åbn og del

Den medfølgende `Bygningsatlas.html` kan åbnes direkte i en moderne browser. Den indeholder modeller, billeder og skrifter. Kildelinks kræver internet, og interaktiv 3D kræver WebGL. Historier, opslag, quizzer og kort kan bruges uden 3D.

Til webbrug skal indholdet af `dist/` ligge samlet på en statisk webserver. Modellerne hentes først, når de åbnes. Websiden kræver ingen database. Kør fra projektmappen for at se den lokalt.

```sh
python3 -m http.server 48136 --bind 127.0.0.1 --directory dist
```

Åbn [forsiden](http://127.0.0.1:48136/). Føj et af disse fragmenter til adressen for at gå direkte til et sted.

| Fragment | Visning |
|---|---|
| `#kort` | Danmarkskort |
| `#bygning/aarhus-raadhus` | Rådhusets historie, modelgrundlag og kilder |
| `#fortaelling/tre-kroner` | Historien om spiret |
| `#model/christiansborg/dele` | Slottet skilt ad |
| `#model/christiansborg/taarn` | Tårnet på Christiansborg |
| `#model/aarhus-raadhus/raad/inde` | Indenfor i Byrådssalen |

## Når der kommer en ny bygning

1. **Find kilderne.** Sammenhold daterede grundplaner, opstalter og snit med nyere fotos, offentlige kort og højder. Tjek om tegningerne viser et forslag, den opførte bygning eller en senere ændring. Gem links til kilderne ved de udsagn og dele, som de dokumenterer. Beskriv forskellen på byggeår, indvielse og færdiggørelse, når kilderne angiver forskellige år.
2. **Tegn og kontrollér i SolidCraft.** Brug SolidCraft via CLI eller MCP til geometri, inspektion og eksport. Navngiv de dele der kan vælges. Sammenlign omrids med det valgte datagrundlag, og kontrollér højder og facader særskilt. Et overlap i plan siger kun noget om de sammenlignede flader. Dokumentér skøn og forenklinger. Gem sammenligningen i `dist/assets/plan-<id>.png`.
3. **Tilslut visningen.** Hver bygning skal have et stabilt id med små engelske bogstaver, tal og bindestreger. Webpakken rummer de færdige visninger. De redigerbare CAD-projekter og den enkelte bygnings oprindelige webviser hører til i de separate bygningspakker.
4. **Skriv en post i `dist/bygninger.js`.** Brug Aarhus som eksempel. Medtag adresse, koordinater, arkitekt, stil, `year` og `yearNote`, historisk introduktion, tidslinje, kilder, modelafgrænsning og fortællinger. Hver fortælling har et unikt id, et billede, en del i modellen og en quiz. Det første svar har indeks 0. Brug kun `inside:true` for rum med ståsteder. Teksterne er redaktionelt indhold og skal være betroet. Galleri, kort, søgning og lister læser de samme data.
5. **Gem billeder fra viseren.** De to kortbilleder hedder `<id>.webp` og `dele-<id>.webp`. Fortællingerne bruger `<cover>.webp`. Gennemse udsnittene før de lægges i `dist/assets/`. Kontrollér også adskilt tilstand, læsbarhed på mobil, kildelinks og browserens tilbageknap.

### Genbrug den nuværende webviser

Importværktøjet er skrevet til samme format som de to første bygningspakker. Det kræver bygningens selvstændige HTML-fil og den tilhørende mappe `site/` med bl.a. `guide.js`, `parts.json`, `view.js` og installerede npm-afhængigheder. Det henter både modellen og opslagsdataene. Det erstatter posten med samme id i `dist/register.js` og filen i `dist/models/`. Her er et eksempel med en udpakket rådhuspakke i nabomappen.

```sh
npm ci --prefix ../Aarhus/site
node tools/import-model.mjs aarhus-raadhus ../Aarhus/AarhusRaadhus.html
python3 tools/billeder.py http://127.0.0.1:48136/ aarhus-raadhus udsnit
```

Kør billedværktøjet med den lokale server i gang. Det skriver webviserens gengivelser til mappen `udsnit/`. Ved andre formater skal webviseren tilpasses de samme beskeder og valg som i `tools/import-model.mjs`.

### Steder og ophav

Adresserne er slået op med `danske-data` i [Danmarks Adresseregister](https://datafordeler.dk/dataoversigt/danmarks-adresseregister-dar/dar-graphql/). Angiv `xy` som øst og nord i meter i ETRS89 / UTM zone 32N, EPSG 25832. Der er én markør pr. by. Illustrationens 1100 × 920 enheder svarer til `x = (øst - 385000) × 0,002` og `y = (6470000 - nord) × 0,002`.

Kystlinjen er forenklet fra [Natural Earth, Admin 0, 1:10 mio.](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/). Kilder til opmåling og arkitektur findes under de enkelte bygninger. Billederne af bygningerne er gengivelser af de to SolidCraft-modeller. Skrifternes licenser ligger i `dist/fonts/`.

## Prøver og udgave til offlinebrug

Node.js bruges til indholdskontrollen og til at samle HTML-filen. Browserprøver og billedværktøj bruger Python med Playwright og Chromium. Miljøvariablen `CHROMIUM` kan pege på en lokal browser. Lad den lokale server køre under browserprøverne.

```sh
node tests/catalog.mjs
node tools/standalone.mjs Bygningsatlas.html
python3 tests/browser.py http://127.0.0.1:48136/ kontroller Bygningsatlas.html
```

Indholdskontrollen gennemgår nøgler, kildereferencer, koordinatinterval, billedfiler og forbindelser til modellerne. Den vurderer ikke kildernes indhold. Browserprøverne afprøver de første to bygninger, både som hjemmeside og lokal HTML-fil. Udvid prøverne med en tur fra kort til model og tilbage, når nye bygninger kommer til.
