// Všechny střihy: model → [místo, druh, rod, název, styly, látka]. Látka: v = snese vzory, h = hladká (jen barvy)
// Styly: e elegantní, p pohodlné, r roztomilé, s sportovní, t teplé, o odvážné, k klasické, l letní
const R = `
vrch tricka tee n tričko pk v
vrch tricka tee_heart n tričko se srdíčkem rp h
vrch tricka tee_big n volné tričko ps v
vrch tricka tee_crop n krátké tričko sp v
vrch tricka tee_long n tričko s dlouhým rukávem pk v
vrch tricka tee_v n tričko do véčka pk v
vrch tricka tee_ringer n tričko s lemy sp h
vrch tricka tee_pocket n tričko s kapsičkou pk v
vrch tricka tee_print n tričko s obrázkem po h
vrch tricka tee_rainbow n tričko s duhou rp h
vrch tricka tee_knot n tričko na uzel rl v
vrch tricka tee_off n tričko s odhalenými rameny ro v
vrch tricka raglan n baseballové tričko sp h
vrch tricka polo f polokošile ks v
vrch tricka polo_knit f pletená polokošile ke h
vrch tricka jersey m dres s desítkou so h
vrch topy tank n tílko ls v
vrch topy tank_rib n žebrované tílko pl h
vrch topy tank_loose n volné tílko sl v
vrch topy tank_print n tílko s květinou rl h
vrch topy cami n saténové tílko el h
vrch topy cami_lace n krajkové tílko re h
vrch topy tube_top m pletený top bez ramínek lo h
vrch topy bustier m krátký top s knoflíky or v
vrch topy corset m korzet oe h
vrch topy smock_top m nabíraný top rl v
vrch topy babydoll m top s mašličkou r v
vrch topy one_shoulder m top na jedno rameno eo h
vrch topy halter m top za krk ol h
vrch topy halter_neck m top se stojáčkem ek v
vrch topy offshoulder m top s volánem rl v
vrch topy sequin_top m flitrový top oe h
vrch topy feather_top m top s peříčky oe h
vrch topy fringe_top m top s třásněmi o h
vrch topy sport_top m sportovní top s v
vrch topy velvet_top m sametový top ek h
vrch halenky blouse f saténová halenka e h
vrch halenky puff_blouse f halenka s balonovými rukávy r v
vrch halenky bow_blouse f halenka s mašlí er h
vrch halenky ruffle_blouse f halenka s volánky r v
vrch halenky peplum f halenka s volánem v pase er v
vrch halenky wrap_top f zavinovací halenka er h
vrch halenky wrap_ballet m baletní svetřík rk h
vrch halenky blouse_bell f halenka se zvonovými rukávy ro v
vrch halenky blouse_bishop f saténová halenka s nabranými rukávy ek h
vrch halenky blouse_vict f halenka s vysokým límcem ek v
vrch halenky blouse_tulle f halenka s tylovými rukávy er h
vrch halenky blouse_peter f halenka s límečkem rk v
vrch halenky blouse_flutter f halenka s motýlími rukávy rl v
vrch halenky blouse_wrapruf f volánková zavinovačka re v
vrch halenky tunic f tunika pl v
vrch kosile shirt f košile ke v
vrch kosile shirt_short f košile s krátkým rukávem pl v
vrch kosile shirt_big f oversize košile po v
vrch kosile shirt_tied f košile na uzel lo v
vrch kosile shirt_dot f košile s kontrastním límcem ek v
vrch kosile tie_shirt f košile s kravatou ko h
vrch kosile vest_shirt f košile s vestou k h
vrch kosile vest_suit f společenská vesta eo v
vrch svetry sweater m svetr tp v
vrch svetry sweater_big m obří svetr tp h
vrch svetry sweater_crop m krátký svetr pt v
vrch svetry sweater_v m svetr do véčka kt h
vrch svetry sweater_cable m copánkový svetr tk h
vrch svetry sweater_cowl m svetr s velkým límcem tp h
vrch svetry sweater_off m svetr s odhalenými rameny tr h
vrch svetry sweater_color m dvoubarevný svetr tp h
vrch svetry xmas_sweater m vánoční svetr tr h
vrch svetry turtle m rolák tk v
vrch svetry turtle_big m volný rolák tp h
vrch svetry turtle_less m rolák bez rukávů ek h
vrch svetry vest_knit f pletená vesta k v
vrch mikiny hoodie f mikina s kapucí ps h
vrch mikiny hoodie_crop f krátká mikina s kapucí so h
vrch mikiny sweatshirt f mikina ps h
vrch mikiny halfzip f mikina na zip st h
vrch mikiny sport_long n funkční tričko s h
vrch mikiny pj_top m pyžamový kabátek pk v
saty kratke slip p saténové minišaty eo h
saty kratke sequin_mini p flitrové šaty oe h
saty kratke feather_mini p šaty s peříčky oe h
saty kratke velvet_mini p sametové šaty e h
saty kratke sweatdress p mikinové šaty ps h
saty kratke knitdress p svetrové šaty tp v
saty kratke tennis p tenisové šaty s h
saty kratke polodress p šaty s límečkem sk v
saty kratke teedress p tričkové šaty p v
saty kratke skater p šaty s kruhovou sukní rk v
saty kratke pinafore p šatovky rk h
saty kratke dungareeskirt p laclové šaty pr h
saty kratke bubbledress p balonové šaty ro h
saty kratke corsetdress p korzetové šaty s tylem oe h
saty kratke flapper p šaty s třásněmi oe h
saty kratke blazerdress p sakové šaty eo h
saty kratke offmini p šaty s volánem na ramenou rl v
saty kratke sunstrap p letní šaty na ramínka l v
saty kratke santadress p santovské šaty ro h
saty kratke fauxfurdress p šaty s kožíškem et h
saty midi puffdress p šaty s mašlí r v
saty midi sundress p šaty s kolovou sukní rl v
saty midi tiered_dress p volánové šaty rl v
saty midi wrapdress p zavinovací šaty le v
saty midi sheath p pouzdrové šaty e v
saty midi shirtdress p košilové šaty k v
saty midi folkdress p lidové šaty rk v
saty midi teadress p retro šaty se spodničkou rk v
saty midi tulledress p tylové šaty re h
saty midi nightgown f noční košile r v
saty dlouhe ballgown f plesová róba er h
saty dlouhe princess f princeznovská róba er h
saty dlouhe mermaid f róba mořské panny eo h
saty dlouhe offgown f róba se spadlými rameny e h
saty dlouhe greekgown f řecká róba e h
saty dlouhe velvetgown f sametová róba ek h
saty dlouhe gown f saténová róba e h
saty dlouhe haltermaxi p dlouhé šaty za krk le v
saty dlouhe traingown f róba s vlečkou e h
saty dlouhe capegown f róba s tylovým pláštěm eo h
saty dlouhe onegown f róba na jedno rameno e v
saty dlouhe rufflegown f volánová róba er h
saty dlouhe longsleevegown f flitrová róba s tylem eo h
saty dlouhe slitgown f asymetrická róba eo h
saty dlouhe boho p dlouhé boho šaty lr v
saty dlouhe knitmaxi p dlouhé úpletové šaty tk h
saty overaly jumpsuit m společenský overal e v
saty overaly partysuit m večerní overal oe h
saty overaly romper m kraťasový overal lr v
saty overaly boilersuit m pracovní overal po h
saty overaly dungarees p lacláče pr h
saty overaly shortalls p krátké lacláče pl h
saty overaly tracksuit f tepláková souprava sp h
saty overaly onesie m huňatý overal pt h
saty overaly pjset n pyžamo pk v
saty overaly pjshortset n letní pyžamo pl h
spodek kalhoty wide p široké kalhoty pe v
spodek kalhoty slim p úzké kalhoty ek v
spodek kalhoty palazzo p splývavé kalhoty e h
spodek kalhoty paperbag p kalhoty s nabraným pasem ep v
spodek kalhoty cargo p kapsáče so h
spodek kalhoty capri p tříčtvrteční kalhoty kl v
spodek kalhoty leatherpants p koženkové kalhoty o h
spodek kalhoty sequinpants p flitrové kalhoty oe h
spodek kalhoty velvetpants p sametové kalhoty eo h
spodek kalhoty trackpants p kalhoty s lampasem so h
spodek kalhoty joggers p tepláky ps h
spodek kalhoty leggings p legíny s v
spodek dziny jeans p džíny pk d
spodek dziny flares p zvonáče ok d
spodek dziny momjeans p ohrnuté džíny pk d
spodek kratasy shorts p šortky lp v
spodek kratasy hotshorts p kraťásky lo h
spodek kratasy bermuda p bermudy kl v
spodek kratasy bikeshorts p cyklistické šortky s h
spodek kratasy ruffleshorts p šortky s mašličkou rl v
spodek kratasy culottes p kulotky pe v
spodek suknek pleat f skládaná sukně kr v
spodek suknek mini f minisukně o v
spodek suknek aline f áčková sukně kr v
spodek suknek tiered_mini f volánová minisukně ro v
spodek suknek leather_skirt f koženková sukně o h
spodek suknek sequin_skirt f flitrová sukně oe h
spodek suknek tutu f tylová sukně r h
spodek suknek bubble f balonová sukně ro h
spodek suknek kilt f skotská sukně ko v
spodek suknek fringeskirt f sukně s třásněmi o h
spodek suknek circle f kolová sukně r v
spodek sukned midi f midi sukně er v
spodek sukned pencil f pouzdrová sukně e v
spodek sukned tiered_midi f volánová sukně rl v
spodek sukned tulle_midi f tylová midi sukně re h
spodek sukned pleat_midi f plisovaná sukně e h
spodek sukned buttonskirt f džínová propínací sukně k d
spodek sukned wrapskirt f zavinovací sukně lr v
spodek sukned hilo f asymetrická sukně le v
spodek sukned maxi f dlouhá sukně e v
spodek sukned pleat_maxi f dlouhá plisovaná sukně e h
spodek sukned tulle_maxi f dlouhá tylová sukně er h
spodek sukned tiered_maxi f dlouhá boho sukně lr v
bunda saka blazer n sako ek v
bunda saka blazer_crop n krátké sako eo v
bunda saka blazer_long n dvouřadé sako eo v
bunda saka tuxedo n smokingové sako eo h
bunda saka sequin_jacket n flitrové sako oe h
bunda bundy biker m křivák o h
bunda bundy denim f džínová bunda po d
bunda bundy varsity f univerzitní bunda so h
bunda bundy cropjacket f krátká bunda o h
bunda bundy bomber m bomber so h
bunda bundy sport_jacket f sportovní bunda s h
bunda bundy puffer f péřovka ts h
bunda bundy hoodie_zip f rozepínací mikina ps h
bunda bundy overshirt f košilová bunda pk v
bunda svetriky cardigan m svetřík pr v
bunda svetriky cardigan_crop m krátký svetřík rk v
bunda svetriky cardigan_long m dlouhý svetr na sebe pt h
bunda svetriky bolero n bolerko e h
bunda kabaty coat m kabát tk v
bunda kabaty trench m trenčkot ek h
bunda kabaty longcoat m dlouhý kabát te v
bunda kabaty duffle m kabát s kapucí tk h
bunda kabaty parka f parka s kožíškem ts h
bunda kabaty raincoat f pláštěnka p h
bunda kabaty furcoat m kabát s kožíškem te h
bunda kabaty furjacket m kožíšek oe h
bunda kabaty robe m župan pt h
bunda prehozy poncho n pončo tr v
bunda prehozy cape m sametový plášť eo h
bunda prehozy kimono n kimono lo v
bunda prehozy vest_puffer f prošívaná vesta st h
bunda prehozy vest_fur f chlupatá vesta ot h
bunda prehozy vest_denim f džínová vesta o d
bunda prehozy boa n péřové boa oe h
bunda prehozy shawl f saténová štóla e h
boty tenisky sneakers p tenisky ps h
boty tenisky hightops p kotníkové tenisky so h
boty tenisky runners p běžecké boty s h
boty tenisky platform p tenisky na platformě or h
boty tenisky sockshoes p ponožkové boty sp h
boty lodicky flats p lodičky e h
boty lodicky ballet p balerínky s páskem r h
boty lodicky maryjane p střevíčky s páskem rk h
boty lodicky glitterflats p třpytivé balerínky oe h
boty lodicky bowflats p balerínky s mašličkou re h
boty lodicky loafers p mokasíny k h
boty lodicky moccasins p semišové mokasíny kp h
boty kozacky boots p kozačky tk h
boty kozacky kneeboots p vysoké kozačky ko h
boty kozacky overknee p kozačky nad kolena o h
boty kozacky ankleboots p kotníkové kozačky ok h
boty kozacky chunky p masivní boty o h
boty kozacky laceboots p šněrovací boty ot h
boty kozacky cowboy p kovbojské boty o h
boty kozacky furboots p válenky tp h
boty kozacky rainboots p holínky p h
boty sandalky sandals p sandály l h
boty sandalky wedges p sandály na klínku le h
boty sandalky flipflops p žabky lp h
boty sandalky clogs p dřeváky pk h
boty sandalky slippers p chlupaté pantofle p h
boty sandalky bunnyslippers p králičí bačkory rp h
nohy ponozky tights p punčochy ek v
nohy ponozky kneesocks p podkolenky kr v
nohy ponozky anklesocks p ponožky p h
nohy ponozky thighhighs p nadkolenky or v
nohy ponozky frillsocks p ponožky s krajkou r h
nohy ponozky legwarmers p návleky na nohy rt v
hlava klobouky strawhat m slaměný klobouk l h
hlava klobouky widehat m široký klobouk le h
hlava klobouky cowboyhat m kovbojský klobouk o h
hlava klobouky fedora f fedora ek h
hlava klobouky cloche m zvonový klobouk ke h
hlava klobouky bucket m klobouček p v
hlava cepice beret m baret kr h
hlava cepice beanie m kulich t v
hlava cepice bearbeanie m kulich s oušky tr h
hlava cepice cap f kšiltovka s h
hlava cepice visor m kšilt s h
hlava cepice earmuffs p klapky na uši tr h
hlava cepice santahat f santovská čepice r h
hlava cepice gradcap f maturitní čepice k h
hlava celenky headband f čelenka k h
hlava celenky bowband f čelenka s mašlí r v
hlava celenky sportband f sportovní čelenka s h
hlava celenky turban m turban eo h
hlava celenky bandana m šátek na hlavu lo v
hlava celenky catears p kočičí ouška ro h
hlava celenky headphones p sluchátka so h
hlava celenky sleepmask f maska na spaní p h
hlava ozdoby bow f mašle r h
hlava ozdoby tiara f korunka e h
hlava ozdoby crown f královská koruna eo h
hlava ozdoby halo f paprsková korunka oe h
hlava ozdoby flowercrown m věneček rl h
hlava ozdoby fascinator f ozdoba s peříčkem e h
hlava ozdoby starclips p hvězdičkové sponky r h
hlava ozdoby flowerclip m květ do vlasů rl h
hlava ozdoby pearlpins p perličkové sponky er h
oci bryle glasses p kulaté brýle k h
oci bryle glasses_cat p kočičí obroučky ko h
oci bryle sun_round p kulaté sluneční brýle l h
oci bryle sun_wide p sluneční brýle ls h
oci bryle sun_heart p srdíčkové brýle ro h
oci bryle sun_cat p kočičí sluneční brýle o h
oci bryle mask f škraboška oe h
krk nahrdelniky necklace m náhrdelník e h
krk nahrdelniky layered m vrstvený náhrdelník lo h
krk nahrdelniky heartneck n srdíčko na krk r h
krk nahrdelniky pearls p perly ek h
krk nahrdelniky statement m honosný náhrdelník eo h
krk nahrdelniky choker m obojek o h
krk nahrdelniky medal f medaile s h
krk nahrdelniky lei m havajský věnec l h
krk satky scarf f šála t h
krk satky longscarf f dlouhá šála tr v
krk satky triscarf m pletený šátek tr h
krk satky neckerchief m šátek k v
krk satky bowtie m motýlek k h
krk satky bigbow f velká mašle r v
krk satky ruffcollar m krajkový límec ko h
usi nausnice earrings p náušnice e h
usi nausnice hoops p kruhové náušnice o h
usi nausnice ear_star p hvězdičkové náušnice r h
usi nausnice ear_pearl p perlové náušnice ek h
usi nausnice ear_gem p náušnice s kamínky e h
usi nausnice ear_heart p srdíčkové náušnice r h
ruce rukavice gloves_long p dlouhé rukavičky e h
ruce rukavice gloves_short p rukavičky ek h
ruce rukavice gloves_lace p rukavičky s lemem er h
ruce rukavice armwarmers p návleky na ruce ot v
ruce rukavice mittens p palčáky tr h
ruce naramky bracelets p náramky o h
ruce naramky watch p hodinky k h
taska kabelky handbag f kabelka k h
taska kabelky clutch n psaníčko e h
taska kabelky baguettebag f malá kabelka o h
taska kabelky bucketbag f vaková kabelka p h
taska kabelky crossbag f kabelka přes rameno p h
taska kabelky heartbag f srdíčková kabelka r h
taska kabelky tote f plátěná taška p h
taska kabelky strawbag f slaměná taška l h
taska kabelky backpack m batoh ps h
taska kabelky sportbag f sportovní taška s h
taska veci basket m piknikový košík lr h
taska veci flowerbasket m košík s květinami r h
taska veci bouquet f kytice r h
taska veci gift m dárek r h
taska veci coffee m kelímek s kávou p h
taska veci popcorn m popcorn p h
taska veci icecream f zmrzlina l h
taska veci candy n lízátko r h
taska veci balloons p balónky r h
taska veci sparkler f prskavka o h
taska veci teddy m plyšový medvídek r h
taska veci camera m fotoaparát k h
taska veci phone m mobil p h
taska veci microphone m mikrofon o h
taska veci books p knížky k h
taska veci lunchbox m svačinový box p h
taska veci bottle f láhev na pití s h
taska veci racket f tenisová raketa s h
taska veci yogamat f podložka na jógu s h
taska veci umbrella m deštník k h
taska veci fan m vějíř e h
taska veci lantern f lucerna k h
taska veci shopping p nákupní tašky o h`;
export const STRIHY = {};
for (const r of R.trim().split('\n')) { const p = r.split(' '), [slot, druh, model, rod] = p, latka = p.pop(), styl = p.pop(); STRIHY[model] = { slot, druh, model, rod, nazev: p.slice(4).join(' '), styl, latka }; }
export const DRUHY = { tricka: 'Trička', topy: 'Topy a tílka', halenky: 'Halenky', kosile: 'Košile a vesty', svetry: 'Svetry a roláky', mikiny: 'Mikiny', kratke: 'Krátké', midi: 'Po kolena', dlouhe: 'Dlouhé', overaly: 'Overaly', kalhoty: 'Kalhoty', dziny: 'Džíny', kratasy: 'Kraťasy', suknek: 'Krátké sukně', sukned: 'Delší sukně', saka: 'Saka', bundy: 'Bundy', svetriky: 'Svetříky', kabaty: 'Kabáty', prehozy: 'Vesty a přehozy', tenisky: 'Tenisky', lodicky: 'Balerínky a lodičky', kozacky: 'Kozačky', sandalky: 'Sandály a pantofle', ponozky: 'Ponožky a punčochy', klobouky: 'Klobouky', cepice: 'Čepice', celenky: 'Čelenky a šátky', ozdoby: 'Ozdoby do vlasů', bryle: 'Brýle', nahrdelniky: 'Náhrdelníky', satky: 'Šály a mašle', nausnice: 'Náušnice', rukavice: 'Rukavice', naramky: 'Náramky', kabelky: 'Tašky a kabelky', veci: 'Drobnosti' };
