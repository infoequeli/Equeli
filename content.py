"""Equeli – vsebina strani. Tu urejaš besedila; nato zaženi: python3 build.py"""

SITE = "https://equeli.si"
EMAIL = "info.equeli@gmail.com"
UPDATED = "31. 12. 2026"

# Obrazci so na strani sami (glej forms.py). Povezave do njih:
FORMS = {
    "izvajalci": "/za-izvajalce/#obrazec",
    "ustanove": "/za-sole-in-zavode/#povprasevanje",
    "kontakt": "/kontakt/#obrazec",
    "starsi": "/izvajalci/#iskanje",
    "podporniki": "/za-podpornike/#podpora",
}

# Raziskovalna baza (štetje po regijah, stanje 12. 11. 2026). Imen izvajalcev ne objavljamo, dokler jih ne potrdijo.
REGIONS = [("Osrednjeslovenska", 11), ("Podravska", 7), ("Jugovzhodna Slovenija", 6), ("Savinjska", 6),
           ("Goriška", 3), ("Koroška", 3), ("Obalno-kraška", 3), ("Primorsko-notranjska", 3), ("Zasavska", 3),
           ("Gorenjska", 2), ("Posavska", 2), ("Pomurska", 0)]

APPROACHES = {
    "H": ("Hipoterapija", "Rehabilitacijska obravnava, pri kateri se gibanje konja v koraku prenaša na udeleženca. Konja vodi vodnik, terapevt usmerja položaj telesa.", "Fizioterapevt ali delovni terapevt z dodatnim usposabljanjem."),
    "T": ("Terapija s pomočjo konja", "Strokovnjak vključi konja v svoje strokovno delo. Cilji izhajajo iz njegove temeljne stroke.", "Npr. psiholog, socialni delavec, specialni pedagog ali delovni terapevt z dodatnim usposabljanjem."),
    "P": ("Pedagoške in specialnopedagoške intervencije", "Strukturirano delo ob konju za učenje, pozornost, samoregulacijo in socialne veščine.", "Specialni ali socialni pedagog, učitelj ali vzgojitelj z dodatnim usposabljanjem."),
    "S": ("Psihosocialne intervencije", "Izkušnja v odnosu s konjem je izhodišče za delo s čustvi, mejami, zaupanjem in odnosi.", "Psiholog, psihoterapevt, socialni delavec ali svetovalec z dodatnim usposabljanjem."),
    "D": ("Delovnoterapevtsko usmerjene intervencije", "Poudarek na vsakodnevnih aktivnostih, motoriki, senzornih izzivih in samostojnosti.", "Diplomirani delovni terapevt z dodatnim usposabljanjem."),
    "J": ("Prilagojeno jahanje", "Učenje jahanja s prilagojeno opremo in pomočjo. Namen je gibanje, veselje in vključenost, ni zdravstvena obravnava.", "Inštruktor jahanja, pogosto z dodatnim znanjem."),
    "A": ("Aktivnosti s konji", "Strokovno vodene aktivnosti, kot so nega, vodenje in opazovanje črede. Podporni ali izobraževalni namen, ni terapija.", "Strokovni sodelavci z usposabljanjem za aktivnosti s konji."),
}

GUIDES = [
    {"slug": "avtizem", "title": "Avtizem",
     "card": "Strukturirano okolje, komunikacija, regulacija in socialne veščine.",
     "lede": "Za starše in skrbnike otrok in mladostnikov z avtizmom. Kateri programi s konji obstajajo, kdo jih izvaja in kaj vprašati, preden se odločite.",
     "summary": ["Delo ob konju poteka v predvidljivem, strukturiranem okolju, ki ga strokovnjak prilagodi otroku.",
                 "Cilji so lahko komunikacija, uravnavanje čustev in vedenja, socialne veščine ali gibanje. Pristop izberete glede na cilj.",
                 "Program ne nadomešča obravnave pri zdravniku, psihologu ali v šoli."],
     "approaches": "TPDA",
     "questions": ["Kakšne izkušnje imate z otroki z avtizmom in kakšno izobrazbo imate?",
                   "Kako prilagodite okolje (hrup, število ljudi, potek srečanja)?",
                   "Kako otroka pripravite na novo okolje? Je mogoč predhodni ogled?",
                   "Kako boste postavili cilje in ali sodelujete s šolo ali drugimi strokovnjaki?",
                   "Kaj se zgodi, če otrok med srečanjem potrebuje premor?"],
     "slovenia": "V raziskovalni bazi Equeli vsaj 6 izvajalcev v javnih opisih izrecno navaja delo z otroki z avtizmom, med njimi samostojni strokovnjaki in konjeniški centri v več regijah. Podatke še preverjamo."},
    {"slug": "gibalne-tezave", "title": "Cerebralna paraliza in gibalne težave",
     "card": "Hipoterapija, delovna terapija s konjem in prilagojeno jahanje.",
     "lede": "Za otroke in odrasle z gibalnimi izzivi ter njihove bližnje. Kaj je hipoterapija, kako se razlikuje od prilagojenega jahanja in kje se izvaja.",
     "summary": ["Za gibalne cilje se najpogosteje ponuja hipoterapija, ki jo izvaja fizioterapevt ali delovni terapevt z dodatnim usposabljanjem.",
                 "Pred vključitvijo je potrebna ocena primernosti. Pri nekaterih stanjih hipoterapija ni primerna.",
                 "Prilagojeno jahanje je rekreacija in ni zdravstvena obravnava."],
     "approaches": "HDJ",
     "questions": ["Kdo vodi obravnavo in kakšno izobrazbo ter usposabljanje ima?",
                   "Ali pred vključitvijo potrebujete mnenje zdravnika ali fizioterapevta?",
                   "Kako je urejeno nameščanje na konja (rampa, podest, pomoč)?",
                   "Ali je prostor dostopen z vozičkom? Ali so na voljo dostopne sanitarije?",
                   "Kako spremljate napredek in kako pogosto se srečujemo?"],
     "slovenia": "Hipoterapijo izvajajo nekateri javni zavodi za usposabljanje in rehabilitacijo ter zasebni izvajalci. V raziskovalni bazi Equeli je 20 organizacij, ki navajajo hipoterapijo, delovno terapijo s konjem ali delo z gibalnimi izzivi."},
    {"slug": "adhd", "title": "ADHD in težave s pozornostjo",
     "card": "Pozornost, samoregulacija in samozavest, povezano s šolo.",
     "lede": "Za starše otrok, ki težko ohranjajo pozornost, so zelo nemirni ali impulzivni. Kateri programi s konji obstajajo in kako izbrati.",
     "summary": ["Najpogosteje se ponuja pedagoško ali specialnopedagoško usmerjeno delo ob konju.",
                 "Cilji so lahko pozornost, samoregulacija, sledenje navodilom in samozavest.",
                 "Dobro je, da so cilji povezani s šolo in vsakdanjim življenjem."],
     "approaches": "PTS",
     "questions": ["Kakšne izkušnje imate z otroki z ADHD?", "Kako je srečanje strukturirano in koliko traja?",
                   "Ali je program individualen ali v skupini?", "Ali sodelujete z učitelji ali šolsko svetovalno službo?",
                   "Kako boste skupaj z nami spremljali napredek?"],
     "slovenia": "V raziskovalni bazi Equeli vsaj 4 izvajalci v javnih opisih izrecno navajajo ADHD ali težave s pozornostjo, več pa jih navaja učne in vedenjske težave. Podatke še preverjamo."},
    {"slug": "motnje-v-dusevnem-razvoju", "title": "Downov sindrom in motnje v duševnem razvoju",
     "card": "Gibanje, komunikacija, samostojnost in druženje, za otroke in odrasle.",
     "lede": "Za otroke in odrasle ter njihove bližnje. Programi s konji lahko podpirajo gibanje, komunikacijo, samostojnost in druženje.",
     "summary": ["Programi so namenjeni otrokom in odraslim; nekateri izvajalci organizirajo tudi skupine in tabore.",
                 "Tempo in komunikacija se prilagodita udeležencu.",
                 "Pred jahanjem nekateri izvajalci zahtevajo zdravniško mnenje. Vprašajte vnaprej."],
     "approaches": "TDHJ",
     "questions": ["Ali imate izkušnje s to skupino, tudi z odraslimi?", "Ali pred vključitvijo potrebujete zdravniško mnenje?",
                   "Kako prilagodite komunikacijo in potek srečanja?", "Ali so mogoči skupinski programi ali tabori?"],
     "slovenia": "Programe s konji izvajajo nekateri centri za usposabljanje, delo in varstvo (CUDV) ter zasebni izvajalci. V raziskovalni bazi Equeli več izvajalcev izrecno navaja Downov sindrom ali motnje v duševnem razvoju. Podatke še preverjamo."},
    {"slug": "ucne-custvene-vedenjske-tezave", "title": "Učne, čustvene in vedenjske težave",
     "card": "Težave v šoli, z obvladovanjem čustev, vedenjem ali samozavestjo.",
     "lede": "Za starše otrok in mladostnikov, ki imajo težave v šoli, z obvladovanjem čustev, vedenjem ali samozavestjo.",
     "summary": ["Konj se odziva na vedenje neposredno, kar strokovnjak uporabi za učenje samoregulacije in sodelovanja.",
                 "Pri učnih težavah je pogostejše pedagoško delo, pri čustvenih in vedenjskih pa psihosocialno.",
                 "Pomembna je izobrazba izvajalca in sodelovanje s šolo ali drugimi strokovnjaki."],
     "approaches": "PST",
     "questions": ["Kakšna je vaša temeljna stroka (pedagog, psiholog, socialni delavec)?", "Kako boste postavili cilje in kako bomo starši vključeni?",
                   "Ali ponujate tudi programe za šole ali skupine?", "Kdaj boste predlagali drugo obliko pomoči?"],
     "slovenia": "V raziskovalni bazi Equeli vsaj 8 izvajalcev izrecno navaja učne ali vedenjske težave, več kot 10 pa čustvene izzive. Nekateri ponujajo tudi programe za šole. Podatke še preverjamo."},
    {"slug": "tesnoba-samopodoba-odnosi", "title": "Tesnoba, samopodoba in odnosi",
     "card": "Za mladostnike in odrasle: čustva, meje, zaupanje in samozavest.",
     "lede": "Za mladostnike in odrasle, ki iščejo podporo pri čustvih, samozavesti, mejah ali odnosih.",
     "summary": ["Izkušnja v odnosu s konjem je izhodišče za pogovor o čustvih, mejah in zaupanju.",
                 "Delo poteka večinoma ob konju na tleh, jahanje ni nujno.",
                 "Pomembno je, da ima izvajalec ustrezno temeljno izobrazbo (npr. psiholog, psihoterapevt, socialni delavec)."],
     "approaches": "STA",
     "questions": ["Kakšno izobrazbo imate in ali ste vpisani v register svoje stroke?", "Kako poteka delo, če se med srečanjem odprejo težke vsebine?",
                   "Kako je poskrbljeno za zaupnost?", "Kdaj boste predlagali drugo obliko pomoči?"],
     "slovenia": "V raziskovalni bazi Equeli več kot 10 izvajalcev navaja čustvene izzive, samopodobo ali psihosocialno delo. Podatke še preverjamo.",
     "alert": "<strong>Če ste v hudi stiski</strong>, ne čakajte na program. Obrnite se na osebnega zdravnika, pokličite Klic v duševni stiski (01 520 99 00) ali Samarijan (116 123). V nujnih primerih pokličite 112."},
    {"slug": "aktivnost-ob-konjih", "title": "Aktivnost ob konjih",
     "card": "Prilagojeno jahanje, druženje in čas v naravi, brez terapevtskih ciljev.",
     "lede": "Za vse, ki želijo varno in prijetno izkušnjo s konji: prilagojeno jahanje, druženje, gibanje in čas v naravi.",
     "summary": ["Prilagojeno jahanje je učenje jahanja s prilagojeno opremo in pomočjo.",
                 "Aktivnosti s konji potekajo pogosto na tleh: nega, vodenje, opazovanje črede.",
                 "Gre za rekreacijo in druženje, ne za zdravstveno obravnavo."],
     "approaches": "JA",
     "questions": ["Kdo vodi aktivnost in kakšno usposobljenost ima za delo z osebami s posebnimi potrebami?",
                   "Kakšna varnostna oprema je na voljo (čelada, prilagojeno sedlo)?",
                   "Koliko ljudi pomaga pri jahanju (vodnik, spremljevalci ob strani)?",
                   "Ali so na voljo skupinski termini, tabori ali družinske aktivnosti?"],
     "slovenia": "V raziskovalni bazi Equeli je 20 organizacij, ki navajajo prilagojeno ali terapevtsko jahanje oziroma aktivnosti s konji: konjeniški klubi, društva, kmetije in centri. Podatke še preverjamo."},
]



