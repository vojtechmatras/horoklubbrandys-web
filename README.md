# HOROKLUB – veřejná úvodní stránka

Statická stránka pro https://horoklubbrandys.cz v samostatném veřejném repozitáři `vojtechmatras/horoklubbrandys-web`.
HTML/CSS bez JavaScriptu, databáze, cookies, analytiky, externích fontů a odkazů na interní aplikace.

## Aktuální kandidát – 8. 12. 2026

**Kandidát po opravě CSS: LOCAL vizuální a responzivní akceptace PASS. Produkční ověření následuje po merge přesného kandidáta PR #1.**
Souhlas vlastníka pokrývá obě změny po úspěšné kontrole; není potřeba jej opakovat.

- Originální pozadí z portálu výsledků: PNG blob `3d0dde1d6105c339b9849dcecde15ce53d85c6df`, beze změny bajtů.
- Nové logo: deterministický převod originálu `Logo_velké.webp` 2048 × 1445 na bílou kresbu s průhledným pozadím. Bez změny tvaru, proporcí, rozlišení či CSS šířek 280/225 px.
- Statická kontrola, browser technické kontroly 7/7 a přímá vizuální kontrola PASS. Oprava se týká pouze CSS pozadí; dítě bez nevhodného ořezu, kontrast všech měřených textů nejméně 4,597:1.

Podrobné důkazy, omezení, původ assetů a návratový bod jsou v [release checkpointu](docs/RELEASE_2026-12-08.md).
Historický návrh v centrální dokumentaci není autoritativní zdroj této aplikace.

## Lokální kontrola

`python check_static.py` ověří statické reference a základní kontrakty. `python -m http.server 8000` spustí místní náhled na http://127.0.0.1:8000/.
Skutečná vizuální kontrola se provádí samostatně v prohlížeči; statický PASS ji nenahrazuje.

## Publikace

Po splnění vizuální akceptace zkontrolovat přesný HEAD/base a souběh, sloučit pouze ověřený kandidát, ověřit GitHub Pages deployment a shodu živých souborů.
Tato úprava nemění DNS, HTTPS, CNAME, HUB, CONTROL ani jiné aplikace.
