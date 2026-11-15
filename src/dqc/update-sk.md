## Časť I — Kde sme boli a čo sa zmenilo

V auguste 2026 končil náš [„Kandidátsky zoznam“](/sk/dqc/ladder) DQC (Diskrétny kvantový časopriestor) pri gravitácii opatrnou vetou: hodiny pri hmote tikajú v automate inak, ale skutočná **príťažlivosť nameraná nebola** a chýba jej matematický „motor“. Geometria DQC vtedy znamenala len jediné číslo v každej bunke: tempo miestnych hodín.

O tri mesiace neskôr je obraz iný. Stroj dostal po mojich prebdených nociach a stovkách hodín novú stavbu a tá absolvovala pätnásť vopred zapečatených testov: štrnásť prešlo, jeden skončil ako nečitateľný a zopakovali sme ho lepším prístrojom. Píšeme teraz tento update, lebo najdôležitejší z nich dobehol teraz v noci 14. novembra 2026: balík hmoty obieha v našom automate (softvérový model DQC) okolo ťažkého zdroja po elipse a tá elipsa sa **pomaly stáča tým istým tempom, akým sa stáča dráha Merkúra okolo Slnka** (zhoda s teóriou na 1 až 2 %). Práve týmto javom v roku 1915 presvedčil Einstein svet, že jeho teória gravitácie je správna.

Na tejto stránke sa vám pokúsim vysvetliť, čo presne sa podarilo, čo sa nepodarilo a prečo celý program mieri k otázke, na ktorú dnes fyzika nemá odpoveď: ako sa gravitácia správa vo svete kvánt.

Jednu vec poviem otvorene hneď na začiatku. Za celým programom je moja osobná stávka, že vesmír funguje ako softvérový program. Túto intuíciu nosím v sebe vyše dvoch desaťročí; prvá verzia môjho textu „Vesmír nehrá kocky – ale počítačovú hru“ vznikla už v roku 2008. Potom myšlienka dlhé roky ležala v zásuvke: taký stroj by jeden človek po večeroch nepostavil. Čakala na dobu umelej inteligencie, ktorá jej až teraz požičala ruky. Bez tej starej intuície by táto práca nevznikla. Je to stávka, nie výsledok: čo je naozaj zmerané a čo nie, oddeľujem v texte nižšie.

<aside class="concept">
<span class="concept-tag">Pripomenutie</span>
<h4>Čo je DQC</h4>
<p>Mriežka buniek, v každej celé čísla a jedno pravidlo, ktoré ich v každom „tiku“ prepočíta podľa susedov. Všetko je presné do posledného bitu a celý svet automatu sa dá pustiť dozadu až na začiatok. Projekt skúša, koľko skutočnej fyziky sa z takého stroja dá dostať. Dokázané to nie je, no moja osobná stávka znie, že vesmír takým strojom naozaj <em>je</em>.</p>
</aside>

### Nová stavba: desať čísel a jedna účtovná kniha

Predstavte si jednu bunku mriežky časopriestoru ako malú fiktívnu kocku v obrovskej 3D šachovnici, matematickej matici (príznačne anglicky „Matrix“). V novom modeli v nej leží zapísaných **10 čísel**, ktoré spolu opisujú miestny stav geometrie:

- **jedno číslo** hovorí, ako rýchlo v tej bunke idú hodiny,
- **tri čísla** hovoria, či a kam priestor „unáša“ alebo „tlačí“ tok čísiel (ako prúd v rieke),
- **šesť čísel** hovorí, ako je bunka natiahnutá: v ktorom smere je meter dlhší a v ktorom kratší.

Desať nie je náhoda. Presne toľko nezávislých čísel má v každom bode aj Einsteinova teória; fyzici im hovoria metrika.

Nad nimi bdie neúprosná a exaktná **účtovná kniha**: štyri čísla, ktoré evidujú, koľko energie a hybnosti v bunke práve je. Kniha sa vedie presne, celými číslami ako ucelenými tokenmi informácie: žiadne desatinné hodnoty, zvyšky po delení ani nepresnosti. Energia v jej základných jednotkách, tokenoch, sa z bunky nemôže stratiť ani v nej vzniknúť; môže len pretiecť do susednej bunky, a čo jedna bunka stratí, druhá do bitu presne získa.