# Rubrike člankov
RUBRICS = [
    ("obiski", "Obiski na terenu", "camera", "Zapisi in fotografije z obiskov izvajalcev po Sloveniji."),
    ("strokovnjaki", "Pogovori s strokovnjaki", "mic", "Kako delajo, kaj jih vodi in kaj svetujejo."),
    ("starsi", "Vprašanja staršev", "message", "Odgovori na pogosta vprašanja družin."),
    ("raziskava", "Iz raziskave", "chart", "Ugotovitve nacionalnega pregleda področja."),
    ("analize", "Strokovne analize", "book", "Analize in raziskovalni prispevki o intervencijah s pomočjo konj."),
]

# Članki. Dodaj nov slovar in zaženi build.py. Objavi samo potrjene vsebine (soglasja za fotografije in izjave!).
# Primer:
# {"slug": "obisk-pri-...", "title": "...", "rubric": "obiski", "date": "2027-01-15", "lede": "Kratek povzetek.",
#  "body": "<p>Besedilo članka v HTML.</p>"}
BODY_TPK_SLO = """
<p class="art-meta">Pripravil: Equeli.si · Pregled razvoja področja · Viri so navedeni na koncu članka</p>
<div class="art-stats">
  <div><b>70. leta</b><span>prvi zapisani začetki hipoterapije v Sloveniji</span></div>
  <div><b>2005</b><span>prvi tečaj hipoterapije za fizioterapevte in ustanovitev Nazaj na konja</span></div>
  <div><b>50+</b><span>organizacij v bazi Equeli, ki izvajajo ali organizirajo programe s konji</span></div>
</div>
<h2>Najprej o izrazih</h2>
<p>Krovni izraz za delo, pri katerem konj sodeluje pri podpori človeku, so <strong>intervence s pomočjo konja (IPK)</strong>. Delimo jih na <strong>terapijo s pomočjo konja (TPK)</strong>, ki jo izvaja ustrezno usposobljen strokovnjak z jasno postavljenimi terapevtskimi cilji, in <strong>aktivnosti s pomočjo konja (APK)</strong>, ki so manj formalne in niso vezane na terapevtske cilje. Hipoterapija, ki jo izvajajo fizioterapevti, je ena od oblik terapije s pomočjo konja. Zgodovina področja v Sloveniji se je začela prav z njo.</p>

<h2>Začetki: posamezniki, društva in zavodi (od 70. let do 1995)</h2>
<p>Viri si glede natančnega začetka niso povsem enotni, ker so prve pobude nastajale hkrati na več koncih. Najzgodnejši zapis sega v <strong>sedemdeseta leta</strong>, ko je prim. dr. Tatjana Veličkovič Dolenc, specialistka razvojne ortopedije, začela izvajati hipoterapijo v okviru Gorenjskega društva za cerebralno paralizo. Nekateri avtorji začetke postavljajo v leto 1989, ko je terapevtsko jahanje začelo izvajati Društvo multiple skleroze.</p>
<p>V Zavodu za usposabljanje invalidne mladine (ZUIM) Kamnik, današnjem CIRIUS Kamnik, se je terapevtsko jahanje začelo v obdobju okoli let <strong>1990/91</strong>, ko so ga izvajali Cirila Burja, Adi Antonin, Niko Cankar in Anastasija Lavrič.</p>
<p>Leta <strong>1993</strong> je Gorenjsko društvo za cerebralno paralizo skupaj s Kobilarno Lipica pripravilo prvo šolo v naravi s konji za 25 otrok s cerebralno paralizo. Ta dogodek pogosto navajajo kot začetek organizirane hipoterapije pri nas.</p>
<p>Kot uradni začetek hipoterapije v Kamniku štejejo leto <strong>1995</strong>, ko je fizioterapevtka Monika Zadnikar kot prva Slovenka zaključila izobraževanje za hipoterapijo pri avstrijskem združenju za terapevtsko jahanje v Gradcu. Leta 1997 so v zavodu odprli hlev z jahalnico. V devetdesetih letih je hipoterapija zaživela tudi v Zdravilišču Topolšica in v Zavodu dr. Marijana Borštnarja Dornava.</p>

<h2>Strokovna rast in prva izobraževanja (2000–2010)</h2>
<p>Leta 2000 je Monika Zadnikar pri nemškem združenju za terapevtsko jahanje (DKThR) v Kölnu pridobila pooblastilo za vodenje tečajev hipoterapije. Prvi tečaj hipoterapije v Sloveniji je bil v ZUIM Kamnik leta <strong>2004</strong>, drugi pa leta <strong>2005</strong>, ko je usposabljanje zaključilo prvih 13 fizioterapevtov. Viri to leto opisujejo kot prelomnico.</p>
<p>Istega leta, <strong>2005</strong>, je bila ustanovljena Ustanova – Fundacija Nazaj na konja s sedežem v Starošincah. Njena ustanovitelja Metka Demšar Goljevšček in Alexander Goljevšček sta se s svojima konjema v Starošince preselila že leta 2001. Fundacija si je za cilj zastavila strokoven razvoj vseh oblik terapije s pomočjo konja, ne le hipoterapije.</p>
<p>Maja <strong>2006</strong> je Nazaj na konja pripravil prvi slovenski strokovni simpozij o terapiji s pomočjo konja. Kot glavna problema področja sta bila že takrat izpostavljena financiranje in usposabljanje strokovnih delavcev.</p>
<p>Leta <strong>2008</strong> je fundacija začela izvajati program usposabljanja za terapevte s pomočjo konja. Namenjen je bil psihologom, pedagogom, specialnim pedagogom, zdravnikom in sorodnim poklicem. S tem se je terapija s pomočjo konja v Sloveniji prvič sistematično razširila tudi na pedagoško, psihosocialno in psihoterapevtsko področje.</p>

<h2>Širjenje v javne zavode in društva (2010–2020)</h2>
<p>V naslednjem desetletju so programe s konji uvedli številni javni zavodi za otroke in mladostnike s posebnimi potrebami: CUDV Draga, CUDV Črna na Koroškem, CUDV Dobrna (ki ima lastno infrastrukturo za hipoterapijo od leta 2012), Bolnišnica za otroke Rakitna in CIRIUS Vipava. Vedno pomembnejšo vlogo so imela tudi društva, na primer društva Sonček, ki programe organizirajo in delno financirajo za svoje člane.</p>
<p>Ob javnih zavodih so začeli nastajati zasebni zavodi, društva in samostojni izvajalci po vsej državi. Strokovni simpozij leta <strong>2017</strong> je opozoril na potrebo po enotnih pogojih dela in cenah storitev. Diplomsko delo, ki je leta 2018 pregledalo stanje področja, je zajelo več kot 30 organizacij, ki izvajajo terapije s pomočjo konj.</p>

<h2>Kje smo danes</h2>
<p><strong>Izobraževanje in register.</strong> Zavod Nazaj na konja danes izvaja izobraževalni program »Terapevt za izvajanje terapije s pomočjo konja«, ki traja 18 mesecev in obsega 600 ur v devetih vsebinskih modulih. Vodi tudi strokovni register terapevtov, ki je za starše in ustanove najzanesljivejši vir podatkov o usposobljenosti izvajalcev. Fizioterapevti se za hipoterapijo usposabljajo po svojih strokovnih poteh.</p>
<p><strong>Izvajalci.</strong> V bazi Equeli je trenutno več kot 50 organizacij, ki programe s konji izvajajo ali organizirajo: zasebni zavodi, samostojni izvajalci, društva, javni zavodi in konjeniški centri. Na equeli.si je predstavljenih 31 centrov z navedeno usposobljenostjo terapevtov. Največ jih je v osrednjeslovenski regiji, v Pomurju pa na equeli.si zaenkrat nimamo nobenega izvajalca.</p>
<p><strong>Financiranje.</strong> Hipoterapija je edini program s konji, ki ga država priznava kot zdravstveni program. V pogovorih z izvajalci in zavodi pa smo slišali, da stroške programov večinoma krijejo zavodi sami, društva, starši in donatorji. Financiranje ostaja, tako kot leta 2006, največji izziv področja.</p>
<p><strong>Raziskave.</strong> Področje se vse bolj povezuje z znanostjo. Objavljene so bile raziskave o vplivu terapije s pomočjo konja pri osebah z Downovim sindromom in o tem, kako terapijo doživljajo osebe s posebnimi potrebami. Konjeniški zavod Epona in UKC Ljubljana sta objavila protokol randomizirane klinične raziskave o hipoterapiji pri otrocih s cerebralno paralizo (<a href="/clanki/hipoterapija-in-fascija-pri-otrocih-s-cerebralno-paralizo/">več o tem</a>). Področje proučujejo tudi številna diplomska in magistrska dela.</p>

<h2>Odprta vprašanja</h2>
<ul>
  <li><strong>Dostopnost:</strong> kako zagotoviti, da bo terapija s pomočjo konja dostopna tudi družinam, ki si je ne morejo privoščiti, in v regijah, kjer izvajalcev ni.</li>
  <li><strong>Enotni standardi:</strong> jasni pogoji dela, cene in preverljiva usposobljenost izvajalcev, o katerih se govori od leta 2017.</li>
  <li><strong>Povezovanje:</strong> več sodelovanja med izvajalci, šolami, zavodi, zdravstvom in financerji.</li>
  <li><strong>Dobrobit konj:</strong> konj je enakovreden član terapevtskega tima, zato je skrb za njegovo dobrobit pogoj za kakovostno delo.</li>
  <li><strong>Raziskave:</strong> več slovenskih raziskav, ki bi učinke terapije s pomočjo konja tudi izmerile.</li>
</ul>
<p>Equeli želi k temu prispevati z nacionalnim pregledom področja, preglednim seznamom izvajalcev in povezovanjem izvajalcev s šolami, zavodi in podporniki. Če imate dopolnitve ali popravke k zgodovini področja, nam pišite na <a href="mailto:info.equeli@gmail.com">info.equeli@gmail.com</a>.</p>

<h2>Viri</h2>
<ul class="art-sources">
  <li>Zbornik prispevkov Sekcije za nevrofizioterapijo, URI – Soča, 2024 (poglavje o CIRIUS Kamnik). <a href="https://www.uri-soca.si/f/docs/spletne-publikacije/SNFT_Zbornik_prispevkov_s_CIP_2024.pdf" target="_blank" rel="noopener">Povezava</a></li>
  <li>Raziskovalna naloga Terapija s pomočjo konja, ZOTKS, Mladi za napredek, 2021. <a href="https://zbirke.zotks.si/2021/resources/SS_Druga_podrocja_638874.pdf" target="_blank" rel="noopener">Povezava</a></li>
  <li>Koleša, K. (2018). Pregled organizacij, ki izvajajo terapije s pomočjo konj v Sloveniji. Diplomsko delo, Fakulteta za socialno delo UL. <a href="https://egradiva.fsd.uni-lj.si/ediplome/senddoc/2173" target="_blank" rel="noopener">Povezava</a></li>
  <li>Hipoterapija, novinarji.si, 2026. <a href="https://www.novinarji.si/studentski-izdelki/2026/05/hipoterapija/" target="_blank" rel="noopener">Povezava</a></li>
  <li>Odločba k ustanovitvi Ustanove – Fundacije Nazaj na konja, Uradni list RS, 2005. <a href="https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/2005-01-3361/odlocba-k-ustanovitvi-ustanove" target="_blank" rel="noopener">Povezava</a></li>
  <li>Zavod Nazaj na konja: izobraževanje. <a href="https://nakonju.si/eng/izobrazevanje/" target="_blank" rel="noopener">Povezava</a></li>
  <li>Kovačič, T., Filej, B. Vpliv terapije s pomočjo konja na motorične spretnosti in samopodobo oseb z Downovim sindromom. <a href="https://www.dlib.si/stream/URN:NBN:SI:DOC-J5YI1V43/dc8ed33f-c1b0-4ddd-b838-9c634231abea/PDF" target="_blank" rel="noopener">Povezava</a></li>
  <li>Oven, A., Kregar, A. (2021). Terapija s pomočjo konja – izkušnje in doživljanje oseb s posebnimi potrebami. Revija za zdravstvene vede. <a href="https://dlib.si/stream/URN:NBN:SI:DOC-JVLZIZKN/d9732d94-f88b-4f9f-a35b-9ba41576cf0d/PDF" target="_blank" rel="noopener">Povezava</a></li>
</ul>
"""

