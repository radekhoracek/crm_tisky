# Pravidla pro práci s projektem crm_tisky

Tento soubor je určen hlavně pro AI agenty. Před prací na M/TEXT (Tonic) zdrojích si přečti příslušný skill v `.github/skills/mtext-crm/` (vlastní verze projektu) a prostředí popsané v `.github/ENVIRONMENT.md`.

## Přehled projektu

- `CRM/CRM/`: e-mailové a SMS šablony, datamodely, skripty a hlavní layouty.
- `CRM/CRM_Tisk/`: tiskové šablony (`CRM_Hromadny`, `CRM_Individualni`), layouty `CRMxxx_vNN` a modely.
- `CRM/Campaign/`: kampaňový projekt.
- `CRM/testy_CRM/`: regresní testy.
- `Tisky/`: vzorové tiskové úlohy (vstupní XML a výstupní PDF).

## Postup u každého úkolu

- Nejprve proveď analýzu struktury a způsobu zápisu relevantních souborů.
- Výsledek analýzy zapiš do samostatného úkolu (todo) a teprve potom měň soubory.
- U převodu tisku ulož celou analýzu i do souboru `<formulář>_analyza.md` ve složce úlohy v `Tisky/` (např. `Tisky/45522/CRM028_analyza.md`). Soubor doplňuj při každé další změně.

## Záznam komunikace a změn

- Veškerá komunikace (zadání a odpovědi) a každá změna v dokumentech se zapisuje do [CHANGELOG.md](CHANGELOG.md) v kořeni repozitáře.
- Každý záznam obsahuje datum, stručný popis zadání nebo odpovědi a seznam změněných souborů.
- Záznamy se přidávají na začátek souboru, od nejnovějšího.

## Obecná pravidla

- Měň jen to, co úloha vyžaduje. Nesouvisející šablony, layouty ani datamodely neupravuj.
- Pracovní adresář M/TEXT (Tonic) mimo repozitář je cílem převodu šablon. Přeložené Tonic šablony se zapisují do tohoto adresáře.
- Názvy souborů a složek používej ve formátu ASCII, bez mezer a diakritiky.

## Šablony (`.template`, `.model`)

- Šablony z Adobe se přepisují do M/TEXT (Tonic) a výsledné `.template` soubory se ukládají do pracovního adresáře M/TEXT (Tonic) pro šablony. Jeho cesta není v repozitáři uvedena.
- Každá šablona má sidecar soubory `.<název>.template.metadata` a `.<název>.template.testcases` ve stejné složce. Nová šablona je musí mít také.
- Pro psaní a úpravy Tonic XML použij skill `mtext-tonic-document`.

## Layouty a styly

- Layouty pojmenovávej ve formátu `CRMxxx_vNN`, kde `xxx` je číslo formuláře a `NN` číslo verze, např. `CRM045_v52.pageLayouts`.
- Pro layouty, styly a `Default.styleCollection` použij skill `mtext-tonic-graphical`.

## Datamodely a mapování

- Datamodely (`.datamodel`) a mapování (`.mapping`) měň jen s vědomím dopadu na šablony, které na ně odkazují.
- Pro práci s datovými modely použij skill `mtext-tonic-data`.

## Skripty

- Skripty běží v prostředí Rhino/ES5. Nepoužívej syntaxi ES6 a novější (`let`, `const`, arrow funkce, šablonové řetězce, `class`).
- Pro skripty a výpočetní uzly použij skill `mtext-tonic-scripting`.

## Modely (`CRM/CRM_Tisk/modely`)

- Soubory v této složce jsou editovatelné jako ostatní zdrojové soubory.
- Sem se ukládají výsledné modely.
