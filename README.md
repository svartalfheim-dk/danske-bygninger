# Bygningsatlas · Ti danske bygninger

Åbn galleriet, vælg en by under **Kort**, eller følg arkitekturen gennem knap ni århundreder under **Tidslinje**. Tryk på **Skil ad** på et bygningskort og derefter på **Åbn i 3D**. Modellen åbner i den valgte tilstand. I en by med flere bygninger viser kortet en fælles markør med antallet.

**Prøv en arkitekturopgave.** Vælg Rundetaarn og tryk på **Se snit**. Drej modellen, indtil du ser Sneglegangen ovenfra. Hvorfor er det hårdere at gå tæt på kernen end langs vinduerne? Find *Hvilken vej op er lettest?* under **Fortællinger**. Her er der en forklaring, en quiz og et link til rampen i 3D.

**Udforsk modellen.** Træk med fingeren eller musen for at dreje. Knib med to fingre, rul eller brug plus og minus for at zoome. Klik på en del, og vælg **Se delen alene** for at se den fra alle sider. Under **Udforsk** finder du delene og en rundvisning. De otte nye bygninger har **Udsyn** med udvalgte ståsteder og **Se snit**, der fjerner udvalgte dele. Nogle ståsteder viser et åbnet snit. Rummene er fortolkninger med faste kamerapositioner.

**Historie og kilder** samler en tidslinje, opslag, links og en sammenligning af model og kort for hver bygning. Søg efter *Riddersalen*, *klokkespil* eller *brønden* med forstørrelsesglasset eller tasten `/`. De 110 opslag beskriver dele og rum. De 24 fortællinger har hver sin quiz.

![De ti bygninger i Bygningsatlas](SolidCraft/Samlet.png)

## Projektfiler

- [De ti hovedmodeller i SolidCraft](SolidCraft/model) og [modellerne skilt ad](SolidCraft/Adskilt.png)
- [Mål, modelafgrænsninger og kilder](SolidCraft/Modeller.md)
- [Genopbygning og tilføjelse af nye bygninger](SolidCraft/Genopbygning.md)
- [Hjemmeside](dist), [værktøjer](tools) og [prøver](tests)

## Åbn og del

Kør `node tools/standalone.mjs Bygningsatlas.html` fra projektets rodmappe for at samle en offlineudgave. Den genererede fil kan åbnes direkte i en moderne browser. Den indeholder modeller, billeder og skrifter. Kildelinks kræver internet, og interaktiv 3D kræver WebGL. Historier, opslag, quizzer og kort kan bruges uden 3D.

Til webbrug skal indholdet af `dist/` ligge samlet på en statisk webserver. Modellerne hentes først, når de åbnes. Websiden kræver ingen database. Kør fra projektmappen for at se den lokalt.

```sh
python3 -m http.server 48136 --bind 127.0.0.1 --directory dist
```