Celý mechanizmus gravitácie je potom slučka dvoch prepojených princípov:

1. **Čo je zapísané v knihe, to prehýba registre geometrie.** Kde je veľa energie, tam hodiny spomalia a priestor sa natiahne. Zmena sa šíri do okolia ako vlna, konečnou rýchlosťou.
2. **Hmota registre číta.** Podľa nich vie, ako rýchlo jej idú hodiny a aký dlhý je meter, a podľa toho sa hýbe.

<figure>
<svg viewBox="0 0 660 270" role="img" aria-label="Jedna bunka mriežky: desať čísel geometrie (jedno pre tempo hodín, tri pre unášanie priestoru, šesť pre natiahnutie), účtovná kniha energie a hybnosti a hmota. Kniha prehýba geometriu, hmota geometriu číta a hmota sa zapisuje do knihy.">
  <defs>
    <marker id="au1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="currentColor"/>
    </marker>
  </defs>
  <text x="30" y="24" class="dim">JEDNA BUNKA MRIEŽKY</text>
  <rect x="30" y="36" width="380" height="96" class="bx"/>
  <text x="46" y="58" class="big">Geometria: 10 čísel</text>
  <rect x="46" y="70" width="104" height="48" class="bxd"/>
  <text x="98" y="90" text-anchor="middle">1 číslo</text>
  <text x="98" y="107" text-anchor="middle" class="dim">tempo hodín</text>
  <rect x="162" y="70" width="104" height="48" class="bxd"/>
  <text x="214" y="90" text-anchor="middle">3 čísla</text>
  <text x="214" y="107" text-anchor="middle" class="dim">unášanie priestoru</text>
  <rect x="278" y="70" width="118" height="48" class="bxd"/>
  <text x="337" y="90" text-anchor="middle">6 čísel</text>
  <text x="337" y="107" text-anchor="middle" class="dim">natiahnutie priestoru</text>

  <rect x="30" y="186" width="380" height="60" class="bxa"/>
  <text x="46" y="210" class="big acc">Účtovná kniha: 4 čísla</text>
  <text x="46" y="230" class="acc">energia a hybnosť, zachované do bitu</text>

  <rect x="490" y="96" width="140" height="70" class="bx"/>
  <text x="560" y="126" text-anchor="middle" class="big">Hmota</text>
  <text x="560" y="145" text-anchor="middle" class="dim">vlna v tej istej mriežke</text>

  <g color="var(--color-accent)"><line x1="150" y1="186" x2="150" y2="138" class="wa" marker-end="url(#au1)"/></g>
  <text x="162" y="166" class="acc">1 · kniha prehýba geometriu</text>
  <g color="currentColor"><line x1="410" y1="84" x2="486" y2="112" class="w" marker-end="url(#au1)"/></g>
  <text x="424" y="78" class="dim">2 · hmota číta</text>
  <g color="var(--color-accent-2)"><line x1="520" y1="166" x2="414" y2="210" class="ws" marker-end="url(#au1)"/></g>
  <text x="474" y="216" class="acc2">hmota sa zapisuje do knihy</text>
</svg>
<figcaption>Slučka novej stavby. Hmota sa zapisuje do účtovnej knihy, kniha prehýba geometriu a hmota geometriu číta. Nikde v nej nie je náhodné číslo ani zaokrúhlenie; každý krok sa dá presne vrátiť.</figcaption>
</figure>

<aside class="concept">
<span class="concept-tag">Pojem</span>
<h4>Zapečatený test</h4>
<p>Každý test sa najprv napíše: čo sa bude merať, aké číslo má vyjsť a v akom pásme. K tomu sa vopred vymenujú <em>nesprávne</em> varianty pravidiel, ktoré na tom istom teste musia zlyhať; inak by test nič nedokazoval. Text aj program sa uložia do verzovacieho systému a až potom sa spustí beh na nastaveniach, ktoré dovtedy nikto nevidel. Výsledok sa už nedá prispôsobiť. Všetky čísla na tejto stránke sú z takýchto poctivých behov, ak nie je napísané inak.</p>
</aside>

