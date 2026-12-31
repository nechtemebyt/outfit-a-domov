// Šatníky: každá příležitost má vlastní kolekci.
// Řádek: místo model rod název | styly | barvy. Barva: kód[/vzor/kód vzoru][+doplňková barva], hvězdička = dárkový kousek z přehlídek.
// Styly: e elegantní, p pohodlné, r roztomilé, s sportovní, t teplé, o odvážné, k klasické, l letní
export const SATNIKY = {
  skola: `
vrch tee n tričko |pk| bil bil/pruhy/mod
vrch tee_heart n tričko se srdíčkem |rp| pud+mal
vrch tee_big n volné tričko |ps| sal cer*
vrch shirt f košile |k| bil neb/svisle/bil
vrch vest_shirt f košile s vestou |kr| bez+bil nam+bil*
vrch tie_shirt f košile s kravatou |ko| bil+vin*
vrch hoodie f mikina s kapucí |ps| lev sed
vrch sweatshirt f mikina |ps| hor
vrch sweater m svetr |tp| kre vin/karo/hor*
vrch turtle m rolák |tk| cer
spodek pleat f skládaná sukně |kr| cerv/karo/nam sed/karo/cer nam*
spodek aline f áčková sukně |kr| kar
spodek jeans p džíny |pk| dzi dzt
spodek wide p široké kalhoty |pk| bez
spodek cargo p kapsáče |ps| oli*
spodek joggers p tepláky |sp| sed
saty pinafore p šatovky |rk| nam+bil vin/karo/hor+bil*
saty dungarees p lacláče |pr| dzi
bunda blazer n sako |ek| nam bez/karo/hne*
bunda denim f džínová bunda |po| dzi
bunda cardigan m svetřík |pr| cerv
bunda varsity f univerzitní bunda |so| nam+bil vin+kre*
boty sneakers p tenisky |ps| bil ruz
boty loafers p mokasíny |k| hne+bil
boty maryjane p střevíčky s páskem |rk| cer
boty hightops p kotníkové tenisky |so| cerv
boty chunky p masivní boty |o| cer*
nohy kneesocks p podkolenky |kr| bil nam/pruhy/bil*
taska backpack m batoh |ps| hor mal*
taska books p učebnice |k| mod+zlu
taska tote f plátěná taška |p| kre+mod
hlava beret m baret |k| vin
hlava bow f mašle |r| nam
oci glasses p kulaté brýle |k| hne
krk bowtie m motýlek |k| cerv*`,
  maturita: `
saty ballgown f plesová róba |er| cerv+cerv neb+bil sma+sma*
saty princess f princeznovská róba |er| ruz+pud lev+bil zla+kre*
saty mermaid f róba mořské panny |eo| sma+sma vin+vin zla+zla*
saty offgown f róba se spadlými rameny |e| nam+zla mal+zla
saty greekgown f řecká róba |e| bil+zla mat+zla
saty velvetgown f sametová róba |ek| cer+zla vin+zla*
saty gown f saténová róba |e| kra+stri pud+zla
saty haltermaxi f róba za krk |eo| tyr+zla cerv+zla
saty puffdress p koktejlky s balonovými rukávy |r| pud+mal
saty partysuit m společenský overal |eo| cer+zla bil+zla*
vrch corset m korzet |eo| bil cer vin*
vrch halter m saténový top za krk |e| zla sma
vrch cami n saténové tílko |e| stri lev
vrch offshoulder m top s odhalenými rameny |er| cer pud
vrch peplum f halenka s volánem |er| kra+stri cerv+zla*
spodek maxi f dlouhá sukně |e| cer ruz sma
spodek sequin_skirt f flitrová sukně |eo| zla stri*
spodek circle f kolová sukně |r| cerv
spodek tutu f tylová sukně |r| lev pud
bunda bolero n bolerko |e| bil stri
bunda furjacket m kožíšek |eo| kre cer*
bunda tuxedo n smokingové sako |ko| cer+bil
boty flats p lodičky |e| zla stri cerv cer
boty ballet p baletní střevíčky |r| pud
boty ankleboots p kotníkové kozačky |o| cer
ruce gloves_long p dlouhé rukavičky |e| bil cer cerv*
ruce bracelets p náramky |e| zla
krk necklace m náhrdelník |e| zla+cerv stri+neb
krk pearls p perly |ek| bil
krk statement m honosný náhrdelník |eo| zla+sma*
krk choker m obojek s kamínkem |o| cer+stri
usi ear_gem p náušnice s kamínky |e| stri+neb zla+cerv
usi ear_pearl p perlové náušnice |ek| zla+bil
hlava tiara f korunka |er| stri+neb zla+cerv*
hlava starclips p hvězdičkové sponky |r| zla
hlava gradcap f maturitní čepice |k| cer+zla
taska clutch n psaníčko |e| zla+bil stri+bil cer+zla
taska bouquet f kytice |r| ruz+bil cerv+zla*`,
  vecirek: `
saty sequin_mini p flitrové šaty |oe| zla stri fuc*
saty feather_mini p šaty s peříčky |oe| cer+cer ruz+pud bil+bil*
saty velvet_mini p sametové šaty |e| sva sma
saty slip p saténové minišaty |eo| cerv+cerv cer+zla
saty puffdress p šaty s mašlí |r| fuc+cer
saty partysuit m večírkový overal |oe| kra+stri fuc+zla*
vrch corset m korzet |o| cer mal
vrch cami n třpytivé tílko |o| stri fia
vrch halter m top za krk |o| zla tyr
vrch offshoulder m top s odhalenými rameny |or| bil cerv
vrch tee_crop n krátké tričko |ps| cer/hvezdy/zla
spodek sequin_skirt f flitrová sukně |oe| fia zla cer*
spodek leather_skirt f koženková sukně |o| cer cerv*
spodek tiered_mini f volánová minisukně |ro| fuc
spodek hotshorts p kraťásky |o| cer
spodek flares p zvonáče |o| bil cer/leo/zla*
bunda biker f křivák |o| cer mal*
bunda furjacket m kožíšek |oe| ruz bil
bunda cropjacket f krátká bunda |o| stri
boty flats p lodičky |e| cer stri
boty kneeboots p vysoké kozačky |o| cer bil*
boty ankleboots p kotníkové kozačky |o| zla cerv
nohy tights p punčochy |ek| cer cer/puntiky/sed
ruce gloves_long p dlouhé rukavičky |eo| cer
ruce bracelets p náramky |o| stri
krk choker m obojek |o| cer+cerv
krk statement m honosný náhrdelník |oe| stri+fuc
usi hoops p kruhové náušnice |o| zla stri
usi ear_star p hvězdičkové náušnice |ro| zla+zla
hlava catears p kočičí ouška |ro| cer+ruz*
hlava starclips p hvězdičkové sponky |r| stri
oci sun_heart p srdíčkové brýle |ro| cerv+mal
oci sun_cat p kočičí brýle |o| cer+cer*
taska clutch n psaníčko |e| stri+bil fuc+zla
taska heartbag f srdíčková kabelka |r| cerv+zla
taska balloons p balónky |r| ruz+zla+tyr*`,
  piknik: `
saty sundress p šaty s kolovou sukní |rl| ruz/puntiky/bil+mal zlu/kytky/kor+hor neb/gingham/bil+bil
saty tiered_dress p volánové šaty |rl| bil mer/kytky/cerv*
saty wrapdress p zavinovací šaty |le| zel/kytky/pud cerv/puntiky/bil*
saty shirtdress p košilové šaty |kl| neb/svisle/bil+kar
saty pinafore p šatovky |r| zlu+bil
saty shortalls p krátké lacláče |pl| dzi ruz*
vrch puff_blouse f halenka s balonovými rukávy |r| bil pud/kytky/mal
vrch offshoulder m top s volánem |rl| zlu/gingham/bil cerv/gingham/bil*
vrch cami n tílko |l| mat kor
vrch tee n tričko |pl| bil/srdce/cerv
vrch tee_crop n krátké tričko |ps| zlu
spodek circle f kolová sukně |rl| cerv/gingham/bil lev/kytky/bil
spodek tiered_midi f volánová sukně |rl| bil mat*
spodek aline f áčková sukně |kl| kor
spodek culottes p kulotky |pl| bez
spodek hotshorts p kraťasy |ls| dzi ruz
spodek tutu f tylová sukně |r| mer*
bunda cardigan m svetřík |rp| zlu bil
bunda denim f džínová bunda |p| neb
boty sandals p sandály |l| kar+kre ruz+bil
boty ballet p balerínky s páskem |r| cerv
boty sneakers p tenisky |ps| zlu
boty flats p balerínky |rk| mat
nohy anklesocks p ponožky s krajkou |r| bil
hlava strawhat m klobouk s červenou stuhou |l| bez+cerv
hlava strawhat m klobouk s modrou stuhou |l| bez+mod
hlava widehat m široký klobouk |le| kre+cer+ruz*
hlava flowercrown m věneček |rl| ruz+zlu+zel zlu+bil+zel*
hlava bandana m šátek na hlavu |l| cerv/puntiky/bil
oci sun_round p kulaté sluneční brýle |l| zla+hne
oci sun_heart p srdíčkové brýle |ro| ruz+mal*
krk necklace m náhrdelník |r| zla+kor
usi ear_heart p srdíčkové náušnice |r| zla+cerv
taska basket m piknikový košík |lr| kar+cerv
taska bouquet f kytice |r| zlu+bil
taska candy n lízátko |r| cerv+bil
taska tote f plátěná taška |p| kre+zel`,
  pyzamo: `
vrch pj_top m pyžamový kabátek |pk| neb/puntiky/bil+bil ruz/srdce/bil+bil lev/hvezdy/zlu+bil
vrch tee_big n obří tričko |p| bil/hvezdy/lev ruz/srdce/cerv
vrch hoodie f huňatá mikina |pt| mat pud
vrch sweater_big m obří svetr |tp| kre+ruz lev+bil*
vrch cami n tílko na spaní |pl| pud mat*
vrch tee n tričko na spaní |p| zlu/puntiky/bil
spodek wide p pyžamové kalhoty |p| neb/puntiky/bil ruz/srdce/bil lev/hvezdy/zlu
spodek joggers p tepláky |ps| sed ruz
spodek leggings p legíny |ps| cer
spodek shorts p šortky na spaní |pl| pud/srdce/cerv mat
saty onesie m huňatý overal |pt| ruz+bil hne+kre mat+bil*
saty nightgown f noční košile |rk| bil+pud lev+bil
saty sweatdress p mikinové šaty |p| sed
saty knitdress p svetrové šaty |tp| pud+bil
bunda robe m župan |pt| ruz+bil bil+neb fia+zlu*
bunda cardigan m huňatý svetřík |pt| lev
boty bunnyslippers p králičí bačkory |rp| ruz+bil bil+pud mat+bil*
boty furboots p huňaté válenky |tp| bez+kre
nohy kneesocks p teplé podkolenky |tp| lev/pruhy/bil ruz
nohy anklesocks p ponožky |p| zlu
hlava sleepmask f maska na spaní |pr| lev+zlu ruz+bil
hlava bowband f čelenka s mašlí |r| mat ruz/puntiky/bil
hlava catears p kočičí ouška |r| bil+ruz*
hlava beanie m kulíšek |t| pud+bil
oci glasses p kulaté brýle |k| zla
krk longscarf f dlouhá šála |t| kre/pruhy/ruz*
taska teddy m plyšový medvídek |rp| hne+kre ruz+bil*
taska coffee n kakao |p| cerv+bil
taska books p knížky |k| lev+ruz`,
  podzim: `
vrch sweater m svetr |tp| hor vin kar/pruhy/kre
vrch turtle m rolák |tk| kre cok
vrch sweater_big m obří svetr |tp| ora+kre sal+kre*
vrch shirt f flanelka |pk| cerv/karo/cer zel/karo/nam*
vrch hoodie f mikina |ps| oli
vrch vest_shirt f košile s vestou |k| hne+kre
spodek jeans p džíny |pk| dzt cer
spodek flares p zvonáče |ko| kar
spodek pleat f skládaná sukně |k| hor/karo/hne vin*
spodek tiered_midi f volánová sukně |r| cok/kytky/hor
spodek cargo p kapsáče |ps| oli
spodek aline f semišová sukně |k| kar
saty knitdress p svetrové šaty |tr| ora+hne vin+kar*
saty shirtdress p košilové šaty |k| zel/karo/nam+hne
saty tiered_dress p volánové šaty |r| hor/kytky/cerv*
bunda trench m trenčkot |ek| bez+hne oli+cok*
bunda longcoat m dlouhý kabát |te| kar vin
bunda coat m kabát |tk| hor cerv
bunda denim f džínová bunda |p| dzt
bunda puffer f péřovka |ts| ora hne*
bunda cardigan m dlouhý svetřík |tp| cok
boty boots p kozačky |tk| hne cer
boty kneeboots p vysoké kozačky |ko| kar cok*
boty rainboots p holínky |p| zlu cerv
boty chunky p masivní boty |o| cok
nohy tights p punčochy |tk| hne hor
hlava beret m baret |k| vin hor
hlava beanie m kulich |t| ora+kre
hlava bucket m klobouček |p| oli/karo/hne*
krk scarf f šála |t| cerv+kre
krk longscarf f dlouhá šála |tr| hor/karo/hne bez/karo/cerv*
krk neckerchief m šátek |k| cerv/puntiky/bil
ruce gloves_short p rukavice |tk| cok
taska crossbag f kabelka přes rameno |k| kar+zla
taska coffee f dýňová káva |p| ora+bil
taska lantern f lucerna |r| cer+zla*
oci glasses p kulaté brýle |k| zla`,
  sport: `
vrch sport_top m sportovní top |s| cer+ruz mat+bil kor+bil fuc+cer*
vrch tee_crop n krátké tričko |sp| bil lev
vrch tee_big n volné tričko |sp| neb zlu
vrch tank n tílko |sl| bil kor sed
vrch hoodie f mikina s kapucí |sp| cer mat*
vrch sweatshirt f mikina |sp| ruz+bil
spodek leggings p legíny |s| cer fia tyr lev/hvezdy/bil* cer/leo/sed*
spodek joggers p tepláky |sp| sed nam
spodek shorts p šortky |s| kor neb
spodek hotshorts p běžecké kraťásky |s| cer
saty tennis p tenisové šaty |sk| bil+mod ruz+bil* 
saty sweatdress p mikinové šaty |sp| lev
bunda sport_jacket f sportovní bunda |s| mod+bil kor+bil zel+bil*
bunda varsity f týmová bunda |so| zel+bil
bunda puffer f krátká péřovka |st| bil zlu*
boty runners p běžecké boty |s| bil+kor mat+bil cer+ruz fuc+zlu*
boty sneakers p tenisky |sp| neb
boty hightops p kotníkové tenisky |so| bil
nohy anklesocks p ponožky |s| bil
nohy kneesocks p sportovní podkolenky |s| bil/pruhy/cerv
ruce bracelets p náramky |s| kor
hlava sportband f sportovní čelenka |s| ruz+bil tyr+bil
hlava cap f kšiltovka |s| bil+ruz nam+bil cerv+bil*
hlava headband f čelenka |r| lev
oci sun_wide p sportovní brýle |so| cer+mod bil+ora*
krk medal f medaile |s| cerv+zla*
taska yogamat f podložka na jógu |sp| lev+bil mat+bil
taska sportbag f sportovní taška |s| ruz+cer nam+bil*
usi ear_pearl p malé náušnice |k| zla+bil`,
  rande: `
saty wrapdress p zavinovací šaty |re| cerv/puntiky/bil pud/kytky/mal
saty slip p saténové šaty |eo| vin+vin pud+zla*
saty sundress p šaty s kolovou sukní |rl| cerv+bil neb/kytky/bil+bil
saty sheath p pouzdrové šaty |e| cer+zla mal+bil*
saty puffdress p šaty s mašlí |r| lev+bil
saty shirtdress p košilové šaty |k| bil/svisle/ruz+kar
vrch blouse f saténová halenka |e| bil mal
vrch bow_blouse f halenka s mašlí |re| kre+cer pud+mal*
vrch ruffle_blouse f halenka s volánky |r| bil
vrch wrap_top f zavinovací halenka |er| sma+sma ruz+ruz
vrch offshoulder m top s odhalenými rameny |or| cerv
vrch peplum f halenka s volánem |er| cer+cer lev+bil*
spodek midi f midi sukně |er| kre ruz/kytky/bil
spodek pencil f pouzdrová sukně |e| cer vin*
spodek jeans p džíny |pk| dzi
spodek circle f kolová sukně |r| cer/puntiky/bil
spodek slim p úzké kalhoty |ek| cer
spodek leather_skirt f koženková sukně |o| vin
bunda cardigan m svetřík |rp| pud
bunda trench m trenčkot |ek| bez+hne
bunda biker f křivák |o| cer pud*
bunda blazer n sako |ek| bil cerv*
boty flats p lodičky |e| cerv cer pud
boty maryjane p střevíčky s páskem |r| cerv
boty ankleboots p kotníkové kozačky |k| hne
boty ballet p balerínky s páskem |r| cer*
nohy tights p punčochy |ek| cer cer/puntiky/sed
krk necklace m náhrdelník |re| zla+cerv
krk pearls p perly |ek| bil
krk choker m obojek |o| cer+cerv*
usi ear_heart p srdíčkové náušnice |r| zla+cerv
usi hoops p kruhové náušnice |o| zla
hlava bow f mašle |r| cerv cer
hlava beret m baret |k| cer*
oci glasses_cat p kočičí obroučky |k| vin
taska handbag f kabelka |k| cerv+zla cer+zla
taska heartbag f srdíčková kabelka |r| ruz+zla*
taska coffee f káva s sebou |p| hne+bil`,
  trhy: `
vrch xmas_sweater m vánoční svetr |tr| cerv+bil zel+bil nam+bil*
vrch sweater m norský svetr |tk| cerv/vlocky/bil nam/vlocky/bil kre/vlocky/cerv*
vrch turtle m rolák |tk| bil vin
vrch sweater_big m obří svetr |tp| bil+cerv
spodek jeans p teplé džíny |tk| dzt
spodek slim p úzké kalhoty |k| cer
spodek pleat f skládaná sukně |kr| cerv/karo/zel zel/karo/cerv*
spodek circle f sametová sukně |re| zel cerv
spodek leggings p teplé legíny |tp| sed/vlocky/bil
saty santadress p santovské šaty |ro| cerv+bil zel+bil*
saty knitdress p svetrové šaty |tr| cerv/vlocky/bil+cer bil+zla*
saty velvet_mini p sametové šaty |e| zel vin
bunda coat m kabát |tk| cerv+vin bil+kre
bunda longcoat m dlouhý kabát |te| zel kar
bunda furcoat m kabát s kožíškem |te| cerv+bil bil+kre*
bunda puffer f péřovka |ts| neb ruz stri*
bunda furjacket m kožíšek |te| kre
boty furboots p válenky |tp| kar+kre bil+bil
boty boots p zimní kozačky |tk| cer hne
boty kneeboots p vysoké kozačky |ko| cerv*
nohy tights p teplé punčochy |tk| cerv/vlocky/bil cer
ruce mittens p palčáky |tr| cerv+bil zel+bil bil+cerv*
hlava santahat f santovská čepice |r| cerv+bil
hlava beanie m kulich s bambulí |t| bil+cerv cerv/vlocky/bil+bil nam/vlocky/bil+bil*
hlava earmuffs p chlupaté klapky |tr| bil+cerv ruz+bil*
krk scarf f šála |t| zel+cerv
krk longscarf f dlouhá šála |tr| cerv/pruhy/bil bil/vlocky/cerv*
usi ear_star p hvězdičkové náušnice |r| zla+zla
taska gift m dárek |r| cerv+zla zel+cerv
taska lantern f lucerna |k| cer+zla
taska candy n lízátko |r| cerv+bil
taska coffee m svařák |t| vin+bil
taska teddy m plyšový medvídek |r| hne+kre*`,
  pohovor: `
vrch shirt f košile |ek| bil neb/svisle/bil pud*
vrch blouse f saténová halenka |e| kre vin
vrch bow_blouse f halenka s mašlí |e| bil+cer cer+bil*
vrch turtle m tenký rolák |k| cer bez
vrch peplum f halenka s volánem |e| nam+bil
vrch vest_shirt f košile s vestou |k| sed+bil nam/svisle/sed+bil*
vrch wrap_top f zavinovací halenka |e| sal+sal*
spodek pencil f pouzdrová sukně |ek| cer sed nam/svisle/sed*
spodek slim p úzké kalhoty |ek| cer nam
spodek wide p široké kalhoty |e| bez cer/svisle/sed
spodek midi f midi sukně |e| nam
spodek culottes p kulotky |e| sed*
saty sheath p pouzdrové šaty |ek| nam+bez sed+cer vin+cer*
saty shirtdress p košilové šaty |k| bez+hne
saty jumpsuit m společenský overal |e| cer+zla sma+zla*
bunda blazer n sako |ek| cer nam bez sed/karo/cer
bunda tuxedo n smokingové sako |eo| bil+cer*
bunda trench m trenčkot |ek| bez+hne
bunda longcoat m dlouhý kabát |ek| sed
boty loafers p mokasíny |k| cer+sed hne+bez
boty flats p lodičky |e| cer nam bez cerv*
boty ankleboots p kotníkové kozačky |k| cer
nohy tights p punčochy |k| cer
krk pearls p perly |ek| bil
krk necklace m jemný náhrdelník |e| zla+bil
krk neckerchief m hedvábný šátek |ke| nam/puntiky/bil cerv/puntiky/bil*
usi ear_pearl p perlové náušnice |ek| zla+bil
oci glasses p kulaté brýle |k| cer zla
oci glasses_cat p kočičí obroučky |ko| cer cerv*
taska handbag f kabelka |k| cer+zla hne+zla vin+zla*
taska books p desky s dokumenty |k| nam+bez
taska coffee f káva s sebou |p| cer+bil
hlava headband f čelenka |k| cer`,
  plaz: `
saty haltermaxi p dlouhé plážové šaty |le| tyr/kytky/bil+bil kor+zla fuc/kytky/zlu+zla*
saty sundress p letní šaty |lr| zlu/puntiky/bil+bil bil/kytky/tyr+tyr
saty tiered_dress p volánové šaty |l| bil neb/ombre/bil*
saty shortalls p krátké lacláče |pl| bil
saty shirtdress p plážová košile |lp| bil/pruhy/neb+bez
vrch cami n tílko |l| kor bil
vrch halter m top za krk |lo| zlu/kytky/kor tyr
vrch offshoulder m top s volánem |lr| bil ruz/kytky/bil*
vrch tee_crop n krátké tričko |ls| neb/pruhy/bil
vrch wrap_top f zavazovací halenka |l| mer/kytky/cerv+mer
vrch shirt f havajská košile |lo| tyr/kytky/zlu cerv/kytky/bil*
spodek hotshorts p džínové kraťasy |ls| dzi bil
spodek shorts p šortky |lp| zlu bil/pruhy/nam
spodek hilo f vlnkovitá sukně |lr| ruz/kytky/bil tyr*
spodek maxi f dlouhá sukně |l| kor/ombre/zlu
spodek tiered_mini f volánová minisukně |lr| bil
spodek culottes p kulotky |lp| mat
bunda denim f džínová bunda |p| neb
bunda bolero n háčkované bolerko |l| bil
boty sandals p sandály |l| kar+kre zla+bil tyr+bil
boty sneakers p plátěnky |ls| bil cerv
boty ballet p espadrilky |l| bez
hlava strawhat m slaměný klobouk |l| bez+tyr
hlava widehat m široký klobouk |le| bil+cer+cerv kre+kor+zlu*
hlava bucket m klobouček |lp| zlu bil/pruhy/tyr*
hlava flowerclip m květ do vlasů |lr| fuc+zlu bil+zlu
hlava bandana m šátek na hlavu |l| neb/kytky/bil
oci sun_wide p sluneční brýle |l| hne+hne bil+cer
oci sun_heart p srdíčkové brýle |ro| zlu+ora*
oci sun_cat p kočičí brýle |o| cerv+cer
krk lei m havajský věnec |lr| fuc+zlu+bil zlu+ora+bil*
usi hoops p kruhové náušnice |l| zla
ruce bracelets p náramky |l| tyr
taska tote f plážová taška |l| zlu/pruhy/bil+cerv
taska basket m košík |l| kar+tyr
taska camera m fotoaparát |k| tyr+cer*`,
  koncert: `
vrch tee_big n tričko kapely |po| cer/hvezdy/cerv bil/hvezdy/cer
vrch tee_crop n krátké tričko |os| cer cerv/leo/cer*
vrch corset m korzet |o| cer fia*
vrch sport_top m top |os| cer+cerv
vrch cami n metalické tílko |o| stri fuc
vrch halter m top za krk |o| cer
vrch hoodie f mikina s kapucí |sp| fia
spodek leather_skirt f koženková sukně |o| cer fia*
spodek hotshorts p džínové kraťasy |os| dzt cer
spodek cargo p kapsáče |os| cer oli
spodek jeans p džíny |pk| cer dzi
spodek flares p zvonáče |o| cerv sva*
spodek tiered_mini f volánová minisukně |ro| cer
spodek pleat f skládaná sukně |ok| cerv/karo/cer zel/karo/cer*
saty slip p saténové minišaty |oe| sva+cer
saty sequin_mini p flitrové šaty |oe| cer tyr*
saty shortalls p krátké lacláče |po| cer
bunda biker f křivák |o| cer cerv stri*
bunda denim f džínová bunda |po| dzi cer*
bunda varsity f univerzitní bunda |so| cer+bil
bunda furjacket m barevný kožíšek |o| fuc tyr*
boty chunky p masivní boty |o| cer bil*
boty kneeboots p vysoké kozačky |o| cer
boty hightops p kotníkové tenisky |os| cer cerv
boty ankleboots p kotníkové kozačky |o| stri
nohy tights p punčochy |o| cer cer/hvezdy/sed
nohy kneesocks p nadkolenky |o| cer/pruhy/bil*
krk choker m obojek |o| cer+stri cerv+zla
ruce gloves_short p kožené rukavice |o| cer
ruce bracelets p náramky |o| stri
hlava cap f kšiltovka |s| cer+cerv
hlava catears p svítící ouška |ro| fuc+zlu*
hlava bandana m šátek na hlavu |o| cerv/puntiky/bil
oci sun_cat p kočičí brýle |o| cer+cer
oci sun_round p kulaté sluneční brýle |o| zla+fia
oci sun_wide p zrcadlové brýle |o| stri+ora*
usi hoops p kruhové náušnice |o| stri
usi ear_star p hvězdičkové náušnice |o| stri+stri
taska crossbag f kabelka přes rameno |o| cer+stri
taska camera m fotoaparát |k| cer+stri`,
  svatba: `
saty tiered_dress p volánové šaty |r| pud lev/kytky/bil
saty wrapdress p zavinovací šaty |er| neb/kytky/bil mer sal*
saty offgown f róba se spadlými rameny |e| lev+stri ruz+zla
saty greekgown f řecká róba |e| neb+stri mer+zla sal+zla*
saty haltermaxi f róba za krk |e| mal+zla sma+zla
saty puffdress p koktejlky s mašlí |r| neb+bil zlu+bil*
saty sheath p pouzdrové šaty |ek| pud+zla tyr+bil
saty gown f saténová róba |e| sma+zla mal/ombre/pud+zla*
saty jumpsuit m společenský overal |e| nam+zla
vrch ruffle_blouse f halenka s volánky |r| pud
vrch wrap_top f zavinovací halenka |e| lev+lev neb+neb
vrch puff_blouse f halenka s balonovými rukávy |r| kre
vrch offshoulder m top s volánem |r| ruz mat*
vrch cami n saténové tílko |e| zla mal
vrch peplum f halenka s volánem |e| sma+zla
spodek hilo f asymetrická sukně |er| neb ruz*
spodek midi f midi sukně |e| mat zlu/kytky/bil
spodek tutu f tylová sukně |r| pud
spodek maxi f dlouhá sukně |e| lev nam
bunda bolero n bolerko |e| kre pud
bunda blazer n sako |ek| pud neb*
bunda furjacket m kožíšek |e| bez*
boty flats p lodičky |e| zla stri pud neb
boty maryjane p střevíčky s páskem |r| lev
boty sandals p slavnostní sandály |le| zla+zla
ruce gloves_short p krátké rukavičky |e| kre
ruce bracelets p náramky |e| zla
krk necklace m náhrdelník |e| zla+ruz stri+neb
krk pearls p perly |ek| bil
usi ear_pearl p perlové náušnice |ek| zla+bil
usi ear_gem p náušnice s kamínky |e| zla+sma*
hlava fascinator f ozdoba do vlasů |eo| ruz+zla neb+stri mal+zla*
hlava flowercrown m věneček |r| pud+bil+zel lev+bil+zel*
hlava widehat m široký klobouk |e| pud+bil+ruz
hlava flowerclip m květ do vlasů |r| ruz+zlu
taska clutch n psaníčko |e| zla+bil pud+zla
taska bouquet f kytice |r| ruz+bil lev+bil
taska gift m svatební dar |r| bil+zla`,
  pariz: `
vrch sweater m námořnický svetr |k| bil/pruhy/nam cerv/pruhy/bil*
vrch tee n proužkaté tričko |pk| bil/pruhy/cer
vrch turtle m rolák |k| cer kre
vrch bow_blouse f halenka s mašlí |er| bil+cer cerv+cerv*
vrch ruffle_blouse f halenka s volánky |r| kre
vrch blouse f saténová halenka |e| cerv
vrch corset m korzet |oe| kre*
spodek pencil f pouzdrová sukně |e| cer cerv*
spodek midi f midi sukně |ek| kar cer/puntiky/bil
spodek slim p cigaretové kalhoty |k| cer
spodek flares p zvonáče |ko| dzt bil*
spodek circle f kolová sukně |r| cerv
spodek leather_skirt f koženková sukně |o| cok
saty sheath p malé černé |e| cer+cer
saty sundress p šaty s kolovou sukní |rk| cer/puntiky/bil+cerv cerv+cer*
saty shirtdress p košilové šaty |k| kre+hne
saty velvet_mini p sametové šaty |e| nam vin*
bunda trench m trenčkot |ek| bez+hne cerv+cer*
bunda longcoat m dlouhý kabát |ek| cer bez/karo/hne*
bunda blazer n sako |ek| bil/puntiky/cer cer
bunda furcoat m kabát s kožíškem |e| kre+cok*
bunda bolero n bolerko |e| cer
boty loafers p mokasíny |k| cer+bil
boty flats p lodičky |e| cerv cer zla*
boty ankleboots p kotníkové kozačky |k| cer
boty kneeboots p vysoké kozačky |o| cok*
boty ballet p balerínky |r| pud
nohy tights p punčochy |ek| cer cer/puntiky/cer
hlava beret m baret |kr| cerv cer kre
hlava widehat m široký klobouk |e| cer+bil+cerv bil+cer+cer*
hlava bandana m hedvábný šátek |k| cerv/puntiky/bil
krk neckerchief m šátek |kr| cerv/puntiky/bil nam/puntiky/bil
krk pearls p perly |ek| bil
ruce gloves_short p rukavičky |e| cer cerv*
oci sun_cat p kočičí brýle |eo| cer+cer
oci sun_round p kulaté sluneční brýle |k| zla+cer
usi ear_pearl p perlové náušnice |ek| zla+bil
usi hoops p kruhové náušnice |o| zla
taska handbag f kabelka |ek| cer+zla cerv+zla
taska camera m fotoaparát |k| hne+cer
taska bouquet f kytice |r| cerv+bil
taska coffee n café au lait |p| bez+bil*`,
};