BODY_ZAVODI = """
<p class="art-meta">Pripravil: Equeli.si · Pogled na področje · Viri so navedeni na koncu</p>

<p>Ko govorimo o terapiji s pomočjo konja, najpogosteje pomislimo na zasebne centre, ranče in društva. Manj znano je, da v Sloveniji programe s konji že vrsto let izvajajo tudi javni zavodi, ki imajo lastne konje, lastno infrastrukturo in strokovne ekipe. Ob koncu leta smo dopolnili podatke o enem od teh programov in ob tem pogledali, kako podobne programe razumejo in podpirajo v drugih evropskih državah in v ZDA.</p>

<h2>Programi s konji v javnih zavodih</h2>
<p>Med javnimi zavodi, ki so na Equeli.si potrdili svoje programe, so centri za usposabljanje, delo in varstvo ter centri za izobraževanje, rehabilitacijo in usposabljanje. CUDV Draga na Igu nam je ta teden poslal podrobnejši opis svojega programa terapij s pomočjo konja. Vanj je vključenih 75 do 80 uporabnikov centra, terapije potekajo štirikrat tedensko po dva termina na dan, uporabniki pa vsak delovni dan skrbijo za konje v okviru Zelenega programa varstveno delovnega centra. Program izvajata diplomirana delovna terapevtka in specialna pedagoginja, obe terapevtki TPK, ob podpori inštruktorja jahanja in pomočnika za TPK. Vsak uporabnik se vključi po predhodnem posvetu z zdravnikom, ob slabem vremenu pa potekajo aktivnosti, povezane s konji, v notranjih prostorih.</p>
<p>Ta opis lepo pokaže, kako se v enem programu povezujeta oba dela intervencij s pomočjo konja: terapija s pomočjo konja (TPK), ki jo vodi strokovnjak z zdravstveno ali pedagoško izobrazbo in dodatnim znanjem za delo s konjem, ter aktivnosti s pomočjo konja (APK), kot je vsakodnevna skrb za konje, ki krepi samostojnost, odgovornost in občutek pripadnosti. Ključno vlogo ima pri tem ekipa, v kateri vsak prispeva svoje znanje: terapevt cilje in strokovno vodenje, inštruktor in pomočnik pa varnost konja in udeleženca.</p>

<h2>Kako to urejajo drugod</h2>
<p>V tujini je vprašanje, kako programe s konji umestiti v sistem zdravstva in socialnega varstva, že dolgo predmet strokovnih razprav. Raziskovalna služba nemškega zveznega parlamenta je leta 2020 pripravila primerjavo, kako so terapije s pomočjo konja financirane v Nemčiji in nekaterih drugih evropskih državah. Pregled pokaže zelo različne rešitve.</p>
<p>V Avstriji lahko zdravstvena zavarovalnica stroške krije v okviru fizioterapije ali delovne terapije, Avstrijska zdravstvena blagajna (ÖGK) pa to možnost navaja na primer pri otroški cerebralni paralizi in multipli sklerozi. V Švici obvezno zdravstveno zavarovanje stroške krije pri multipli sklerozi, invalidsko zavarovanje pa pri prirojeni cerebralni paralizi in trisomiji 21 do 20. leta starosti. V Nemčiji zakonska zdravstvena zavarovalnica stroškov ne krije, ker skupni zvezni odbor leta 2006 koristi ni ocenil kot dovolj dokazane. Tam se zato programi financirajo drugače, posamezni programi terapevtskega jahanja pa lahko dobijo podporo tudi v okviru pomoči otrokom in mladim.</p>
<p>V ZDA Ameriško združenje za hipoterapijo (AHA) poudarja, da gibanje konja uporabljajo licencirani fizioterapevti, delovni terapevti in logopedi kot eno od orodij v okviru svoje terapije. Zato se storitev obračuna po šifrah teh terapij in ne kot ločena storitev. Ameriški svet za konje (American Horse Council) skupaj s PATH Intl. in AHA opozarja, da posebna šifra, ki to delo opisuje kot ločeno in »eksperimentalno« storitev, vodi v zavrnitve zahtevkov, zato si prizadevajo za jasnejšo zakonsko opredelitev. Ena od zveznih držav, Kolorado, ima že zakon, ki programu Medicaid izrecno nalaga plačilo terapije z uporabo gibanja konja.</p>

<h2>Kaj lahko iz tega vzamemo</h2>
<p>Primeri iz tujine nakazujejo, da je za stabilno financiranje pomembno jasno opredeliti, kdo program izvaja, s kakšno izobrazbo, za katere cilje in kako se spremljajo rezultati. Tudi slovenska stroka ima pri tem dobra izhodišča: skupno terminologijo, register strokovnjakov z ustreznim usposabljanjem, interdisciplinarne ekipe v javnih zavodih in prve raziskave, ki nastajajo v sodelovanju s kliničnimi ustanovami.</p>
<p>Pri nas programe TPK in APK danes financirajo starši, zavodi iz lastnih sredstev, društva, donatorji in projekti. Vsak od teh virov je dragocen, dolgoročno pa bodo programi najbolj stabilni, ko se bodo povezovali med seboj. Javni zavodi lahko z izkušnjami in podatki pokažejo, kako program deluje v vsakdanjem življenju uporabnikov. Centri lahko svoje znanje delijo z zavodi, ki konj nimajo. Raziskovalci lahko pomagajo, da učinke spremljamo natančno in pošteno, podjetja in fundacije pa lahko podprejo konkretne programe, dokler ne najdejo trajnejšega mesta v sistemu.</p>
<p>Če ste zavod, ki izvaja program s konji ali bi ga rad začel, center, ki bi z zavodi rad sodeloval, ali raziskovalec, ki ga zanima to področje, nam pišite na <a href="mailto:info.equeli@gmail.com">info.equeli@gmail.com</a>. Programe, ki čakajo na podporo, si lahko ogledate na strani <a href="/za-podpornike/">Za donatorje</a>, sodelovanja med centri in ustanovami pa v <a href="/za-sole-in-zavode/#mreza">Mreži sodelovanj</a>.</p>

<h2>Viri</h2>
<ul class="art-sources">
  <li><a href="https://www.bundestag.de/resource/blob/827938/05d9b516b330d5d22252271b51408d7d/WD-9-096-20-pdf-data.pdf" target="_blank" rel="noopener">Wissenschaftliche Dienste des Deutschen Bundestages: Zur Kostenübernahme einer Hippotherapie im Rahmen der gesetzlichen Krankenversicherung in Deutschland und ausgewählten europäischen Ländern (WD 9 - 3000 - 096/20), 2020</a></li>
  <li><a href="https://www.americanhippotherapyassociation.org/assets/docs/AHA-Coding-and-billing-position-March-2018-1.pdf" target="_blank" rel="noopener">American Hippotherapy Association: Position on Coding and Billing When Hippotherapy Is Part of a Plan of Care, 2018</a></li>
  <li><a href="https://horsecouncil.org/project/poorly-written-insurance-codes-cause-patients-to-lose-care/" target="_blank" rel="noopener">American Horse Council: Poorly written insurance codes cause patients to lose care</a></li>
  <li><a href="/izvajalci/">Equeli.si: profil CUDV Draga (podatki centra, december 2026)</a></li>
</ul>
"""

BODY_PREDANOST = """
<p class="art-meta">Pripravil: Equeli.si · Pogled na področje · Viri so navedeni na koncu</p>

<p>Kdor je kdaj obiskal terapevtski center s konji, ve, koliko osebne predanosti v to delo vlagajo strokovnjaki, prostovoljci in družine. Konje je treba hraniti, kovati, zdraviti in trenirati vse leto, ne le takrat, ko potekajo terapije. Strokovnjaki se dodatno izobražujejo, prostovoljci pomagajo pri vodenju konj, starši pa pogosto sami doplačujejo, da lahko otrok redno prihaja. Zato si mora področje zastaviti vprašanje, ki ga je doslej raje preskakovalo: kako zagotoviti, da programov ne bo ohranjala pri življenju le osebna predanost posameznikov?</p>

<h2>O istem vprašanju razmišljajo tudi v tujini</h2>
<p>Mednarodna zveza HETI (Federation of Horses in Education and Therapy International) vsaka tri leta organizira mednarodni kongres, ki bo maja 2027 potekal v Oslu. V okviru kongresa bo 19. maja odprt forum z naslovom <em>From Passion to Profession</em> (Od predanosti do poklica). Govorci bodo predstavili kulturne, psihološke in strukturne ovire, zaradi katerih področje težko postane finančno vzdržno. Izhajali bodo iz nedavnih raziskav in iz mednarodne ankete, ki so jo izvedli pred kongresom. Organizatorji se sprašujejo, kako doseči, da bo predanosti izvajalcev sledilo tudi strokovno priznanje, ustrezno plačilo in vzdržno delovanje.</p>
<p>Vprašanje ni novo, vendar ga raziskave vse natančneje osvetljujejo. Raziskovalki Rita Seery in Deborah Wells sta z anketo med izvajalci v Veliki Britaniji in na Irskem ugotovili, da so poleg dobrobiti udeležencev in konj med najpomembnejšimi izzivi finančna vzdržnost in prepoznavnost področja. Pokazali sta tudi, da se izobrazba izvajalcev zelo razlikuje, saj 41,5 % vprašanih ni imelo nobene kvalifikacije, povezane s konji.</p>
<p>Podobno sliko je pokazala raziskava v Franciji, v kateri je sodelovalo 188 izvajalcev. Večina jih dela s krajšim delovnim časom, 63 % pa jih ima še drugo poklicno dejavnost. Kot glavno težavo so navedli finančne omejitve, ki otežujejo skrb za konje, njihovo zamenjavo in nakup prilagojene opreme. Kljub temu so izvajalci o prihodnosti svojega dela razmeroma optimistični.</p>

<h2>Kaj to pomeni za Slovenijo</h2>
<p>Ugotovitve iz tujine so zelo podobne temu, kar slišimo pri nas. Slovenski centri, s katerimi smo se pogovarjali v okviru nacionalnega pregleda, opisujejo podobne izzive. Stroški oskrbe konj so stalni, programi pa so pogosto financirani iz projektov in se po njihovem izteku končajo. Družine marsikje doplačujejo sorazmerno velik delež cene, zato vsi otroci ne morejo prihajati redno, čeprav je prav rednost pogosto ključna za to, kaj program lahko prinese.</p>
<p>Pri tem ne gre le za denar. Na forumu HETI bodo govorili tudi o kulturnih in psiholoških ovirah, na primer o prepričanju, da delo, ki ga opravljamo iz predanosti, ne bi smelo biti dobro plačano, in o zadržkih, ki jih imamo, ko je treba za podporo prositi. Številni izvajalci so najprej strokovnjaki in ljubitelji konj, šele nato organizatorji in zbiralci sredstev.</p>

<h2>Prvi uspešno podprt projekt</h2>
<p>Ob koncu leta nas veseli novica, da je bil projekt <a href="/za-podpornike/">Otroci iz zavodov ob konjih v letu 2027</a>, ki ga izvaja Zavedno delo s konji, Rock Ranč, uspešno podprt. Skupine iz zavodov bodo tako tudi v novem letu lahko redno prihajale na ranč. Podpora je potekala neposredno med podpornikom in izvajalcem, Equeli pa je pomagal predstaviti potrebo in povezati obe strani.</p>
<p>Na podporo še čakajo drugi programi. Med njimi so redne terapije za otroke Društva Sonček Notranjska pri Zavodu Hipo Team, terapije in klinična raziskava Konjeniškega zavoda Epona ter programa za mladostnike Strokovnega centra Višnja Gora in za otroke Strokovnega centra Kranj. Vsi so z namenom in zneski predstavljeni na strani <a href="/za-podpornike/">Za podpornike</a>.</p>

<h2>Vabilo k sodelovanju</h2>
<p>Centre in izvajalce vabimo, da nam pišejo, če imajo potrebo, ki bi jo radi predstavili podpornikom, ali sodelovanje, ki bi ga radi pokazali. Njihove izkušnje bodo dragocene tudi v anketi nacionalnega pregleda, ki jo pripravljamo.</p>
<p>Šole in zavodi, ki razmišljajo o programu s konji za svoje otroke ali mladostnike, lahko izvajalce in primere sodelovanj poiščejo na strani <a href="/za-sole-in-zavode/">Za šole in zavode</a>.</p>
<p>Podjetja in posamezniki lahko programe podprejo z donacijo ali sponzorstvom, ki vedno gre neposredno izvajalcu ali organizaciji. Projekti, ki čakajo na podporo, so predstavljeni na strani <a href="/za-podpornike/">Za podpornike</a>, za dodatne informacije pa nam lahko pišete na <a href="mailto:info.equeli@gmail.com">info.equeli@gmail.com</a>.</p>
<p>Področje je zraslo iz predanosti posameznih strokovnjakov in centrov. Dolgoročno uspešno pa bo, ko bomo njihovo delo podprli skupaj.</p>

<h2>Viri</h2>
<ul class="art-sources">
  <li>HETI Congress 2027, Open Forum <em>From Passion to Profession: Cultural, Psychological and Structural Barriers to Sustainable EAS</em>, 19. 5. 2027, Oslo. <a href="https://heticongress.org/" target="_blank" rel="noopener">Povezava</a></li>
  <li>HETI Federation: Call out for 2030 HETI International Congress hosts (o kongresu 2027 v Oslu). <a href="https://hetifederation.org/?p=14391" target="_blank" rel="noopener">Povezava</a></li>
  <li>Seery, R., Wells, D. (2024). An Exploratory Study into the Backgrounds and Perspectives of Equine-Assisted Service Practitioners. <em>Animals</em>, 14(2), 347. <a href="https://doi.org/10.3390/ani14020347" target="_blank" rel="noopener">Povezava</a></li>
  <li>Vial, C., Neveux, C., Valenchon, M., Kergus, R. (2025). Equine assisted services in France: current status and challenges for the future. <a href="https://ideas.repec.org/p/hal/journl/hal-05265426.html" target="_blank" rel="noopener">Povezava</a></li>
</ul>
"""

