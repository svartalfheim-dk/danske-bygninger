// Årstallet på kortet beskriver begivenheden i "yearNote". Hver kildehenvisning
// svarer til en post i bygningens register eller i "sources" herunder.
window.HOUSES = [
 {
  id:'christiansborg', title:'Christiansborg Slot', short:'Christiansborg', city:'København', address:'Christiansborg Slot 1, 1218 København K',
  xy:[725110.32,6175853.55], year:1928,yearNote:'Hovedslottet stod færdigt', style:'Nybarok', architects:'Thorvald Jørgensen', tone:'blue',
  alt:'Hovedslottet rejser sig over de buede staldfløje og Marmorbroen på Slotsholmen.',
  intro:'Tre generationer af slotte ligger side om side på Slotsholmen. Se efter skiftet fra de lyse stalde over kirkens søjler til hovedslottets tunge granit.',
  lead:'Tre slotte på én grund',
  paragraphs:[
   ['To brande ændrede Christiansborg. Ridebaneanlægget overlevede dem begge. Står man på Marmorbroen, ser man derfor en af de ældste dele af anlægget i forgrunden og det yngste slot bagved.','stalde slot'],
   ['C.F. Hansens kirke hører til det andet Christiansborg. Dens lave kuppel, trekantgavl og lige søjler er en god indgang til klassicismen. Sammenlign den med det svungne spir på Thorvald Jørgensens nybarokke slot.','church his'],
   ['Granitsten fra hele Danmark og Grønland kom til at beklæde det nye slots nederste mure. I Prins Jørgens Gård kan man i stedet finde sandsten fra forgængeren. Bygningens historie kan aflæses i selve facaden.','his arch']
  ],
  years:[
   ['1794','Det første Christiansborg brænder. Ridebaneanlægget bliver stående.','stalde','bane'],
   ['1826','Slotskirken ved det andet Christiansborg indvies.','church','kirke'],
   ['1884','En ny brand ødelægger hovedslottet. Kirken og staldene overlever.','slot stalde','sydstald'],
   ['1918','Rigsdagen flytter ind i sin fløj, mens resten af slottet endnu er under opførelse.','his','salen'],
   ['1928','Det tredje Christiansborg står færdigt. Tårnet har kun én krone.','tower','taarn'],
   ['1934','To nye kroner fuldender spiret.','tower','taarn'],
   ['2000','Bjørn Nørgaards gobeliner får plads i Riddersalen.','hall','ridder']
  ],
  sources:{stalde:['Den Kongelige Samling · Ridebanen og de to brande','https://denkongeligesamling.dk/christiansborg-slot/sale-rum/de-kongelige-stalde/']},
  limitations:'Anlæggets ydre følger Københavns Kommunes bymodel. Ridebanens buer og flere facader er forenklet. Riddersalen og Folketingssalen er selvstændige rumstudier. Der er ingen sammenhængende etageplan i modellen.',
  mapcheck:'For 12 valgte omrids er det fælles areal 94,9 % af det samlede omrids. Terræn, bro og fritstående udsmykning er udeladt.',
  maprefs:'kk geo dhm luft tegning',
  stories:[
   {id:'tre-kroner', title:'Hvorfor har tårnet tre kroner?',cover:'spir',part:'taarn',label:'Se spiret',kind:'Tårnet',
    lead:'I seks år så Københavns skyline lidt anderledes ud. På spidsen af Christiansborg sad en enkelt krone.',
    text:[
     ['Arkitekt Thorvald Jørgensen havde tegnet tre kroner over hinanden. Under byggeriet blev udsmykningen beskåret for at holde udgifterne nede. Da slottet stod færdigt i 1928, var kun én krone kommet på plads.','tower'],
     ['Indenrigsminister Bertel Dahlgaard mente, at den enlige krone fik slottet til at ligne Korsør Banegård. På hans initiativ fik tårnet i 1934 de sidste to kroner.','tower']
    ],tip:'Drej spiret, så du ser det fra siden. Følg rækken fra den bredeste krone til den mindste. Hvad gør den aftagende størrelse ved oplevelsen af højden?',
    quiz:['Hvad var årsagen til, at der kun sad én krone i 1928?',['Kobberet var udsolgt','Der blev sparet på udsmykningen','Spiret var for smalt'],1,'Arkitekten havde tegnet tre fra begyndelsen. Besparelsen udsatte de sidste to til 1934.']},
   {id:'to-brande',title:'Staldene, der overlevede to brande',cover:'ridebane',part:'bane',label:'Udforsk Ridebanen',kind:'Slotsanlægget',
    lead:'Vil du finde det første Christiansborg, så vend blikket fra tårnet og ned mod hestene.',
    text:[
     ['Da Christian 6. lod det første Christiansborg opføre, fik hestene en central plads. De lange stalde, buerne og Ridehuset omkranser stadig den åbne gård. Fra Marmorbroen kan man følge hele anlæggets midterlinje.','slot stalde'],
     ['I 1794 brændte det første slot. I 1884 brændte det næste. Begge gange undgik Ridebaneanlægget hovedslottets skæbne. Den åbne plads er i dag et af de tydeligste spor efter 1700-tallets kongeslot.','stalde his']
    ],tip:'Vælg Skil ad i overblikket. Find de to lave, buede fløje ved broen. Kan du se, hvordan de to sider spejler hinanden?',
    quiz:['Hvilken del er ældst?',['Ridebaneanlægget','Slotskirken','Tårnet'],0,'Ridebaneanlægget er fra det første slot. Kirken er fra det andet og tårnet fra det tredje.']},
   {id:'billeder-i-traad',title:'Tusind år vævet ind i en sal',cover:'ridder',part:'ridder',inside:true,label:'Besøg Riddersalen',kind:'Kunst og rum',
    lead:'I slottets største sal kan man gå langs væggene og følge danmarkshistorien gennem et helt årtusinde.',
    text:[
     ['Bjørn Nørgaards 17 gobeliner har hængt i Riddersalen siden 2000. De blev givet til dronning Margrethe i anledning af hendes 50-års fødselsdag. En gobelin er et vævet billede, hvor trådene selv danner motivet.','hall arch'],
     ['Når Kongehuset holder gallamiddag, er den lange sal både festlokale og ramme om en fortælling om landet. Se, hvordan de gentagne billedfelter langs siderne holder rummet sammen, selv når man står langt fra dem.','hall']
    ],tip:'Stil dig ved salens ene ende. Drej blikket mod væggen, og se hvordan vinduer og vævede felter skifter. Modellens farvefelter markerer værkernes placering og rytme. Se originalerne hos Den Kongelige Samling.',
    quiz:['Hvad danner billederne i en gobelin?',['Farvet glas','Oliemaling','Vævede tråde'],2,'De vævede billeder i Riddersalen kaldes gobeliner.']},
   {id:'salens-trae',title:'Et mødelokale i egetræ',cover:'sal',part:'salen',inside:true,label:'Besøg Folketingssalen',kind:'Folkestyre',
    lead:'Sæt dig i tankerne på en af de grønne stole. Hvem kan du se uden at dreje dig?',
    text:[
     ['I Folketingssalen krummer rækkerne sig om talerstolen. Når politikerne følger en debat, har de både taleren og mange af deres kolleger i synsfeltet.','room'],
     ['Egetræ går igen i borde, stole og reoler. Folketinget fortæller, at håndværkerne indrettede salen uden at bruge et eneste søm. Over talerstolen symboliserer fire gipsfigurer visdom, årvågenhed, sandhed og retfærdighed.','room']
    ],tip:'Se først rummet ovenfra og derefter fra gulvet. Prøv at finde en plads med udsyn til både talerstolen og de modsatte rækker. Skulpturerne er ikke gengivet i detalje.',
    quiz:['Hvilket træ går igen i salens møbler?',['Eg','Ask','Fyr'],0,'Egetræet går igen i stole, borde og reoler.']}
  ]
 },
 {
  id:'aarhus-raadhus', title:'Aarhus Rådhus',short:'Aarhus Rådhus',city:'Aarhus',address:'Rådhuspladsen 2, 8000 Aarhus C',
  xy:[574743.25,6223719],year:1941,yearNote:'Rådhuset blev indviet',style:'Funktionalisme',architects:'Arne Jacobsen og Erik Møller',tone:'sage',
  alt:'Det åbne rådhustårn med urskive ved tre fløje af forskellig højde, omgivet af parken.',
  intro:'Byen fik sit tårn efter en heftig debat. Indenfor skifter rådhuset karakter fra lyse marmorflader til runde trapper, messing og mørk moseeg.',
  lead:'Fra tre fløje til ét hus',
  paragraphs:[
   ['Arne Jacobsen og Erik Møller fordelte funktionerne i tre forskudte bygninger. Hovedfløjen rummer de store sale. Kontorerne ligger langs højfløjens åbne gang, og lavfløjen afslutter rækken mod Banegårdspladsen.','arkitekt maengde plan'],
   ['Marmoret fra Porsgrunn i Norge binder de tre huse sammen. Den første skibslast måtte på grund af is lægge til i Grenå. Den sidste kom med tog til København, hvor stenen blev skåret op før rejsen til Aarhus.','historie'],
   ['Indenfor er messinggelændere, døre, lamper og møbler en del af arkitekturen. Hans J. Wegner tegnede store dele af inventaret. Sammenlign det skarpe hjørne på en fløj med den runde trappe i trafikhallen.','historie arkitekt foto']
  ],
  years:[
   ['1937','Byrådet modtager 53 forslag. Arne Jacobsen og Erik Møller vinder med et rådhus uden tårn.','arkiv historie','hoved'],
   ['1937','Efter den offentlige debat ønsker byrådet et mere monumentalt hus. Arkitekterne føjer et tårn til planerne.','arkiv historie','ramme'],
   ['1941','Aarhus indvier rådhuset i juli under byens købstadsjubilæum. De sidste arbejder mangler stadig.','arkiv','indgang'],
   ['1942','Arkitekternes værkoversigt daterer rådhuset til 1942, året hvor byggeriet blev færdigt.','arkitekt tidslinje','hal'],
   ['2017','Klokkespillet bliver renoveret. Efter arbejdet hænger der 48 klokker.','klokker','spil']
  ],
  sources:{arkitekt:['Arne Jacobsen Design · Rådhusets arkitektur','https://arnejacobsen.com/da/works/aarhus-raadhus/'],tidslinje:['Arne Jacobsen Design · Værkernes tidslinje','https://arnejacobsen.com/da/liv/tidslinje/']},
  limitations:'Fløjene er tegnet efter tagomrids, grundplaner og fotos. To haller, kontorgangen og byrådssalen har tilsammen tolv faste ståsteder. De øvrige kontorer er massive i modellen. Inventar, kunst, beplantning og klokkernes placering er fortolket.',
  mapcheck:'For de tre udvalgte tagomrids er det fælles areal 99,4 % af det samlede omrids. Sålbænke, altaner og trapper er udeladt.',
  maprefs:'plan kort opstalt foto vektor dhm',
  stories:[
   {id:'et-taarn-til-aarhus',title:'Rådhuset, der manglede et tårn',cover:'ur',part:'ramme',label:'Udforsk tårnet',kind:'Byens vartegn',
    lead:'Forestil dig Aarhus Rådhus uden ur, tårn eller marmor. Så nærmer du dig det projekt, der vandt konkurrencen i 1937.',
    text:[
     ['Dommerne var enige om vinderforslaget. Men uden for bedømmelseslokalet mente mange, at byen havde fået tegnet en almindelig administrationsbygning. De ønskede et rådhus, som tydeligt viste, hvad det var.','arkiv historie'],
     ['Arkitekterne fandt en løsning med en 60 meter høj, åben betonramme og en fast kerne. Seks balkoner og to urskiver sidder på konstruktionen. Mellem søjlerne øverst kan man stadig se himlen.','historie trap foto']
    ],tip:'Træk delene fra hinanden i overblikket. Find den lukkede stamme bag det åbne skelet. Læg mærke til, hvor de to ure sidder i forhold til søjlerne.',
    quiz:['Hvad fik arkitekterne til at tilføje et tårn?',['Et krav om flere kontorer','Debatten om byens vartegn','En ændring i parkens størrelse'],1,'Borgere og politikere ønskede et tydeligere kendetegn for byen.']},
   {id:'gulvet-fra-mosen',title:'Et gulv fra mosen',cover:'hal',part:'hal',inside:true,label:'Besøg Rådhushallen',kind:'Materialer',
    lead:'Træet under dine fødder i rådhushallen kan være op til 7.000 år gammelt.',
    text:[
     ['Under tørvegravning ved Silkeborg fandt man egetræ, som havde ligget i mosen i tusinder af år. Det mørke træ kunne bruges som parket. Rådhushallen og vandrehallen fik tilsammen 60.000 parketstave over godt 1.000 kvadratmeter.','historie'],
     ['Se hvordan det mørke gulv møder lyse svalegange. En svalegang er en åben gang langs væggen med udsyn til rummet. Over gangene ligger fire buede tagfelter med vinduer, som trækker dagslyset ned i hallen.','foto plan']
    ],tip:'Kig ned på parketten, og vælg derefter ståstedet Under hvælvene. Hvor kommer lyset ind? Prøv også at løfte taget i overblikket.',
    quiz:['Hvor blev egetræet fundet?',['Ved Silkeborg','I Porsgrunn','På Slotsholmen'],0,'Moseegen kom fra Silkeborgegnen. Porsgrunn leverede marmoret til facaderne.']},
   {id:'byen-paa-gulvet',title:'Byen under byrådets fødder',cover:'raad',part:'raad',inside:true,label:'Besøg Byrådssalen',kind:'Kunst og rum',
    lead:'Når byrådet i Aarhus mødes for at diskutere byens fremtid, sidder politikerne oven på et kort over den.',
    text:[
     ['Gulvtæppet måler 250 kvadratmeter. Otte millioner garnender danner et billede af Aarhus. Rundt om tæppet rejser væggene sig i cubamahogni, med portrætter af tidligere borgmestre.','byraad'],
     ['Også den, der står uden for salen, møder et billede. På salens yderside mod trafikhallen findes Hagedorn Olsens store maleri Et menneskesamfund. Placeringen gør selve væggen mellem de to rum til en udstillingsflade.','byraad']
    ],tip:'Skift fra mødebordet til formandspladsen. Tæppet og portrætterne er skematiske i modellen. Sammenlign med kommunens billeder i kilden.',
    quiz:['Hvad forestiller det store tæppe?',['Rådhusets grundplan','Det danske rigsvåben','Et kort over Aarhus'],2,'Rådhuset rummer et kort over den by, byrådet arbejder for.']},
   {id:'trappens-kurve',title:'Følg håndlisten ned',cover:'trappe',part:'trappe',inside:true,label:'Besøg trafikhallen',kind:'Form og bevægelse',
    lead:'Fra pladsen går man ind under byrådssalen. Et rundt hul i gulvet viser, at man nu har flere veje at vælge imellem.',
    text:[
     ['I trafikhallen bøjer trappen ned mod parterret, mens et lige løb går op i huset. Det runde hul giver kontakt mellem etagerne. Når man går ned, kan man stadig se lyset fra taget.','foto plan maengde'],
     ['Håndlisten i messing følger trinnene, så man kan aflæse bevægelsen som en linje i rummet. Lagt i forlængelse af hinanden ville rådhusets indvendige messinggelændere nå omkring 1,6 kilometer.','historie']
    ],tip:'Se den runde trappe fra kanten og fra parterret. Hvilke dele af etagen ovenover kan du stadig få øje på?',
    quiz:['Hvor fører den buede trappe hen?',['Ned i parterret','Op i tårnet','Ud på balkonen'],0,'Trappen følger åbningen ned til den lavere etage.']}
  ]
 }
]