## Časť II — Výsledková listina

Stavbu softvérového modelu časopriestoru si možno predstaviť ako dom so štyrmi poschodiami. Čím vyššie, tým stúpa náročnosť a viac vecí naraz musí fungovať: na prvom poschodí sa tvorí len pole, na štvrtom sa dve telesá navzájom priťahujú poľom, ktoré samy vytvárajú.

<figure>
<svg viewBox="0 0 660 250" role="img" aria-label="Štyri poschodia stavby a stav každého: pole samo a hmota v hotovom poli sú zapečatené takmer celé, uzavretá slučka z polovice, dve živé telesá len na začiatku.">
  <text x="30" y="24" class="dim">ŠTYRI POSCHODIA STAVBY (dieliky sú hrubý odhad, nie meranie)</text>
  <rect x="30" y="38" width="600" height="44" class="bx"/>
  <text x="46" y="65" class="big">4 · Dve živé telesá</text>
  <text x="250" y="65" class="dim">telesá pole vytvárajú aj čítajú a hýbu sa</text>
  <rect x="540" y="52" width="18" height="14" class="bxa"/><rect x="562" y="52" width="18" height="14" class="bxd"/><rect x="584" y="52" width="18" height="14" class="bxd"/><rect x="606" y="52" width="18" height="14" class="bxd"/>
  <rect x="30" y="88" width="600" height="44" class="bx"/>
  <text x="46" y="115" class="big">3 · Uzavretá slučka</text>
  <text x="250" y="115" class="dim">teleso vo vlastnom poli, stojaca dvojica</text>
  <rect x="540" y="102" width="18" height="14" class="bxa"/><rect x="562" y="102" width="18" height="14" class="bxa"/><rect x="584" y="102" width="18" height="14" class="bxd"/><rect x="606" y="102" width="18" height="14" class="bxd"/>
  <rect x="30" y="138" width="600" height="44" class="bx"/>
  <text x="46" y="165" class="big">2 · Hmota v hotovom poli</text>
  <text x="250" y="165" class="dim">svetlo, hodiny, pád, obeh</text>
  <rect x="540" y="152" width="18" height="14" class="bxa"/><rect x="562" y="152" width="18" height="14" class="bxa"/><rect x="584" y="152" width="18" height="14" class="bxa"/><rect x="606" y="152" width="18" height="14" class="bxa"/>
  <rect x="30" y="188" width="600" height="44" class="bx"/>
  <text x="46" y="215" class="big">1 · Pole samo</text>
  <text x="250" y="215" class="dim">vlny geometrie, vyžarovanie</text>
  <rect x="540" y="202" width="18" height="14" class="bxa"/><rect x="562" y="202" width="18" height="14" class="bxa"/><rect x="584" y="202" width="18" height="14" class="bxa"/><rect x="606" y="202" width="18" height="14" class="bxd"/>
</svg>
<figcaption>Plný dielik znamená zapečatený výsledok, prerušovaný otvorenú prácu. Dve spodné poschodia sú hotové do úrovne jemných opráv, dve horné sú na začiatku.</figcaption>
</figure>

### Poschodie 1: samotné pole

<ul class="score">
<li><span class="val">0,998 / 0,996 / 1,008 zo vzorca</span><span><strong>Gravitačné vlny vyžarujú podľa učebnice.</strong> Kmitajúci zdroj v kocke 160 × 160 × 160 buniek vyžaruje vlny geometrie. Koľko energie odnášajú, ako slabnú so vzdialenosťou, do ktorých smerov idú a ako to závisí od rýchlosti kmitania, sedí so vzorcom, ktorým sa počítajú gravitačné vlny obiehajúcich hviezd.</span></li>
<li><span class="val">dvojnásobok energie vlny, na 1 %</span><span><strong>Aj vlastná energia vĺn spomaľuje hodiny.</strong> V Einsteinovej teórii totiž „váži“ nielen hmota, ale aj energia poľa. V našom automate je to poctivo merateľné: vlna geometrie bez akejkoľvek hmoty spomalí hodiny presne tak, ako má. Staršia verzia účtovania, v ktorej časť energie vĺn chýbala, na tom istom teste zlyhávala.</span></li>
</ul>

