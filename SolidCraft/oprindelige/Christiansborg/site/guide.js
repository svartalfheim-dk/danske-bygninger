export const links={
 slot:['Folketinget · Rundt på Christiansborg','https://www.ft.dk/Folketinget/~/media/PDF/publikationer/Informationsark/Christiansborg/Rundt_paa_christiansborg.ashx'],
 his:['Folketinget · Christiansborgs historie','https://www.ft.dk/folkestyret/folketinget-og-christiansborg/christiansborgs-historie'],
 tower:['Folketinget · Tårnets historie','https://www.ft.dk/da/taarnet/historien'],
 room:['Folketinget · Om Folketingssalen','https://www.ft.dk/folketingssalen/om-folketingssalen'],
 hall:['Den Kongelige Samling · Riddersalen','https://denkongeligesamling.dk/christiansborg-slot/sale-rum/riddersalen/'],
 arch:['Lex · Christiansborg Slot','https://lex.dk/Christiansborg_Slot'],
 bridge:['Lex · Marmorbroen','https://lex.dk/Marmorbroen'],
 ride:['Kongehuset · Kareter og heste','https://www.kongehuset.dk/kongelige-samlinger/kareter-og-heste'],
 church:['Kend København · Slotskirken','https://www.hovedstadshistorie.dk/slotsholmen/christiansborg-slotskirke/'],
 teater:['Teatermuseet · Hofteatrets historie','https://www.hofteatret.dk/node/66'],
 stald:['Den Kongelige Samling · De Kongelige Stalde','https://denkongeligesamling.dk/christiansborg-slot/rundvisninger/privat-rundvisning-de-kongelige-stalde/'],
 luft:['Folketinget · Situationsplan, figur 1','https://www.ft.dk/-/media/sites/ft/pdf/folkestyret/folketinget-og-christiansborg/nye-rammer/folketingets-nye-rammer_konkurrenceprogram-2023.pdf#page=3'],
 fotos:['Folketinget · Christiansborg udefra','https://www.ft.dk/da/billeder_fra_christiansborg/christiansborg_udefra'],
 trap:['Trap Danmark · Slotte og palæer','https://trap5.lex.dk/kapitel/slotte-og-palaeer-iii-statsforvaltning-arkitektur-og-historie/'],
 kk:['Københavns Kommune · Bymodel 2013, CC BY','https://www.opendata.dk/city-of-copenhagen/kobenhavn-3d-bymodel'],
 geo:['GeoDanmark · Vektor','https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/'],
 dhm:['Danmarks Højdemodel · Terræn og overflade','https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/'],
 foto:['Dataforsyningen · Skråfoto','https://docs.dataforsyningen.dk/skraafoto'],
 fbb:['Kulturarv · Christiansborg Slot 1','https://www.kulturarv.dk/fbb/bygningvis.pub?bygning=3150373']
}
export const sections=['Hovedslottet','Kirken og forbindelserne','Ridebaneanlægget','Mod kanalen','Inde på slottet']
export const info={}
function part(id,group,delta,fact,lead,note,sources,room){
 info[id]={group,delta,fact,lead,note,sources:sources.split(' '),room}
}
part('taarn',0,[0,0,45],'106 meter','Tre kroner på toppen','Da slottet stod færdigt i 1928, havde Thorvald Jørgensen kun fået råd til én krone. Først i 1934 kom de to sidste på. Zoom ind på spiret og se, hvordan de tre kroner bliver mindre opad.','tower')
part('kongeport',0,[0,68,22],'1907–1928','En ældre port i et nyt slot','Midt i granitfacaden ligger Kongeporten. Portrummet går tilbage til C.F. Hansens andet Christiansborg. Se facaden fra Slotspladsen. Oven over porten ligger Tronsalens balkon, hvorfra en ny regent udråbes.','slot trap')
part('nord',0,[-38,6,16],'Kongehuset og Højesteret','Et festlokale vender mod gården','Kongefløjen rummer de kongelige repræsentationslokaler. Riddersalen vender ind mod gården, mens Højesteret har lokaler i den del af fløjen, der vender ud mod Ridebanen.','slot hall trap','ridder')
part('syd',0,[38,6,16],'Folketinget','Et slot bliver parlament','I 1848 fik den nye lovgivende forsamling den søndre fløj af det daværende slot. I det nuværende Christiansborg ligger Folketingssalen ud mod Slotspladsen. Vandrehallen forbinder den med den tidligere Landstingssal.','slot room','salen')
part('gaard',0,[0,-14,8],'Tre fløje','Den åbne side af slottet','Stil dig ved gitteret i tankerne og se ind mod tårnet. Det første Christiansborg havde en høj fløj her. Efter branden i 1794 åbnede C.F. Hansen gården mod Ridebanen. I dag kan man se fra hestene til Kongeporten.','arch trap')
part('plads',0,[0,90,4],'Frederik 7.','En konge til hest','Rytterstatuen på pladsen viser Frederik 7., der underskrev grundloven i 1849. Den anden rytter på modellen står på den modsatte side af slottet og forestiller Christian 9.','slot fotos')
part('kirke',1,[-79,9,10],'Indviet i 1826','Kirken der overlevede','C.F. Hansens klassicistiske slotskirke overlevede slotsbranden i 1884. I 1992 satte en raket ild til kirken under karnevallet. Efter fem års genopbygning kunne man igen træde ind mellem de fire joniske søjler.','church slot')
part('kuppel',1,[-79,9,52],'Klassicisme','Se mod Rom','Slotskirken har en rund kuppel inspireret af Pantheon i Rom. Skil bygningerne ad, og se den lave hvælving og den runde mur, som bærer den. Muren kaldes en tambur.','church')
part('kirkgang',1,[-66,82,34],'Prins Jørgens Gård','Fra slottet til kirken','Den lave løngang forbinder hovedslottet med Slotskirken. Se fra Slotspladsen, hvordan den gentages på den modsatte side af hovedbygningen. Forbindelserne er med til at gøre det store anlæg symmetrisk.','luft slot')
part('minister',1,[69,51,24],'Rigsdagsgården','På tværs af gården','Ministergangen forbinder slottet med bygningerne ved det tidligere Gehejmearkiv. Kig gennem porten fra Slotspladsen. På den anden side ligger Rigsdagsgården og indgangen til Folketinget.','luft slot')
part('ret',1,[-69,-11,11],'Prins Jørgens Gård','Et genbrugt indgangsparti','Ved hjørnet mellem slottet og staldene findes Højesterets indgang. Thorvald Jørgensen brugte dele fra det andet Christiansborg i den nye bygning. Se, hvordan de lyse søjler står foran den mørkere slotsfløj.','slot luft')
part('passage',1,[70,-9,10],'Rigsdagsgården','Mellem to gårdrum','Her lukker Forbindelsesbygningen Rigsdagsgården mod sydvest. Følg den fra Folketingsfløjen mod det tidligere rigsarkiv. På turen krydser den begyndelsen af Søndre Ridebanefløj.','luft')
part('bane',2,[0,-40,4],'Christian 9.','Midt mellem hestene','På Ridebanen træner Kongehusets heste. Rytterstatuen af Christian 9. står på slottets midterakse. Drej modellen, så du ser hen over Marmorbroen. Statuen, gitteret og tårnet kommer til at stå på række.','ride fotos')
part('ridehus',2,[-73,-50,13],'20 × 60 meter indvendigt','Et højt rum til ridning','Ridehuset på nordsiden er bygget til, at hestene kan trænes under tag. Den lange, høje tagflade fortæller om det store åbne rum. På den anden side af Ridebanen fik en bygning med næsten samme ydre en helt anden funktion.','ride slot')
part('teater',2,[73,-50,13],'Hofteatret fra 1767','Teater over staldene','Christian 7. fik indrettet en teatersal oven over staldene i Søndre Ridebanefløj. Salen blev bygget om i 1842 og huser i dag Teatermuseet. Indgangen er i buegangen ud mod Ridebanen.','teater slot')
part('nordstald',2,[-80,-31,10],'1700-tallet','Fra retten til ridehuset','Følg den lave fløj fra Højesterets indgang. Først er buegangen trukket tilbage. Ved hjørnet runder muren blødt ud til Ridehuset. Denne del af anlægget stammer fra det første Christiansborg.','ride luft')
part('sydstald',2,[80,-31,10],'De Kongelige Stalde','Heste, seletøj og kareter','Den søndre staldfløj indgår i det anlæg, hvor Kongehuset stadig har heste og kareter. Før bilerne var staldene en vigtig del af den daglige transport til og fra slottet. Se den lave række buer foran stalden.','stald ride')
part('buenord',3,[-60,-80,10],'Fra det første slot','Stalden bøjer af','Den krumme nordre fløj fører blikket fra Ridehuset ind mod portpavillonerne. Kig ovenfra og følg rygningen på kobbertaget. Den er krum som muren under den.','ride bridge')
part('buesyd',3,[60,-80,10],'To slotsbrande','Den gamle ramme står endnu','Sammen med den nordre bue har denne fløj overlevet brandene i 1794 og 1884. Fra luften kan du se, hvordan de to staldfløje omfavner Ridebanen og samler indkørslen ved kanalen.','ride arch')
part('pavnord',3,[-27,-89,7],'Omkring 1745','En port i rokoko','Nicolai Eigtved tegnede pavillonerne ved indkørslen til det første Christiansborg. De flankerer den brede passage over broen. Kig efter den lille gangport gennem selve pavillonen.','slot bridge')
part('pavsyd',3,[27,-89,7],'Omkring 1745','En pendant ved kanalen','Den søndre pavillon spejler den nordre på den anden side af broen. Prøv at dreje om på kanalsiden. Over buen sidder et udsmykket topstykke, her vist som en forenklet silhuet.','slot bridge')
part('bro',3,[0,-115,2],'Frederiksholms Kanal','Den oprindelige hovedindkørsel','Tre lave buer fører Marmorbroen over kanalen. Broen og pavillonerne dannede den fornemme ankomst til det første Christiansborg. Drej broen om på siden for at se hvælvene og medaljonerne på pillerne.','bridge slot')
part('ridder',4,[0,0,0],'40 × 14 × 10 meter','Tusind år langs væggene','I Riddersalen kan der dækkes op til 400 gæster. De 17 gobeliner af Bjørn Nørgaard fortæller danmarkshistorie i billeder. Her markerer farvefelter gobelinerne. Mønstre, placering og lysekroner er fortolkninger.','hall slot')
part('salen',4,[0,0,0],'179 medlemmer','Hvorfor en hestesko?','Bordene følger en hestesko omkring formanden, der sidder foran vinduerne mod Slotspladsen. Herfra kan formanden se alle medlemmerne. Modellen viser princippet i salens indretning. Stoleantal, afstande og loger er illustrative.','room')

