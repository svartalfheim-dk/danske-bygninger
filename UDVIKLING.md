# Arbejd med Bygningsatlas

[Tilbage til forsiden](README.md) · [SolidCraft og genopbygning](SolidCraft/Genopbygning.md) · [Modeller og kilder](SolidCraft/Modeller.md)

Kommandoerne herunder køres fra projektets rod i Bash. Vejledningen til SolidCraft bruger i stedet mappen `SolidCraft/` som udgangspunkt.

## Find den rigtige fil

| Opgave | Start her |
| --- | --- |
| Ret navigation, søgning, kort og galleri | [atlas.js](dist/atlas.js) og [atlas.css](dist/atlas.css) |
| Redigér fortællinger, quizzer og ståsteder | [historier.py](SolidCraft/src/historier.py) og [links.json](SolidCraft/src/links.json) |
| Redigér tekster om Christiansborg og Aarhus Rådhus | [bygninger.js](dist/bygninger.js) og de to modellers [oprindelige visere](SolidCraft/oprindelige) |
| Ændr en model eller dens opdeling | [Modelopskrifter](SolidCraft/src) og [genopbygning](SolidCraft/Genopbygning.md) |
| Ret visningen af en enkelt del i 3D | [view.js](SolidCraft/viser/view.js) og [scene.js](SolidCraft/viser/scene.js) |
| Undersøg et omrids eller en adskillelse | [Kortudsnit](SolidCraft/kortudsnit) og [kontrolresultater](SolidCraft/kontrol) |

[Installationsscriptet](SolidCraft/src/installer.py) skriver de genererede poster mellem to kommentarer i `dist/bygninger.js`. Det opdaterer også [opslagsregistret](dist/register.js), billeder og visninger. Ret i de tilhørende kildefiler, så ændringerne overlever næste kørsel.

## Tilføj en bygning