### Poschodie 2: hmota číta hotové pole

Tu je pole predpísané a nehybné a skúša sa, či ho hmota a svetlo čítajú správne.

<ul class="score">
<li><span class="val">0,997 až 0,9998 z Einsteinovej hodnoty</span><span><strong>Svetlo sa pri hmote ohýba dvakrát viac, než čakal Newton.</strong> Ohyb svetla pri Slnku bol v roku 1919 prvým potvrdením Einsteinovej teórie; rozdiel proti Newtonovi robí práve natiahnutie priestoru. V automate vychádza ohyb aj oneskorenie lúča podľa Einsteinovej hodnoty, nezávisle od farby svetla.</span></li>
<li><span class="val">rozdiel pádu pod 0,04 %</span><span><strong>Rôzne telesá padajú rovnako.</strong> Dva rôzne balíky hmoty pustené v tom istom poli padajú rovnako rýchlo. Je to Galileiho pokus so šikmou vežou, tu na celých číslach.</span></li>
<li><span class="val">jedna geometria pre všetkých</span><span><strong>Hodiny, pravítka aj vlny vidia ten istý priestor.</strong> Dve rôzne telesá a vlna merajú tú istú geometriu vrátane jemných dodatkov druhého rádu. Nie je to samozrejmosť: v zle navrhnutom modeli by každý druh hmoty „cítil“ iný priestor.</span></li>
<li><span class="val">0,1 až 0,4 % od teórie</span><span><strong>Ohyb svetla sedí aj v jemnom dodatku druhého rádu.</strong> Pri silnejšom poli pribudne k ohybu svetla druhá, jemnejšia oprava s presne známou hodnotou. Automat ju trafil v dvoch nezávislých testoch. Iné rozumne vyzerajúce varianty pravidiel vyšli o 6 až 14 % vedľa a týmito testami vypadli.</span></li>
<li><span class="val">do 40 % rýchlosti svetla</span><span><strong>Teleso v pohybe sa správa podľa špeciálnej relativity.</strong> Balík hmoty letiaci mriežkou sa skracuje a jeho energia rastie presne podľa Einsteinových vzorcov, hoci mriežka pod ním stojí.</span></li>
<li><span class="val">1,066 a 1,060 proti 1,0495</span><span><strong>Elipsa obehu sa stáča ako dráha Merkúra.</strong> Prvé finále programu. Balík hmoty obehol ťažký zdroj trikrát, spolu 47 462 tikov, a po každom obehu sa jeho elipsa pootočila. Tempo stáčania sedí s Einsteinovou teóriou na 1 až 2 %. Staré pravidlo čítania poľa by dalo trojnásobok a testom vypadlo.</span></li>
</ul>

<figure>
<svg viewBox="0 0 660 300" role="img" aria-label="Elipsa obehu okolo zdroja sa po každom obehu pootočí; tri po sebe idúce obehy tvoria ružicu.">
  <text x="30" y="24" class="dim">PRVÉ FINÁLE: STÁČANIE ELIPSY</text>
  <g transform="translate(300,160)">
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="w"/>
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="wd" transform="rotate(22)"/>
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="wa" transform="rotate(44)"/>
    <circle cx="0" cy="0" r="9" fill="var(--color-accent-2)"/>
    <circle cx="84" cy="0" r="5" fill="currentColor"/>
  </g>
  <text x="318" y="148" class="acc2">zdroj</text>
  <text x="394" y="152">balík hmoty</text>
  <text x="470" y="70" class="dim">obeh 1</text>
  <text x="470" y="90" class="dim">obeh 2 (prerušovaný)</text>
  <text x="470" y="110" class="acc">obeh 3</text>
  <text x="470" y="150">Newton: elipsa stojí.</text>
  <text x="470" y="170">Einstein: stáča sa.</text>
  <text x="470" y="200" class="acc">Automat: stáča sa</text>
  <text x="470" y="218" class="acc">Einsteinovým tempom.</text>
</svg>
<figcaption>Obeh v automate (schéma, pootočenie je zväčšené). Pri Merkúre robí toto stáčanie (odborne precesia perihélia) 43 oblúkových sekúnd za storočie; v teste je pole oveľa silnejšie, aby bol jav merateľný za tri obehy.</figcaption>
</figure>

