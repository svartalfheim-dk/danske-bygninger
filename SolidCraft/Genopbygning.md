# Fra SolidCraft til Bygningsatlas

Åbn en af de ti hovedfiler i `model/` for at arbejde direkte i SolidCraft. Denne vejledning dækker også, hvordan de otte seneste modeller kan dannes fra opskrifter og kobles til webvisningen i `dist/`. Christiansborg og Aarhus Rådhus følger med som færdige SolidCraft-filer. De oprindelige opskrifter til begge bygninger ligger i `oprindelige/`.

## Mappestruktur og krav

Kør kommandoerne fra mappen `SolidCraft/`. Brug en arbejdskopi, da et nyt gennemløb skriver til mapperne med de færdige modeller og webvisninger. Kommandoerne nedenfor bruger Bash. Der er brugt SolidCraft CLI 0.62.0, Python 3, Node.js og npm.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy "shapely>=2" matplotlib playwright
python -m playwright install chromium
npm ci --prefix viser
```

Hver model har en nøgle, som også bruges i filnavne, i søgning og i adresser på hjemmesiden.

```sh
huse="grundtvig aros egeskov dybboel rundetaarn legohouse oesterlars rubjerg"
```

## Ret tekst, kilde eller ståsted

Ret en post i `src/historier.py`. I `src/links.json` er der plads til ubrugte numre, så hver kilde beholder sit nummer. Tilføj nye kilder sidst i listen. Ståsteder angives med navn, x, y, z, drejning og hældning i grader. En afsluttende sandhedsværdi kan vælge en åbnet model. Gemte webdata i `arbejde/<id>/view.bin` kommer fra de komprimerede SolidCraft-eksporter. De gør det muligt at genbygge visningen uden at gentage tegnearbejdet.

```sh
python src/historier.py
(cd viser && node bundle.mjs $huse)
python src/prøve.py $huse
python src/installer.py ../dist $huse
```

## Ændr geometrien

Et eksempel er højden af fyrtårnets lanterne i `src/rubjerg.py`. Modelopskriften bruger en millimeter pr. meter. Den genererer kommandoer og kalder SolidCraft CLI til oprettelse, eksport og genåbning. Viseren bruger materialer og overflader fra eksporten. De navngivne dele styrer både webviserens valg og den gemte eksploderede visning. Kommandoerne for én bygning kan afprøves ved at sætte `huse=rubjerg`.

```sh
set -e
for id in $huse
do
  python "src/$id.py"
  (cd viser && node pack.mjs "$id")
done
python src/efterse.py $huse
python src/adskillelse.py $huse
```

Gentag derefter afsnittet om tekster og ståsteder. I `kontrol/<id>.json` er `maal` ydermål uden pladen og omgivelserne i sokkelkomponenten. I `kontrol/dele-<id>.json` er `maal_med_plade` hele modellen. Planprojektionen bruger delene i `valgte` og fylder indre huller i de sammenlignede ydre omrids. Figuren viser også, hvor grænserne ikke falder sammen. Kontrollér forskellene visuelt, og opdatér afgrænsningen ved større ændringer.

### Genskab kun en CAD-fil

Hvis der kun er brug for CAD-filen, kan kommandofilerne afvikles direkte med SolidCraft CLI. Her er et eksempel i mappen `arbejde/rubjerg/`. Kør sekvensen i samme version af SolidCraft for at bevare komponenternes id'er.

```sh
solidcraft-cli run byg.json --param-check strict --save dele.sc --out cad.obj --chord 0.038 --quiet
solidcraft-cli run rens.json --in dele.sc --save ren.sc --quiet
solidcraft-cli run vis.json --in ren.sc --save samling.sc --quiet
solidcraft-cli eval samling.sc --json-out genaabnet.json --quiet
```

## Føj en ny bygning til

1. Vælg et kort id og lav en opskrift som `src/rubjerg.py`. Brug unikke nøgler, beskrivende navne, passende startvinkler og forskydninger. Sokkel og landskab har deres egen komponent.
2. Udarbejd et lokalt grundlag i samme format som `kortudsnit/`, og vælg relevante omrids i `src/efterse.py`. Sammenhold kort og højder med daterede arkitekturtegninger, snit og fotos. Notér ombygninger og usikre mål.
3. Tilføj kilder, opslag, tidslinje, kamerapositioner og quizzer. Brug den nye nøgle i `huse`. Generér først geometri og kontroller, dernæst visninger og webfiler. Tilføj nøglen til standardlisten i `src/installer.py`, hvis den skal med ved fremtidig kørsel uden argumenter.
4. Kontrollér galleriet, markøren på kortet, den fælles tidslinje og mindst ét opslag i hver gruppe. Kør prøverne i [udviklervejledningen](../UDVIKLING.md#kør-og-test). Lav en ny enkeltfil til offlinebrug fra projektets rodmappe.

```sh
node tests/catalog.mjs
node tools/standalone.mjs Bygningsatlas.html
```