Åbn [forsiden](http://127.0.0.1:48136/). Føj et af disse fragmenter til adressen for at gå direkte til et sted.

| Fragment | Visning |
|---|---|
| `#kort` | Danmarkskort |
| `#tidslinje` | Alle ti med en forklaring på deres årstal |
| `#fortaelling/den-korte-vej` | Quiz om Sneglegangen |
| `#model/rundetaarn/loeft` | Rundetaarn i snit |
| `#model/egeskov/midte/inde` | Snit ved brønden i Egeskov |
| `#model/grundtvig/skib/inde` | Fra midtergangen i Grundtvigs Kirke |
| `#model/legohouse/dele` | LEGO House trukket fra hinanden |
| `#bygning/aarhus-raadhus` | Rådhusets historie, modelgrundlag og kilder |
| `#fortaelling/tre-kroner` | Historien om spiret |
| `#model/christiansborg/dele` | Slottet skilt ad |
| `#model/christiansborg/taarn` | Tårnet på Christiansborg |
| `#model/aarhus-raadhus/raad/inde` | Indenfor i Byrådssalen |

## Når der kommer en ny bygning

1. **Find kilderne.** Sammenhold daterede grundplaner, opstalter og snit med nyere fotos, offentlige kort og højder. Tjek om tegningerne viser et forslag, den opførte bygning eller en senere ændring. Gem links til kilderne ved de udsagn og dele, som de dokumenterer. Beskriv forskellen på byggeår, indvielse og færdiggørelse, når kilderne angiver forskellige år.
2. **Tegn og kontrollér i SolidCraft.** Brug SolidCraft via CLI eller MCP til geometri, inspektion og eksport. Navngiv de dele der kan vælges. Sammenlign omrids med det valgte datagrundlag, og kontrollér højder og facader særskilt. Et overlap i plan siger kun noget om de sammenlignede flader. Dokumentér skøn og forenklinger. Gem sammenligningen i `dist/assets/plan-<id>.png`.
3. **Tilslut visningen.** Hver bygning skal have et stabilt id med små engelske bogstaver, tal og bindestreger. Læg visningen i `dist/models/<id>.html` og delene i `dist/register.js`. For husene fra Grundtvigs Kirke til Rubjerg Knude Fyr følger kildefiler og fremgangsmåde med i mappen `SolidCraft/`. De to første visninger har en anden importvej, som er beskrevet nedenfor.
4. **Skriv en post i `dist/bygninger.js`.** Brug Aarhus som eksempel. Medtag adresse, koordinater, arkitekt, stil, `year` og `yearNote`, historisk introduktion, tidslinje, kilder, modelafgrænsning og fortællinger. Hver fortælling har et unikt id, et billede, en del i modellen og en quiz. Det første svar har indeks 0. Brug kun `inside:true` for rum med ståsteder. Teksterne er redaktionelt indhold og skal være betroet. Galleri, tidslinje, kort, søgning og lister læser de samme data. Nye poster kommer til sidst i galleriet, hvis de ikke står i `sequence` i `dist/atlas.js`. Ved automatisk import af de otte nyeste modeller gendannes teksten mellem de to kommentarer i `dist/bygninger.js`. Ret i så fald i `src/historier.py` i mappen `SolidCraft/`.
5. **Gem billeder fra viseren.** De to kortbilleder hedder `<id>.webp` og `dele-<id>.webp`. Fortællingerne bruger `<cover>.webp`. Gennemse udsnittene før de lægges i `dist/assets/`. Kontrollér også adskilt tilstand, læsbarhed på mobil, kildelinks og browserens tilbageknap.

### Genbrug den nuværende webviser

Importværktøjet er skrevet til samme format som de to første bygningspakker. Det kræver bygningens selvstændige HTML-fil og den tilhørende mappe `site/` med bl.a. `guide.js`, `parts.json`, `view.js` og installerede npm-afhængigheder. Det henter både modellen og opslagsdataene. Det erstatter posten med samme id i `dist/register.js` og filen i `dist/models/`. Kilderne til de to første modeller ligger i `SolidCraft/oprindelige/`. Genopbyg webviseren for rådhuset fra den medfølgende SolidCraft-eksport, og indlæs den i samlingen med følgende kommandoer fra projektets rodmappe.

```sh
(cd SolidCraft/oprindelige/Aarhus/site && npm ci && node bundle.mjs)
node tools/import-model.mjs aarhus-raadhus SolidCraft/oprindelige/Aarhus/AarhusRaadhus.html
python3 tools/billeder.py http://127.0.0.1:48136/ aarhus-raadhus udsnit
```

For Christiansborg er mappen `SolidCraft/oprindelige/Christiansborg`, id'et er `christiansborg`, og filen hedder `Christiansborg.html`. Skal geometrien ændres, ligger CAD-koden i bygningens egen `cad/`-mappe. Fra bygningens mappe køres `bash cad/genskab.sh` for Christiansborg eller `bash cad/saml.sh` efterfulgt af `(cd site && npm ci && node pack.mjs && node bundle.mjs)` for Aarhus Rådhus. Kopiér den opdaterede hovedfil fra den lokale `model/` til den tilsvarende fil under `SolidCraft/model/`.

Kør billedværktøjet med den lokale server i gang. Det skriver webviserens gengivelser til mappen `udsnit/`. Ved andre formater skal webviseren tilpasses de samme beskeder og valg som i `tools/import-model.mjs`.

### Steder og ophav

Placeringerne er fundet med `danske-data` via [GeoDanmark Vektor](https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/) og [Danmarks Adresseregister](https://datafordeler.dk/dataoversigt/danmarks-adresseregister-dar/dar-graphql/). Angiv `xy` som øst og nord i meter i ETRS89 / UTM zone 32N, EPSG 25832. Markøren tager sin position fra den første bygning i hver by. Fyrets placering er bestemt ud fra tårnets omrids. Illustrationens 1100 × 920 enheder svarer til `x = (øst - 385000) × 0,002` og `y = (6470000 - nord) × 0,002`.

Kystlinjen er forenklet fra [Natural Earth, Admin 0, 1:10 mio.](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/). Kilder til opmåling og arkitektur findes under de enkelte bygninger. Billederne af bygningerne er gengivelser af de ti SolidCraft-modeller. Skrifternes licenser ligger i `dist/fonts/`.

## Prøver og udgave til offlinebrug

Node.js bruges til indholdskontrollen og til at samle HTML-filen. Browserprøver og billedværktøj bruger Python med Playwright og Chromium. Miljøvariablen `CHROMIUM` kan pege på en lokal browser. Lad den lokale server køre under browserprøverne.

```sh
node tests/catalog.mjs
node tools/standalone.mjs Bygningsatlas.html
python3 tests/browser.py http://127.0.0.1:48136/ kontroller Bygningsatlas.html
python3 tests/samling.py http://127.0.0.1:48136/ kontroller Bygningsatlas.html
```

Indholdskontrollen gennemgår nøgler, kildereferencer, koordinatinterval, billedfiler og forbindelser til modellerne. Den vurderer ikke kildernes indhold. Den første browserprøve dækker navigationen, de to oprindelige bygninger og siden uden WebGL. Den anden åbner alle ti i galleriet og fra den lokale fil, tjekker quizzerne og afprøver blandt andet ståsteder og rundvisninger i de otte nyeste modeller. Ved udvidelser bør nye byer og antal på kortet kontrolleres i `tests/samling.py`.