BODY_NASRCJU = """
<p class="art-meta">Avtor: Zavod Equiness · Analiza anonimnih vprašalnikov projekta NaSrčJu (LAS) · Objavljeno z dovoljenjem zavoda</p>
<div class="art-stats">
  <div><b>51</b><span>začetnih in 51 končnih vprašalnikov otrok</span></div>
  <div><b>3,34&nbsp;→&nbsp;3,66</b><span>skupna povprečna samoocena na lestvici od 1&nbsp;do&nbsp;4</span></div>
  <div><b>85&nbsp;%&nbsp;→&nbsp;94&nbsp;%</b><span>delež odgovorov »precej drži« ali »zelo drži« (84,9 % → 94,0 %)</span></div>
</div>
<h2>O projektu</h2>
<p>Zavod Equiness iz Jugorja pri Metliki je v okviru projekta NaSrčJu, ki ga je podprla lokalna akcijska skupina (LAS), izvajal program za otroke v naravi. Program izhaja iz pristopa Čuteča pot modrosti, ki otroke vabi k opazovanju svojih občutkov, telesnih odzivov in osebnih moči ter k doživljanju naravnega okolja.</p>
<p>Otroci so na začetku in na koncu programa izpolnili anonimne vprašalnike. Z njimi so ocenili 12 trditev s petih področij: čustvena pismenost, umirjanje in opora narave, samozaupanje, odnosi in sodelovanje ter odnos do narave.</p>
<h2>Rezultati</h2>
<p>Pri vseh 12 trditvah je bila povprečna ocena po programu višja kot pred njim. Največje razlike so se pokazale pri tem, kako znajo otroci povedati, kaj čutijo, kako zaupajo vase in kako opazijo dogajanje v svojem telesu:</p>
<ul>
  <li><strong>»Znam povedati, kaj čutim«:</strong> s 2,84 na 3,47 (+0,63),</li>
  <li><strong>»Verjamem, da lahko premagam izzive«:</strong> s 3,08 na 3,61 (+0,53),</li>
  <li><strong>»Opazim, kaj se dogaja v mojem telesu«:</strong> s 3,18 na 3,64 (+0,46).</li>
</ul>
<p>Pri odnosu do narave in občutku miru ob živalih so bile razlike manjše, a so bile ocene že na začetku zelo visoke (na primer »Ob živalih se počutim bolj mirno«: 3,80 na začetku). Pri štiristopenjski lestvici je zato prostora za dvig manj, kar ne pomeni, da ta področja v programu niso bila pomembna.</p>
<h3>Primerjava po področjih</h3>
<table class="art-table">
  <thead><tr><th>Področje</th><th>Pred</th><th>Po</th><th>Razlika</th></tr></thead>
  <tbody>
    <tr><td>Čustvena pismenost</td><td>3,12</td><td>3,59</td><td>+0,47</td></tr>
    <tr><td>Umirjanje in opora narave</td><td>3,45</td><td>3,68</td><td>+0,22</td></tr>
    <tr><td>Samozaupanje</td><td>3,15</td><td>3,64</td><td>+0,49</td></tr>
    <tr><td>Odnosi in sodelovanje</td><td>3,34</td><td>3,61</td><td>+0,27</td></tr>
    <tr><td>Odnos do narave</td><td>3,68</td><td>3,80</td><td>+0,12</td></tr>
  </tbody>
</table>
<h3>Primerjava vseh 12 trditev</h3>
<table class="art-table">
  <thead><tr><th>Trditev</th><th>Pred</th><th>Po</th><th>Razlika</th></tr></thead>
  <tbody>
    <tr><td>V1. Opazim, kako se počutim.</td><td>3,35</td><td>3,65</td><td>+0,30</td></tr>
    <tr><td>V2. Znam povedati, kaj čutim.</td><td>2,84</td><td>3,47</td><td>+0,63</td></tr>
    <tr><td>V3. Opazim, kaj se dogaja v mojem telesu (npr. napetost, mir).</td><td>3,18</td><td>3,64</td><td>+0,46</td></tr>
    <tr><td>V4. Ko mi je težko, znam najti način, da se umirim.</td><td>3,08</td><td>3,47</td><td>+0,39</td></tr>
    <tr><td>V5. Narava mi pomaga, da se počutim bolje.</td><td>3,47</td><td>3,70</td><td>+0,23</td></tr>
    <tr><td>V6. Ob živalih se počutim bolj mirno.</td><td>3,80</td><td>3,86</td><td>+0,06</td></tr>
    <tr><td>V7. Verjamem, da lahko premagam izzive.</td><td>3,08</td><td>3,61</td><td>+0,53</td></tr>
    <tr><td>V8. Pogumno poskusim nove stvari.</td><td>3,22</td><td>3,67</td><td>+0,46</td></tr>
    <tr><td>V9. V skupini se počutim sprejetega.</td><td>3,32</td><td>3,63</td><td>+0,31</td></tr>
    <tr><td>V10. Rad/a sodelujem z drugimi.</td><td>3,35</td><td>3,58</td><td>+0,23</td></tr>
    <tr><td>V11. Zanimivo mi je opazovati živali in rastline.</td><td>3,65</td><td>3,76</td><td>+0,12</td></tr>
    <tr><td>V12. Pomembno mi je skrbeti za naravo, rastline in živali.</td><td>3,72</td><td>3,84</td><td>+0,12</td></tr>
  </tbody>
</table>
<p class="art-note">Lestvica: 1 – sploh ne drži, 4 – zelo drži. Povprečja so izračunana le iz razvidnih odgovorov, zato se število odgovorov med trditvami nekoliko razlikuje.</p>
<h2>Interpretacija</h2>
<p>Rezultati kažejo spodbuden premik: po programu so otroci sebe opisovali bolj samozavestno, bolje so znali ubesediti svoja čustva in bolj pozorno so opazili, kaj se dogaja v njihovem telesu. Prav te veščine so temelj čustvene pismenosti in samouravnavanja, ki ju je program želel krepiti. Visoke ocene pri odnosu do narave in živali že na začetku kažejo, da so otroci v program vstopili z odprtostjo, na kateri je bilo mogoče graditi.</p>
<p>Zavod Equiness je rezultate predstavil skrbno in pošteno: kot skupinske samoocene otrok, brez pretiravanja o vzrokih. Prav tak pristop krepi zaupanje v naše področje. Hkrati je to lep zgled, kako lahko vsak center z enostavnimi vprašalniki pred programom in po njem spremlja, kaj se pri udeležencih spreminja, in na tem gradi naprej.</p>
<h2>O Zavodu Equiness</h2>
<p>Equiness je neprofitni zavod z izkušnjami v projektih LAS in projektih, ki jih podpirajo zasebne fundacije. Pri svojem delu izhaja iz razumevanja, da smo ljudje del narave in da se lahko skozi opazovanje, sobivanje in stik z živalskim in rastlinskim svetom veliko naučimo o sebi, odnosih in skupnosti. Več o zavodu: <a href="https://www.equiness.eu/" target="_blank" rel="noopener">equiness.eu</a> in <a href="/izvajalci/">profil na equeli.si</a>.</p>
<p>Ste tudi vi izvedli raziskavo ali spremljali učinke svojega programa? Pišite nam na <a href="mailto:info.equeli@gmail.com">info.equeli@gmail.com</a>, z veseljem jo predstavimo.</p>
<div class="art-funding">
  <p>Projekt je podprt s sredstvi Evropske unije in se izvaja v okviru Strateškega načrta skupne kmetijske politike 2023–2027 za Slovenijo.</p>
  <img src="/assets/img/nasrcju/eu-skp.jpg" alt="Sofinancira Evropska unija · Republika Slovenija · Skupna kmetijska politika" width="1688" height="166" loading="lazy">
  <img src="/assets/img/nasrcju/leader.png" alt="LEADER – Lokalni razvoj, ki ga vodi skupnost" width="1755" height="460" loading="lazy">
</div>
"""

