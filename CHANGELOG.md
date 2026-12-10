# Changelog

Záznam veškeré komunikace a změn v dokumentech projektu. Nejnovější záznamy jsou nahoře.

## 2026-12-10

- **Zadání:** Převést úlohu `Tisky/45524` (CRM029 „Žádost o přiznání výhod ZTP/P“).
- **Analýza:** Zapsána v [Tisky/45524/CRM029_analyza.md](Tisky/45524/CRM029_analyza.md). Jednostránkový formulář ze šedých bloků s bílými poli, nejbližší vzor CRM108_10 a layout `CRM108.pageLayout`.
- **Odpovědi:** layout CRM108, pole zákazníka editovatelná, pole Držitele a Potvrzení prázdná, Obchodník přes sdílený `FormularObchodnik.model`, prostředník ano.
- **Změna:** Vytvořen [CRM/CRM_Tisk/modely/CRM029.model](CRM/CRM_Tisk/modely/CRM029.model) a sidecar `.CRM029.model.testcases`.
- **Změna:** Přidána testovací data [CRM/CRM_Tisk/testdata/CRM029_T404.xml](CRM/CRM_Tisk/testdata/CRM029_T404.xml) a testcase `CRM029_T404` do `CRM/CRM_Tisk/sablony/.CRM_Individualni.template.testcases`.

- **Zadání:** Kam je sepsaná analýza CRM028? **Odpověď:** Celá jen v úkolech konverzace, v CHANGELOG zkráceně. Uživatel zvolil uložení do `Tisky/45522` a pravidlo pro další úkoly.
- **Změna:** Vytvořen [Tisky/45522/CRM028_analyza.md](Tisky/45522/CRM028_analyza.md) s celou analýzou a rozhodnutími.
- **Změna:** [AGENTS.md](AGENTS.md), sekce „Postup u každého úkolu“: analýza převodu tisku se ukládá do `<formulář>_analyza.md` ve složce úlohy v `Tisky/`.

- **Zadání:** Blok nadpisu (HEADER1 a HEADER2, zvýrazněný v Adobe) je také editovatelný a logo je černobílé.
- **Analýza:** Vzor pro editovatelný nadpis je CRM089.model (HEADER1 a HEADER2 s `AllowInput`), černobílé logo je v `modely\LogoBW.model` (`innogy-logo-black.svg`). Logo MVM existuje jen barevné (`mvm-logo.svg`).
- **Odpovědi:** HEADER1 bude tučně 10 pt, HEADER2 bude také editovatelný, logo MVM zůstává beze změny, pravidla se mají zapamatovat.
- **Změna:** [CRM/CRM_Tisk/modely/CRM028.model](CRM/CRM_Tisk/modely/CRM028.model): logo se vkládá přes `LogoBW.model`, HEADER1 je editovatelné pole (bold 10 pt), HEADER2 má místo `ReadOnly` nově `AllowInput`.
- **Změna:** Pravidlo „editovatelný nadpis a černobílé logo přes LogoBW.model“ uloženo do paměti projektu.

- **Zadání:** Aktualizovaná data `CRM028_T124.xml` mají BODY/BODY1 v CDATA, sekce BODY má být editovatelná.
- **Analýza:** Vzor v projektu je `modely\section\PlainEditableMultiline_v2.model` (CRM112/142/144). Je to prosté textové pole, editovatelné jen při `ZCIN_NO_REFER`=X, s pevnou výškou 12,8 cm, bez přetékání a bez HTML formátování.
- **Odpovědi:** BODY bude editovatelné vždy, výška 15,6 cm (celý region Body na 1. straně), `</p>` se převádí na prázdný řádek, testovací data se přepíšou.
- **Změna:** [CRM/CRM_Tisk/modely/CRM028.model](CRM/CRM_Tisk/modely/CRM028.model): region Body používá místo `DynamicContent8px.model` vlastní editovatelné pole (`BodyPlain`, převod HTML na prostý text).
- **Změna:** [CRM/CRM_Tisk/testdata/CRM028_T124.xml](CRM/CRM_Tisk/testdata/CRM028_T124.xml) nahrazen novou verzí z `Tisky/45522`.
- **Zadání:** Rozhodnutí si pamatovat na příště.
- **Změna:** Do paměti projektu uložena pravidla: editovatelné BODY, vlastní bloky podle out_PDF bez úprav sdílených souborů, další strana jen při přetečení, prostředník přes `Zprostredkovatel.model`.

