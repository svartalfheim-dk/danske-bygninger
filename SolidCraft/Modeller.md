# Bygningsatlas · Modeller og kilder

De ti hovedfiler ligger i `model/`. Åbn en fil i SolidCraft. Brug **Bygningens dele** til de otte nye modeller, **Slottets dele** til Christiansborg og **Rådhusets dele** til Aarhus Rådhus. Hver fil åbner samlet. Riddersalen og Folketingssalen er separate studier med hver sit aftagelige loft i `model/rum/`.

[De ti modeller samlet](Samlet.png) · [De ti modeller adskilt](Adskilt.png)

## Mål og kontrol

Målestokken er 1:1000. En millimeter i modellen svarer til en meter på stedet. Målene her er filernes samlede bredde, dybde og højde inklusive plade, omgivelser og fremspring, målt langs den lokale models akser. Højden inkluderer altså også pladens tykkelse. **Opslag** tæller det, man kan udforske på hjemmesiden. **Legemer** tæller lukkede faste legemer i den samlede hovedfil. For Christiansborg kommer de fire filer til rumstudier oveni.

| Hovedfil | Ydermål i mm | Opslag | Legemer | Sammenfald i plan |
|---|---:|---:|---:|---:|
| [Østerlars Rundkirke](model/oesterlars.sc) | 37,00 × 34,00 × 26,15 | 8 | 394 | [89,6 %](kontrol/plan-oesterlars.png) |
| [Egeskov Slot](model/egeskov.sc) | 59,00 × 63,00 × 35,09 | 9 | 1.740 | [95,7 %](kontrol/plan-egeskov.png) |
| [Rundetaarn](model/rundetaarn.sc) | 23,00 × 21,00 × 45,69 | 7 | 1.455 | [95,7 %](kontrol/plan-rundetaarn.png) |
| [Rubjerg Knude Fyr](model/rubjerg.sc) | 17,00 × 14,00 × 25,62 | 7 | 351 | [94,3 %](kontrol/plan-rubjerg.png) |
| [Christiansborg Slot](model/christiansborg.sc) | 237,00 × 368,67 × 110,06 | 24 | 5.425 | [94,9 %](kontrol/plan-christiansborg.png) |
| [Dybbøl Mølle](model/dybboel.sc) | 48,15 × 25,00 × 25,60 | 8 | 541 | [94,1 %](kontrol/plan-dybboel.png) |
| [Grundtvigs Kirke](model/grundtvig.sc) | 48,00 × 90,00 × 50,00 | 10 | 2.850 | [93,0 %](kontrol/plan-grundtvig.png) |
| [Aarhus Rådhus](model/aarhus-raadhus.sc) | 88,00 × 168,00 × 62,20 | 20 | 8.168 | [99,4 %](kontrol/plan-aarhus-raadhus.png) |
| [ARoS](model/aros.sc) | 78,02 × 66,00 × 41,64 | 8 | 902 | [99,5 %](kontrol/plan-aros.png) |
| [LEGO House](model/legohouse.sc) | 118,00 × 94,00 × 24,27 | 9 | 1.423 | [95,8 %](kontrol/plan-legohouse.png) |

De otte tilføjede modeller rummer tilsammen 9.656 lukkede legemer med positivt volumen. SolidCraft CLI 0.62.0 har genåbnet filerne uden fejl eller advarsler i de registrerede trin. Forskydningerne i de gemte visninger svarer til grundlaget for webviseren. Ved fuld adskillelse blev alle 243 par af omsluttende kasser for de 66 valgbare dele sammenlignet inden for hver bygning. Den mindste målte afstand i slutstillingen er 0,11 mm. Soklen indgår ikke i partesten. Når animationen kører, kan dele passere igennem hinanden.

Sammenfald i plan er fælles areal divideret med arealet af begge flader tilsammen, hvor overlap tæller én gang. Projektionerne viser udvalgte ydre omrids. Kortmaterialet blev også brugt, da modellerne blev tegnet. Tallene er derfor en kontrol mod arbejdsgrundlaget. De kan ikke bruges til at vurdere højder, interiører, materialer eller en bygnings samlede nøjagtighed.

