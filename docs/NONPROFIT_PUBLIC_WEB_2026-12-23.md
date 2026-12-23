# AREA 10 / P0 – veřejná prezentace spolku pro Google Workspace for Nonprofits

**READY_FOR_OWNER_APPROVAL / NOT_DEPLOYED, 23. 12. 2026. STOP před schválením vlastníka.**

## Cíl, výchozí stav a oprávnění

Vlastník požaduje jednoduchou úplnou prezentaci neziskového spolku místo úvodní obrazovky. Dle vlastníka byl Horoklub přijat do Google for Nonprofits, aktivace Workspace však odmítnuta kvůli neověřenému vztahu organizace/domény. Individuální příčina zamítnutí nebyla nezávisle prokázána a není odvozována jen z chybějícího obsahu.

Ověřený origin `https://github.com/vojtechmatras/horoklubbrandys-web.git`, main `48d688a287505251a517986050c5ee9fcf8a7119`. Kanonická kopie byla čistá na větvi souběžného Draft PR #2, HEAD `25375a663f16d6ff699ee117db63f392b218595d`; poté vytvořena oddělená větev `draft/nonprofit-public-web-20261223` přímo z aktuálního origin/main. Žádný obsah PR #2 nebyl přenesen, přepsán, sloučen nebo nasazen. Repo-local AGENTS.md není přítomen; použity globální instrukce, projektové pokyny, AREA10/manuál v1.0, aktuální centrální stav, relevantní HK-TECH-029 a optimalizační standard §11.

Živá stránka před prací HTTP200, HTML Git blob `1fc3d792d3eeb51b32eeff5c61d83504652d8616`, shodný s main. Obsah i metadata stále uváděly připravovaný web. Skutečné read-only Pages API: legacy, `source.branch=main`, `source.path=/`, CNAME `horoklubbrandys.cz`, `https_enforced=true`, stav built. [Čtecí konfigurace](evidence/2026-12-23/pages-before.json). Poslední úspěšný Pages run pro tento main: 48098659646. Konfigurace nebyla změněna a pracovní větev ji nespouští.

## Ověřené veřejné údaje a poslání

- Název: **Horoklub Brandýs nad Labem, z.s.**; IČO **09666826**; právní forma **spolek**.
- Sídlo: **Karla Tájka 1501, 250 01 Brandýs nad Labem-Stará Boleslav**.
- Rejstřík: **Městský soud v Praze, oddíl L, vložka 74063**; vznik **5. 12. 2020**.
- Kontakt **horoklub@email.cz** je převzat z vlastníkem určeného oficiálního kontaktu, aktuálního webu a projektové dokumentace; e-mail není vydáván za položku potvrzenou rejstříkem. Ověřen mailto odkaz, žádná zpráva se neposílala.