### Poschodia 3 a 4: slučka sa uzatvára

Na vyšších poschodiach už telesá pole samy vytvárajú. Tu je model najmladší.

<ul class="score">
<li><span class="val">vlastná sila nula, v pásme</span><span><strong>Teleso samo seba netlačí.</strong> Balík hmoty sediaci vo vlastnom poli ostane stáť. Znie to banálne, ale je to prvá vec, ktorá sa v zle uzavretej slučke pokazí: teleso by sa začalo samo urýchľovať.</span></li>
<li><span class="val">súčet síl v pásme</span><span><strong>Akcia a reakcia pre stojacu dvojicu.</strong> Dve telesá sa cez pole priťahujú rovnako veľkými opačnými silami. Iné kombinácie pravidiel na tom istom teste zlyhali.</span></li>
<li><span class="val">hybnosť na 0,03 až 0,24 %</span><span><strong>Dve telesá pustené z pokoja padajú k sebe.</strong> Prvý zapečatený test, v ktorom sa dve telesá hýbu v poli, ktoré samy vytvárajú. Čo získa jedno teleso, to stratí druhé a pole, s presnosťou na zlomky percenta. Test trvá len okolo dvesto tikov; dlhšie zatiaľ nevieme (pozri nižšie).</span></li>
</ul>

## Časť III — Čo nefunguje a čo nevieme

Výsledkovú listinu treba čítať spolu s touto časťou. Bez nej by bola reklamou.

- **Dlhý beh dvoch živých telies sa rozpadne.** V účtovnej knihe pomaly rastie drobná vlnka, v ktorej susedné bunky striedajú znamienko ako políčka šachovnice. Podľa predbežných skúšok prerastie po zhruba tisíc tikoch do výbuchu. Obeh dvoch telies potrebuje asi desaťtisíc tikov, takže to hlavné, **dve telesá obiehajúce okolo seba vo vlastnom poli, zatiaľ nemáme.** Príčinu poznáme približne (tok hmoty a jej energia si na najkratších vlnách presne neodpovedajú) a jej oprava je prvá úloha na rade.
- **Telesá v živej slučke nie sú poriadne telesá.** V krátkom páde sú to voľné klbká vĺn, ktoré sa časom rozplývajú. Súdržné telesá, ktoré držia pohromade, zatiaľ fungujú len v hotovom poli.
- **Sila gravitácie je vložené číslo.** Model nevie povedať, prečo je gravitácia práve taká slabá. Pokus odvodiť to z vlastností vákua nevyšiel; sila ostáva nastaviteľným parametrom.
- **V najjemnejšej oprave sa model od Einsteina líši.** Jedno číslo, ktoré opisuje tempo hodín v silnom poli, vychádza v teórii −4/3 a v našom modeli podľa odvodenia (nie zapečateného testu) −1 alebo −5/6 podľa variantu. Buď nám chýba kus pravidla, alebo je to predpoveď, ktorou sa model od Einsteinovej teórie líši. Dnes to nevieme rozhodnúť a nijaký z doterajších testov na to nie je citlivý.
- **Niektoré odchýlky sú v pásme, ale nevysvetlené.** Balík hmoty sa na obehu stáča o 1,5 až 2 % viac než bod na tej istej dráhe. Dve telesá padajú k sebe o 6 až 8 % rýchlejšie, než dáva sila medzi stojacimi telesami. Jeden z pätnástich testov skončil verdiktom „nečitateľné“, lebo merací prístroj neprešiel vlastnou kontrolou, a musel sa zopakovať s lepším.
- **Nikto cudzí to zatiaľ neoveril.** Jesenné výsledky nie sú v preprinte a neprešli recenziou. Vývojový repozitár je súkromný.

