# HOROKLUB – dočasná veřejná úvodní stránka

**DRAFT / bez publikace, 8. 12. 2026.** Zdroje připravené pro samostatný veřejný repozitář a budoucí GitHub Pages na doméně `horoklubbrandys.cz`. Tato pracovní větev v soukromé dokumentaci není produkční hosting.

Obsah: `index.html`, `styles.css`, `assets/logo-horoklub.png` (obrazový převod originálního loga, bílá kresba), `assets/favicon.png`, `assets/pozadi-portal-vysledku.png` (návrhový, nikoli referenční schválený motiv).

Technologie: pouze HTML/CSS, žádný JavaScript, databáze, cookies, analytika, externí fonty ani externí služby. Nejsou obsaženy odkazy na interní HUB/CONTROL. Kontaktní `horoklub@email.cz` před veřejným vydáním potvrdit.

Lokálně: `python -m http.server 8000` spuštěné v adresáři stránky a otevřít `http://127.0.0.1:8000/`, nebo přímo `index.html`.

## Podmínky následné publikace
1. Schválit design a ověřit reálné mobilní/desktopové zobrazení; motiv je nyní převzat z existujícího zdroje, před produkční změnou ověřit výslednou kompozici.
2. Vytvořit samostatný **veřejný** GitHub repozitář (GitHub konektor v této relaci neumí repozitář vytvořit); nezasahovat do existujícího veřejného `horoklub-public-assets`.
3. Přenést do jeho kořene sedm zdrojových souborů z této složky (HTML, CSS, 3 assety, README, test), bez interních dokumentů; aktivovat GitHub Pages až na základě schválení.
4. Ověřit přidání a vlastnictví domény v Pages, DNS u WEDOSu včetně zachování e-mailových záznamů, následně samostatným souhlasem změnit jen webové DNS záznamy. Neprovádět změny NS, MX/TXT a nepublikovat CNAME před připraveným ověřením.
5. Ověřit HTTPS, `www`, zobrazení na telefonu a favicon. Zapsat přesný release checkpoint do AREA 10.

Předchozí screenshot WEDOSu: 4 záznamy pro `@` a `*` (A/AAAA), bez zobrazených MX/TXT; aktuální live DNS a hosting se před nasazením znovu ověří.

**Stav:** LOCAL statické kontroly PASS; prohlížeč Chromium se zde nepodařilo spustit (NOT_TESTED). GitHub Pages, DNS, certifikát a produkce: NOT_DEPLOYED.
