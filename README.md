# HOROKLUB – veřejná úvodní stránka

Statická stránka pro https://horoklubbrandys.cz v samostatném veřejném repozitáři `vojtechmatras/horoklubbrandys-web`.
HTML/CSS bez JavaScriptu, databáze, cookies, analytiky, externích fontů a odkazů na interní aplikace.

## Kandidát veřejné identity a OAuth Branding – bez publikace

**READY_FOR_OWNER_APPROVAL pro přípravu.** Tato pracovní větev přidává popis aplikací, odkaz a návrh `/ochrana-osobnich-udaju/`, společný favicon podle AREA10. Právní text je neúčinný návrh s otevřenými body; živá privacy URL je dosud404. Žádný merge, nasazení nebo Google změny nejsou tímto schváleny.

[Postup OAuth Branding a schvalovací brány](docs/OAUTH_BRANDING.md). [Testovací checkpoint](docs/PUBLIC_IDENTITY_2026-12-08.md). Právní autorita zůstává v AREA11; webová HTML je její návrhová publikovatelná podoba, nikoli další nezávislé právní znění.

## Poslední produkční release – 8. 12. 2026

**OVĚŘENO V PRODUKCI:** PR #1 sloučen z přesného kandidáta `37de54d7dda9ab1f6f729aca8efebbde2bf56d03`, release main `d0c72b1546a6b03657b6a06d8143ab509ed8d05d`. GitHub Pages SUCCESS; živá doména HTTP 200, shoda 5/5 souborů a 7/7 browser scénářů PASS.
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
