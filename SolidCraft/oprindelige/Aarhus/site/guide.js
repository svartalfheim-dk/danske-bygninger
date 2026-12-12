export const links={
 historie:['Aarhus Kommune · Rådhusets historie','https://aarhus.dk/om-kommunen/aarhus-raadhus/historien-om-aarhus-raadhus/'],
 byraad:['Aarhus Kommune · Byrådssalen','https://aarhus.dk/demokrati/politik/byraadet/byraadsmoeder/byraadssalen'],
 klokker:['Aarhus Kommune · Klokkespillet','https://aarhus.dk/om-kommunen/aarhus-raadhus/aarhus-raadhus-klokkespil/'],
 arkiv:['Aarhus Stadsarkiv · Historien om et rådhus','https://stadsarkiv.aarhus.dk/nyheder/2026/ugens-aarhushistorie-historien-om-et-raadhus'],
 foto:['Arkitekturbilleder · Facader og rum','https://www.arkitekturbilleder.dk/bygning/aarhus-raadhus'],
 trap:['Trap Danmark · Aarhus Rådhus','https://trap.lex.dk/Aarhus_R%C3%A5dhus'],
 ur:['Aarhus Rådhus · Mål på uret','https://da.wikipedia.org/wiki/Aarhus_R%C3%A5dhus'],
 maengde:['Trap, 5. udgave · Bygningens opdeling','https://trap5.lex.dk/by/aarhus-aarhus-amt/'],
 plan:['UPC · Grundplan, side 26 (PDF)','https://pa.upc.edu/es/media/pdfassignatures/24_cuaderno_maestrosnordicos_r.pdf#page=26'],
 kort:['Aarhus Kommune · Bygningsoversigt (PDF)','https://aarhus.dk/media/s3llt5lz/2024-0092-2025-08-20-gennemgang-af-byggeprojekter-aarhus-raadhus.pdf?format=noformat#page=10'],
 opstalt:['A&AePortal · Opstalt og etageplaner','https://aaeportal.com/images/83097/aarhus-city-hall-principal-elevation-and-plans-of-the-first-and-second-floors'],
 vektor:['GeoDanmark Vektor · Vilkår','https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/'],
 dhm:['Klimadatastyrelsen · Danmarks Højdemodel','https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/'],
 cc:['Creative Commons · CC BY 4.0','https://creativecommons.org/licenses/by/4.0/deed.da']
}
export const sections=['Tårnet','De tre fløje og indgangen','Tagene og dagslyset','Byen omkring huset','Inde på rådhuset']
export const info={}
function del(key,group,delta,fact,lead,note,sources,room){
 info[key]={group,delta,fact,lead,note,sources:sources.split(' '),room}
}
del('ramme',0,[36,0,6],'60 m · 12 søjler i modellen','Tårnet kom til bagefter','Jacobsen og Møller vandt konkurrencen med et rådhus uden tårn. Aarhusianerne ville have et vartegn. Arkitekterne tegnede en åben ramme af beton, så himlen kan ses mellem søjlerne over urene.','historie maengde foto')
del('kerne',0,[16,2,2],'Seks balkoner rundt om kernen','Et tårn inde i tårnet','Kig mellem betonsøjlerne. Inderst står en smal, lukket stamme. Mellem stammen og den ydre ramme løber altanerne hele vejen rundt. Træk delene fra hinanden for at se forskellen.','trap foto')
del('sydur',0,[42,-19,7],'7 m i diameter','Hvad er klokken?','Uret vender mod Banegårdspladsen. De to sorte visere er cirka 2½ og 3 meter lange. I modellen står de på ti minutter over ti. Drej skiven til siden for at se, hvor langt viserne sidder foran skiven.','ur foto')
del('nordur',0,[43,21,6],'Den anden af to urskiver','Samme tid fra den anden side','Fra Rådhuspladsen ser man den anden urskive. De to ure sidder på modsatte sider af den åbne ramme, så man kan aflæse tiden fra begge ender af Park Allé.','trap foto')
del('spil',0,[36,0,21],'48 klokker · 8 til 2.240 kg','Byens tungeste instrument','Ved renoveringen i 2017 fik klokkespillet sit nuværende antal klokker. Drej delen, så du ser op under taget. Antallet er gengivet i modellen, mens størrelserne og de syv rækker er en fortolkning.','klokker')
del('hoved',1,[-10,15,0],'Indviet i juli 1941','Glas midt i marmoret','Gavlen mod Frederiks Allé afslører husets store rum. Kontorerne langs facaderne omslutter en høj hal, hvor dagslyset kan trænge ind gennem den store glasvæg. Løft taget for at finde den.','arkiv plan maengde','hal')
del('hoej',1,[-4,-9,0],'Seks etager mod Park Allé','Hvorfor hedder den Panoptikon?','Se ned gennem det lange tagvindue. Her ligger kontorerne på hver side af en åben gang med svalegange i flere etager. Fra den ene etage kan man se, hvad der sker på de andre.','maengde kort foto')
del('lav',1,[11,-23,0],'Tre etager · afrundet tag','Fløjen ændrer højde','Følg husrækken fra tårnet mod Banegårdspladsen. Her bliver huset lavere, og de mange små vinduer afløses af brede, høje glasfelter. Se på gavlen for at finde tagets svage bue.','maengde foto kort')
del('indgang',1,[20,16,2],'Rådhuspladsen 2','Et tag over de besøgende','Søjlerne foran dørene fortsætter op forbi balkonen. Bag de tre store vinduespartier ligger byrådssalen. Under balkonen træder man ind i trafikhallen.','plan opstalt foto','trappe')
del('tag',2,[-17,19,40],'Grønne kanter langs facaden','Byens ønske om et synligt tag','I de tidlige tegninger var taget fladt. Da byens borgere og politikere ønskede et mere markant rådhus, blev taget hævet. De skrå kanter skjuler i dag meget af det, der sker midt på taget.','historie foto')
del('shed',2,[-19,18,50],'Fire buer over hallen','Lys mellem hvælvene','Se på taget fra siden. Hvert felt har en buet profil. De høje vinduer under buerne leder lyset ned i Rådhushallen, hvor de hvide bjælker gentager mønstret fra taget.','foto plan','hal')
del('lys',2,[-10,17,52],'Et gitter af glas','Dagslys over den runde trappe','Her bliver lyset spredt over en bredere flade. Stil dig ved trappen, og kig op. Sammenlign det firkantede net med hvælvene over nabohallen.','foto plan','trappe')
del('stribe',2,[-4,-9,14],'Langsgående ovenlys','Et vindue, der følger gangen','Glasbåndet følger kontorgangen næsten fra gavl til gavl. Løft det af og kig ned på rækkerne af døre og de smalle svalegange.','foto maengde')
del('bue',2,[11,-23,14],'Kobber over lavfløjen','En næsten flad bue','Zoom ind på kanten af taget. De smalle false følger kobberpladerne. Ved tårnet får tagfladen et indhak, så den kan møde den høje fløj.','foto kort')
del('park',3,[-29,-7,0],'Tidligere Søndre Kirkegård','Et rådhus på en kirkegård','Området havde været byens kirkegård. Arkitekterne fik en grund, hvor en park kunne ligge op ad kontorerne. I modellen er stier og trækroner forenklet, så man kan se parkfacaden.','historie trap')
del('plads',3,[0,62,0],'Foran hovedindgangen','To forskellige ankomster','På pladsen går man direkte til hovedtrappen. På Park Allé ligger gaden lavere, så man kan se en ekstra række vinduer under indgangsniveauet. Terrænet er vist i forenklede trin.','plan foto dhm')
del('spring',3,[25,-14,0],'Agnete og Havmanden','Hvor ender rådhuset?','Ved den lave gavl åbner gaden sig omkring springvandet med Agnete og Havmanden. De to små former i modellen markerer skulpturen. Bassinet viser, hvordan figurerne samler pladsen foran gavlen.','trap foto')
del('hal',4,[-45,17,26],'60.000 parketstave i to haller','Et gulv fra mosen','Rådhushallen og vandrehallen har tilsammen godt 1.000 m² gulv af moseeg fra Silkeborgegnen. Noget af træet er op til 7.000 år gammelt. Kig op fra det mørke gulv mod de lyse altaner.','historie foto')
del('trappe',4,[4,11,27],'Trapper i to retninger','Følg den runde åbning','Fra trafikhallen fører en buet trappe ned i parterret, mens en ligeløbstrappe fører op mod byrådssalen. Læg mærke til, hvordan gelænderet tegner cirklen i gulvet.','plan foto')
del('raad',4,[35,6,38],'Et bykort på 250 m²','Aarhus under fødderne','I den rigtige sal forestiller gulvtæppet byen Aarhus. Det består af otte millioner garnender. Cubamahogni dækker væggene, hvor tidligere borgmestre ser ned på mødebordene. Mønster og portrætter er antydet her.','byraad foto')
export const route=[
 ['ramme','Et omstridt vartegn','I 1937 vandt Arne Jacobsen og Erik Møller konkurrencen om det nye rådhus. Først efter en offentlig debat fik bygningen sit tårn. Se, hvor lidt af himlen betonskelettet tager.','historie arkiv'],
 ['sydur','Tiden i byen','Arkitekterne lod de store skiver sidde uden på søjlerne. Drej denne skive om på kanten. Hvordan ser syv meter ud, når tykkelsen er så lille?','foto ur'],
 ['spil','Tid i toner','Kig op i klokkespillet nedefra. Den letteste klokke vejer otte kilo. Den tungeste vejer 280 gange så meget.','klokker'],
 ['hoved','Marmor fra Norge','Marmoret kom fra Porsgrunn. På grund af en isvinter måtte det første skib sætte sin last i land i Grenå. En senere leverance kom med tog.','historie'],
 ['hal','Moseeg fra Silkeborg','Vælg at stå i rummet. Kig ned mod gulvet og op mod buerne, der bringer dagslyset helt ind i hallen. Den mørke moseeg blev fundet under tørvegravning.','historie foto'],
 ['trappe','Messing ved hånden','Lad blikket følge trappens kurve. Hvis man lagde husets indvendige messinggelændere i forlængelse af hinanden, ville de måle omkring 1,6 kilometer.','historie'],
 ['raad','Byrådets møbler','Hans J. Wegner var med til at tegne rådhusets inventar. I byrådssalen mødes møblerne og et bykort i form af et stort tæppe. Kig ned på det fra oven.','historie byraad']
]
