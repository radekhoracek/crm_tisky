# CRM029 – analýza převodu do M/TEXT

Formulář: CRM029 „Žádost o přiznání výhod ZTP/P“ (TEMPL_CODE 404).

Zdroje: [CRM029.pdf](CRM029.pdf) (Adobe XFA), [out_PDF.pdf](out_PDF.pdf) (vzor výstupu, 1 strana), [CRM029_T404.xml](CRM029_T404.xml) (data).

## 1. Struktura Adobe šablony (XFA)

Dynamický XFA formulář, jedna strana A4. Content area x=20,1 mm, y=5 mm, 175,7 × 265,9 mm. Šedé bloky (rgb 212,212,212) s bílými poli, písmo Arial 8 pt.

### Master page

| Prvek | Popis |
| --- | --- |
| `barcode`, `DOC_ID_BARCODE` | Code 39 + číslo 5 pt, vlevo nahoře |
| `Image1` | logo innogy vpravo nahoře (černobílé) |
| `Paticka` | „Jsme tu pro Vás …“ a „Powered by MVM“ |
| `KOD_RWE`, `TEMPL_CODE`, `ID_form` | identifikace dole („kod_innogy“) |

### Page1 (shora dolů)

| Blok | Obsah |
| --- | --- |
| Nadpis | statický text „ŽÁDOST O PŘIZNÁNÍ VÝHOD ZTP/P“ (bold) |
| Obchodník (šedý) | „OBCHODNÍK:“ `SALES_PART_I`; `SALES_PART_II` + `SALES_POM` (v Adobe useknuté „C 22058“) |
| Žadatel / Zákazník (šedý) | „Žadatel / Zákazník (subjekt, se kterým je uzavřena Smlouva)“, Zákazník č.: `CUSTNUMB`; Titul, jméno, příjmení: `CUSTNAME`; „Trvale bytem“; Ulice: `CUSTSTREET`, Číslo pop./orient: `CUSTSTRNUMBER`; Obec: `CUSTCITY`, PSČ: `CUSTPOSTALCODE`; Datum narození: `CUSTBIRTHDATE`, Telefon: `CUSTTEL1`, E-mail: `CUSTEMAIL`; Číslo místa spotřeby: `PREMNUMBER`; Adresa místa spotřeby: `PREMADR` |
| Držitel průkazu ZTP/P (šedý) | Titul, jméno, příjmení (`JMENO`); Trvale bytem; Ulice (`ULICE`), Číslo pop./orient (`CISLO`); Obec (`OBEC`), PSČ (`PSC`); Datum narození (`DATNAR`), Platnost průkazu od / do. Pole nemají data a nejsou ve `form.datamodel`, v out_PDF jsou prázdná. |
| Poučení (šedý) | statický text o doložení průkazu ZTP/P |
| Potvrzení (šedý) | statický text a), b), poznámka **); pole V (`WHERE2`), Dne (`DATE2`), prázdné pole „Podpis oprávněné úřední osoby a razítko úřadu“ – vše prázdné |
| Informace o zpracování osobních údajů (šedý) | statický text a tučné věty o nahlášení změn a vzniku nároku na slevu |
| Podpisy (šedý) | svislý popisek „Místo pro Váš podpis“; 3 sloupce: Žadatel, Držitel průkazu ZTP/P „(pokud je starší 18 let a není zároveň žadatelem)“, Obchodník „(převzal a ověřil na základě plných mocí)“; v každém `WHERE_CUST` + `DATE_CUST` a bílé pole pro podpis |

## 2. Data (CRM029_T404.xml)

- `form_id` = CRM029, `verze_alc` prázdná, `template` = 404.
- Vyplněné údaje zákazníka a místa spotřeby, `WHERE_CUST` = Ostrava, `DATE_CUST` = 10.08.2026.
- Žádná data pro Držitele průkazu ani pro Potvrzení. `MIDD_INVISIBLE` = X.

## 3. Návaznost v M/TEXT

- Model se vybírá přes `form.header.template_path`: `modely\CRM029.model`.
- Nejbližší vzor: `CRM108_10.model` – formulář z tabulek se stylem `Form` (šedé pozadí) a buňkami se stylem `InputArea` (bílé), layout `layouty\CRM108.pageLayout` s regiony Barcode, Logo, NadpisFormular, Obchodnik, Body, PatickaVlevoFormular, PatickaVpravoFormular, KodRwe, TemplDesc. Okraje odpovídají Adobe (levý okraj 2,0 cm).
- Blok Obchodník odpovídá sdílenému `modely\FormularObchodnik.model` (SALES_PART_I, SALES_PART_II + SALES_POM).
- Pravá patička: `modely\PatickaInnogyPoweredByMvn.model`; identifikace: `IdentifikaceFormulare_v2.model`.
- Žádný sdílený podpisový blok nemá 3 sloupce Žadatel / Držitel / Obchodník – je nutný vlastní blok.
- Pole Držitele a Potvrzení (`JMENO`, `DATNAR`, `OBEC`, `PSC`, `CISLO`, `ULICE`, `WHERE2`, `DATE2`) ve `form.datamodel` nejsou.

## 4. Rozhodnutí

| Téma | Rozhodnutí |
| --- | --- |
| Layout | existující `layouty\CRM108.pageLayout` (nový layout se nevytváří) |
| Logo | černobílé přes `\\CRM_Tisk\modely\LogoBW.model` |
| Blok Obchodník | sdílený `modely\FormularObchodnik.model` (plný text „C 220583“, Adobe ho usekává) |
| Žadatel / Zákazník | všechna pole editovatelná (`InlineField` se stylem `AllowInput`) |
| Držitel průkazu a Potvrzení | prázdná bílá pole k ručnímu vyplnění, bez datových uzlů |
| Podpisy | vlastní tabulka se 3 sloupci (Žadatel, Držitel, Obchodník), svislý popisek „Místo pro Váš podpis“, `WHERE_CUST` a `DATE_CUST` editovatelné |
| Prostředník | `Zprostredkovatel.model` na konci obsahu (layout CRM108 nemá region Zprostredkovatel), viditelný když `MIDD_INVISIBLE` ≠ X |
| Patička | vlevo `PatickaJsmeTuProVas.model`, vpravo obrázek `mvm-logo.svg` (`PatickaInnogyPoweredByMvn.model` je jen text, neodpovídá Adobe) |
| Sdílené soubory | beze změny |

## 5. Výsledné soubory

- `CRM/CRM_Tisk/modely/CRM029.model` a sidecar `.CRM029.model.testcases`
- `CRM/CRM_Tisk/testdata/CRM029_T404.xml`
- testcase `CRM029_T404` v `CRM/CRM_Tisk/sablony/.CRM_Individualni.template.testcases`

## 6. Omezení a otevřené body

- Šířky sloupců jsou přepočtené ze souřadnic XFA, jemné doladění je potřeba po vykreslení ve Workbench.
- Prostředník je v toku obsahu za podpisy, ne v patičce.
- Vykreslení v M/TEXT Workbench (testcase `CRM029_T404`) zatím nebylo ověřeno.