<aside class="concept">
<span class="concept-tag">Poctivá poznámka</span>
<h4>Je to teda Einsteinova gravitácia?</h4>
<p>Zatiaľ nie. Správne tvrdenie je užšie: v situáciách, ktoré sme testovali (slabé až stredne silné pole, svetlo, hodiny, pád, obeh, vlny), dáva automat tie isté čísla ako Einsteinova teória, v pásmach uvedených pri každom teste. Či sa zhoda udrží v silnom poli a v plnej dynamike, je otvorené pre ďalší výskum a experimenty. V jednom čísle sa model od teórie už dnes líši.</p>
</aside>

## Časť IV — Kam smerujeme: kvantová gravitácia

### Otázka, na ktorú fyzika nemá odpoveď

Fyzika má dve veľké teórie. Kvantová mechanika opisuje atómy a častice a zatiaľ nezrovnaná Einsteinova teória opisuje gravitáciu. Obe sú overené s ohromnou presnosťou a nevedia sa dohodnúť na jednej jednoduchej otázke.

Kvantová častica môže byť v stave, ktorému sa hovorí superpozícia: jej vlna je na dvoch miestach súčasne. Hmota však vytvára gravitačné pole. A tu tkvie jadro nezrovnalosti: **Aké pole vytvára teleso, ktorého vlna je „tu a zároveň aj inde“?** Jedno ucelené pole uprostred? Dve polovičné polia? Alebo je aj samotné pole v superpozícii, teda má oba tvary naraz?

To zatiaľ dnešná fyzika nevie. Niekoľko laboratórií vo svete však už dnes pripravuje stolové experimenty, ktoré by to mali rozhodnúť: dve drobné telesá, každé v superpozícii, sa majú nechať pôsobiť na seba len gravitáciou a sleduje sa, či sa pritom kvantovo previažu. Meranou veličinou je fáza, ktorá sa medzi nimi nazbiera.

### Čo k tomu môže povedať stroj na celých číslach

DQC má k tejto otázke nezvyčajný prístup, lebo v ňom neexistuje náhoda. Ako som písal v mojom pôvodnom článku, podporujúc slávny výrok Alberta Einsteina „Boh nehrá kocky“. Vlna je skutočné pole z celých čísel a naozaj je rozprestretá na oboch miestach. Skutočná poloha častice, „bodka“, je vždy len na jednom z nich. To, čo sa v laboratóriu javí ako náhoda, je v našom automate presne daný výsledok; náhodne vyzerá len tomu, kto nepozná presný stav všetkých buniek.

Otázka kvantovej gravitácie sa tým mení z filozofickej na konštrukčnú: **čo sa zapisuje do účtovnej knihy, vlna alebo bodka?** Práve táto účtovná kniha prehýba geometriu, takže odpoveď rozhoduje o tom, aké pole teleso v superpozícii vytvára. Každú možnosť sa dá postaviť, spustiť a zmerať. A keďže stroj sa dá pustiť dozadu, dá sa pri každej presne ukázať, kde bola informácia v ktoromkoľvek okamihu.

Obe polovice tejto úlohy už v automate jednotlivo stoja:

- **Kvantová strana** je v publikovanom preprinte: vlna na celých číslach, interferencia na dvojštrbine po jednej častici a korelácie dvoch častíc nad hranicou, ktorú žiadna obyčajná klasická teória neprekročí (hodnota 2,79 v Bellovom teste).
- **Gravitačná strana** je táto stránka: pole s desiatimi číslami, ktoré v testovaných situáciách dáva Einsteinove čísla.

A existuje prvý malý most medzi nimi. V zjednodušenom jednorozmernom modeli s bodovými hmotami sme zapečatili pravidlo, pri ktorom platia naraz dve veci. Druhé teleso sa o rozdvojení prvého nedozvie skôr, než k nemu dorazí pole: skorá zmena je presná nula. A neskôr sa medzi telesami nazbiera presne jedna vzájomná fáza, teda veličina, na ktorú mieria stolové experimenty. Je to hračka, nie výsledok o svete: jeden rozmer, bodové hmoty a fázy vedené v pomocných počítadlách, nie v plnom motore vlny.

### Cesta