Zdroje načtené 23.12.: [oficiální platný výpis](https://or.justice.cz/ias/ui/rejstrik-firma.vysledky?subjektId=1103233&typ=PLATNY), [ARES – údaje z veřejného rejstříku](https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty-vr/09666826) a [ARES – základní údaje](https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/09666826). Výpis vrací HTTP200; při normalizaci HTML potvrzeny název, IČO, soud/spis a účel. Prostá hledání řetězců IČO a soudu v raw HTML původně neseděla kvůli rozdělení čísel a skloňování názvu soudu; nejde o rozpor údajů. [Sanitizovaný výsledek](evidence/2026-12-23/official-register-check.json), [organizační údaje bez osob](evidence/2026-12-23/organization-verification.json). Datum aktualizace záznamu VR je 31.10.2026, dnešní datum je datum jeho načtení.

Přečteny čl. I–II dostupných platných stanov 2020; projektová dokumentace potvrzuje jejich platnost do účinnosti stanov 2027 od 1.1.2027 dle vlastníka. Neziskový účel a podpora sportovního lezení/horolezectví v Brandýse a okolí souhlasí s aktuálním zapsaným účelem. Texty o dětech, kroužcích, trénincích a klubových měřeních vycházejí ze schváleného zadání a dosavadních klubových agend. Další možné aktivity uvedené ve stanovách nebyly svévolně přidávány. Neveřejná kopie stanov, její interní URL ani údaje o zakladatelích nejsou vloženy do veřejného repozitáře.

## Změny a vizuální hranice

`index.html`: slogan Lezeme spolu. Rosteme spolu.; úvod, poslání, tři činnosti, kontakt a identifikační sekce. V title, description i viditelném obsahu odstraněna všechna sdělení o připravovaných či nedokončených stránkách. Jediný H1, jediný main, český jazyk, canonical, smysluplné nadpisy a skip link. Web výslovně provozuje registrovaný spolek, odkaz vede přímo na oficiální výpis.

`styles.css`: zachována původní modrá paleta, gradient, proporce a šířky loga, pravidla pozadí s dítětem a opacity 0,20 desktop / 0,08 mobil. Doplněny čitelné obsahové sekce a responzivní karty bez rámců nebo nových závislostí. Úzká hlavička se může zalomit, aby se údaje nepřekrývaly. Na malých výškách se stránka běžně svisle posouvá, obsah není skryt.

**Favicon:** zůstává původní lokální 48×48 reference i asset, jak vyžaduje vymezený rozsah zachování grafiky a nepřidávání závislostí. Manuálová odchylka společného externího 32px favicon tím není potichu označena za vyřešenou; její kandidát je již v nedotčeném PR #2 a může být koordinován až při jeho budoucím schválení. Tento P0 kandidát nezavádí externí obrázek ani jinou novou síťovou závislost.

Nepřidány obchod, ceny, přihlašování, formuláře, analytika, cookies, externí fonty, klientský JavaScript ani další aplikace. Existující historické release protokoly zůstávají historickým důkazem, nikoli novými stránkami návrhu GDPR.

## Automatické kontroly

`python check_static.py --self-test`: **STATIC_CHECKS_PASS; 13/13 negativních mutací správně odmítnuto**. Kontroluje identitu, metadata, jediný H1/main, dočasné texty, kontakt, oficiální URL, lokální zdroje, žádný aktivní obsah/interní URL, doménu, neměnné assety a základní CSS/responzivní pravidla. Negativní testy probíhají jen v dočasné kopii, nikoli změnou pracovních souborů.

Mutace: dočasný text, chybný title, prázdná description, druhý H1, změna IČO, jiný kontakt, přidaná cizí URL při zachovaném rejstříkovém odkazu, chybějící asset, script, chybný canonical, neuzavřené CSS, prázdná CSS deklarace a drift favicon. Výstupní kontrola diffu a neměnnosti CNAME PASS.

## Skutečné vykreslení a přímá vizuální akceptace

Microsoft Edge/Chromium **159.0.4402.55**, místní HTTP server. Všech šest snímků přímo prohlédnuto, ne pouze měřeny DOM rozměry. Bez deformace loga, nechtěného ořezu dítěte, překryvů textu a neovladatelných odkazů. Světlé texty na tmavých obsahových kartách; dekorace mimo čtečku a klikání.

| Rozměr | Přetečení | Vizuální/klávesnicová kontrola | Minimum kontrastu textu |
|---|---|---|---|
|320×568|0px|PASS|4,691:1|
|390×844|0px|PASS|4,821:1|
|768×1024|0px|PASS|6,261:1|
|1366×768|0px|PASS|6,979:1|
|1920×1080|0px|PASS|7,179:1|
|200% reflow,683×384CSSpx,DPR2|0px|PASS|5,618:1|

200% test odpovídá přepočtu fyzické plochy 1366×768 na poloviční CSS viewport a dvojnásobné vykreslení; screenshot je skutečně vykreslený zvětšený/reflow obsah. Nejde o tvrzení, že bylo ručně použito tlačítko zoomu v liště. Samostatný pokus nastavit default zoom čistého headless profilu nezměnil skutečné DPR a nebyl vydáván za PASS; finální důkaz 200% je výše přesně popsaný ekvivalentní reflow.

V každém rozměru: načtení loga/pozadí/favicon 48, geometrie tlačítka a odkazu, žádné HTTP/pageerror, funkční skip link, dosažitelnost obou mailto a rejstříku přes Tab, viditelný focus PASS. E-mailový klient se nespouštěl a zprávy se neposílaly; cílový oficiální rejstřík čtecím požadavkem HTTP 200 ověřen zvlášť. Nativní CSS parser načetl všechna zdrojová pravidla a všechny deklarace prošly CSS.supports. Shorthand vlastnosti nebyly chybně porovnávány s jejich rozbalenými CSSOM longhandy; počáteční chyby měřicího skriptu opraveny bez změny webu.

Kontrast změřen vůči skutečnému vykreslenému podkladu pod každým textovým uzlem při dočasně skrytém textu; původní povrchy zachovány, souřadnice přepočteny podle DPR. Všechny běžné texty >=4,5:1 a velké >=3:1. Nejde o kompletní certifikaci přístupnosti. Fyzický telefon, další prohlížečové enginy a favicon přímo v liště NOT_TESTED.

[Důkazy browseru](evidence/2026-12-23/browser-results.json), [kontrast](evidence/2026-12-23/contrast.json), [desktop](evidence/2026-12-23/preview-1366.png), [mobil](evidence/2026-12-23/preview-390.png), [320px](evidence/2026-12-23/preview-320.png), [tablet](evidence/2026-12-23/preview-768.png), [wide](evidence/2026-12-23/preview-1920.png), [200% reflow](evidence/2026-12-23/preview-zoom200.png).

## Nezměněná grafika

[Git blob a SHA256 všech assetů](evidence/2026-12-23/asset-hashes.json). Proti původnímu main nulový binární diff:

|Soubor|Git blob|
|---|---|
|assets/logo-horoklub.png|64af3222c03e96ead2edc27e2eef9d2685ddd7ea|
|assets/pozadi-portal-vysledku.png|3d0dde1d6105c339b9849dcecde15ce53d85c6df|
|assets/favicon.png|fdf7a74abbf9328999744e9deb146aa1e561e818|

## Porovnání s požadavky Google

Oficiální [návod Google for Nonprofits](https://support.google.com/nonprofits/answer/9937659), načten 23.12.2026, uvádí oblasti kontroly:

|Oblast|Stav kandidáta|
|---|---|
|Funkční skutečný obsah místo zástupné stránky|Plná prezentace, bez dočasných textů; LOCAL PASS, PROD zatím původní|
|Jasný vztah organizace a domény|Oficiální název, doména a výslovný provozovatel|
|Poslání a organizační údaje|Poslání, aktivity, fyzické sídlo, IČO a rejstřík|
|Kvalitní konkrétní obsah|Vlastní klubové texty a originální klubová grafika|
|Komerční aktivity|Žádný obchod, vstupenky nebo jiné komerční prvky nepřidány|

Jde o technické a obsahové splnění veřejných bodů v kandidátu, nikoli o důkaz vlastnictví v účtu Google nebo záruku aktivace Workspace. Individuální příčina odmítnutí zůstává NEPOTVRZENA. Opětovné podání žádosti, alternativní doklady nebo nastavení Google nebyly provedeny.

## Souběh, následný krok a STOP

PR #2 zůstává OPEN/DRAFT na 25375a663f16d6ff699ee117db63f392b218595d. Nový kandidát mění index.html, styles.css, check_static.py a README.md stejně jako některé části PR #2; při jeho budoucím začleňování je nutné ruční sladění zejména homepage, pravidel testu a favicon. Nevracet z PR #2 starý nadpis o přípravě stránek ani nepřenést neúčinné právní texty do této prezentace. Žádná větev PR #2 se nyní nerebasuje ani neaktualizuje.

Budoucí případně schválený produkční zásah smí zahrnout pouze přesný tento obsahový kandidát do existujícího main/Pages, následně ověřit deployment a živé soubory/PC/mobil. Původní main je návratový bod; návrat by se řešil novým revertem, nikoli resetem/force push. Žádná změna DNS/MX/CNAME/HTTPS/Pages konfigurace, Google Workspace, žádost, interní aplikace nebo GDPR publikace není součástí souhlasu.

**Jediný další krok vlastníka:** posoudit náhledy a výslovně schválit přesného kandidáta a jeho vymezené nasazení. Do té doby STOP na READY_FOR_OWNER_APPROVAL/NOT_DEPLOYED. Důkazy a kanonická pracovní větev ponechány, nic nemazáno. Soukromé originály a raw čtení rejstříku zůstávají mimo Git v existujícím pracovním prostoru C:/Horoklub/Work/public-nonprofit-20261223.
