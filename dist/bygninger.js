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

// Start på samlingen fra SolidCraft
window.HOUSES.push(...[
 {
  "id": "grundtvig",
  "title": "Grundtvigs Kirke",
  "short": "Grundtvigs Kirke",
  "city": "København",
  "address": "På Bjerget 14B, 2400 København NV",
  "xy": [
   721956,
   6180194.8
  ],
  "year": 1940,
  "yearNote": "Hele kirken blev indviet",
  "style": "Ekspressionisme",
  "architects": "P.V. Jensen-Klint og Kaare Klint",
  "role": "Arkitekter",
  "tone": "sand",
  "alt": "Kirkens stejle vestfacade med tre toppe, de lave sideskibe og de røde tegltage.",
  "intro": "En landsbykirkes trappegavl er vokset til et 49 meter højt tårn. Gå om på siden og se, hvor mange gange det samme motiv dukker op.",
  "lead": "Kirken, der begyndte i tårnet",
  "paragraphs": [
   [
    "Grundstenen blev lagt på Grundtvigs fødselsdag i 1921. I 1927 kunne menigheden allerede holde gudstjeneste i tårnet. Først derefter begyndte arbejdet med krypt og hovedskib.",
    "k0 k2"
   ],
   [
    "P.V. Jensen-Klint døde i 1930. Sønnen Kaare Klint overtog arbejdet frem til indvielsen i 1940. Endnu en generation satte sit præg på rummet, da Esben Klint tegnede blandt andet belysning.",
    "k0 k2"
   ],
   [
    "Den lyse teglsten går igen ude og inde. Se, hvordan smalle fremspring og nicher gør en mur i næsten én farve til et mønster af lys og skygge.",
    "k0 k3"
   ]
  ],
  "years": [
   [
    "1921",
    "Grundstenen lægges den 8. september.",
    "k0",
    "vest"
   ],
   [
    "1927",
    "Tårnkirken indvies som midlertidigt kirkerum.",
    "k0",
    "taarn"
   ],
   [
    "1928",
    "Arbejdet på hovedskib og krypt begynder.",
    "k0",
    "skib"
   ],
   [
    "1930",
    "Kaare Klint overtager efter sin far.",
    "k0",
    "stole"
   ],
   [
    "1940",
    "Den 8. september indvies hele kirken.",
    "k2",
    "hvaelv"
   ]
  ],
  "sources": {},
  "limitations": "Vestfacadens rytme, tværgavle og taghøjder bygger på tegninger, højder og fotografier. Søjler, hvælv og siddepladser viser rummets hovedtræk. De enkelte sten, det fulde inventar, krypten og husene omkring kirken er udeladt.",
  "mapcheck": "Bygningskrop, stræbepiller, indgang og kor er med. Forskellen ved koret skyldes især udbygningernes forenklede form. Sammenfaldet er 93,0 %.",
  "maprefs": "geo dhm k0 k2 k3",
  "stories": [
   {
    "id": "foerst-et-taarn",
    "title": "En gudstjeneste i et halvt byggeri",
    "part": "taarn",
    "kind": "Byggeriets etaper",
    "cover": "grundtvig-1",
    "lead": "I december 1927 kunne man gå i kirke her. Der var endnu næsten tretten år til den store indvielse.",
    "text": [
     [
      "Man opførte først det brede tårn mod vest. Her fik Bispebjerg Sogn et midlertidigt kirkerum. I foråret 1928 begyndte byggearbejdet på hovedskibet og krypten.",
      "k0 k2"
     ],
     [
      "Den første etape fik senere en helt anden rolle i oplevelsen af kirken. I dag er tårnet den høje front foran det lange rum, hvor menigheden sidder.",
      "k3"
     ]
    ],
    "tip": "Start med tårnet alene. Sæt det på plads igen, og se kirken fra siden. Hvor stor en del af bygningens længde er kommet til siden 1927?",
    "label": "Se Tårnkirken",
    "quiz": [
     "Hvilket rum tog menigheden først i brug?",
     [
      "Krypten",
      "Tårnkirken",
      "Det færdige hovedskib"
     ],
     1,
     "Tårnet gav sognet et kirkerum under resten af byggeriet."
    ],
    "inside": false
   },
   {
    "id": "to-lofter",
    "title": "Hvorfor har kirken to højder?",
    "part": "skib",
    "kind": "Rummets proportioner",
    "cover": "grundtvig-2",
    "lead": "Det samme sted kan man måle både 14 og 22 meter til loftet. Det kommer an på, hvilken side af søjlerne man står på.",
    "text": [
     [
      "Et sideskib er 5,5 meter bredt. Midterskibet er næsten dobbelt så bredt. Her vokser højden også, så de højeste hvælv når 22 meter op over gulvet.",
      "k0"
     ],
     [
      "I et tværsnit gennem kirken kan du se rummene ved siden af hinanden. Inde i modellen kan du selv flytte blikket fra rækken af stole til ribberne, der samler sig over midtergangen.",
      "k3"
     ]
    ],
    "tip": "Kig op fra midtergangen og skift ståsted til sideskibet. Brug en søjle som pejlemærke, mens du skifter.",
    "label": "Gå ind i skibet",
    "quiz": [
     "Hvor meget højere er midterskibets hvælv?",
     [
      "5,5 meter",
      "8 meter",
      "14 meter"
     ],
     1,
     "Forskellen mellem 22 og 14 meter er 8 meter."
    ],
    "inside": true
   }
  ]
 },
 {
  "id": "aros",
  "title": "ARoS",
  "short": "ARoS",
  "city": "Aarhus",
  "address": "Aros Allé 2, 8000 Aarhus C",
  "xy": [
   574518.3,
   6223855.1
  ],
  "year": 2004,
  "yearNote": "Museet åbnede her",
  "style": "Samtidsarkitektur",
  "architects": "Schmidt Hammer Lassen",
  "role": "Arkitekter",
  "tone": "blue",
  "alt": "En kvadratisk teglbygning med en glasgade og en farvet ring på taget.",
  "intro": "Fra gaden ligner museet en rød kasse. På taget tegner en cirkel sig helt ud til de fire sider. Inde i huset bøjer en gade sig gennem midten.",
  "lead": "Kvadrat, kurve og cirkel",
  "paragraphs": [
   [
    "Museet flyttede i 2004 ind i en bygning af Schmidt Hammer Lassen. Den kvadratiske plan er omtrent 52 meter på hver led. Terrænet falder omkring huset, så man oplever forskellige facadehøjder.",
    "k3 k4"
   ],
   [
    "En overdækket passage krydser huset. Gaden forbinder to sider af byen og deler museumsbygningen i en side med gallerier og en side med andre funktioner. En spiraltrappe forbinder etagerne.",
    "k3 k0"
   ],
   [
    "I 2011 åbnede Olafur Eliassons Your rainbow panorama på taget. Værket føjer en ny geometri til huset og gør en gåtur til en undersøgelse af farver.",
    "k5"
   ]
  ],
  "years": [
   [
    "1997",
    "Schmidt Hammer Lassen vinder konkurrencen.",
    "k4",
    "sale"
   ],
   [
    "2000",
    "Det første spadestik tages.",
    "k4",
    "gade"
   ],
   [
    "2004",
    "Museet indvies 7. april.",
    "k4",
    "glas"
   ],
   [
    "2011",
    "Den 28. maj åbner farvegangen for publikum.",
    "k5",
    "farver"
   ]
  ],
  "sources": {},
  "limitations": "Her ses hovedhuset fra 2004 med tagværket fra 2011. De senere tilbygninger og det delvist underjordiske Skyspace er udeladt. Det skrånende terræn og de lange ramper er forkortet. Trappen og den indre gade er rumstudier. Farveglasset er illustreret med 96 nuancer. Udsigten over byen er udeladt.",
  "mapcheck": "Kontrollen gælder det kvadratiske tagomrids alene. Adgangsbroer og kunstværket på taget er udeladt. Sammenfaldet er 99,5 %.",
  "maprefs": "geo dhm k2 k3 k5",
  "stories": [
   {
    "id": "cirkel-over-kvadrat",
    "title": "Kan en cirkel fylde et firkantet tag?",
    "part": "farver",
    "kind": "Geometri",
    "cover": "aros-1",
    "lead": "To steder i museets beskrivelse dukker det samme mål op. Facaden er omtrent 52 meter bred. Regnbuen er 52 meter i diameter.",
    "text": [
     [
      "Forestil dig en cirkel i et kvadrat med samme bredde. Ringen når midten af hver side, men efterlader fire hjørner. Det er den figur, du kan se, når du vender museet med taget op.",
      "k4 k5"
     ],
     [
      "Olafur Eliasson løftede gangen op på slanke søjler. Derved kommer der også en åben stribe mellem det farvede glas og den tunge teglfacade.",
      "k5"
     ]
    ],
    "tip": "Vælg Vis i bygningen og skift synsvinkel til Lodret oppefra. Tæl de steder, hvor ringen næsten rører husets kant.",
    "label": "Se farveringen",
    "quiz": [
     "Hvor mange hjørner ligger uden for cirklen?",
     [
      "Ingen",
      "To",
      "Fire"
     ],
     2,
     "Cirklen når siderne, mens alle fire hjørner ligger udenfor."
    ],
    "inside": false
   },
   {
    "id": "byens-gade",
    "title": "Hvorfor går der en gade gennem museet?",
    "part": "gade",
    "kind": "Byrum",
    "cover": "aros-2",
    "lead": "Går du mod ARoS fra den ene side, kan du fortsætte gennem bygningen i retning af den anden.",
    "text": [
     [
      "En passage forbinder Vester Allé med området ved Musikhuset. Arkitekterne brugte den som en gade gennem huset med kig til de andre etager.",
      "k0 k3"
     ],
     [
      "Gaden bøjer, og midt i det lyse rum står en spiraltrappe. Den forbinder etagerne på tværs af den vandrette tur. To retninger mødes i samme rum.",
      "k3"
     ]
    ],
    "tip": "Start ved den ene ende, og skift ståsted til midten. Kig op langs balkonerne og se, hvordan de følger kurven.",
    "label": "Stå i museumsgaden",
    "quiz": [
     "Hvilket spor afslører gaden udefra?",
     [
      "Et højt glasfelt",
      "En kuppel",
      "En række gavle"
     ],
     0,
     "Glasset markerer enderne af det åbne rum mellem de to røde fløje."
    ],
    "inside": true
   }
  ]
 },
 {
  "id": "egeskov",
  "title": "Egeskov Slot",
  "short": "Egeskov",
  "city": "Kværndrup",
  "address": "Egeskov Gade 18, 5772 Kværndrup",
  "xy": [
   594904,
   6115412.6
  ],
  "year": 1554,
  "yearNote": "Hovedbygningen stod færdig",
  "style": "Renæssance",
  "architects": "Frands Brockenhuus",
  "role": "Bygherre",
  "tone": "blue",
  "alt": "To parallelle langhuse med røde gavle og runde tårne i vandet.",
  "intro": "To tagrygge, to langhuse og en fælles midte. Inde i den tykke mur gemmer sig både en brønd og smalle trapper.",
  "lead": "Slottet med to rygge",
  "paragraphs": [
   [
    "Frands Brockenhuus lod slottet opføre. Bygningen blev færdig i 1554, hvor senmiddelalderlige træk endnu kunne leve sammen med renæssancens interesse for orden. Egeskov peger på Morten Bussert som en mulig bygmester.",
    "k1 k3"
   ],
   [
    "De to høje huse har hver sit tag. Mellem dem er en så tyk mur, at den rummer forbindelser mellem etagerne og en brønd, som oprindeligt var afgørende for vandforsyningen.",
    "k1"
   ],
   [
    "Ved restaureringen i 1880’erne ændrede arkitekten Helgo Zettervall gavle og tårne. De høje, spidse kobbertage sætter stadig deres præg på slottets profil.",
    "k1 k3"
   ]
  ],
  "years": [
   [
    "1554",
    "Bygherren Frands Brockenhuus har sit dobbelthus færdigt.",
    "k1",
    "vest"
   ],
   [
    "1881–86",
    "Helgo Zettervall omformer gavle og tårnhætter.",
    "k3",
    "gavle"
   ],
   [
    "1890’erne",
    "En jernhængebro afløser stendæmningen mod øst.",
    "k1",
    "bro"
   ],
   [
    "1986",
    "Dele af slottet åbner for besøgende.",
    "k6",
    "trappe"
   ]
  ],
  "sources": {},
  "limitations": "Modellen viser hovedbygningen i vandet med de nyere spir. Den massive dobbeltmur er åbnet for at vise princippet. Brøndens og trappernes placering i muren er fortolket. Broer, farver, tårninteriører og tilslutningen til land er skematiske. Slotspark og driftsbygninger er udeladt.",
  "mapcheck": "De to langhuse, midtermuren og tårnene indgår i sammenligningen. Broer og tagudhæng er udeladt. Sammenfaldet er 95,7 %.",
  "maprefs": "geo dhm k1 k3",
  "stories": [
   {
    "id": "en-broend-i-muren",
    "title": "Hvor gemmer man en brønd på et slot?",
    "part": "midte",
    "kind": "Vandforsyning",
    "cover": "egeskov-1",
    "lead": "Der er vand på alle sider af Egeskov. Alligevel fik slottet sin egen brønd inde i huset.",
    "text": [
     [
      "Slottet er bygget som to langhuse tæt op ad hinanden. Mellem dem var der plads til mere end mursten. Her løb trapper fra kælderen og videre mellem etagerne.",
      "k1"
     ],
     [
      "Også brønden lå inde i dobbeltmuren. Ifølge slottets egen bygningshistorie var den oprindeligt den eneste reelle vandforsyning. Væggen løste dermed flere opgaver samtidig.",
      "k1 k3"
     ]
    ],
    "tip": "Drej muren næsten lodret oppefra. Find det runde hul mellem de to parallelle murflader.",
    "label": "Find brønden",
    "quiz": [
     "Hvad rummede dobbeltmuren ud over vandforsyningen?",
     [
      "Trapper",
      "En stald",
      "Et klokketårn"
     ],
     0,
     "Der var også smalle trappeforbindelser mellem etagerne."
    ],
    "inside": false
   },
   {
    "id": "slottets-nye-top",
    "title": "Kan man se 1800-tallet på et slot fra 1554?",
    "part": "spir",
    "kind": "Restaurering",
    "cover": "egeskov-2",
    "lead": "De grønne spir er blandt det første, mange lægger mærke til ved Egeskov. Deres form fortæller om en stor forandring af slottets ydre.",
    "text": [
     [
      "I 1880’erne arbejdede den svenske arkitekt Helgo Zettervall på Egeskov. Hjørnetårnenes lave hætter blev erstattet af højere spir med kobber, og gavlene fik en mere ensartet form.",
      "k1 k3"
     ],
     [
      "Se på slottet igen uden spirene. Det er et tankeeksperiment. De gamle tage var også til stede, men de fyldte mindre i silhuetten.",
      "k1"
     ]
    ],
    "tip": "Drej de to spir og se, hvordan et lille tagvindue bryder den store kegle. Saml slottet, og sammenlign dem med de røde gavle.",
    "label": "Se spirene",
    "quiz": [
     "Hvilket materiale dækker de nyere hjørnespir?",
     [
      "Halm",
      "Tegl",
      "Kobber"
     ],
     2,
     "De tidligere spånhætter blev erstattet af kobberdækkede spir."
    ],
    "inside": false
   }
  ]
 },
 {
  "id": "dybboel",
  "title": "Dybbøl Mølle",
  "short": "Dybbøl Mølle",
  "city": "Sønderborg",
  "address": "Dybbøl Banke 7, 6400 Sønderborg",
  "xy": [
   548597.35,
   6084696.2
  ],
  "year": 1936,
  "yearNote": "Den nuværende mølle blev genopført",
  "style": "Hollandsk vindmølle",
  "architects": "Dansk møllebyggeri",
  "role": "Byggetradition",
  "tone": "sage",
  "alt": "Fire vinger over en hvid møllekrop, et udkraget galleri og et langt magasin med kviste.",
  "intro": "Den hvide mølle på bakkekammen er den femte på stedet. Noget af murværket neden under den udvendige gang er ældre end resten af møllen.",
  "lead": "Et vartegn, der stadig kunne male mel",
  "paragraphs": [
   [
    "I 1744 blev der rejst en træmølle her. Både i 1849 og i 1864 blev en mølle på stedet ødelagt under krig. Den hvide bygning kom efterhånden til at stå som et symbol på Sønderjylland.",
    "k0 k2"
   ],
   [
    "I 1935 fulgte en brand. Da møllen blev genopført, fik den hat og dele af maskineriet fra Ceciliemøllen i Sønderborg. Man kan derfor læse mere end én mølles historie i bygningen.",
    "k0 k2 k4"
   ],
   [
    "Det almindelige mølleri sluttede i 1990. Efter en større renovering kunne man igen male mel i 2013.",
    "k2"
   ]
  ],
  "years": [
   [
    "1744",
    "Den første træmølle bliver rejst på stedet.",
    "k0",
    "krop"
   ],
   [
    "1853",
    "En grundmuret mølle opføres. Dele af murene findes stadig.",
    "k2",
    "bund"
   ],
   [
    "1864",
    "Møllen bliver ødelagt under krigen og siden genopført.",
    "k2",
    "hat"
   ],
   [
    "1935–36",
    "Efter en brand genopføres møllen med genbrugte dele.",
    "k0 k4",
    "hat"
   ],
   [
    "2013",
    "Efter en lang pause kan kværnen igen male mel.",
    "k2",
    "kvaern"
   ]
  ],
  "sources": {},
  "limitations": "Møllekroppen, galleriet og den tilstødende bygning følger kort og fotos. Vingerne står stille med et modelleret spænd på 24 m. Den viste kværn er en principskitse. Dele af driften, rummene og de andre bygninger på gården er udeladt.",
  "mapcheck": "Galleriet, kroppen, undermøllen og magasinet er med. Vinger og vindrose er udeladt. Sammenfaldet er 94,1 %.",
  "maprefs": "geo dhm k0 k2 k4",
  "stories": [
   {
    "id": "den-lille-rose",
    "title": "Hvorfor har møllen to sæt vinger?",
    "part": "rose",
    "kind": "Vindens retning",
    "cover": "dybboel-1",
    "lead": "Fra vejen ser man de fire store vinger. Gå om bag møllen i modellen, og se efter et meget mindre hjul.",
    "text": [
     [
      "Det lille hjul er en vindrose. Det reagerer på vindretningen og hjælper med at dreje møllehatten. Når hatten drejer, følger de store vinger med.",
      "k0 k2"
     ],
     [
      "Resten af møllekroppen bliver stående. Se efter den mørke kant, hvor hatten møder murværket. Her mødes de to dele, der kan bevæge sig i forhold til hinanden.",
      "k0"
     ]
    ],
    "tip": "Åbn vindrosen alene, og vælg Vis i bygningen. Drej langsomt synsvinklen til møllens bagside.",
    "label": "Find vindrosen",
    "quiz": [
     "Hvad hjælper vindrosen med at dreje?",
     [
      "Møllehatten",
      "Galleriet",
      "Hele murværket"
     ],
     0,
     "Hatten tager de store vinger med rundt, når vindretningen ændrer sig."
    ],
    "inside": false
   },
   {
    "id": "den-femte-moelle",
    "title": "Fem møller på én bakketop",
    "part": "galleri",
    "kind": "Bygningsspor",
    "cover": "dybboel-2",
    "lead": "Hvis en mølle brænder, hvor meget af den gamle bygning kan så leve videre?",
    "text": [
     [
      "Træmøllen fra 1744 er forsvundet. I 1853 stod en grundmuret mølle færdig, og noget af dette murværk findes i undermøllen i dag.",
      "k0 k2"
     ],
     [
      "Efter branden i 1935 fik den nye mølle dele fra en anden bygning. Vingerne er også blevet udskiftet siden. De forskellige aldre er med til at fortælle, hvordan man holder en arbejdende mølle i live.",
      "k2 k4"
     ]
    ],
    "tip": "Brug omgangen som skillelinje. Se først på stiverne og find derefter det ældre murværk nedenunder.",
    "label": "Se omgangen",
    "quiz": [
     "Hvilken del rummer ældre murværk fra 1853?",
     [
      "Vindrosen",
      "Undermøllen",
      "Trægangen"
     ],
     1,
     "Murværk under galleriet blev bevaret."
    ],
    "inside": false
   }
  ]
 },
 {
  "id": "rundetaarn",
  "title": "Rundetaarn",
  "short": "Rundetaarn",
  "city": "København",
  "address": "Købmagergade 52A, 1150 København K",
  "xy": [
   724792.7,
   6176414
  ],
  "year": 1642,
  "yearNote": "Tårnet stod færdigt",
  "style": "Renæssance",
  "architects": "Christian 4.",
  "role": "Bygherre",
  "tone": "blue",
  "alt": "Rundetaarn med gylden rebus og observatoriets kuppel over platformen.",
  "intro": "To gæster kan gå lige mange omgange og komme lige højt op. Alligevel har den ene gået tre gange så langt.",
  "lead": "Tre huse i ét",
  "paragraphs": [
   [
    "Tårnet er én del af Trinitatis. Her skulle universitetet have kirke, bibliotek og observatorium. Fra den snoede gang er der adgang til bibliotekssalen oven over kirken.",
    "k3 k1"
   ],
   [
    "Sneglegangen går i dag 7,3 gange rundt om en hul kerne. Man kan sammenligne selve bygningen med en stor skrue. I midten står kernen stille, mens gulvet vinder højde hele vejen rundt.",
    "k0 k3"
   ],
   [
    "De sidste meter til platformen kræver trapper. På toppen af tårnet står en langt yngre bygning. Det nuværende folkeobservatorium er fra 1929.",
    "k0 k4"
   ]
  ],
  "years": [
   [
    "1637",
    "Christian 4.s byggeprojekt begynder.",
    "k3",
    "mur"
   ],
   [
    "1642",
    "Tårnet står færdigt som en del af Trinitatis.",
    "k3",
    "portal"
   ],
   [
    "1643",
    "Caspar Finckes lave gitter hører til de tidlige år.",
    "k3",
    "platform"
   ],
   [
    "1929",
    "Det nuværende observatorium afløser tidligere udgaver.",
    "k4",
    "stjerner"
   ],
   [
    "2026",
    "Observatoriebygningen bliver restaureret.",
    "k4",
    "stjerner"
   ]
  ],
  "sources": {},
  "limitations": "Tårnet er fritlagt fra Trinitatis Kirke, bibliotek og nabohuse. Sneglegangen er bygget af korte skrå flader med konstant stigning pr. omgang. Trapperne, vinduernes rytme og rebussen er forenklet. Kuppelens farve er en fortolkning af det patinerede kobber før restaureringen.",
  "mapcheck": "Ydermur og portal er sammenholdt med tårnets eget omrids. Platformens udhæng er udeladt. Sammenfaldet er 95,7 %.",
  "maprefs": "geo dhm k0 k1 k3",
  "stories": [
   {
    "id": "den-korte-vej",
    "title": "Hvilken vej op er lettest?",
    "part": "snegl",
    "kind": "Matematik i mursten",
    "cover": "rundetaarn-1",
    "lead": "Forestil dig, at to venner går ved siden af hinanden hele vejen rundt. Den ene bliver tæt ved kernen, den anden følger ydermuren.",
    "text": [
     [
      "Den indre rute er 93,5 meter lang og den ydre 281 meter. De to venner stiger lige meget, men den yderste skal gå omtrent tre skridt for hvert skridt langs kernen.",
      "k0"
     ],
     [
      "Det giver en afvejning. Vil du gå kort, så vælg inderkanten. Vil du have en mere jævn stigning, så træk ud mod vinduerne.",
      "k0"
     ]
    ],
    "tip": "Drej rampen, så du ser den fra oven. Sammenlign den inderste cirkel med den yderste. Se den bagefter fra siden.",
    "label": "Se Sneglegangen",
    "quiz": [
     "Hvor er gulvet stejlest?",
     [
      "Langs ydermuren",
      "Lige meget overalt",
      "Tæt ved kernen"
     ],
     2,
     "Stigningen er fordelt over den korteste vej inde ved kernen."
    ],
    "inside": false
   },
   {
    "id": "to-tidsaldre",
    "title": "Hvor gammelt er huset på toppen?",
    "part": "stjerner",
    "kind": "Astronomi",
    "cover": "rundetaarn-2",
    "lead": "Et kig op fra Købmagergade viser både en konges byggeprojekt og en observatoriebygning fra det 20. århundrede.",
    "text": [
     [
      "Tårnet stod færdigt i 1642. På toppen har forskellige observatorier afløst hinanden. Det nuværende kom til knap tre hundrede år senere.",
      "k3 k4"
     ],
     [
      "En restaurering i 2026 gav endnu et tidslag. Kuppelen og dens underbygning kan forandres, selv om murcylinderen nedenunder stadig bestemmer, hvor meget plads der er.",
      "k4 k0"
     ]
    ],
    "tip": "Se kuplen alene og sæt den tilbage på platformen. Hvilke andre cirkler kan du finde på tårnet?",
    "label": "Undersøg kuplen",
    "quiz": [
     "Hvornår kom det nuværende observatorium til?",
     [
      "1642",
      "1929",
      "2026"
     ],
     1,
     "I 2026 blev bygningen fra 1929 restaureret."
    ],
    "inside": false
   }
  ]
 },
 {
  "id": "legohouse",
  "title": "LEGO House",
  "short": "LEGO House",
  "city": "Billund",
  "address": "Ole Kirks Plads 1, 7190 Billund",
  "xy": [
   507217.4,
   6176108.1
  ],
  "year": 2017,
  "yearNote": "Huset åbnede",
  "style": "Samtidsarkitektur",
  "architects": "BIG · Bjarke Ingels Group",
  "role": "Arkitekter",
  "tone": "sage",
  "alt": "Forskudte hvide bygningskroppe med farvede tagterrasser og otte runde ovenlys.",
  "intro": "Fra gaden ser du hvide sider. Fra luften ser du farver. Fra pladsen i midten kan du opdage, at taget på én del af huset er gulv for den næste.",
  "lead": "En by på taget",
  "paragraphs": [
   [
    "På grunden lå før Billunds rådhus. BIG placerede et overdækket torv på omkring 2.000 kvadratmeter midt i det nye hus. Her kan man komme forbi og mødes.",
    "k4 k7"
   ],
   [
    "Huset består af 21 hvide, forskudte volumener. De rager ud over hinanden og efterlader dele af tagene fri. De tiloversblevne tagflader bliver til udendørs opholdssteder.",
    "k3 k4"
   ],
   [
    "Allerøverst ligger Masterpiece Gallery. Otte runde ovenlys er fordelt i to rækker ligesom knopperne på en stor byggeklods. Her får figuren en opgave i en rigtig bygning.",
    "k4 k5"
   ]
  ],
  "years": [
   [
    "2014",
    "Seks grundsten af beton lægges i Billund.",
    "k6",
    "torv"
   ],
   [
    "2017",
    "LEGO House åbner den 28. september.",
    "k7",
    "zoner"
   ]
  ],
  "sources": {},
  "limitations": "De 21 volumener er grupperet efter lag og retning. Placeringer bygger på tagfelter i luftfoto og højdemodel. Farver, terrasser, etageadskillelser og torvet er fortolket. Udstillinger, kælder og det nøjagtige bæresystem er udeladt.",
  "mapcheck": "Kontrollen gælder de stablede volumener og trapper. Et lavt felt i det sydvestlige hjørne er udeladt, da det ikke fremstår som en høj bygningskrop i højdedataene. Sammenfaldet er 95,8 %.",
  "maprefs": "geo dhm k0 k4 k1",
  "stories": [
   {
    "id": "otte-cirkler",
    "title": "Hvorfor er der otte cirkler på taget?",
    "part": "lys",
    "kind": "Dagslys",
    "cover": "legohouse-1",
    "lead": "En lille klods og et stort hus har samme mønster på toppen. I huset lukker mønstret dagslys ind.",
    "text": [
     [
      "Arkitekterne brugte proportionerne fra en klods med to gange fire knopper, da de formgav den øverste udstillingssal. De otte knopper blev til runde ovenlys.",
      "k4"
     ],
     [
      "Nedenunder ligger Masterpiece Gallery med modeller skabt af entusiaster. De besøgende ser derfor de runde felter nedefra, mens man først kan genkende hele figuren oppefra.",
      "k4 k5"
     ]
    ],
    "tip": "Vend tagpladen, så de otte glasfelter vender mod dig. Tæl rækkerne, før du sætter den tilbage.",
    "label": "Tæl ovenlysene",
    "quiz": [
     "Hvad gør knopperne i den store tagfigur?",
     [
      "De lukker dagslys ind",
      "De bærer en bro",
      "De opsamler regnvand"
     ],
     0,
     "De er udformet som ovenlys over galleriet."
    ],
    "inside": false
   },
   {
    "id": "plads-paa-taget",
    "title": "Hvordan bliver et tag til et gulv?",
    "part": "terrasser",
    "kind": "Byliv",
    "cover": "legohouse-2",
    "lead": "Forestil dig en stak ens kasser. Skub den øverste lidt ud over kanten. Nu er et stykke af den nederste kasses låg frit.",
    "text": [
     [
      "På LEGO House danner sådanne forskydninger en række udendørs terrasser. Over de hvide facader får man et landskab af vandrette flader med plads til at bevæge sig og lege.",
      "k0 k3"
     ],
     [
      "Nede i byen er der et andet stort fælles rum. Pladsen midt i huset ligger under de forskudte bygninger og er med til at forbinde dem.",
      "k4"
     ]
    ],
    "tip": "Se mellemlaget alene. Vælg Vis i bygningen og skift til Lodret oppefra. Hvilke tagfelter kan du stadig få øje på?",
    "label": "Se terrasserne",
    "quiz": [
     "Hvad giver plads til en tagterrasse?",
     [
      "At gøre alle vægge højere",
      "At forskyde etagerne",
      "At lukke torvet"
     ],
     1,
     "Noget af taget nedenunder bliver frit, når den næste del forskydes."
    ],
    "inside": false
   }
  ]
 },
 {
  "id": "oesterlars",
  "title": "Østerlars Rundkirke",
  "short": "Østerlars",
  "city": "Østerlars",
  "address": "Vietsvej 25, 3760 Gudhjem",
  "xy": [
   879492,
   6130105
  ],
  "year": "ca. 1150–1200",
  "yearNote": "Omtrentlig datering",
  "style": "Romansk rundkirke",
  "architects": "Ukendt",
  "role": "Bygmester",
  "tone": "sage",
  "alt": "Hvidt, rundt kirkeskib med mørkt kegletag, støttepiller, våbenhus og et mindre kor.",
  "intro": "Hvor ville du placere døbefonten i en rund kirke? I Østerlars ligger et lille kapel inde i den søjle, der bærer hvælvet.",
  "lead": "En kirke inde i kirken",
  "paragraphs": [
   [
    "Kirkens egen præsentation daterer byggeriet til omkring 1150. Dansk Arkitektur Center skriver omkring 1200. Årstallet på kortet viser spændet mellem de to vurderinger.",
    "k4 k0"
   ],
   [
    "Kirken er den største af Bornholms fire rundkirker. Den runde mur omslutter endnu en ring, der ved gulvet opløser sig i seks piller. Mellem pillerne står døbefonten.",
    "k0 k3"
   ],
   [
    "Oven over kirkerummet er der yderligere to etager. Kirken har haft flere funktioner, men hverken tidspunktet for det store tags tilkomst eller alle detaljer om brugen kan fastslås.",
    "k3 k5"
   ]
  ],
  "years": [
   [
    "Ca. 1150–1200",
    "Opførelsen henføres til middelalderen. Den præcise datering er usikker.",
    "k4 k0",
    "rum"
   ],
   [
    "1325–50",
    "Den indre murcylinder får en fortællende frise af kalkmalerier.",
    "k3",
    "daab"
   ],
   [
    "1684",
    "Regnskaberne omtaler de store støttepiller.",
    "k3",
    "piller"
   ],
   [
    "1870",
    "Våbenhuset bliver grundigt ombygget.",
    "k3",
    "vaaben"
   ]
  ],
  "sources": {},
  "limitations": "Skibet, hvælvet og de syv støttepiller er tolket efter mål, billeder og kort. Korets og apsissens form er tilnærmet. Kalkmalerierne er markeret med farvebånd. Det fritstående klokketårn, store dele af inventaret og kirkegården er udeladt.",
  "mapcheck": "Her sammenlignes ydermur, øvre etager, kor, våbenhus og støttepiller. Den største forskel findes ved korets tag og apsis. Sammenfaldet er 89,6 %.",
  "maprefs": "geo dhm k0 k3 k4 k5",
  "stories": [
   {
    "id": "inde-i-soejlen",
    "title": "Et rum inde i en søjle",
    "part": "daab",
    "kind": "Konstruktion",
    "cover": "oesterlars-1",
    "lead": "Gå helt ind til døbefonten. Her står man midt i kirkens bærende konstruktion.",
    "text": [
     [
      "Fra en kirkebænk ser midten næsten ud som én tyk søjle. Nede ved gulvet kan man dog kigge tværs gennem den. Seks åbninger skaber forbindelse mellem det lille rum i midten og resten af kirken.",
      "k3"
     ],
     [
      "Kig op. Oven over åbningerne samles murværket igen i en cylinder. Her har menigheden kunnet følge en billedfortælling hele vejen rundt.",
      "k3 k5"
     ]
    ],
    "tip": "Skift ståsted fra midten til kirkebænkene. Prøv at tælle pillerne, og find farvebåndene over buerne.",
    "label": "Gå til døbefonten",
    "quiz": [
     "Hvad står mellem de seks piller?",
     [
      "Et orgel",
      "En døbefont",
      "En trappe til taget"
     ],
     1,
     "Det lille rum fungerer som dåbskapel."
    ],
    "inside": true
   },
   {
    "id": "syv-stoetter",
    "title": "Hvor gammel er en støttepille?",
    "part": "piller",
    "kind": "Kildekritik",
    "cover": "oesterlars-2",
    "lead": "En gammel regning kan fortælle, at noget fandtes på en bestemt dag. Den fortæller sjældent hele historien.",
    "text": [
     [
      "De store piller, som står uden på Østerlars, optræder i kirkens regnskaber i 1684. De kan være opført før den tid, og dele kan være ombygget siden.",
      "k3"
     ],
     [
      "Hvis man kun så bygningen ovenfra, kunne man tro, at alle piller var sat efter en præcis plan. Drej modellen. Der er stor forskel på, hvor tæt de står.",
      "k3 geo"
     ]
    ],
    "tip": "Find den brede støtte ved koret og sammenlign den med de smallere på den modsatte side.",
    "label": "Tæl støttepillerne",
    "quiz": [
     "Hvad viser omtalen i 1684?",
     [
      "At kirken blev indviet da",
      "At alle piller er lige gamle",
      "At støttepiller fandtes på det tidspunkt"
     ],
     2,
     "De kan være både ældre og senere ombygget."
    ],
    "inside": false
   }
  ]
 },
 {
  "id": "rubjerg",
  "title": "Rubjerg Knude Fyr",
  "short": "Rubjerg Knude",
  "city": "Lønstrup",
  "address": "Rubjerg Knude, 9480 Løkken",
  "xy": [
   546540,
   6367639
  ],
  "year": 1900,
  "yearNote": "Lyset blev tændt",
  "style": "Fyrtårn",
  "architects": "F. A. Bold",
  "role": "Fyrvæsenets bygmester",
  "tone": "sand",
  "alt": "Det firkantede fyrtårn i klitten med rød lanterne og hvid altan.",
  "intro": "Først skjulte sandet lyset. Så kom havet for tæt på tårnet. De to begivenheder ligger et halvt århundrede fra hinanden.",
  "lead": "En bygning på vandring",
  "paragraphs": [
   [
    "Da flammen blev tændt i december 1900, kunne den ses mere end 42 kilometer ude i Vesterhavet. På land stod tårnet dengang omkring 200 meter fra kanten.",
    "k1"
   ],
   [
    "Sandet samlede sig ved de planter og grene, man brugte til at holde det på plads. Til sidst blev klitten så høj, at den begrænsede udsynet til lyset. Fyret blev slukket i 1968.",
    "k1"
   ],
   [
    "I 2019 blev hele tårnet flyttet. Naturstyrelsens turguide omtaler cirka 80 meter. Meddelelsen efter flytningen opgiver 70 meter. Tidslinjen følger meddelelsen fra genåbningen.",
    "k1 k4"
   ]
  ],
  "years": [
   [
    "1900",
    "De første søfolk kan se lyset fra det nye fyr.",
    "k1",
    "lanterne"
   ],
   [
    "1968",
    "Sandflugten gør det vanskeligt at se lyset. Fyret slukkes.",
    "k1",
    "mur"
   ],
   [
    "2016",
    "En ny trappe åbner vejen til udsigten.",
    "k2",
    "trappe"
   ],
   [
    "2019",
    "Den 22. oktober flyttes tårnet 70 meter ind i landet.",
    "k4",
    "fod"
   ],
   [
    "2025",
    "Naturstyrelsen fortæller om en ny trappe og en installation i lanternen.",
    "k0",
    "galleri"
   ]
  ],
  "sources": {},
  "limitations": "Fyret er vist efter flytningen med blik for indretningen fra 2016. Trappens løb, de små åbninger, lanternens indre og klitten er fortolket. Projektet om en ny trappe fra 2025 er ikke gengivet. Spidsen går op over taghætten.",
  "mapcheck": "Kortet viser tårnkroppen uden fundament, dørtrin og altan. Stedet er sat efter tårnets aktuelle bygningsomrids. Sammenfaldet er 94,3 %.",
  "maprefs": "geo dhm k1 k3 k4",
  "stories": [
   {
    "id": "fyr-paa-farten",
    "title": "Hvordan flytter man et fyr?",
    "part": "fod",
    "kind": "Kysten",
    "cover": "rubjerg-1",
    "lead": "Den 22. oktober 2019 flyttede en hel bygning. Den var stadig samlet, da den nåede frem.",
    "text": [
     [
      "Havet havde gennem årtier bragt skrænten tæt på murene. Man valgte at flytte tårnet ind over sandet på en midlertidig bane. Løsningen krævede, at man først fik adgang til foden under murværket.",
      "k1 k4"
     ],
     [
      "Selv to tekster fra Naturstyrelsen giver lidt forskellige afstande. Den ene fortæller, hvad der skulle ske. Meddelelsen fra november 2019 beskriver den udførte flytning som 70 meter.",
      "k1 k4"
     ]
    ],
    "tip": "Se fundamentet alene, og vælg derefter Vis i bygningen. Læg mærke til, hvor lille en del af fyrets højde foden udgør.",
    "label": "Se fundamentet",
    "quiz": [
     "Hvad blev flyttet i 2019?",
     [
      "Kun glasrummet",
      "Hele tårnet",
      "Kun klitten"
     ],
     1,
     "Tårnet blev flyttet samlet længere ind på land."
    ],
    "inside": false
   },
   {
    "id": "lyset-forsvandt",
    "title": "Da klitten voksede over lyset",
    "part": "lanterne",
    "kind": "Lys og landskab",
    "cover": "rubjerg-2",
    "lead": "Et fyr virker kun, hvis der er frit udsyn mellem lyset og skibet.",
    "text": [
     [
      "Fyrfolkene skulle blandt andet holde linseapparatets urværk i gang. Det skulle trækkes op hver tredje time. Udenfor måtte de kæmpe med sandet.",
      "k1"
     ],
     [
      "Grenene, som skulle binde sandet, fik det også til at hobe sig op. Efter slukningen i 1968 stod murene tilbage. Mange år senere kunne besøgende gå op i tårnet og opleve højden på egen krop.",
      "k1 k2"
     ]
    ],
    "tip": "Drej glashuset. Følg en tænkt vandret linje ud gennem en rude, og forestil dig klitten vokse op foran den.",
    "label": "Undersøg lanternen",
    "quiz": [
     "Hvorfor mistede fyret sin funktion i 1968?",
     [
      "Klitten skjulte lyset",
      "Trappen blev flyttet",
      "Tårnet var væltet"
     ],
     0,
     "Sandet begrænsede lysets rækkevidde til søs."
    ],
    "inside": false
   }
  ]
 }
]);
// Slut på samlingen fra SolidCraft