<figure>
<svg viewBox="0 0 680 430" role="img" aria-label="Cesta ku kvantovej gravitácii: gravitačná vetva (stabilná slučka, súdržné telesá, živý obeh, bilancia vyžarovania) a kvantová vetva (štatistika bez náhody, previazanie bez rýchlejšieho signálu) sa spájajú v teste telesa na dvoch miestach ako zdroja poľa.">
  <defs>
    <marker id="au4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="currentColor"/>
    </marker>
  </defs>
  <text x="30" y="24" class="dim">GRAVITAČNÁ VETVA</text>
  <text x="370" y="24" class="dim">KVANTOVÁ VETVA</text>

  <rect x="30" y="38" width="280" height="46" class="bxa"/>
  <text x="170" y="58" text-anchor="middle" class="big acc">Dnes: krátky pád dvoch telies</text>
  <text x="170" y="75" text-anchor="middle" class="acc">a obeh v hotovom poli</text>
  <g color="currentColor"><line x1="170" y1="84" x2="170" y2="104" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="106" width="280" height="46" class="bx"/>
  <text x="170" y="126" text-anchor="middle" class="big">1 · Stabilná slučka</text>
  <text x="170" y="143" text-anchor="middle" class="dim">presný tok hmoty, koniec šachovnice</text>
  <g color="currentColor"><line x1="170" y1="152" x2="170" y2="172" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="174" width="280" height="46" class="bx"/>
  <text x="170" y="194" text-anchor="middle" class="big">2 · Súdržné telesá v živom poli</text>
  <text x="170" y="211" text-anchor="middle" class="dim">namiesto rozplývajúcich sa klbiek</text>
  <g color="currentColor"><line x1="170" y1="220" x2="170" y2="240" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="242" width="280" height="46" class="bx"/>
  <text x="170" y="262" text-anchor="middle" class="big">3 · Živý obeh dvoch telies</text>
  <text x="170" y="279" text-anchor="middle" class="dim">druhé finále; vyžarovanie na jednotku</text>

  <rect x="370" y="38" width="280" height="46" class="bxa"/>
  <text x="510" y="58" text-anchor="middle" class="big acc">Dnes: vlna, dvojštrbina, Bell 2,79</text>
  <text x="510" y="75" text-anchor="middle" class="acc">publikovaný preprint</text>
  <g color="currentColor"><line x1="510" y1="84" x2="510" y2="104" class="w" marker-end="url(#au4)"/></g>
  <rect x="370" y="106" width="280" height="46" class="bx"/>
  <text x="510" y="126" text-anchor="middle" class="big">A · Štatistika meraní bez náhody</text>
  <text x="510" y="143" text-anchor="middle" class="dim">vlna na oboch miestach, bodka na jednom</text>
  <g color="currentColor"><line x1="510" y1="152" x2="510" y2="172" class="w" marker-end="url(#au4)"/></g>
  <rect x="370" y="174" width="280" height="46" class="bx"/>
  <text x="510" y="194" text-anchor="middle" class="big">B · Previazanie bez rýchlejšieho signálu</text>
  <text x="510" y="211" text-anchor="middle" class="dim">v tom istom motore ako gravitácia</text>

  <g color="var(--color-accent-2)">
    <line x1="170" y1="288" x2="300" y2="338" class="ws" marker-end="url(#au4)"/>
    <line x1="510" y1="220" x2="380" y2="338" class="ws" marker-end="url(#au4)"/>
  </g>
  <rect x="130" y="342" width="420" height="62" class="bxa"/>
  <text x="340" y="366" text-anchor="middle" class="big acc">Teleso na dvoch miestach ako zdroj poľa</text>
  <text x="340" y="386" text-anchor="middle" class="acc">indikátor: fáza previazania = vzájomná energia × čas,</text>
  <text x="340" y="400" text-anchor="middle" class="acc">a nič sa nešíri rýchlejšie než pole</text>
</svg>
<figcaption>Dve vetvy sa stretnú v jednom teste. Jeho indikátor je tá istá veličina, ktorú chcú zmerať pripravované stolové experimenty, takže výsledok automatu by sa dal postaviť vedľa skutočného merania.</figcaption>
</figure>

Poradie krokov je dané tým, čo dnes nefunguje. Najprv treba opraviť šachovnicovú vlnku, aby slučka vydržala dlhý beh. Potom dostať do živého poľa súdržné telesá a nechať dve z nich obiehať okolo seba: to je druhé finále, pri ktorom sa dá zároveň na jednotku skontrolovať, či energia, ktorú obeh stráca, je presne tá, ktorú odnášajú vlny. Súbežne treba kvantovú stranu preniesť do toho istého motora, v ktorom beží gravitácia. Až potom dáva zmysel posledný test.