Samlingen er lavet til arkitekturformidling. Flere konstruktionsdele går ind i hinanden i samlet tilstand, og nogle detaljer er meget fine. Der er ikke udført en fysisk print- eller samlingsprøve. Modellerne er uegnede som byggetegninger. Webviseren viser SolidCraft-eksporter med beregnet belysning, materialer og faste ståsteder.

## Undersøg bygningerne

Hvert årstal henviser til den angivne hændelse. Under hver bygning står modellens afgrænsning og de faglige kilder. På hjemmesiden er henvisningerne også knyttet til de relevante opslag og fortællinger.

### Østerlars Rundkirke · Østerlars

**ca. 1150–1200** · Omtrentlig datering

Hvor ville du placere døbefonten i en rund kirke? I Østerlars ligger et lille kapel inde i den søjle, der bærer hvælvet.

Skibet, hvælvet og de syv støttepiller er tolket efter mål, billeder og kort. Korets og apsissens form er tilnærmet. Kalkmalerierne er markeret med farvebånd. Det fritstående klokketårn, store dele af inventaret og kirkegården er udeladt.

Her sammenlignes ydermur, øvre etager, kor, våbenhus og støttepiller. Den største forskel findes ved korets tag og apsis. Sammenfaldet er 89,6 %.

**Ståsteder** · Ved døbefonten · Ved kirkebænkene · Under buen