ARTICLES = [
    dict(slug="programi-s-konji-v-javnih-zavodih", rubric="analize", date="2026-12-31",
         title="Programi s konji v javnih zavodih: kako jih razumejo in podpirajo drugod",
         lede="Nekateri slovenski javni zavodi imajo lastne konje in interdisciplinarne ekipe. Pogledali smo, kako je organiziran eden od teh programov in kako terapije s pomočjo konja umeščajo v sistem v Avstriji, Švici, Nemčiji in ZDA.",
         body=BODY_ZAVODI),
    dict(slug="od-predanosti-do-poklica", rubric="analize", date="2026-12-29",
         title="Od predanosti do poklica: kako bodo programi s konji dolgoročno uspešni",
         lede="Strokovnjaki, ki po Evropi izvajajo intervencije s pomočjo konj, v svoje delo vlagajo veliko osebne predanosti, njihovi programi pa pogosto nimajo stabilnega financiranja. V članku predstavljamo, kaj o tem kažejo raziskave iz tujine in kaj to pomeni za Slovenijo.",
         body=BODY_PREDANOST),
    dict(slug="nasrcju-otroci-ob-konjih-in-v-naravi", rubric="analize", date="2026-12-10",
         title="NaSrčJu: kako so otroci ocenili sebe pred programom v naravi in po njem",
         lede="Zavod Equiness je v projektu NaSrčJu z anonimnimi vprašalniki spremljal samooceno 51 otrok. Po programu so bile ocene višje pri vseh 12 trditvah, najbolj pri izražanju čustev in samozaupanju.",
         body=BODY_NASRCJU),
    dict(slug="terapija-s-pomocjo-konja-v-sloveniji-od-zacetkov-do-danes", rubric="analize", date="2026-12-10",
         title="Terapija s pomočjo konja v Sloveniji: od začetkov do danes",
         lede="Kako so se intervence s pomočjo konja pri nas razvile iz posameznih pobud fizioterapevtov, društev in zavodov v stroko z izobraževanji, registrom in raziskavami, in kje smo danes.",
         body=BODY_TPK_SLO),
    dict(slug="hipoterapija-in-fascija-pri-otrocih-s-cerebralno-paralizo", rubric="analize", date="2026-12-07",
         title="Hipoterapija in fascija pri otrocih s cerebralno paralizo",
         lede="Konjeniški zavod Epona in UKC Ljubljana sta objavila protokol randomizirane klinične raziskave o vplivu hipoterapije na torakolumbalno fascijo pri otrocih s spastično cerebralno paralizo.",
         body="""
<p class="art-meta">Protokol raziskave · Vodja: dr. Sabina Devjak Novak, Konjeniški zavod Epona · <a href="https://doi.org/10.26659/pm3.2025.26.3-4.156" target="_blank" rel="noopener">Objavljeni protokol</a></p>
<div class="art-stats">
  <div><b>27</b><span>otrok s spastično cerebralno paralizo, starih 4–12 let</span></div>
  <div><b>3</b><span>skupine: hipoterapija 1× na teden, 2× na teden in kontrolna skupina</span></div>
  <div><b>5</b><span>lastnosti fascije, merjenih z napravo MyotonPRO</span></div>
</div>
<h2>Izhodišče</h2>
<p>Učinki hipoterapije na grobo motoriko, ravnotežje in spastičnost pri otrocih s cerebralno paralizo so dobro dokumentirani. Manj pa vemo o tem, kaj se med hipoterapijo dogaja s torakolumbalno fascijo, vezivnim tkivom v ledvenem delu hrbta, ki povezuje mišice trupa in medenice ter sodeluje pri drži in gibanju. Vpliv hipoterapije na to tkivo doslej še ni bil raziskan.</p>
<p>Raziskava zato preverja kratkoročne učinke hipoterapije na viskoelastične in biomehanske lastnosti fascije ter na kakovost življenja otrok in njihovih staršev oziroma skrbnikov.</p>
<h2>Kako je zasnovana</h2>
<ul>
  <li><strong>Zasnova:</strong> randomizirana kontrolirana raziskava z enojno slepim ocenjevanjem.</li>
  <li><strong>Udeleženci:</strong> 27 otrok s spastično cerebralno paralizo, starih od 4 do 12 let, na ravni II ali III po lestvici GMFCS, z napotitvijo zdravnika specialista in v redni nevrofizioterapiji.</li>
  <li><strong>Skupine:</strong> hipoterapija enkrat na teden, hipoterapija dvakrat na teden in kontrolna skupina brez obravnave.</li>
  <li><strong>Trajanje:</strong> 4 tedne, z meritvami pred, med in po obravnavi.</li>
  <li><strong>Kraj izvajanja:</strong> Konjeniški zavod Epona, Novo mesto. Sponzor raziskave je UKC Ljubljana.</li>
</ul>
<h2>Kaj merijo</h2>
<p><strong>Fascija.</strong> Z napravo MyotonPRO neinvazivno merijo frekvenco nihanja, togost, logaritemski dekrement, relaksacijo napetosti in lezenje tkiva.</p>
<p><strong>Gibanje.</strong> Hoja na 10 metrov v udobnem in hitrem tempu, kadenca, stoja na eni nogi z odprtimi in zaprtimi očmi ter funkcionalni doseg naprej in v stran.</p>
<p><strong>Kakovost življenja.</strong> Vprašalnik CP QOL-Child za otroke in njihove starše oziroma skrbnike.</p>
<h2>Na katera vprašanja bo odgovorila</h2>
<ul>
  <li>Ali hipoterapija spremeni lastnosti torakolumbalne fascije?</li>
  <li>Ali je pomembno, kako pogosto otrok prihaja na hipoterapijo?</li>
  <li>Ali so spremembe fascije povezane z gibanjem in s kakovostjo življenja?</li>
</ul>
<h2>Zakaj je pomembna</h2>
<p>Raziskava odpira novo področje razumevanja, kako gibanje konja deluje na telo. Z merljivimi podatki prispeva k z dokazi podprti fizioterapiji in k temu, da hipoterapija postane še trdnejši del celostne obravnave otrok s cerebralno paralizo. Gre za pomemben korak za stroko v Sloveniji.</p>
<div class="callout"><strong>Opomba.</strong> Objavljen je protokol raziskave, rezultatov še ni. Ko bodo objavljeni, jih bomo predstavili na tej strani.</div>
<p><a class="btn btn-dark" href="https://doi.org/10.26659/pm3.2025.26.3-4.156" target="_blank" rel="noopener">Preberite objavljeni protokol</a> <a class="btn btn-ghost" href="/za-podpornike/">Podprite raziskavo</a></p>
<h2>Viri</h2>
<ul class="refs">
  <li>Can hippotherapy change the viscoelastic properties of thoracolumbar fascia and quality of life in children with spastic cerebral palsy and their parents/caregivers? A study protocol for a randomized controlled trial (2025). <em>Health, Sports &amp; Rehabilitation Medicine</em>, 26(3–4). doi:10.26659/pm3.2025.26.3-4.156</li>
  <li>ClinicalTrials.gov, NCT07134582 (HYPPOTER25).</li>
</ul>
"""),
    dict(slug="meja-kot-dinamika-blizine-in-razdalje", rubric="analize", date="2026-11-27",
         title="Program Moje meje",
         lede="Kvalitativna analiza individualne terapije s pomočjo konja: kako se osebne meje pokažejo v telesu in prostoru ob konju, ki se giblje prosto.",
         body="""
<p class="art-meta">Avtorica: Ela Rebolj · Kvalitativna analiza · <a href="/assets/doc/meja-kot-dinamika-blizine-in-razdalje.pdf" target="_blank" rel="noopener">Celotna analiza (PDF, 10 strani)</a></p>
<div class="art-stats">
  <div><b>18/20</b><span>udeležencem je konj vsaj enkrat sam pristopil</span></div>
  <div><b>17/20</b><span>udeležencev je doživelo, da se konj odmakne zaradi svojih potreb</span></div>
  <div><b>17/20</b><span>udeležencev je izkušnjo povezalo s svojimi odnosi</span></div>
</div>
<h2>Izhodišče</h2>
<p>Meja se ne pokaže le v besedah, ampak najprej v telesu in v prostoru: v tem, kako blizu nekoga spustimo in kdaj se umaknemo. Konj kot čredna žival razdaljo uravnava glede na to, kako varno se počuti, in sam izbira, ali pride, ostane ali odide. Zato je razdalja med človekom in prosto gibajočim se konjem viden pokazatelj odnosa.</p>
<p>Analiza pokaže, da se vsakdanji vzorci meja, kot sta prilagajanje drugim in čakanje na potrditev, ob konju pokažejo v prostoru. Skozi srečanja so udeleženci te vzorce prepoznali, ločili, kaj pripada konju in kaj njim, ter se naučili poskrbeti za svoj prostor. Izkušnjo je večina povezala s svojimi odnosi doma, v partnerstvu in na delu.</p>
<h2>Kako je potekala</h2>
<ul>
  <li><strong>Udeleženci:</strong> 20 odraslih (11 žensk, 9 moških) v individualni terapiji s pomočjo konja.</li>
  <li><strong>Program:</strong> »Moje meje«, zasnovan v okviru izobraževanja za terapijo s pomočjo konja pri Zavodu Nazaj na konja: 12 srečanj po 60 minut, enkrat tedensko, z delom na tleh ob kobili Nutelli.</li>
  <li><strong>Vaje:</strong> opazovanje konja za ograjo, razdalja v istem prostoru, bližina in umik, vodenje konja ter hoja med točkami v prostoru.</li>
  <li><strong>Podatki in analiza:</strong> terapevtski zapiski in pisne refleksije udeležencev, tematska analiza. Podatki so anonimizirani.</li>
</ul>
<h2>Kaj se je pokazalo</h2>
<p><strong>Vsakdanji vzorci postanejo vidni.</strong> Prilagajanje drugim, potreba po potrditvi, napetost in zadrževanje čustev so se ob konju pokazali v prostoru: kot razdalja, čas v stiku in odziv na konjev prihod ali odhod. Tam jih je bilo mogoče opazovati brez obsojanja.</p>
<p><strong>Ograda kot prostor za raziskovanje.</strong> Konjevo približevanje in umikanje je pri sedmih udeležencih prebudilo teme iz življenja doma, v partnerstvu in na delu. Sprememba položaja, korak nazaj ali v stran, je odprla nov pogled nase in na drugega.</p>
<p><strong>Od drugih k sebi.</strong> Udeleženci, ki so konjev odhod sprva razumeli osebno, so postopno ločili, kaj pripada konju in kaj njim. Ker konj ohranja svojo voljo, se je pozornost premaknila k lastnemu dihu, nameri in umiku.</p>
<blockquote><p>Na začetku: »V začetku ure sem samo z opazovanjem konja takoj šla v občutek, da me NE MARA.«<br>Proti koncu: »Sprejemam, da ima svoj prostor in sem s tem ok.«</p></blockquote>
<blockquote><p>Na začetku: »… prepozno prepoznam, da svoj prostor potrebujem …«<br>Proti koncu: »… kako fino je tudi stopiti korak nazaj ali se obrniti stran …«</p></blockquote>
<h2>Sklep</h2>
<p>Meja ni le nekaj, kar izrečemo. Je dinamika bližine in razdalje med dvema bitjema z lastno voljo. Konj, ki prihaja in odhaja v svojem ritmu, pokaže, da v odnosu najbolj vplivamo na svoj odziv.</p>
<div class="callout"><strong>Omejitve.</strong> Zapiske je vodila izvajalka sama, refleksije so samoporočila, število srečanj se je med udeleženci razlikovalo, analiza je opisna in vključuje eno skupino. Kodiranje je preliminarno, naslednji korak je preverba z drugim koderjem.</div>
<p><a class="btn btn-dark" href="/assets/doc/meja-kot-dinamika-blizine-in-razdalje.pdf" target="_blank" rel="noopener">Preberite celotno analizo (PDF)</a></p>
<h2>Viri</h2>
<ul class="refs">
  <li>Callara, A. L. idr. (2024). Unveiling directional physiological coupling in human–horse interactions. <em>iScience</em>, 27, 110857.</li>
  <li>Cartaud, A. idr. (2018). Physiological response to facial expressions in peripersonal space determines interpersonal distance in a social interaction context. <em>Frontiers in Psychology</em>, 9, 657.</li>
  <li>Mellody, P. <em>Facing Codependence</em>.</li>
  <li>Starling, M., McLean, A. in McGreevy, P. (2016). The contribution of equitation science to minimising horse-related risks to humans. <em>Animals</em>, 6(3), 15.</li>
  <li>Van Dierendonck, M. (2005). Social contact in horses. V: <em>The Human-Animal Relationship</em>.</li>
  <li>von Mohr, M. idr. (2023). My social comfort zone: Attachment anxiety shapes peripersonal and interpersonal space. <em>iScience</em>, 26(2), 105955.</li>
</ul>
"""),
]