### Čo by model mohol ukázať navyše

Toto sú kandidáti, nie výsledky. Sú to veci, ktoré bežný výpočet buď nevie spraviť presne (zaokrúhľuje a nedá sa vrátiť), alebo na ne nemá mechanizmus bez náhody. Hodnota a náročnosť sú náš odhad.

<div class="tablewrap">

| Kandidát | Indikátor úspechu | Hodnota | Náročnosť |
|---|---|---|---|
| **Presná bilancia vyžarovania** | úbytok energie obehu sa rovná energii vĺn v účtovnej knihe, na jednotku, a beh sa dá vrátiť na bit | stredná | stredná |
| **Vlastné číslo v jemnej oprave** | buď nájdeme chýbajúci kus pravidla, alebo ostane rozdiel proti Einsteinovi ako predpoveď pre neutrónové hviezdy | vysoká, ak rozdiel ostane | nízka až stredná |
| **Štatistika meraní bez náhody** | polohy bodky cez veľa presných stavov sledujú druhú mocninu vlny | vysoká | stredná |
| **Previazanie bez rýchlejšieho signálu** | korelácie nad klasickou hranicou a zároveň nulový prenos signálu pred čelom poľa | veľmi vysoká | vysoká; známe vety hovoria, že bez ústupku to nejde, treba ukázať, kde ústupok je |
| **Kvantová gravitácia** | dve telesá na dvoch miestach sa cez pole previažu a fáza sa rovná vzájomnej energii krát čas | veľmi vysoká | vysoká; stojí na všetkom vyššie |
| **Informácia v hlbokej jame** | teleso sa zrúti do veľmi silného poľa, beh sa vráti na bit a dá sa ukázať, kde informácia bola | vysoká | vysoká |
| **Sila gravitácie zo stavu celku** | miestne meraná sila závisí od stavu celého uzavretého vesmíru automatu predpovedaným spôsobom | stredná až vysoká | stredná |
| **Stopa zrnitosti** | presný tvar, akým sa rýchlosť svetla na mriežke líši podľa farby a smeru, porovnaný s astronomickými hranicami | nízka až stredná | nízka |

</div>

<div class="finale">
<h3>Čo z toho plynie</h3>
<p>V auguste mal automat kvantovú stranu a z gravitácie len hodiny, ktoré pri hmote tikajú pomalšie. V novembri má pole s desiatimi číslami na bunku, ktoré vyžaruje vlny podľa učebnice, ohýba svetlo Einsteinovým dvojnásobkom, nechá rôzne telesá padať rovnako a stáča elipsu obehu ako dráhu Merkúra. <strong>To všetko na celých číslach, bez jediného zaokrúhlenia a s možnosťou pustiť každý beh dozadu.</strong></p>
<p>Zároveň nemá to najdôležitejšie: dve telesá, ktoré by okolo seba vydržali obiehať vo vlastnom poli. A jedno treba povedať otvorene. Že vesmír je softvérový program, je moja osobná stávka, nie dokázaný výsledok. Na stole je zatiaľ rastúci zoznam vecí, ktoré taký automat dokáže, a presný zoznam tých, ktoré zatiaľ nedokáže.</p>
<p>Kvantová gravitácia je na tejto ceste cieľ, nie výsledok. Dôvod, prečo k nej mierime, je jednoduchý: je to otázka, pri ktorej stroj bez náhody a s presnou účtovnou knihou musí dať jednoznačnú odpoveď, a tú odpoveď bude možné porovnať s meraním.</p>
</div>

<p class="colophon">Zostavené z projektového denníka DQC (stav 14. 11. 2026). Čísla pochádzajú zo zapečatených behov so spätným chodom na bit; miesta, kde ide o zjednodušený model alebo o neoverený odhad, sú v texte výslovne označené. Jesenné výsledky zatiaľ nie sú súčasťou preprintu a neprešli externou recenziou.</p>