// Supplerende billed- og tegningskilder. De åbner i et selvstændigt faneblad.
links.tegning=['Den Kongelige Samling · Plan fra 1731 og facader fra 1732','https://denkongeligesamling.dk/samlingen/hm-kongens-haandbibliotek/tegninger-tryk/det-foerste-christiansborg/']
links.konk=['Arkitektforeningen · Skitsekonkurrencen 1904','https://user-9y8ca5x.cld.bz/ChristiansborgsGenopforelse-1904/1']
links.rig=['Rigsdagen på Christiansborg · 1926','https://user-9y8ca5x.cld.bz/RigsdagenPaaChristiansborg-1926']
links.licens=['Creative Commons Navngivelse 4.0','https://creativecommons.org/licenses/by/4.0/deed.da']
export const route=[
 ['bro','Det første slot · 1700-tallet','Forestil dig en karet på vej over broen. Fra den anden bred havde man udsyn til en hel slotsfløj på tværs af den gård, der i dag står åben. I Kongens Håndbibliotek kan du se et tidligt forslag til facaden.','tegning arch'],
 ['teater','Det første slot · 1767','På hver sin side af Ridebanen ligger to næsten ens huse med høje tage. I det ene trænede man heste. I det andet lod Christian 7. arkitekten Nicolas-Henri Jardin bygge et teater. De første tilskuere så en sal i grå, blå og gyldne farver.','teater ride'],
 ['kirke','Det andet slot · 1826','Ved branden i 1794 gik det første hovedslot tabt. C.F. Hansen tegnede det næste. På hans kirke sidder et lille tempelmotiv foran den store, næsten glatte mur. Kig efter den trekantede gavl over de fire søjler.','his church'],
 ['ret','Fra andet til tredje slot · 1884','I 1884 brændte hovedslottet igen. Man kan stadig finde levn fra C.F. Hansens slot flere steder. Her er selve bygningen tegnet af Thorvald Jørgensen, mens han genbrugte det ældre indgangsparti.','slot his'],
 ['taarn','Det tredje slot · 1907–1928','Hvad ville du have sat øverst på et nyt slot? I 1904 kunne arkitekterne give deres bud. Se konkurrencens tegninger under kilderne, og drej derefter rundt om Thorvald Jørgensens tårn. De tre kroner blev først fuldtallige i 1934.','konk tower'],
 ['salen','Det tredje slot · Rigsdagen','I 1918 kunne Rigsdagen tage de nye lokaler i brug. Stil dig i midtergangen og se frem mod formandens plads. Vend så blikket op mod tilhørerpladserne. Man kan følge en debat fra flere niveauer i salen.','his room rig'],
 ['ridder','Det tredje slot · Kongehuset','Prøv til sidst at kigge ned. De sort-hvide fliser er ældre end salen og kommer fra Kunstkammerbygningen. På væggene fortæller gobelinerne om Danmark gennem tusind år. Her finder man flere tiders historie i samme rum.','slot hall']
]