**Fortællinger** · Et rum inde i en søjle · Hvor gammel er en støttepille?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Dansk Arkitektur Center · Østerlars Rundkirke](<https://dac.dk/magazine/steder/osterlars-rundkirke-392>)
- [Lex · Rotunde, hvælv og bygningshistorie](<https://lex.dk/%C3%98sterlars_Kirke>)
- [Østerlars Kirke · Om kirken og dateringen](<https://www.oesterlarskirke.dk/>)
- [Østerlars Kirke · Kirkens historie](<https://www.oesterlarskirke.dk/om-kirken/default-00793d1c32>)

### Egeskov Slot · Kværndrup

**1554** · Hovedbygningen stod færdig

To tagrygge, to langhuse og en fælles midte. Inde i den tykke mur gemmer sig både en brønd og smalle trapper.

Modellen viser hovedbygningen i vandet med de nyere spir. Den massive dobbeltmur er åbnet for at vise princippet. Brøndens og trappernes placering i muren er fortolket. Broer, farver, tårninteriører og tilslutningen til land er skematiske. Slotspark og driftsbygninger er udeladt.

De to langhuse, midtermuren og tårnene indgår i sammenligningen. Broer og tagudhæng er udeladt. Sammenfaldet er 95,7 %.

**Ståsteder** · Ved vandet · Fra slotspladsen · Snit ved brønden · Snit langs trappen

**Fortællinger** · Hvor gemmer man en brønd på et slot? · Kan man se 1800-tallet på et slot fra 1554?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Trap Danmark · Egeskov](<https://trap.lex.dk/Egeskov_-_Slots-_og_Kulturstyrelsen>)
- [Egeskov · Slottets arkitektur](<https://egeskov.dk/oplevelser/slottet/slottets-arkitektur>)
- [Egeskov · Slotsguide](<https://egeskov.dk/oplevelser/slottet/slotsguide>)
- [Danske Herregårde · Bygning og ombygninger](<https://www.danskeherregaarde.dk/nutid/egeskov>)
- [Egeskov · Ejerrække og åbning af slottet](<https://egeskov.dk/oplevelser/slottet/ejerraekke>)

### Rundetaarn · København

**1642** · Tårnet stod færdigt

To gæster kan gå lige mange omgange og komme lige højt op. Alligevel har den ene gået tre gange så langt.

Tårnet er fritlagt fra Trinitatis Kirke, bibliotek og nabohuse. Sneglegangen er bygget af korte skrå flader med konstant stigning pr. omgang. Trapperne, vinduernes rytme og rebussen er forenklet. Kuppelens farve er en fortolkning af det patinerede kobber før restaureringen.

Ydermur og portal er sammenholdt med tårnets eget omrids. Platformens udhæng er udeladt. Sammenfaldet er 95,7 %.

**Ståsteder** · Den første omgang · Ved kernen · Halvvejs · Ved kanten · Ved flagstangen

**Fortællinger** · Hvilken vej op er lettest? · Hvor gammelt er huset på toppen?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Rundetaarn · Mål og vægt](<https://www.rundetaarn.dk/article/maal-og-vaegt/>)
- [Rundetaarn · Bibliotekssalen, plan og snit i 1:200](<https://www.rundetaarn.dk/wp-content/uploads/2022/01/rt-udstilllingsplan-og-snit-1-200.pdf#page=1>)
- [Lex · Rundetårn, snit og facade](<https://lex.dk/Rundet%C3%A5rn>)
- [Rundetaarn · Observatoriets restaurering](<https://www.rundetaarn.dk/intro/restaurering/>)

### Rubjerg Knude Fyr · Lønstrup

**1900** · Lyset blev tændt

Først skjulte sandet lyset. Så kom havet for tæt på tårnet. De to begivenheder ligger et halvt århundrede fra hinanden.

Fyret er vist efter flytningen med blik for indretningen fra 2016. Trappens løb, de små åbninger, lanternens indre og klitten er fortolket. Projektet om en ny trappe fra 2025 er ikke gengivet. Spidsen går op over taghætten.

Kortet viser tårnkroppen uden fundament, dørtrin og altan. Stedet er sat efter tårnets aktuelle bygningsomrids. Sammenfaldet er 94,3 %.

**Ståsteder** · Ved foden · På reposen · Mod lanternen · Langs rækværket

**Fortællinger** · Hvordan flytter man et fyr? · Da klitten voksede over lyset

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Naturstyrelsen · Planer for trappe og lanterne, 2025](<https://naturstyrelsen.dk/nyheder/2025/marts/danmarksberoemt-fyr-renoveres-med-stoette-fra-realdania>)
- [Naturstyrelsen · Fyr og sandflugt](<https://naturstyrelsen.dk/find-et-naturomraade/naturguider/thy-og-vendsyssel/rubjerg-knude-og-rubjerg-klitplantage/oplevelser>)
- [Realdania · Adgang til tårnet](<https://realdania.dk/projekter/rubjergknude>)
- [Arkitekturbilleder · Fyrtårnet](<https://www.arkitekturbilleder.dk/bygning/rubjerg-knude-fyr>)
- [Naturstyrelsen · Genåbningen i 2019](<https://naturstyrelsen.dk/nyheder/2019/november/nu-bliver-rubjerg-knude-fyr-genaabnet>)

### Christiansborg Slot · København

**1928** · Hovedslottet stod færdigt

Tre generationer af slotte ligger side om side på Slotsholmen. Se efter skiftet fra de lyse stalde over kirkens søjler til hovedslottets tunge granit.

Anlæggets ydre følger Københavns Kommunes bymodel. Ridebanens buer og flere facader er forenklet. Riddersalen og Folketingssalen er selvstændige rumstudier. Der er ingen sammenhængende etageplan i modellen.

For 12 valgte omrids er det fælles areal 94,9 % af det samlede omrids. Terræn, bro og fritstående udsmykning er udeladt.

**Fortællinger** · Hvorfor har tårnet tre kroner? · Staldene, der overlevede to brande · Tusind år vævet ind i en sal · Et mødelokale i egetræ

- [Folketinget · Rundt på Christiansborg](<https://www.ft.dk/Folketinget/~/media/PDF/publikationer/Informationsark/Christiansborg/Rundt_paa_christiansborg.ashx>)
- [Folketinget · Christiansborgs historie](<https://www.ft.dk/folkestyret/folketinget-og-christiansborg/christiansborgs-historie>)
- [Folketinget · Tårnets historie](<https://www.ft.dk/da/taarnet/historien>)
- [Folketinget · Om Folketingssalen](<https://www.ft.dk/folketingssalen/om-folketingssalen>)
- [Den Kongelige Samling · Riddersalen](<https://denkongeligesamling.dk/christiansborg-slot/sale-rum/riddersalen/>)
- [Lex · Christiansborg Slot](<https://lex.dk/Christiansborg_Slot>)
- [Lex · Marmorbroen](<https://lex.dk/Marmorbroen>)
- [Kongehuset · Kareter og heste](<https://www.kongehuset.dk/kongelige-samlinger/kareter-og-heste>)
- [Kend København · Slotskirken](<https://www.hovedstadshistorie.dk/slotsholmen/christiansborg-slotskirke/>)
- [Teatermuseet · Hofteatrets historie](<https://www.hofteatret.dk/node/66>)
- [Den Kongelige Samling · De Kongelige Stalde](<https://denkongeligesamling.dk/christiansborg-slot/rundvisninger/privat-rundvisning-de-kongelige-stalde/>)
- [Folketinget · Situationsplan, figur 1](<https://www.ft.dk/-/media/sites/ft/pdf/folkestyret/folketinget-og-christiansborg/nye-rammer/folketingets-nye-rammer_konkurrenceprogram-2023.pdf#page=3>)
- [Folketinget · Christiansborg udefra](<https://www.ft.dk/da/billeder_fra_christiansborg/christiansborg_udefra>)
- [Trap Danmark · Slotte og palæer](<https://trap5.lex.dk/kapitel/slotte-og-palaeer-iii-statsforvaltning-arkitektur-og-historie/>)
- [Københavns Kommune · Bymodel 2013, CC BY](<https://www.opendata.dk/city-of-copenhagen/kobenhavn-3d-bymodel>)
- [GeoDanmark · Vektor](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Dataforsyningen · Skråfoto](<https://docs.dataforsyningen.dk/skraafoto>)
- [Kulturarv · Christiansborg Slot 1](<https://www.kulturarv.dk/fbb/bygningvis.pub?bygning=3150373>)
- [Den Kongelige Samling · Plan fra 1731 og facader fra 1732](<https://denkongeligesamling.dk/samlingen/hm-kongens-haandbibliotek/tegninger-tryk/det-foerste-christiansborg/>)
- [Arkitektforeningen · Skitsekonkurrencen 1904](<https://user-9y8ca5x.cld.bz/ChristiansborgsGenopforelse-1904/1>)
- [Rigsdagen på Christiansborg · 1926](<https://user-9y8ca5x.cld.bz/RigsdagenPaaChristiansborg-1926>)
- [Creative Commons Navngivelse 4.0](<https://creativecommons.org/licenses/by/4.0/deed.da>)
- [Den Kongelige Samling · Ridebanen og de to brande](<https://denkongeligesamling.dk/christiansborg-slot/sale-rum/de-kongelige-stalde/>)

### Dybbøl Mølle · Sønderborg

**1936** · Den nuværende mølle blev genopført

Den hvide mølle på bakkekammen er den femte på stedet. Noget af murværket neden under den udvendige gang er ældre end resten af møllen.

Møllekroppen, galleriet og den tilstødende bygning følger kort og fotos. Vingerne står stille med et modelleret spænd på 24 m. Den viste kværn er en principskitse. Dele af driften, rummene og de andre bygninger på gården er udeladt.

Galleriet, kroppen, undermøllen og magasinet er med. Vinger og vindrose er udeladt. Sammenfaldet er 94,1 %.

**Ståsteder** · Langs omgangen · Mod vingerne · Ved kværnen · Ved tragten

**Fortællinger** · Hvorfor har møllen to sæt vinger? · Fem møller på én bakketop

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Dansk Mølleforum · Dybbøl Mølle](<https://www.moelle-forum.dk/rundt-til-danske-m-ller/register/d/dybb-l-m-lle>)
- [Lex · Møllens konstruktion og historie](<https://lex.dk/Dybb%C3%B8l_M%C3%B8lle>)
- [Dagens Byggeri · Vingerne og restaureringen](<https://dagensbyggeri.dk/renovering/dybbol-molle-restaureres-for-35-millioner-kroner/>)

### Grundtvigs Kirke · København

**1940** · Hele kirken blev indviet

En landsbykirkes trappegavl er vokset til et 49 meter højt tårn. Gå om på siden og se, hvor mange gange det samme motiv dukker op.

Vestfacadens rytme, tværgavle og taghøjder bygger på tegninger, højder og fotografier. Søjler, hvælv og siddepladser viser rummets hovedtræk. De enkelte sten, det fulde inventar, krypten og husene omkring kirken er udeladt.

Bygningskrop, stræbepiller, indgang og kor er med. Forskellen ved koret skyldes især udbygningernes forenklede form. Sammenfaldet er 93,0 %.

**Ståsteder** · Fra midtergangen · Fra sideskibet · Under hvælvet · Fra alteret · Mod koret

**Fortællinger** · En gudstjeneste i et halvt byggeri · Hvorfor har kirken to højder?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Grundtvigs Kirke · Mål, materialer og inventar](<https://www.grundtvigskirke.dk/kirken>)
- [Grundtvigs Kirke · Historie og P.V. Jensen-Klints tegninger](<https://www.grundtvigskirke.dk/kirken/historien>)
- [DK Arkitekter · Grundplaner, opstalter, snit og fotografier](<https://dkarkitekter.dk/arkitekturstudier/grundtvigs-kirke>)

### Aarhus Rådhus · Aarhus

**1941** · Rådhuset blev indviet

Byen fik sit tårn efter en heftig debat. Indenfor skifter rådhuset karakter fra lyse marmorflader til runde trapper, messing og mørk moseeg.

Fløjene er tegnet efter tagomrids, grundplaner og fotos. To haller, kontorgangen og byrådssalen har tilsammen tolv faste ståsteder. De øvrige kontorer er massive i modellen. Inventar, kunst, beplantning og klokkernes placering er fortolket.

For de tre udvalgte tagomrids er det fælles areal 99,4 % af det samlede omrids. Sålbænke, altaner og trapper er udeladt.

**Fortællinger** · Rådhuset, der manglede et tårn · Et gulv fra mosen · Byen under byrådets fødder · Følg håndlisten ned

- [Aarhus Kommune · Rådhusets historie](<https://aarhus.dk/om-kommunen/aarhus-raadhus/historien-om-aarhus-raadhus/>)
- [Aarhus Kommune · Byrådssalen](<https://aarhus.dk/demokrati/politik/byraadet/byraadsmoeder/byraadssalen>)
- [Aarhus Kommune · Klokkespillet](<https://aarhus.dk/om-kommunen/aarhus-raadhus/aarhus-raadhus-klokkespil/>)
- [Aarhus Stadsarkiv · Historien om et rådhus](<https://stadsarkiv.aarhus.dk/nyheder/2026/ugens-aarhushistorie-historien-om-et-raadhus>)
- [Arkitekturbilleder · Facader og rum](<https://www.arkitekturbilleder.dk/bygning/aarhus-raadhus>)
- [Trap Danmark · Aarhus Rådhus](<https://trap.lex.dk/Aarhus_R%C3%A5dhus>)
- [Aarhus Rådhus · Mål på uret](<https://da.wikipedia.org/wiki/Aarhus_R%C3%A5dhus>)
- [Trap, 5. udgave · Bygningens opdeling](<https://trap5.lex.dk/by/aarhus-aarhus-amt/>)
- [UPC · Grundplan, side 26 (PDF)](<https://pa.upc.edu/es/media/pdfassignatures/24_cuaderno_maestrosnordicos_r.pdf#page=26>)
- [Aarhus Kommune · Bygningsoversigt (PDF)](<https://aarhus.dk/media/s3llt5lz/2024-0092-2025-08-20-gennemgang-af-byggeprojekter-aarhus-raadhus.pdf?format=noformat#page=10>)
- [A&AePortal · Opstalt og etageplaner](<https://aaeportal.com/images/83097/aarhus-city-hall-principal-elevation-and-plans-of-the-first-and-second-floors>)
- [GeoDanmark Vektor · Vilkår](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Klimadatastyrelsen · Danmarks Højdemodel](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [Creative Commons · CC BY 4.0](<https://creativecommons.org/licenses/by/4.0/deed.da>)
- [Arne Jacobsen Design · Rådhusets arkitektur](<https://arnejacobsen.com/da/works/aarhus-raadhus/>)
- [Arne Jacobsen Design · Værkernes tidslinje](<https://arnejacobsen.com/da/liv/tidslinje/>)

### ARoS · Aarhus

**2004** · Museet åbnede her

Fra gaden ligner museet en rød kasse. På taget tegner en cirkel sig helt ud til de fire sider. Inde i huset bøjer en gade sig gennem midten.

Her ses hovedhuset fra 2004 med tagværket fra 2011. De senere tilbygninger og det delvist underjordiske Skyspace er udeladt. Det skrånende terræn og de lange ramper er forkortet. Trappen og den indre gade er rumstudier. Farveglasset er illustreret med 96 nuancer. Udsigten over byen er udeladt.

Kontrollen gælder det kvadratiske tagomrids alene. Adgangsbroer og kunstværket på taget er udeladt. Sammenfaldet er 99,5 %.

**Ståsteder** · Ved indgangen · Ved trappen · Fra den anden ende · På tagterrassen · Under ringen

**Fortællinger** · Kan en cirkel fylde et firkantet tag? · Hvorfor går der en gade gennem museet?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [K2 · Museumsgaden og byggeprojektet](<https://d-k2.dk/referencer/kultur/aros/>)
- [Arkitekturbilleder · ARoS](<https://www.arkitekturbilleder.dk/bygning/aros-museum-of-modern-art>)
- [Dansk Arkitektur Center · ARoS](<https://dac.dk/magazine/steder/aros-evig-regnbue-over-aarhus-436>)
- [AarhusWiki · Fra konkurrence til museum](<https://aarhuswiki.dk/wiki/ARoS_Kunstmuseum>)
- [ARoS · Olafur Eliasson og Your rainbow panorama](<https://www.aros.dk/permanente-vaerker/olafur-eliasson-your-rainbow-panorama-2011/>)
- [ARoS · Skyspace og programmet for 2026](<https://www.aros.dk/pressemeddelelser-og-pressekontakt/presse/aros-2026/>)

### LEGO House · Billund

**2017** · Huset åbnede

Fra gaden ser du hvide sider. Fra luften ser du farver. Fra pladsen i midten kan du opdage, at taget på én del af huset er gulv for den næste.

De 21 volumener er grupperet efter lag og retning. Placeringer bygger på tagfelter i luftfoto og højdemodel. Farver, terrasser, etageadskillelser og torvet er fortolket. Udstillinger, kælder og det nøjagtige bæresystem er udeladt.

Kontrollen gælder de stablede volumener og trapper. Et lavt felt i det sydvestlige hjørne er udeladt, da det ikke fremstår som en høj bygningskrop i højdedataene. Sammenfaldet er 95,8 %.

**Ståsteder** · På pladsen · Mod indgangen · I galleriet · Mellem podierne

**Fortællinger** · Hvorfor er der otte cirkler på taget? · Hvordan bliver et tag til et gulv?

- [GeoDanmark · Bygningsomrids](<https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/>)
- [Danmarks Højdemodel · Terræn og overflade](<https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/>)
- [ArchDaily · BIG, planer, snit og fotografier](<https://www.archdaily.com/880900/lego-house-big?ad_medium=adbo_17>)
- [LEGO · Baggrund, bygningsmål og idé](<https://www.lego.com/cdn/product-assets/product.bi.additional.info.pdf/21037_EN_BI_Info_Booklet.pdf#page=10>)
- [LEGO House · Åbningen i Billund](<https://legohouse.com/da-dk/presse/den-kreative-leg>)
- [BIG · Bygningens idé og opdeling](<https://big.dk/projects/lego-brand-house-2740>)
- [LEGO House · Masterpiece Gallery](<https://legohouse.com/en-gb/what-s-on/masterpiece-gallery>)
- [LEGO · Grundstenene i 2014, side 14](<https://www.lego.com/cdn/cs/aboutus/assets/blt3b90c6cf3fb867b8/The-LEGO-Group-Responsibility-Report-2014.pdf#page=14>)
- [LEGO · Åbningen den 28. september 2017](<https://www.lego.com/en-us/aboutus/news/2019/october/lego-house-grand-opening>)

## Datagrundlag og genbrug

Steder og omrids er fundet med danske-data. `kortudsnit/` indeholder de udvalgte koordinater for de otte nye bygninger, referencepunkt i ETRS89 / UTM zone 32N, lokal drejning, kilde og registreringsdato. Omrids og beregnede planfigurer er bearbejdninger af [GeoDanmark Vektor fra Klimadatastyrelsen og GeoDanmark](https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Danmarks Højdemodel](https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/) og ortofoto er supplerende grundlag. Dokumentationen for de to første bygninger er bevaret i `kontrol/`.

[Genopbyg de otte nye modeller og webvisninger](Genopbygning.md)
