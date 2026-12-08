# Veřejná identita, zásady a OAuth Branding – přípravný checkpoint

**READY_FOR_OWNER_APPROVAL – návrh a testy, NOT_DEPLOYED.** Právní a konfigurační brány vydání jsou otevřené; tento stav není souhlas s publikací ani Google verifikace.

## Obnova po přerušení

Převzata rešerše a načtené zdroje, nikoli domnělá implementace. Při obnově nebyly nalezeny nové webové soubory, commit, odpovídající webový Draft PR ani pracovní artefakty předchozího pokusu. Kanonická webová kopie čistá na main `48d688a287505251a517986050c5ee9fcf8a7119`; tento main odpovídal vzdálenému a živému webu. Selhání nebo úspěch průběžného souhrnu nebylo použito jako důkaz jiných operací.

Nová oddělená větev `draft/public-identity-oauth-20261208` z tohoto ověřeného main, stejná kanonická kopie. Relevantní projektové pokyny, AREA10 Vizuální manuál1.0, AREA11 včetně novějších otevřených rozhodnutí a AREA06/autorizační poučení byly načteny. Rozpracované mzdové soubory a souběžné PR ponechány nedotčené. Podrobné interní identifikátory a provozní údaje nejsou součástí tohoto veřejného protokolu.

## Připravené změny

- `index.html`: původní úvodní plocha zůstává beze změny rozložení; pod ní přidán popis aplikací, provozovatele a viditelný odkaz na zásady. Bez interních odkazů a bez přihlašování do jiných systémů.
- `ochrana-osobnich-udaju/index.html`: návrhová webová podoba D01-P v0.1. Devět oddílů: správce, účely a údaje/tituly, Google účet a API, použití/uložení/příjemci/předávání, Limited Use, uchování/výmaz, práva a rozhodování. Výstraha návrhu, otevřené body a `noindex`; není to účinná politika ani další samostatný web.
- `styles.css`: pouze doplňující styly informačního bloku a právní stránky. Původní CSS úvodní plochy a kompozice pozadí zachovány. Originální logo a všechny existující assety byte-identické; CNAME beze změny.
- Favicon v obou stránkách odkazuje na jediný centrální originál `https://vojtechmatras.github.io/horoklub-public-assets/favicon-32.png`, 32×32. Stažený veřejný originál pouze pro ověření, Git blob `2305773653326c481b2a9336dd3ade63df8c1ed9`, žádná nová repo kopie. Také stávající apple-touch-icon odkaz sjednocen, nevytvářela se jiná ikona.
- Existující `check_static.py` rozšířen pro dvě stránky a výslovný seznam povolených veřejných externích URL; nezrušena kontrola proti interním URL a neočekávaným zdrojům.
- [Konkrétní postup OAuth Branding](OAUTH_BRANDING.md), README a tento checkpoint; bez právního duplikátu v novém Markdown souboru. Normativní návrh zůstává v AREA11, HTML je jeho přesně testovaná redakce.

## Ověřená identifikace a právní hranice

Při přípravě ověřen oficiální [ARES](https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/09666826): Horoklub Brandýs nad Labem, z.s., IČO09666826, Karla Tájka1501, 25001 Brandýs nad Labem-Stará Boleslav. [Omezený záznam identifikace](evidence/2026-12-08/public-identity/ares-company.json). Nečteny osobní údaje členů nebo zaměstnanců.

Návrh používá existující právní tituly jako kandidáty k potvrzení, nikoli nová hotová právní zjištění. Novější rozhodnutí o účetní zohledněno: účetnictví/závěrky/daňová přiznání, nikoli mzdy; podklady e-mailem bez přímého přístupu k sešitům. Veřejné výsledky interních měření nejsou prohlášeny za právně vypořádané. Nejsou vymyšleny lhůty, mezinárodní záruky, certifikace nebo soulad Limited Use.