- **Zadání:** Převést do M/TEXT `Tisky/45522/CRM028.pdf`, výsledek podobný `out_PDF.pdf`, data `CRM028_T124.xml`.
- **Analýza:** CRM028.pdf je dynamický XFA formulář (Sdělení zákazníkovi – dlouhý text). Má barcode, logo, HEADER1/2, bloky Obchodník a Zákazník s místem spotřeby, korespondenční adresu, místo a datum, BODY s přetečením, patičku a prostředníka. Stejný základ jako hotový CRM031, a proto je použitý sdílený layout `CRM_Individualni_heads.pageLayouts`. Model se vybírá přes `form.header.template_path` (`modely\CRM028.model`).
- **Odpovědi:** Blok Zákazník je vlastní, přesně podle out_PDF. Další strana vznikne jen při přetečení BODY, bez prázdné 2. strany z Adobe. Prostředník se zobrazuje, když `MIDD_INVISIBLE` ≠ X.
- **Změna:** Vytvořen [CRM/CRM_Tisk/modely/CRM028.model](CRM/CRM_Tisk/modely/CRM028.model) a sidecar `.CRM028.model.testcases`.
- **Změna:** Přidána testovací data [CRM/CRM_Tisk/testdata/CRM028_T124.xml](CRM/CRM_Tisk/testdata/CRM028_T124.xml) a testcase `CRM028_T124` do `CRM/CRM_Tisk/sablony/.CRM_Individualni.template.testcases`.

- **Zadání:** Prořezat M/TEXT dokumentaci a vytvořit vlastní verzi. Analýza: tonic-reference 531 souborů (cca 1,4 MB), mtext-tonic-* 56 souborů, .github/md 31 souborů (cca 4 MB). Odpověď: nová lehká verze, vše ponechat, tonic-reference zahrnout.
- **Změna:** Zkopírována složka `.github/skills/mtext/` do `.github/skills/mtext-crm/` (591 souborů). Originál beze změny, `.github/md` beze změny.
- **Změna:** [AGENTS.md](AGENTS.md) odkazuje na skilly v `.github/skills/mtext-crm/` místo `.github/skills/mtext/`.
- **Zadání:** Vytvořit pravidla pro projekt. Odpovědi: AI agenti, čeština, oblasti šablony, datamodely, skripty, layouty a pojmenování, ASCII názvy.
- **Změna:** Vytvořen [AGENTS.md](AGENTS.md) v kořeni repozitáře (původně smazaný soubor z pracovní kopie).
- **Zadání:** Pracovní adresář M/TEXT (Tonic) je cíl převodu šablon z Adobe.
- **Změna:** [AGENTS.md](AGENTS.md) upraven: adresář je cíl převodu, nikoli jen reference.
- **Zadání:** Výsledné modely se ukládají do `CRM\CRM_Tisk\modely`, soubory jsou editovatelné.
- **Zadání:** Přejmenovat adresář `crm_tisky` na `zadani`.
- **Výsledek:** Přejmenování selhalo, protože složku drží otevřený proces (VS Code). Složka zůstala beze změny.
- **Zadání:** U každého úkolu nejdřív analyzovat strukturu a zapsat výsledek do samostatného todo.
- **Změna:** Pravidlo uloženo do paměti projektu a do [AGENTS.md](AGENTS.md) (sekce „Postup u každého úkolu“).
- **Zadání:** Veškerá komunikace a změny v dokumentech se mají zapisovat.
- **Změna:** Vytvořen [CHANGELOG.md](CHANGELOG.md) a doplněna sekce „Záznam komunikace a změn“ v [AGENTS.md](AGENTS.md).
