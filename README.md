# Horoklub Brandýs nad Labem – veřejná prezentace

Statická HTML/CSS prezentace neziskového sportovního spolku pro https://horoklubbrandys.cz/.
Bez JavaScriptu, formulářů, analytiky, cookies, externích fontů a runtime závislostí.

## Kandidát 23. 12. 2026

**READY_FOR_OWNER_APPROVAL / NOT_DEPLOYED.** Větev `draft/nonprofit-public-web-20261223` vychází z main `48d688a287505251a517986050c5ee9fcf8a7119`. Nahrazuje úvodní text skutečnou prezentací poslání, aktivit, kontaktu a ověřené identity spolku. Grafické soubory i CNAME zachovány. Žádné GDPR či OAuth návrhy z Draft PR #2 nejsou součástí tohoto kandidáta.

[Checkpoint, ověření zdrojů, testy a náhledy](docs/NONPROFIT_PUBLIC_WEB_2026-12-23.md).
Historický release 8. 12. zůstává v [původním protokolu](docs/RELEASE_2026-12-08.md); není důkazem vydání tohoto kandidáta.

## Kontroly

`python check_static.py --self-test` provede statické a negativní regresní kontroly.
Lokální náhled lze spustit stávajícím statickým HTTP serverem, například `python -m http.server 8000`.
Skutečný browser, snímky a kontrast jsou samostatné důkazy v checkpointu.

## Publikace

GitHub Pages má režim legacy, zdroj `main` / kořen, doménu `horoklubbrandys.cz` a vynucené HTTPS. Konfigurace nebyla měněna. Push této pracovní větve není nasazení. Merge ani publikace nyní nejsou schváleny; po případném výslovném souhlasu je nutná nová kontrola přesného kandidáta, souběhu, Pages deploymentu a živého obsahu.