1. **Sammenhold kilderne.** Find daterede grundplaner, opstalter, snit og fotos. Skeln mellem konkurrenceforslaget, det opførte hus og senere ombygninger. Knyt kilderne til de udsagn og bygningsdele, de dokumenterer.
2. **Tegn i SolidCraft.** Følg [opskriften til en ny bygning](SolidCraft/Genopbygning.md#føj-en-ny-bygning-til). Vælg et stabilt id med små engelske bogstaver, tal og bindestreger. Navngiv de dele, der kan vælges. Sammenhold omridset med kortet, og kontrollér højder og facader særskilt. Beskriv skøn og forenklinger.
3. **Skriv historien.** Angiv adresse, koordinater, arkitekt eller bygherre, stil og en tidslinje. Brug `yearNote` til at forklare, om `year` angiver en datering, indvielse eller ombygning. Hver fortælling har et unikt id, et billede, en del i modellen og en quiz. Første svar har indeks 0. Brug kun `inside: true`, når der er et ståsted. Gennemgå alle tekster inden import, da viseren indsætter dem som HTML.
4. **Kontrollér billederne.** I `dist/assets/` hedder kortbillederne `<id>.webp` og `dele-<id>.webp`. Fortællingerne bruger `<cover>.webp`, og sammenligningen med kortet hedder `plan-<id>.png`. Tjek de færdige udsnit på både telefon og stor skærm.
5. **Afprøv turen.** Åbn bygningen fra galleriet og kortet, gå gennem rundvisningen, svar på en quiz og brug tilbageknappen. Nye bygninger kommer sidst i galleriet, medmindre de placeres i listen `sequence` i `dist/atlas.js`. Opdatér også optællinger i tests og README.

## Kør og test

Webstedet henter en selvstændig HTML-fil fra [dist/models](dist/models), når man åbner en bygning. Udgiv hele [dist](dist) samlet med undermapperne intakte. Start den lokale server i en terminal.

```sh
python3 -m http.server 48136 --bind 127.0.0.1 --directory dist
```

Lad serveren køre. Brug en anden terminal til indholdskontrol og en offlineudgave. Begge kommandoer bruger Node.js.

```sh
node tests/catalog.mjs
node tools/standalone.mjs Bygningsatlas.html
```

[Indholdskontrollen](tests/catalog.mjs) gennemgår id'er, kildehenvisninger, koordinater, billedfiler og forbindelser til modellerne. Kildernes indhold skal vurderes separat.

### Browserprøver

Brug Python 3 med Playwright og Chromium. Hvis du allerede har en lokal Chromium, kan du sætte miljøvariablen `CHROMIUM` til stien til programmet.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install playwright
python -m playwright install chromium
python tests/browser.py http://127.0.0.1:48136/ kontroller Bygningsatlas.html
python tests/samling.py http://127.0.0.1:48136/ kontroller Bygningsatlas.html
```

[Den første prøve](tests/browser.py) dækker navigation, søgning, de to oprindelige bygninger og visningen uden WebGL. [Den anden](tests/samling.py) åbner alle ti modeller fra serveren og offlinefilen, tjekker quizzerne og afprøver adskillelse, ståsteder og rundvisninger. Begge gemmer skærmbilleder i `kontroller/`.

## Christiansborg og Aarhus Rådhus

De to første modeller har hver sin mappe med CAD-kode og webviser. [Importværktøjet](tools/import-model.mjs) læser bygningens selvstændige HTML-fil og den tilhørende `site/`-mappe. Det erstatter posten i `dist/register.js` og den tilsvarende fil i `dist/models/`.

Genopbyg begge visere fra de medfølgende SolidCraft-eksporter med Node.js og npm.

```sh
(cd SolidCraft/oprindelige/Aarhus/site && npm ci && node bundle.mjs)
node tools/import-model.mjs aarhus-raadhus SolidCraft/oprindelige/Aarhus/AarhusRaadhus.html

(cd SolidCraft/oprindelige/Christiansborg/site && npm ci && node bundle.mjs)
node tools/import-model.mjs christiansborg SolidCraft/oprindelige/Christiansborg/Christiansborg.html
```

Ved ændringer i geometrien køres først den relevante kommando med SolidCraft CLI. Kopiér den nye hovedfil fra bygningens egen `model/`-mappe til den tilsvarende fil i [SolidCraft/model](SolidCraft/model), og gentag importen ovenfor.

```sh
(cd SolidCraft/oprindelige/Christiansborg && bash cad/genskab.sh)
(cd SolidCraft/oprindelige/Aarhus && bash cad/saml.sh && cd site && npm ci && node pack.mjs && node bundle.mjs)
```

[Billedværktøjet](tools/billeder.py) bruger den lokale server og Playwright. Her gemmes rådhusets billeder i en separat mappe, så de kan gennemgås inden kopiering til `dist/assets/`.

```sh
python tools/billeder.py http://127.0.0.1:48136/ aarhus-raadhus udsnit
```

## Koordinater og kort

`xy` angiver øst og nord i meter i ETRS89 / UTM zone 32N, EPSG 25832. Der er én markør pr. by. Første bygning i hver by bestemmer positionen. Rubjerg Knude Fyr er placeret efter tårnets omrids.

Kortet har 1100 × 920 enheder. Beregn positionen med `x = (øst - 385000) × 0,002` og `y = (6470000 - nord) × 0,002`. Markørernes placering og bynavnenes bredde skal kontrolleres ved forskellige skærmstørrelser.

## Kilder og tredjepart

[MIT-licensen](LICENSE.md) gælder projektets egne bidrag. Bevar de medfølgende kildeangivelser og licenstekster, når du genbruger materialet.

- **Bygninger og terræn.** Placeringer er fundet med `danske-data` via [Danmarks Adresseregister](https://datafordeler.dk/dataoversigt/danmarks-adresseregister-dar/dar-graphql/) og [GeoDanmark Vektor](https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/). Kortudsnit og planfigurer er bearbejdninger af data fra Klimadatastyrelsen og GeoDanmark under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Danmarks Højdemodel](https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/) og ortofoto supplerer omridsene. Christiansborg bygger også på [Københavns Kommunes bymodel fra 2013](https://www.opendata.dk/city-of-copenhagen/kobenhavn-3d-bymodel). Se [kilderne for de enkelte bygninger](SolidCraft/Modeller.md).
- **Danmarkskort.** Kystlinjen er forenklet fra [Natural Earth, Admin 0, 1:10 mio.](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/).
- **Skrifter.** [DM Sans](dist/fonts/dm-sans-LICENSE.md) og [Newsreader](dist/fonts/newsreader-LICENSE.md) medfølger under SIL Open Font License 1.1.
- **3D og komprimering.** Webvisningerne indeholder Three.js og fflate. [Byggescriptet](SolidCraft/viser/bundle.mjs) medtager bibliotekernes licenser i de enkelte HTML-filer. [Offlineværktøjet](tools/standalone.mjs) medtager desuden webstedets skrifter og skrifternes licenser.