Otevřené před publikací: konečné účely a tituly, právní režim zdraví/propagace a veřejných výsledků, skutečné datové toky všech zahrnutých aplikací, smluvní režim Google a dalších poskytovatelů a předávání mimo EHP, příjemci/lidský přístup, retence a výmaz Google dat/tokenů/záloh/logů, skutečný lidský přezkum a účinnost. Návrhový závazek Limited Use musí být podložen skutečnými procesy. Je to cílená příprava veřejné informace, nikoli nový právní audit všech oblastí.

## LOCAL – výsledky kontrol

Skutečný Edge/Chromium158.0.4370.61, místní HTTP, nikoli produkční nasazení:

| Kontrola | Výsledek |
|---|---|
| Statické reference, dvě stránky, žádný JS/formulář a interní URL, draft značky | PASS |
| Homepage a Privacy Policy:1366×1000,390×844,320×740,751×900 | 8/8 scénářů PASS |
| Všechny původní geometrické metriky úvodní plochy proti main48d688a | Přesná shoda v4/4 rozměrech |
| Horizontální overflow, pageerror, HTTP chyby | 0 |
| Odkaz homepage → zásady → zpět | PASS ve4/4 rozměrech |
| Kanonický favicon skutečně načten a dekódován | 32×32,8/8 PASS |
| Klávesnicový focus | Viditelný,8/8 PASS |
| HTML odstavce zásad proti připravenému kanonickému znění | Přesná shoda v4/4 rozměrech |
| Kontrast všech textů proti vykreslenému pozadí | PASS; minimum homepage4,594:1, zásady8,487:1 |
| Logo/pozadí/CNAME proti main | Byte-identické |

[Snímky desktopu](evidence/2026-12-08/public-identity/home-desktop.png), [mobilu](evidence/2026-12-08/public-identity/home-mobile.png), [zásady PC](evidence/2026-12-08/public-identity/privacy-top-desktop.png), [zásady mobil](evidence/2026-12-08/public-identity/privacy-top-mobile.png), [browser výsledky](evidence/2026-12-08/public-identity/browser.json), [kontrast](evidence/2026-12-08/public-identity/contrast.json). Vizuálně posouzeny desktop/mobil i úzké zobrazení, včetně konce dlouhé stránky. Kontrola kontrastu: minimum z pixelů za rozsahem každého textového uzlu při skrytém textu, povrchy zachovány; nikoli úplná certifikace přístupnosti.

Fyzický telefon, další prohlížečové enginy a ikona přímo v browserové liště NOT_TESTED. URL z odkazů na oficiální podklady byla načtena při rešerši; test navigace neprovádí přihlášení nebo změny účtu Google.

## REMOTE/PROD a následný rozsah

Živá homepage před přípravou HTTP200; navržené privacy URL HTTP404. Nová cesta ověřena jen v kandidátu přes místní server. Veřejnou dostupnost nového obsahu po plánovaném nasazení nyní nelze potvrdit: nasazení není schváleno. Po samostatném schválení bude nutné ověřit přesný merge/Pages i oba živé odkazy, obsah a PC/mobil. Samotný Draft PR tyto kroky nenahrazuje.

Nebyl proveden merge, push do main, Pages deploy, změna DNS/hostingu/HTTPS, OAuth Branding/Audience/domén/scope/klientů/rolí nebo Apps Script deploy. Nečtena ani neměněna ostrá mzdová data. Živý Google stav a Search Console v této relaci nově neověřeny; použita doložená diagnostika vlastnící oblasti06.

Aktivní cesta06→stabilní autorizace→veřejná identita/Branding, hloubka3/P1/bez odchylky. Převzaté etapy1–3 autorizační přípravy zůstávají hotové ve svém rozsahu; runtime opravy, produkční změny a úplná provozní akceptace čekají. Úplný počet hlavních etap oblasti není doložen. Tato podetapa končí připraveným balíčkem a vrací otevřenou právní/konfigurační závislost do AREA06.

Pracovní kopie a důkazy `C:/Horoklub/Work/public-identity-oauth-20261208` ponechány pro review, nic nemazáno. Jediný nejbližší krok: vypořádat označené mezery a schválit konečné veřejné znění s AREA11. Konkrétní následný produkční rozsah a Google brány viz [postup](OAUTH_BRANDING.md).
