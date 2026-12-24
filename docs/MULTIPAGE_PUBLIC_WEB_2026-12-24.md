# AREA 10 / P0 – vícestránková veřejná prezentace, 24. 12. 2026

**READY_FOR_OWNER_APPROVAL / NOT_DEPLOYED.** Kandidát je pouze v samostatné pracovní větvi a Draft PR. Bez nového výslovného souhlasu nemergovat ani nenasazovat.

## Důvod a návaznost

Vlastník předal anonymizovanou informaci, že podpora Google 24.12.2026 označila obsahovou hloubku jednostránkového webu a chybějící standardní podstránky za nedostatečné a nabídla nové posouzení po doplnění. Jde o OWNER_REPORTED_SUPPORT_FEEDBACK: originál korespondence v této relaci nebyl samostatně načten. Nejde o nový technický FAIL předchozího vydání.

Předchozí PR3 a dokumentační PR114 jsou MERGED; release `e1374981ea2fc904c7961c9b604a6093c1282e0c`, Pages run51418548066 SUCCESS a produkční akceptace zůstávají historicky platné. Nové otevření mění obsahový cíl. [Přípravný protokol minulého vydání](NONPROFIT_PUBLIC_WEB_2026-12-23.md) a [skutečné produkční uzavření v AREA10](https://github.com/vojtechmatras/horoklub-dokumentace/blob/847fc0cf1786ccfa447fb40e36e5f0c41669fdf9/project-memory/AREA_10_PUBLIC_PRESENTATION.md) se nepřepisují.

## Preflight a prostředí

Ověřen origin `https://github.com/vojtechmatras/horoklubbrandys-web.git`, main `e1374981ea2fc904c7961c9b604a6093c1282e0c`. Kanonický klon C:/Horoklub/horoklubbrandys-web byl čistý na předchozí kandidátní větvi b2e276a. Po fetch založena nová `draft/nonprofit-multipage-20261224` přímo z origin/main; nebyl potřeba další worktree/klon. Původní refs, pracovní prostředí a důkazy zachovány. Repo-local AGENTS není přítomen. Přečteny globální instrukce, projektové pokyny, OPTIMIZATION_STANDARD §11, aktuální oblast/stav a relevantní HK-TECH-027/029.

Centrální main `847fc0cf1786ccfa447fb40e36e5f0c41669fdf9`; otevřené PR čtecím inventářem zkontrolovány. Jediný souběžný web PR2 je OPEN/DRAFT, HEAD `25375a663f16d6ff699ee117db63f392b218595d`. Není změněn, rebasován ani začleňován. Centrální GDPR/OAuth/stanovy a ostatní větve zachovány.

[Pages preflight](evidence/2026-12-24/pages-before.json): legacy, main /, původní doména, HTTPS enforced a built. Nová pracovní větev žádný deployment nespouští; workflow/config publikace nepřidány. Živý HTML blob `dde2e8a07e5ab1ff41b96074f54115f2514142b7` se shoduje s původním produkčním main. Jednotlivé nové URL nejsou vydávány za produkčně dostupné.

ZIP Horoklub-navrh.zip přečten bez spuštění/extrakce jeho kódu. Obsahuje šest krátkých HTML a multi.css, ale žádné původní assety. Byl jen srovnávacím podkladem. Nepřebírán navržený cover podklad, zjednodušené metadata ani neověřený rejstříkový odkaz. Implementace vychází přímo z produkce; nové multi.css, generátor či framework v aplikaci nejsou.

## Skutečná architektura a obsah

| URL po případném vydání | Dokument | Vlastní obsah |
|---|---|---|
| / | index.html | zachovaný slogan a úvod; souvislost tréninků, rozcestník a identita |
| /o-nas/ | o-nas/index.html | vznik 2020, místní neziskové poslání, přístup k dětem, vazba k doméně |
| /krouzky/ | krouzky/index.html | začátečníci/mírně pokročilí, dvě pokročilé skupiny, náplň, týdenní režim a postup prvního dotazu |
| /aktivity/ | aktivity/index.html | interní závody, rychlost, vytrvalost včetně tříminutových měření, smysl srovnatelných podmínek |
| /kontakt/ | kontakt/index.html | oficiální e-mail, dotaz rodiče a rozlišení sídla od místa tréninků |
| /dokumenty/ | dokumenty/index.html | skutečně ověřené přímé oficiální odkazy, vysvětlení výpisu/Sbírky listin/ARES |

Každý dokument má jedinečný title/description/H1/canonical. Všech šest položek navigace je na každé stránce; jedna správná aria-current=page, skip link na focusovatelný main, související obsahové odkazy a společná úplná identifikační patička. Navigace se na mobilu přirozeně zalomí, bez hamburgeru nebo JavaScriptu. Jediný společný styles.css, originální assets a CNAME. Logo má zachované rozměry/proporce; původní CSS zachováno jako základ a rozšířeno pro navigaci a podstránky. Podstránky mají mírnější dekorativní pozadí a užší čtecí sloupec.

## Zdroje konkrétních tvrzení

Všechny centrální odkazy níže byly čteny na main847fc0c. Do veřejných HTML přeneseny jen veřejně vhodné skutečnosti, žádné interní URL, identifikátory aplikací nebo osobní záznamy.

| Tvrzení | Podklad a hranice |
|---|---|
| název, IČO09666826, spolek, sídlo Karla Tájka1501/25001 Brandýs nad Labem-Stará Boleslav, soud L74063 a vznik5.12.2020 | předchozí oficiální rejstřík/ARES ověření; aktuální výpis znovu dostupný, bez rozporu |
| neziskový účel a místní sportovní lezení/horolezectví | zapsaný účel a dříve přečtené čl.I–II platných stanov2020; AREA11 odděluje interní archiv a právní návrhy |
| skupina pro začátečníky/mírně pokročilé a dvě pokročilé; týdenní pravidelnost | AREA01 §2 Skupiny a workflow; AREA02 potvrzuje provozní skupiny a účast. Konkrétní časy, kapacity ani volná místa se nepřenášejí jako aktuálně ověřená nabídka |
| technika, koordinace, síla, vytrvalost, postupný rozvoj, bezpečné chování | předchozí vlastníkem schválené texty a aktuální výslovné zadání; jde o srozumitelné rozvedení náplně, nikoli novou kvalifikaci či garanci |
| interní závody, pokusy, rychlostní TOP/limit/výška, vytrvalost a srovnatelnost stěn | AREA12 eviduje skutečný závodní provoz a kontrolní měření, 3min/180s vytrvalost a oddělení rychlostních lokalit; osobní výkony, data a technické detaily nezveřejněny |
| kontakt horoklub@email.cz a doména | oficiální kontakt určen vlastníkem a předchozí web; nevytvořen nový doménový mailbox |
| sídlo není údaj o místě tréninku | pouze identifikační role zapsané adresy; místo tréninků aktuálně veřejně doloženo nebylo, proto se neodhaduje |

AREA09 obsahuje jen obecný rozsah provozu, nedokládá dnešní dostupnost míst. AREA02 je historická/revizní evidence, ne autorita pro nový veřejný rozvrh. Detailní anonymizovaná reportáž o konkrétní datované akci nebyla bezpečně doložena; žádná událost, účast, úspěch či partnerství nebyly vymyšleny. Uvedeny ověřené typy skutečných aktivit. Údaje z neveřejných listin, podpisy a osobní data se nekopírují.

Veřejné cíle: [platný výpis](https://or.justice.cz/ias/ui/rejstrik-firma.vysledky?subjektId=1103233&typ=PLATNY), [Sbírka listin](https://or.justice.cz/ias/ui/vypis-sl-firma?subjektId=1103233), [ARES](https://ares.gov.cz/ekonomicke-subjekty/res/09666826). Všechny HTTP200; Sbírka potvrzuje subjekt a listiny, ARES navíc skutečně vykreslen v Edge a potvrdil název/IČO, nikoli pouze generické SPA200. [Výsledky odkazů](evidence/2026-12-24/public-links.json). E-mail neodesílán, soukromé ani interní portály neodkazovány. Žádné GDPR/OAuth návrhy z PR2 publikovány.

## Automatické a skutečné browserové testy

`check_static.py --self-test`: STATIC_CHECKS_PASS a **25/25 negativních mutací odmítnuto**. Rozšířen původní skript bez závislostí: šest dokumentů, průchodnost celého menu, cesty a křížové kotvy, společné assety, úplná identita, metadata/H1 a jejich jedinečnost, aria-current, mailto, povolené externí cíle, žádné aktivní/interní prvky, dočasný text, CSS a CNAME. HTML má vyvážené značky; CSS kontrolováno staticky a nativním browserovým parserem/CSS.supports. Negativní testy jen v TemporaryDirectory; zahrnují chybějící podstránku, nesprávnou navigaci/current, duplicitní description, neplatné kotvy, cizí obrázek/odkaz, script, inline handler, chybnou identitu/metadata/canonical, poškozený asset a CSS.

Skutečný Edge/Chromium159.0.4402.55, lokální HTTP server. **36/36 vykreslení PASS**, klikací navigační cyklus všech šesti URL v každé velikosti PASS. V každém případě: bez horizontálního přetečení (0px), prvků přes okraj a kolizí navigace; načtené logo/pozadí/favicon48×48; poměr loga zachován a pozadí contain; všechny CSS deklarace přijaty; bez HTTP/pageerror. Tab projde odkazy se zřetelným focus, kontakt i dokumenty dosažitelné, skip link Enter skutečně zaměří main.

| Rozměr | Šest stránek | Nejnižší kontrast textu ze šesti |
|---|---|---|
|320×568|PASS|4,617:1|
|390×844|PASS|4,752:1|
|768×1024|PASS|5,193:1|
|1366×768|PASS|6,979:1|
|1920×1080|PASS|7,179:1|
|200% ekvivalentní reflow:683×384CSSpx/DPR2|PASS|5,545:1|

Kontrast vůči skutečně vykreslenému podkladu pod všemi textovými uzly: běžné texty >=4,5:1, velké >=3:1, 36/36 PASS. [Browser výsledky včetně hashů testovaných vstupů](evidence/2026-12-24/browser-results.json), [kontrast po stránkách](evidence/2026-12-24/contrast.json). Všech 12 individuálních PC/mobilních snímků přímo prohlédnuto; ostatní čtyři varianty posouzeny v kontaktních přehledech skutečných celostránkových screenshotů. Čitelnost, kompozice dítěte a loga, odsazení, zalomení a chybějící části bez zjištěné závady. DOM test sám není vydáván za vizuální akceptaci.

## Náhledy pro vlastníka

[Společný desktop](evidence/2026-12-24/contact-1366.png) · [společný mobil](evidence/2026-12-24/contact-390.png). Individuální celostránkové snímky:

|Stránka|Desktop1366|Mobil390|
|---|---|---|
|Úvod|[náhled](evidence/2026-12-24/preview-uvod-1366.png)|[náhled](evidence/2026-12-24/preview-uvod-390.png)|
|O nás|[náhled](evidence/2026-12-24/preview-o-nas-1366.png)|[náhled](evidence/2026-12-24/preview-o-nas-390.png)|
|Kroužky|[náhled](evidence/2026-12-24/preview-krouzky-1366.png)|[náhled](evidence/2026-12-24/preview-krouzky-390.png)|
|Aktivity|[náhled](evidence/2026-12-24/preview-aktivity-1366.png)|[náhled](evidence/2026-12-24/preview-aktivity-390.png)|
|Kontakt|[náhled](evidence/2026-12-24/preview-kontakt-1366.png)|[náhled](evidence/2026-12-24/preview-kontakt-390.png)|
|Dokumenty|[náhled](evidence/2026-12-24/preview-dokumenty-1366.png)|[náhled](evidence/2026-12-24/preview-dokumenty-390.png)|

200% je přesně popsané ekvivalentní přeskupení, ne ruční toolbar zoom. Nejde o kompletní audit přístupnosti. Fyzický telefon, další enginy, favicon přímo v liště a produkční vykreslení nového kandidáta NOT_TESTED. Zachován výslovně schválený lokální48px favicon; obecná manuálová varianta externí32px se z PR2 nepřebírá. Počet stránek ani testy negarantují aktivaci Google.

## Grafická integrita a ochrany

[Úplné SHA256 a Git bloby](evidence/2026-12-24/asset-hashes.json), nulový diff proti produkčnímu main:

- logo: `64af3222c03e96ead2edc27e2eef9d2685ddd7ea`
- originální pozadí: `3d0dde1d6105c339b9849dcecde15ce53d85c6df`
- lokální favicon: `fdf7a74abbf9328999744e9deb146aa1e561e818`

Žádné generované náhrady, nové obrázky v aplikačních assets, obchod/ceny, přihlašování, formuláře, cookies, analytika, externí fonty nebo runtime závislosti. Nové PNG jsou pouze testovací screenshoty v docs/evidence. CNAME a publikace nezměněny.

## Reakce na Google a vydávací brána

[Oficiální návod Google9937659](https://support.google.com/nonprofits/answer/9937659) znovu přečten: požaduje funkční konkrétní obsah, jasnou identitu/vztah k doméně a organizační údaje. Nestanovuje univerzální počet podstránek. Šest samostatných URL, podrobnější popis skutečných skupin a aktivit, kontaktní informace a veřejné zdroje reagují na individuální připomínku předanou vlastníkem. Návrh není jen rozdělením původního odstavce; každá stránka přináší vlastní vysvětlení a další cestu návštěvníka. Nejsou tvrzeny nové úspěchy ani komerční programy. Posouzení obsahu proti připomínce PASS; finální rozhodnutí je výhradně na Google a není garantováno.

PR2 při případném budoucím schválení vyžaduje ruční sladění homepage, společné navigace/patiček, CSS, testů, favicon a odkazů na právní dokumenty. Nic z něj automaticky nevracet ani nemergovat. Kontrola pomocí git merge-tree potvrdila konflikty v index.html, styles.css, check_static.py a README.md; žádný skutečný merge/rebase či změna PR2 neproběhly.

Cesta AREA10 → veřejný web → vícestránková prezentace, hloubka3/P0/bez rozšíření. Preflight, implementace, automatické a vizuální ověření dokončeny; technický a centrální checkpoint se předávají dvěma Draft PR. Celkový počet hlavních etap AREA10 není doložen. Použité dočasné skripty, všechny36snímků a podklady ponechány v C:/Horoklub/Work/public-multipage-20261224 pro návaznost, nic nemazáno. Přidaná infrastruktura žádná.

**Jediný další krok vlastníka:** posoudit texty a PC/mobilní náhledy všech šesti stránek a schválit přesný výsledný commit k případnému vydání. Až nový výslovný souhlas dovolí preflight přesného HEAD/main, merge, stávající Pages a nezávislou produkční akceptaci všech URL. Do té doby STOP na READY_FOR_OWNER_APPROVAL / NOT_DEPLOYED. DNS/MX/CNAME/HTTPS/Pages/Google Workspace, podpora, nová aktivační žádost a jiné aplikace nebyly změněny ani kontaktovány.
## Dokončení po přerušení

Na vzdálený checkpoint cfe428490a7f8654975b35a4810a1051bb4e85f2 navazuje redakční commit v téže větvi. Úvod, O nás, Aktivity, Kontakt a Dokumenty mají cílené jazykové úpravy. Rozsah programů, identifikace, architektura, CSS a originální grafika zůstaly zachovány. Kontakt rozlišuje sídlo od místa tréninku a odkazuje na domluvu e-mailem.

Po korektuře znovu prošla statická kontrola a 25 negativních případů. Všech 36 vykreslení včetně navigace, klávesnice, načtení grafiky a CSS prošlo. Minimum kontrastu zůstalo 4,617 : 1. Aktualizované snímky dotčených stránek byly přímo zkontrolovány v přehledu pro 320 a 1366 px, včetně zalomení změněných nadpisů. Výsledné náhledy a hashe vstupů jsou v aktualizovaných důkazech výše. Přesný výsledný HEAD uvádí technický Draft PR a navazující centrální checkpoint.