# Centri – samo javno dostopni podatki (register Nazaj na konja, spletne strani centrov, Konjeniška zveza Slovenije).
# confirmed=True: center je potrdil sodelovanje z Equeli -> javno prikazan. Ostali so v bazi, a skriti.
# Brez telefonov in e-pošte. group: javni | register | potrjeni | drugi | organizator
# potrjeni = center je podatke sam posredoval prek obrazca Equeli. space: neobvezno, prostori. programs: neobvezno, imena programov.
# offer: kode pristopov iz APPROACHES (H, T, P, S, D, J, A). who: komu je program namenjen.
REG = "https://nakonju.si/terapevti/"
KZS = "https://www.konj-zveza.org/jahalne-sole-klubi/"
CENTERS = [
    # --- javni zavodi ---
    dict(name="CIRIUS Kamnik", place="Kamnik", region=["Osrednjeslovenska"], group="javni", offer=["H", "D", "J"],
         who="Otroci in mladostniki z gibalno oviranostjo", team="Fizioterapevti in delovni terapevti zavoda", horses="",
         url="https://cirius-kamnik.si/", reg=""),
    dict(name="CUDV Dobrna", place="Dobrna", region=["Savinjska"], group="javni", offer=["H"],
         who="Otroci, mladostniki in odrasli z gibalnimi in razvojnimi ovirami", team="Doc. dr. Tine Kovačič, magister fizioterapije", horses="2",
         url="https://centerdobrna.si/", reg=REG + "tine-kovacic/", confirmed=True),
    dict(name="CUDV Draga", place="Ig", region=["Osrednjeslovenska"], group="javni", offer=["T", "J", "A"],
         who="Otroci, mladostniki in odrasli z motnjami v duševnem razvoju, tudi z dodatnimi motnjami v gibanju, avtizmom ali težavami pri sprejemanju dražljajev iz okolja – samo uporabniki centra",
         programs="V program terapij s pomočjo konja je vključenih 75 do 80 uporabnikov centra, nekateri vsak teden, drugi na dva ali tri tedne. Terapije potekajo štirikrat tedensko po dva termina na dan, uporabniki pa vsak delovni dan skrbijo za konje v okviru Zelenega programa varstveno delovnega centra. Ob slabem vremenu potekajo aktivnosti, povezane s konji, v notranjih prostorih. Vsak uporabnik se vključi po predhodnem posvetu z zdravnikom. Center ima lastne konje in infrastrukturo.",
         team="Diplomirana delovna terapevtka in specialna pedagoginja, obe terapevtki TPK, ob podpori inštruktorja jahanja in pomočnika za TPK", horses="",
         url="https://www.center-db.si/", reg="", confirmed=True),
    dict(name="CIRIUS Vipava", place="Vipava", region=["Goriška"], group="javni", offer=["H"],
         who="Učenci zavoda – otroci in mladostniki s posebnimi potrebami; sodeluje tudi z društvi za otroke s posebnimi potrebami",
         team="Dve hipoterapevtki s pomočniki", horses="1",
         programs="Hipoterapija dvakrat na teden v okviru športnega dne. Tudi otroci, ki ne jahajo, sodelujejo pri delu s konjem: čiščenje in vodenje. Izvajanje je odvisno od vremena.",
         url="https://www.cirius-vipava.si/", reg="", confirmed=True),
    dict(name="CUDV Radovljica", place="Radovljica", region=["Gorenjska"], group="javni", offer=["H"],
         who="Uporabniki centra; hipoterapija je del rednih programov zavoda in je omogočena vsem uporabnikom, pri katerih ni kontraindikacij",
         team="Diplomirani fizioterapevt s specializacijo za hipoterapijo; v timu še športni pedagog, delovni terapevt, habilitator in varuh",
         horses="", programs="Hipoterapija na kmetiji hipoterapevta",
         url="", reg="", confirmed=True),
    dict(name="Bolnišnica za otroke in mladostnike Rakitna", place="Rakitna", region=["Osrednjeslovenska"], group="javni", offer=["S", "A"],
         who="Otroci in mladostniki v bolnišnični obravnavi", team="Terapevtski tim bolnišnice", horses="",
         url="https://mkz-rakitna.si/", reg=""),
    dict(name="ZUDV dr. Marijana Borštnarja Dornava", place="Dornava", region=["Podravska"], group="javni", offer=["P"],
         who="Otroci in mladostniki z motnjami v duševnem razvoju", team="Strokovni tim zavoda", horses="",
         url="https://www.zavod-dornava.si/", reg=""),
    # --- strokovnjaki v registru Nazaj na konja ---
    dict(name="Zavod Nazaj na konja", place="Starošince, Cirkovce", region=["Podravska"], group="register", offer=["T", "S"],
         who="Otroci in mladostniki s posebnimi potrebami, učnimi, vedenjskimi in duševnimi izzivi", team="Metka Demšar Goljevšček, Kaja Koleša, Maša Bastič", horses="5",
         url="https://nakonju.si/", reg=REG + "metka-demsar-goljevscek/", confirmed=True),
    dict(name="Terapevtsko-konjeniški zavod Olsen", place="Pivka", region=["Primorsko-notranjska"], group="register", offer=["D", "T"],
         who="Otroci z gibalnimi, vedenjskimi, socialnimi in kognitivnimi izzivi", team="Maja Kristan Kirn, dipl. delovna terapevtka", horses="3",
         url="https://www.zavod-olsen.si/", reg=REG + "maja-kristan-kirn/", confirmed=True),
    dict(name="Konjeniško-terapevtski zavod Arion", place="Ljubljana in Mislinja", region=["Osrednjeslovenska", "Koroška"], group="register", offer=["P"],
         who="Otroci in mladostniki", team="Tajda Knez, mag. inkluzivne in socialne pedagogike", horses="5",
         url="", reg=REG + "tajda-knez/", confirmed=True),
    dict(name="Moonrise – terapije s pomočjo konj", place="Domžale", region=["Osrednjeslovenska"], group="register", offer=["T", "D", "A"],
         who="Otroci, mladostniki, odrasli in starejši, šolske in vrtčevske skupine ter uporabniki zavodov; individualno, v manjših skupinah ali za razrede",
         programs="Terapije s pomočjo konj (30 ali 45 minut, individualno); Poni jezdeci za otroke do 8 let (priprava in nega konja, vodene aktivnosti v maneži, vodeno jahanje); sprostitveno jahanje za tiste, ki želijo stik s konjem brez učenja jahanja; aktivnosti s konji za skupine s poudarkom na komunikaciji, zaupanju, odnosih in sodelovanju. Cena individualnega dela od 20 do 70 €.",
         team="Tanja Slovenec, dipl. delovna terapevtka in terapevtka s pomočjo konj", horses="3",
         space="Zunanja jahalnica ali ograda, sanitarije, parkirišče",
         url="https://moonrise.si/", reg=REG + "tanja-slovenec-terapevtka-s-pomocjo-konja/", confirmed=True),
    dict(name="Zavedno delo s konji, Rock Ranč", place="Šentvid pri Stični", region=["Osrednjeslovenska"], group="register", offer=["T", "P", "S", "J", "A"],
         who="Otroci, mladostniki, odrasli in starejši, šolske in vrtčevske skupine ter uporabniki zavodov; individualno, v manjših skupinah ali za razrede",
         programs="Različni programi, prilagojeni posamezniku: za vsakega iščemo najbolj primerne dejavnosti in načine, kako ga konji lahko podprejo. Cena je odvisna od programa.",
         team="Živa Logar, specialna in rehabilitacijska pedagoginja, terapevtka za intervencije s pomočjo konj, inštruktorica in jahalna pedagoginja (NPK iz konjeništva), mentorica bodočim terapevtom; veterinarka z znanji osteopatije za konje, jahalna pedagoginja in učiteljica metode Movement Based Learning. Obe sta trenerki konj po konjem prijaznih pristopih.",
         horses="20", space="Zunanja jahalnica ali ograda, sanitarije, parkirišče",
         url="https://rockranch.si/", reg=REG + "ziva-logar-terapevtka-s-pomocjo-konja/", confirmed=True),
    dict(name="Marengo dežela", place="Koprivnica", region=["Posavska"], group="register", offer=["T", "A"],
         who="Downov sindrom, avtizem, cerebralna paraliza, motnje v duševnem razvoju", team="Natalija Oštir, univ. dipl. socialna delavka", horses="3",
         url="https://www.facebook.com/MarengoDezela/", reg=REG + "natalija-ostir/", confirmed=True),
    dict(name="Konjeniški zavod EPONA", place="Novo mesto", region=["Jugovzhodna Slovenija"], group="register", offer=["T", "H", "A"],
         who="Otroci, mladostniki in odrasli s posebnimi potrebami z najrazličnejšimi primanjkljaji", team="dr. Sabina Devjak Novak", horses="2",
         url="", reg=REG + "sabina-devjak-novak/", confirmed=True),
    dict(name="Terapija s pomočjo konja Češča vas", place="Novo mesto", region=["Jugovzhodna Slovenija"], group="register", offer=["T"],
         who="Otroci in odrasli s posebnimi potrebami", team="Polona Pušavec, univ. dipl. socialna delavka", horses="2",
         url="", reg=REG + "polona-pusavec/"),
    dict(name="Terapevtski zavod Pokrov dom", place="Klek (Trbovlje)", region=["Zasavska"], group="register", offer=["T", "A"],
         who="Otroci, mladostniki in odrasli ter šolske in vrtčevske skupine; individualno ali za razrede in večje skupine",
         programs="Terapije s pomočjo konja, aktivnosti s konji in športni dnevi za šole in vrtce.",
         team="Maruša Čamer, dipl. vzgojiteljica in terapevtka s pomočjo konja, vodja programov", horses="1",
         space="Zunanja jahalnica ali ograda, parkirišče",
         url="", reg=REG + "marusa-camer/", confirmed=True),
    dict(name="Športno-terapevtski klub Pegasus", place="Gabrovka", region=["Zasavska"], group="register", offer=["T", "P", "A"],
         who="Otroci, mladostniki in odrasli; individualno in v manjših skupinah",
         programs="Terapija s pomočjo konja s poudarkom na celostnem razvoju: socialne veščine, osebnostna rast, samoopazovanje, koncentracija, učno področje in motorika",
         team="Irena K. Kovač, prof. športne vzgoje, kineziologinja, terapevtka s pomočjo konja (specializacija 2013)",
         horses="2", space="Zunanja jahalnica ali ograda, sanitarije, parkirišče",
         url="https://pegasusclub.weebly.com/", reg=REG + "irena-k-kovac/", confirmed=True),
    dict(name="Hijaterapija, Konjeniški klub Rojnik", place="Grosuplje", region=["Osrednjeslovenska"], group="register", offer=["S"],
         who="Otroci in mladostniki", team="Julija Božič, mag. psihologije; Katra Zajc Švara, mag. socialnega dela", horses="2",
         url="", reg=REG + "julija-bozic/"),
    dict(name="Posestvo Jurečič – terapije s konji", place="Ljubljana", region=["Osrednjeslovenska"], group="register", offer=["S"],
         who="Čustvene in vedenjske težave", team="Nastja Krajšek, psihoterapevtske znanosti", horses="4",
         url="", reg=REG + "nastja-krajsek/"),
    dict(name="Terapija s pomočjo konja – Elizabeta Fijavž", place="Štala Glinšek, Škale 35a, Velenje", region=["Savinjska"], group="register", offer=["T", "P"],
         who="Otroci in mladostniki s posebnimi potrebami (vse kategorije); individualno",
         programs="Terapija s pomočjo konja (30 minut, individualno): čiščenje konja, vodenje in jahanje z individualno prilagojenimi vajami za dosego zastavljenih ciljev. Cena 30 € za 30 minut.",
         team="Elizabeta Fijavž, specialna pedagoginja in terapevtka s pomočjo konja; članica društva ZIKS", horses="1",
         space="Pokrita jahalnica, dostop za invalidski voziček, sanitarije, parkirišče",
         url="", reg=REG + "elizabeta-fijavz/", confirmed=True),
    dict(name="Terapija s pomočjo konja – Sara Krašovec", place="Škofja vas", region=["Savinjska"], group="register", offer=["T"],
         who="Motnje v duševnem razvoju, avtizem, čustveno-vedenjske in gibalne težave", team="Sara Krašovec", horses="1",
         url="", reg=REG + "sara-krasovec/"),
    dict(name="Zavod Škatlica", place="Sveti Tomaž", region=["Podravska"], group="register", offer=["S", "P"],
         who="Avtizem, ADHD in vedenjski izzivi", team="Dora Klar", horses="2",
         url="https://www.skatlica.si/", reg=""),
    dict(name="Zavod Equiness", place="Jugorje pri Metliki", region=["Jugovzhodna Slovenija"], group="register", offer=["T", "A"],
         who="Otroci, mladostniki, odrasli in starejši, šolske in vrtčevske skupine ter uporabniki zavodov; individualno, v manjših skupinah ali za razrede",
         programs="Terapija s pomočjo konja in aktivnosti s konji.",
         team="Sara Grahelj, vodja zavoda in programov: mag. inž. zootehnike, v izobraževanju iz geštalt terapije", horses="7",
         space="Zunanja jahalnica ali ograda, dostop za invalidski voziček, sanitarije, parkirišče",
         url="https://www.equiness.eu/", reg="", confirmed=True),
    dict(name="Zavod Topot", place="Pesnica pri Mariboru", region=["Podravska"], group="register", offer=["T", "P", "S", "A"],
         who="Otroci, mladostniki in odrasli, tudi ranljivi mladostniki; individualno ali v manjših skupinah",
         programs="Učenje s pomočjo konj za mlade in odrasle. V programe za mladostnike vključujejo ranljive posameznike, tudi v okviru projektov Erasmus+. Za odrasle izvajajo programe osebnostnega razvoja. Cena po povpraševanju.",
         team="Dora Klar, direktorica in izvajalka: diplomantka mednarodnih odnosov in magistra poslovnih ved, mladinska delavka z večletnimi izkušnjami s psihosocialnim svetovanjem, zaključeno 2-letno strokovno izobraževanje za terapevtko s pomočjo konja.",
         horses="5", space="Zunanja jahalnica ali ograda, dostop za invalidski voziček, sanitarije, parkirišče",
         url="https://www.instagram.com/zavod.topot/", reg="", confirmed=True),
    dict(name="zGIBka", place="Povir pri Sežani", region=["Obalno-kraška"], group="register", offer=["T", "A"],
         who="Vedenjsko-čustvene in učne težave, tesnoba, samopodoba", team="Taja Tavčar, prof. razrednega pouka", horses="1",
         url="https://www.zgibka.com/", reg=REG + "taja-tavcar-terapevtka-s-pomocjo-konja/"),
    dict(name="LIAN – aktivnosti s konji, Andreja Zega", place="Ajdovščina, Banjšice", region=["Goriška"], group="register", offer=["T", "P", "A"],
         who="Otroci, mladostniki, odrasli in starejši, šolske in vrtčevske skupine ter uporabniki zavodov; individualno, v manjših skupinah ali za razrede",
         programs="Terapije s pomočjo konja, pedagoške intervencije in aktivnosti s konji. Podrobnosti o programih so na spletni strani lian.si.",
         team="Andreja Zega, profesorica razrednega pouka in terapevtka za izvajanje terapij s pomočjo konja", horses="2",
         space="Zunanja jahalnica ali ograda, sanitarije, parkirišče",
         url="https://lian.si", reg=REG + "andreja-zega/", confirmed=True),
    dict(name="Konjeniški center AMAY", place="Ložnica pri Žalcu", region=["Savinjska"], group="register", offer=["T", "P", "S", "D", "J", "A"],
         who="Otroci, mladostniki, odrasli in starejši; individualno, v manjših skupinah, za šole, vrtce in zavode", team="Maya Mlinar, vodja programov; Tajda Knez, strokovna sodelavka", horses="",
         space="Pokrita jahalnica, dostop za invalidski voziček, sanitarije, parkirišče",
         url="https://amay-si.com/", reg="", confirmed=True),
    dict(name="Zavod Na drugačni poti", place="Sodražica", region=["Jugovzhodna Slovenija"], group="register", offer=["T", "S"],
         who="Otroci in mladostniki; individualno delo, prilagojeno razvojni stopnji in potrebam posameznika",
         programs="Psihoterapevtsko in psihosocialno delo z otroki in mladostniki v naravnem okolju ob živalih: nedirektivni pristopi, pogovor, igra in ustvarjanje. Cilj je krepiti čustveno pismenost, samopodobo in kakovost odnosov ter spodbujati osebnostno rast",
         team="Ajda Čampa, mag. psihosoc. svet., specializantka psihoterapije otrok in mladostnikov, edukantka psihodinamske psihoterapije, terapevtka s pomočjo konj",
         horses="", space="Zunanja jahalnica ali ograda, sanitarije, parkirišče",
         url="https://www.instagram.com/drugacna_pot/", reg="", confirmed=True),
    dict(name="Zavod Hipo Team", place="Brje pri Dobravljah", region=["Goriška"], group="register", offer=["H", "P", "A"],
         who="Otroci, mladostniki in odrasli s posebnimi potrebami; programi za društva in zavode",
         team="Kristina Naglost, terapevtka s pomočjo konja (prva generacija usposabljanja v Starošincih)", horses="1",
         programs="Hipoterapija v sodelovanju s fizioterapevti-hipoterapevti z Vipavske doline, pedagoško jahanje in aktivnosti s konji, več kot 25 let",
         url="", reg="", confirmed=True),
    dict(name="Društvo Ha-Li", place="Pivka", region=["Primorsko-notranjska"], group="register", offer=["A"],
         who="Delavnice, tudi za osebe s posebnimi potrebami", team="Katarina Žmak, strokovna sodelavka", horses="4",
         url="", reg=REG + "katarina-zmak/"),
    dict(name="Kmetija Tomaževi", place="Hruševje", region=["Obalno-kraška"], group="register", offer=["A"],
         who="Osebe s posebnimi potrebami", team="Zala Stegel, strokovna sodelavka", horses="2",
         url="", reg=REG + "zala-stegel-strokovna-sodelavka-za-izvajanje-aktivnosti-s-pomocjo-konja/"),
    # --- drugi centri (ponudba po navedbah centrov) ---
    dict(name="Konjeniški klub Celje", place="Škofja vas", region=["Savinjska"], group="drugi", offer=["T", "J"],
         who="Individualno, 30-minutna srečanja", team="Nina Korošec Mladenović, mag. inkluzivne pedagogike", horses="",
         url="https://skonji.si/", reg=""),
    dict(name="Zavod Pegaz", place="Sevno pri Novem mestu", region=["Jugovzhodna Slovenija"], group="drugi", offer=["T"],
         who="Terapije in strokovna predavanja", team="", horses="", url="https://zavod-pegaz.si/", reg=""),
    dict(name="Društvo Hippos", place="Slovenska Istra", region=["Obalno-kraška"], group="drugi", offer=["H", "J", "A"],
         who="Otroci; hipoterapija in terapevtsko jahanje", team="", horses="4", url="https://drustvohippos.si/", reg=""),
    dict(name="Konjeniški center Si", place="Ljubljana, Stožice", region=["Osrednjeslovenska"], group="drugi", offer=["H", "P", "S", "J"],
         who="Hipoterapija, pedagoško in psihoterapevtsko jahanje, prilagojeno športno jahanje", team="", horses="",
         url="https://www.konjeniskicenter.com/", reg=""),
    dict(name="Zavod Villa Artemida", place="Mirna Peč", region=["Jugovzhodna Slovenija"], group="register", offer=["T", "J", "A"],
         who="Otroci, mladostniki, odrasli, starejši, šolske in vrtčevske skupine ter uporabniki zavodov; individualno in v skupinah",
         programs="Terapije in aktivnosti s konji",
         team="Urša Rangus, inštruktorica jahanja, dipl. terapevtka s pomočjo konj, dipl. vzgojiteljica predšolskih otrok, vodja programov",
         horses="5", space="Zunanja jahalnica ali ograda, klančina za vzpenjanje, dostop za invalidski voziček, sanitarije, parkirišče",
         url="https://villa-artemida.si/", reg="", confirmed=True),
    dict(name="Zavod 16 podkvic", place="Litija", region=["Zasavska"], group="drugi", offer=["J"],
         who="Terapevtsko jahanje", team="", horses="", url=KZS + "zavod-16-podkvic/", reg=""),
    dict(name="Pesniški dvor", place="Pesnica pri Mariboru", region=["Podravska"], group="drugi", offer=["J", "A", "T"],
         who="Terapevtsko jahanje, aktivnosti in terapije s pomočjo konja", team="", horses="",
         url=KZS + "drustvo-za-aktivnosti-in-terapijo-s-pomocjo-konja-pesniski-dvor-happf-farm/", reg=""),
    dict(name="Posestvo Marsilea", place="Pacinje, Dornava", region=["Podravska"], group="drugi", offer=["J"],
         who="Terapevtsko jahanje, tudi za člane društva Sonček Ptuj–Ormož", team="", horses="",
         url="https://spc-cid.si/posestvo-marsilea/", reg=""),
    dict(name="Konjeniško-terapevtski zavod KONI", place="Šentjanž pri Dravogradu", region=["Koroška"], group="register", offer=["T", "S", "J", "A"],
         who="Otroci, mladostniki, odrasli, starejši ter šolske in vrtčevske skupine; individualno, v manjših skupinah in za razrede",
         programs="Terapije in aktivnosti s konji, ki spodbujajo razvoj socialnih veščin, pozitivne samopodobe, samozavesti in sposobnosti odločanja. Coaching s konji za odrasle, programi za pare in družine ter izkustveni programi za skupine, namenjeni krepitvi zaupanja, komunikacije in sodelovanja. Cena po dogovoru glede na obliko izvajanja.",
         team="Laura Polajner, psihologinja, terapevtka s pomočjo konja in inštruktorica jahanja; vodja programov",
         horses="", space="Zunanja jahalnica ali ograda, dostop za invalidski voziček, sanitarije, parkirišče",
         url="", reg="", confirmed=True),
    # --- društva, ki programe organizirajo ---
    dict(name="Sonček – Mariborsko društvo za cerebralno paralizo", place="Maribor", region=["Podravska"], group="organizator", offer=["J", "H"],
         who="Člani društva; terapevtsko jahanje na partnerskih lokacijah", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Sonček Ptuj–Ormož", place="Ptuj", region=["Podravska"], group="organizator", offer=["H"],
         who="Člani društva; hipoterapija na Posestvu Marsilea", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Društvo Sonček Posavje", place="Leskovec pri Krškem", region=["Posavska"], group="organizator", offer=["H", "J"],
         who="Člani društva", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Društvo Sonček Celje", place="Celje", region=["Savinjska"], group="organizator", offer=["J"],
         who="Člani društva", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Sonček – Gorenjsko društvo za cerebralno paralizo", place="Kranj", region=["Gorenjska"], group="organizator", offer=["H"],
         who="Člani društva", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Sonček – Primorsko društvo za cerebralno paralizo", place="Nova Gorica", region=["Goriška"], group="organizator", offer=["H"],
         who="Člani društva; hipoterapija v Brjah", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Sonček – Notranjsko društvo za cerebralno paralizo", place="Slavinje", region=["Primorsko-notranjska"], group="organizator", offer=["H", "J"],
         who="Hipoterapija za člane društva pri Zavodu Hipo Team v Brjah pri Ajdovščini", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Sonček – Društvo za cerebralno paralizo Dolenjske in Bele krajine", place="Novo mesto", region=["Jugovzhodna Slovenija"], group="organizator", offer=["H", "J"],
         who="Člani društva", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
    dict(name="Društvo za cerebralno paralizo Ponikve", place="Videm-Dobrepolje", region=["Osrednjeslovenska"], group="organizator", offer=["H"],
         who="Člani, tudi odrasli", team="", horses="", url="https://www.soncek.org/drustva/", reg=""),
]


def shown_centers():
    """Centri, ki so potrdili sodelovanje in so javno prikazani."""
    return [c for c in CENTERS if c.get("confirmed")]


# ---------------- MREŽA SODELOVANJ ----------------
# Obstoječa sodelovanja med centri in ustanovami (šole, vrtci, zavodi, društva).
# center  = točno ime centra iz CENTERS (center mora biti prikazan, confirmed=True)
# partner = ime ustanove; kraj; regija (ena od REGIONS); vrsta = Šola / Vrtec / Zavod / Društvo / Občina / Drugo / Center (sodelovanje med centri – ne prikažemo med ustanovami)
# kaj     = kratko, kaj izvajajo skupaj
# vir     = "potrjeno" (potrdili obe strani) | "center" (navedel center) | "javno" (javni vir, npr. spletna stran ustanove)
# porocilo = (neobvezno) povezava do javnega poročila o skupnem programu; prikaže se le, če obstaja
PARTNERSHIPS = [
    # Zavod Equiness – navedla Sara Grahelj po e-pošti (10. 12. 2026) za objavo v mreži
    dict(center="Zavod Equiness", partner="OŠ Bršljin", kraj="Novo mesto", regija="Jugovzhodna Slovenija", vrsta="Šola", kaj="Sodelovanje s šolo", vir="center"),
    dict(center="Zavod Equiness", partner="OŠ Loka Črnomelj", kraj="Črnomelj", regija="Jugovzhodna Slovenija", vrsta="Šola", kaj="Sodelovanje s šolo", vir="center"),
    dict(center="Zavod Equiness", partner="Belokranjski domovi za starejše", kraj="Bela krajina", regija="Jugovzhodna Slovenija", vrsta="Zavod", kaj="Sodelovanje z domovi za starejše", vir="center"),
    dict(center="Zavod Equiness", partner="Zavod Zajčja luknja", kraj="", regija="", vrsta="Zavod", kaj="Sodelovanje z zavodom", vir="center"),
    dict(center="Zavod Equiness", partner="Zavetje narave", kraj="", regija="", vrsta="Drugo", kaj="Sodelovanje", vir="center"),
    dict(center="Zavod Equiness", partner="Kempler Institut", kraj="Nizozemska", regija="Tujina", vrsta="Drugo", kaj="Mednarodno sodelovanje", vir="center"),
    # Iz javnih virov (19. 11. 2026) – v potrditev poslano centrom po e-pošti; vir_url = kje je sodelovanje objavljeno.
    # Rock Ranč – navedla Živa Logar v obrazcu (22. 11. 2026), objava potrjena
    dict(center="Zavedno delo s konji, Rock Ranč", partner="Strokovni center Kranj", kraj="Kranj", regija="Gorenjska", vrsta="Zavod", kaj="Projekt aktivnosti s pomočjo konj za mladostnike (2026), načrtujejo nadaljevanje", vir="potrjeno", vir_url="https://vzkranj.splet.arnes.si/2026/08/02/rock-ranc/"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="OŠ Ferda Vesela Šentvid pri Stični", kraj="Šentvid pri Stični", regija="Osrednjeslovenska", vrsta="Šola", kaj="Sodelovanje s šolo", vir="center"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="CSD Grosuplje (Palčica)", kraj="Grosuplje", regija="Osrednjeslovenska", vrsta="Zavod", kaj="Sodelovanje s CSD", vir="center"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="Strokovni center Višnja Gora", kraj="Višnja Gora", regija="Osrednjeslovenska", vrsta="Zavod", kaj="Izobraževanje strokovnih delavk in obisk mladostnikov na ranču", vir="potrjeno"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="Bolnišnica za otroke Šentvid pri Stični", kraj="Šentvid pri Stični", regija="Osrednjeslovenska", vrsta="Zavod", kaj="Sodelovanje z bolnišnico", vir="center"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="Zavod Nazaj na konja", kraj="Starošince", regija="Podravska", vrsta="Center", kaj="Strokovno sodelovanje", vir="center"),
    dict(center="Zavedno delo s konji, Rock Ranč", partner="Vzgojni zavod Veržej", kraj="Veržej", regija="Pomurska", vrsta="Zavod", kaj="Erasmus+ projekt Konjerastniki", vir="javno", vir_url="https://www.vzgojni-zavod-verzej.si/2026/06/01/konjerastniki-zakljucek-projekta/"),
    dict(center="Zavod Škatlica", partner="Vzgojni zavod Veržej", kraj="Veržej", regija="Pomurska", vrsta="Zavod", kaj="Erasmus+ projekt Konjerastniki", vir="javno", vir_url="https://www.vzgojni-zavod-verzej.si/2026/06/01/konjerastniki-zakljucek-projekta/"),
    dict(center="Zavod Hipo Team", partner="CIRIUS Vipava", kraj="Vipava", regija="Goriška", vrsta="Zavod", kaj="Hipoterapija", vir="center"),
    dict(center="Zavod Hipo Team", partner="Sonček – Primorsko društvo za cerebralno paralizo", kraj="Nova Gorica", regija="Goriška", vrsta="Društvo", kaj="Hipoterapija in aktivnosti s konji", vir="center"),
    dict(center="Zavod Hipo Team", partner="Sožitje Ajdovščina-Vipava", kraj="Ajdovščina", regija="Goriška", vrsta="Društvo", kaj="Aktivnosti s konji", vir="center"),
    dict(center="Zavod Hipo Team", partner="Sonček – Notranjsko društvo za cerebralno paralizo", kraj="Slavinje", regija="Primorsko-notranjska", vrsta="Društvo", kaj="Hipoterapija", vir="center"),
    dict(center="Marengo dežela", partner="Društvo Sožitje Krško", kraj="Krško", regija="Posavska", vrsta="Društvo", kaj="Redno sodelovanje", vir="center"),
    dict(center="Marengo dežela", partner="Društvo Sožitje Brežice", kraj="Brežice", regija="Posavska", vrsta="Društvo", kaj="Redno sodelovanje", vir="center"),
    dict(center="Marengo dežela", partner="Društvo za cerebralno paralizo Sonček Posavje", kraj="Leskovec pri Krškem", regija="Posavska", vrsta="Društvo", kaj="Redno sodelovanje", vir="center"),
    dict(center="Marengo dežela", partner="OŠ dr. Mihajla Rostoharja Krško", kraj="Krško", regija="Posavska", vrsta="Šola", kaj="Občasno sodelovanje", vir="center"),
    dict(center="Konjeniški zavod EPONA", partner="Polžek – društvo za otroke s posebnimi potrebami", kraj="Novo mesto", regija="Jugovzhodna Slovenija", vrsta="Društvo", kaj="Terapije s pomočjo konja za otroke", vir="center"),
    dict(center="Konjeniški zavod EPONA", partner="Sonček – Društvo za cerebralno paralizo Dolenjske in Bele krajine", kraj="Novo mesto", regija="Jugovzhodna Slovenija", vrsta="Društvo", kaj="Terapije s pomočjo konja", vir="center"),
    dict(center="Marengo dežela", partner="OŠ Ane Gale Sevnica", kraj="Sevnica", regija="Posavska", vrsta="Šola", kaj="Občasno sodelovanje", vir="center"),
    dict(center="LIAN – aktivnosti s konji, Andreja Zega", partner="Ljudska univerza Ajdovščina", kraj="Ajdovščina", regija="Goriška", vrsta="Drugo", kaj="Sodelovanje kot zunanja sodelavka", vir="center"),
    dict(center="LIAN – aktivnosti s konji, Andreja Zega", partner="DS Camping Banjšice", kraj="Banjšice", regija="Goriška", vrsta="Drugo", kaj="Aktivnosti s konji za otroke na Banjšicah", vir="center"),
    dict(center="LIAN – aktivnosti s konji, Andreja Zega", partner="OŠ Kozara Nova Gorica", kraj="Nova Gorica", regija="Goriška", vrsta="Šola", kaj="Aktivnosti s konji na Banjšicah (šolsko leto 2025/26)", vir="center"),
    dict(center="LIAN – aktivnosti s konji, Andreja Zega", partner="OŠ Miren, podružnica Kostanjevica", kraj="Kostanjevica na Krasu", regija="Goriška", vrsta="Šola", kaj="Aktivnosti s konji na Banjšicah (šolsko leto 2025/26)", vir="center"),
    dict(center="Konjeniški center AMAY", partner="II. osnovna šola Žalec", kraj="Žalec", regija="Savinjska", vrsta="Šola", kaj="Športni dan s konji za učence oddelka s prilagojenim programom", vir="center"),
]


# ---------------- KOORDINATE ZA ZEMLJEVID MREŽE ----------------
# Približna lega po kraju (lat, lng). Ključ = ime centra iz CENTERS ali ime partnerja iz PARTNERSHIPS.
# Nov center ali partner brez koordinat se na zemljevidu ne pokaže (v seznamu pa je).
COORDS = {
    "Konjeniško-terapevtski zavod KONI": (46.5650, 15.0230),
    "Terapija s pomočjo konja – Elizabeta Fijavž": (46.3880, 15.1000),
    "CUDV Dobrna": (46.3366, 15.2264),
    "CUDV Draga": (45.9612, 14.5282),
    "CIRIUS Vipava": (45.8466, 13.9620),
    "Zavod Nazaj na konja": (46.3890, 15.7980),
    "Terapevtsko-konjeniški zavod Olsen": (45.6820, 14.1960),
    "Konjeniško-terapevtski zavod Arion": (46.0700, 14.4700),
    "Moonrise – terapije s pomočjo konj": (46.1360, 14.6000),
    "Zavod Topot": (46.6070, 15.6780),
    "Zavedno delo s konji, Rock Ranč": (45.9530, 14.8430),
    "Marengo dežela": (46.0130, 15.3900),
    "Konjeniški zavod EPONA": (45.7880, 15.1250),
    "Polžek – društvo za otroke s posebnimi potrebami": (45.8040, 15.1560),
    "Sonček – Društvo za cerebralno paralizo Dolenjske in Bele krajine": (45.8075, 15.1610),
    "Športno-terapevtski klub Pegasus": (45.9980, 14.9290),
    "Konjeniški center AMAY": (46.2630, 15.1780),
    "Zavod Equiness": (45.6370, 15.3020),
    "OŠ Bršljin": (45.8150, 15.1520),
    "OŠ Loka Črnomelj": (45.5730, 15.1880),
    "Belokranjski domovi za starejše": (45.5790, 15.1950),
    "LIAN – aktivnosti s konji, Andreja Zega": (45.8870, 13.9080),
    "Ljudska univerza Ajdovščina": (45.8860, 13.9050),
    "DS Camping Banjšice": (46.0350, 13.7000),
    "OŠ Kozara Nova Gorica": (45.9530, 13.6480),
    "OŠ Miren, podružnica Kostanjevica": (45.8510, 13.6330),
    "II. osnovna šola Žalec": (46.2500, 15.1650),
    "Zavod Hipo Team": (45.8870, 13.7740),
    "Društvo Sožitje Krško": (45.9590, 15.4920),
    "Društvo Sožitje Brežice": (45.9040, 15.5920),
    "Društvo za cerebralno paralizo Sonček Posavje": (45.9370, 15.4620),
    "OŠ dr. Mihajla Rostoharja Krško": (45.9640, 15.4850),
    "OŠ Ane Gale Sevnica": (46.0080, 15.3150),
    "Sonček – Primorsko društvo za cerebralno paralizo": (45.9560, 13.6480),
    "Sožitje Ajdovščina-Vipava": (45.8870, 13.9090),
    "Sonček – Notranjsko društvo za cerebralno paralizo": (45.7160, 14.2450),
    "Strokovni center Kranj": (46.2390, 14.3556),
    "Vzgojni zavod Veržej": (46.5840, 16.1650),
    "OŠ Ferda Vesela Šentvid pri Stični": (45.9500, 14.8410),
    "CSD Grosuplje (Palčica)": (45.9550, 14.6580),
    "Strokovni center Višnja Gora": (45.9580, 14.7460),
    "Bolnišnica za otroke Šentvid pri Stični": (45.9545, 14.8470),
}


# Spletne strani partnerjev v mreži (ime iz PARTNERSHIPS -> povezava).
# Kjer ustanova nima svoje strani, je povezava na stran zveze, ki jo navaja.
PARTNER_URLS = {
    "Polžek – društvo za otroke s posebnimi potrebami": "http://www.polzek.si/",
    "CIRIUS Vipava": "https://www.cirius-vipava.si/",
    "Strokovni center Kranj": "https://www.sc-kranj.si/",
    "Vzgojni zavod Veržej": "https://www.vzgojni-zavod-verzej.si/",
    "OŠ dr. Mihajla Rostoharja Krško": "https://osmr.splet.arnes.si/",
    "OŠ Ane Gale Sevnica": "https://www.os-anegale.si/",
    "Društvo Sožitje Krško": "https://www.zveza-sozitje.si/zasavsko-posavsko-in-dolenjsko-podrocje.html",
    "Društvo Sožitje Brežice": "https://www.zveza-sozitje.si/zasavsko-posavsko-in-dolenjsko-podrocje.html",
    "Sožitje Ajdovščina-Vipava": "https://www.zveza-sozitje.si/",
    "Društvo za cerebralno paralizo Sonček Posavje": "https://www.soncek.org/drustva/",
    "Sonček – Primorsko društvo za cerebralno paralizo": "https://www.soncek.org/drustva/",
    "Sonček – Notranjsko društvo za cerebralno paralizo": "https://www.soncek.org/drustva/",
}


# Projekti za podporo (Equeli Impact). Objavimo samo projekte, ki jih je izvajalec potrdil.
# Denar gre neposredno izvajalcu; Equeli sredstev ne zbira in ne posreduje.
PROJECTS = [
    dict(slug="epona-terapije-2027", kind="Terapije", center="Konjeniški zavod EPONA", place="Novo mesto · Jugovzhodna Slovenija",
         title="Redne terapije s pomočjo konja za otroke v letu 2027",
         goal="Otrokom s posebnimi potrebami iz družin, ki si rednih obravnav ne morejo privoščiti, omogočiti celoten cikel terapije s pomočjo konja.",
         who="Otroci s posebnimi potrebami; Epona sodeluje z društvom Polžek in Društvom Sonček Dolenjske in Bele krajine",
         budget=[("Pet obravnav za enega otroka", "220 €"), ("Cel cikel desetih obravnav za enega otroka", "400 €"), ("Cikel desetih obravnav za pet otrok", "2.000 €")],
         total="400 € na otroka", note="Zneski temeljijo na cenah Epone. Podpora je mogoča kot donacija ali sponzorstvo."),
    dict(slug="epona-raziskava-myotonpro", kind="Raziskava", center="Konjeniški zavod EPONA", place="Novo mesto · Jugovzhodna Slovenija",
         title="Klinična raziskava: hipoterapija pri spastični cerebralni paralizi",
         goal="Epona načrtuje klinično raziskavo, kako hipoterapija vpliva na viskoelastične lastnosti ledvenega dela fascije pri osebah s spastično obliko cerebralne paralize. Meritve so neinvazivne in neboleče. Raziskavo je odobrila Komisija za etiko RS.",
         who="Osebe s spastično obliko cerebralne paralize; meritve vsak dan, najmanj šest mesecev",
         budget=[("Naprava MyotonPRO za merjenje lastnosti mehkih tkiv", "7.285 €")],
         total="7.285 €", note="Znesek po aktualni ponudbi proizvajalca.",
         link=("myoton.com", "https://www.myoton.com/")),
    dict(slug="rock-ranc-zavodi-2027", funded=True, kind="Delavnice in terapije", center="Zavedno delo s konji, Rock Ranč", place="Šentvid pri Stični · Osrednjeslovenska",
         title="Otroci iz zavodov ob konjih v letu 2027",
         goal="Skupinam iz zavodov omogočiti, da tudi v letu 2027 redno prihajajo na ranč. Otroci ob konjih, v naravi in z vrstniki gradijo sodelovanje, zaupanje, zdrave meje in samoregulacijo. Programi so se izkazali, projektna sredstva pa se iztekajo.",
         who="Otroci in mladostniki s posebnimi potrebami ter iz ranljivih okolij; Rock Ranč sodeluje s Strokovnim centrom Kranj, SC Višnja Gora, Bolnišnico za otroke Šentvid pri Stični in CSD Grosuplje (Palčica)",
         budget=[("Dvourna delavnica s konji za skupino petih mladostnikov", "300 €"), ("Dan dejavnosti s konji za cel razred (25 učencev)", "375 €"), ("Deset ur redne terapije s pomočjo konja za enega otroka", "600 €"), ("Deset delavnic za skupino iz zavoda, celo leto", "3.000 €")],
         total="od 300 €", note="Zneski temeljijo na cenah Rock Ranča. Podpora je mogoča kot donacija ali sponzorstvo.",
         link=("rockranch.si", "https://rockranch.si/")),
    dict(slug="soncek-notranjska-hipo-team-2027", kind="Terapije", center="Zavod Hipo Team", place="Brje pri Ajdovščini · Goriška",
         title="Redne terapije s konjem za otroke Društva Sonček Notranjska",
         goal="Društvo Sonček Notranjska za svoje člane organizira hipoterapijo pri Zavodu Hipo Team. Terapija poteka enkrat na teden za štiri otroke, a se zaradi stroškov ne morejo vsi udeleževati redno. S podporo bi otroci lahko prihajali vsak teden, ne glede na to, ali si starši doplačilo lahko privoščijo.",
         who="Otroci s cerebralno paralizo in drugimi gibalnimi ovirami, člani Društva Sonček Notranjska; hipoterapijo izvaja ekipa Zavoda Hipo Team s hipoterapevtko",
         budget=[("En teden terapije za štiri otroke (delež društva)", "220 €"), ("En mesec terapij za štiri otroke (delež društva)", "880 €"), ("Doplačilo staršev za en termin enega otroka", "20 €")],
         total="od 20 €", note="Zneski po navedbah Društva Sonček Notranjska. Podpora je mogoča kot donacija društvu ali izvajalcu."),
    dict(slug="sc-visnja-gora-rock-ranc-2027", kind="Delavnice in terapije", center="Zavedno delo s konji, Rock Ranč", place="Šentvid pri Stični · Osrednjeslovenska",
         title="Program s konji za mladostnike Strokovnega centra Višnja Gora",
         goal="Strokovni center Višnja Gora si želi za skupino šestih do sedmih mladostnikov redni program na Rock Ranču. Strokovni delavki centra sta se na ranču že izobraževali, mladostniki pa so bili tam na obisku. Sredstev za redni program center nima.",
         who="Mladostniki s čustvenimi in vedenjskimi težavami iz Strokovnega centra Višnja Gora, skupaj s strokovnima delavkama centra",
         budget=[("Dvourna delavnica s konji za skupino mladostnikov", "300 €"), ("Deset delavnic za skupino, celo leto", "3.000 €")],
         total="od 300 €", note="Zneski temeljijo na cenah Rock Ranča. Podpora je mogoča kot donacija ali sponzorstvo.",
         link=("rockranch.si", "https://rockranch.si/")),
    dict(slug="sc-kranj-rock-ranc-2027", kind="Delavnice in terapije", center="Zavedno delo s konji, Rock Ranč", place="Šentvid pri Stični · Osrednjeslovenska",
         title="Nadaljevanje programa s konji za otroke Strokovnega centra Kranj",
         goal="Strokovni center Kranj je v letu 2026 skupaj z Rock Rančem izvajal program s konji, ki se konča z letom. Izkušnje so bile zelo dobre, zato želijo program nadaljevati tudi v letu 2027.",
         who="Otroci in mladostniki s čustvenimi in vedenjskimi težavami iz Strokovnega centra Kranj, skupaj s strokovnimi delavkami centra",
         budget=[("Dvourna delavnica s konji za skupino", "300 €"), ("Deset delavnic za skupino, celo leto", "3.000 €")],
         total="od 300 €", note="Zneski temeljijo na cenah Rock Ranča. Podpora je mogoča kot donacija ali sponzorstvo.",
         link=("rockranch.si", "https://rockranch.si/")),
]
