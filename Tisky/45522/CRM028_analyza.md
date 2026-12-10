# CRM028 – analýza převodu do M/TEXT

Formulář: CRM028 „Sdělení zákazníkovi – dlouhý text“ (TEMPL_CODE 124).

Zdroje: [CRM028.pdf](CRM028.pdf) (Adobe XFA), [out_PDF.pdf](out_PDF.pdf) (vzor výstupu), [CRM028_T124.xml](CRM028_T124.xml) (data).

Výsledek: [CRM/CRM_Tisk/modely/CRM028.model](../../CRM/CRM_Tisk/modely/CRM028.model).

## 1. Struktura Adobe šablony (XFA)

`CRM028.pdf` je dynamický XFA formulář (LiveCycle Designer 9, XFA 2.8). Text PDF obsahuje jen hlášku „Please wait…“, protože obsah je uložený v XFA šabloně.

### MasterPage1 (A4, contentArea x=25 mm, y=20 mm, 165 × 255 mm)

| Prvek | Popis |
| --- | --- |
| `barcode` | Code 39, y=6,35 mm, šířka 130 mm, bez textu |
| `DOC_ID_BARCODE` | Arial 5 pt pod čárovým kódem |
| `Image1` | logo innogy vpravo nahoře (x=170 mm, 20 × 30 mm), černobílé |
| `Paticka` | „Jsme tu pro Vás: **800 11 33 55** • **www.innogy.cz** • hustá síť poboček“ Arial 8 pt a obrázek „Powered by MVM“ |
| Prostředník | „Zpracováno zprostředkovatelem MIDDLEMAN, jednajícím pro innogy Energie, s.r.o. …“, skrytý když `MIDD_INVISIBLE` = X |
| `TEMPL_CODE`, `ID_form` | „innogy formulář“ 5 pt, `relevant="-print"` (netiskne se) |

### Page1

| Oblast | Pole |
| --- | --- |
| Nadpis (editovatelný, zvýrazněný blok 135 mm) | `HEADER1` Arial bold 10,7 pt, `HEADER2` víceřádkový |
| Obchodník (vlevo) | „Obchodník“, `SALESNAME`, `SALESADDRESS1`, `SALESADDRESS2`, IČ: `SALESIC`, DIČ: `SALESDIC` (x=38 mm), „Zápis v OR: `SALESREGISTER1`, `SALESREGISTER2`“ |
| Zákazník (vlevo) | „Zákazník č.“ `CUSTNUMB` (bold), `CUSTNAME`, `CUSTADDRESS1`, `CUSTADDRESS2`, „Číslo a adresa místa spotřeby:“ `PREMNUMBER`, `PREMADDRESS1`, `PREMADDRESS2`, IČ: `CUSTIC`, DIČ: `CUSTDIC`, „Zastoupen:“ `CUSTPROXY` |
| Adresa (vpravo) | `CORESS` (jméno a 2 řádky adresy) |
| Místo a datum | `WHERE` (vpravo zarovnané), „dne“ `DATE` |
| Text | `BODY` (HTML, Arial 8 pt, min. 153 mm), overflow na Page2 |

### Page2

Samostatná stránka (`breakBefore` MasterPage2) s nepojmenovaným prázdným polem. V `out_PDF.pdf` je proto vždy prázdná 2. strana. `BODY1` se nikde netiskne.

## 2. Data (CRM028_T124.xml)

- `form_id` = CRM028, `verze_alc` je prázdná, `template` = 124.
- `BODY` a `BODY1` jsou HTML v CDATA (aktualizovaná verze dat).
- `MIDD_INVISIBLE` = X, takže prostředník je skrytý.
- `HEADER1` = „DŮLEŽITÉ SDĚLENÍ OD INNOGY“, `HEADER2` je prázdný.

## 3. Návaznost v M/TEXT

- Model se vybírá přes `form.header.template_path`: nejdřív `modely\CRM028_<verze_alc>.model`, jinak `modely\CRM028.model` (viz `CRM/CRM/data/form.datamodel`). Šablony `CRM_Individualni` a `CRM_Hromadny` se nemění.
- CRM028 má stejný Adobe základ jako už převedený CRM031, proto používá sdílený layout `layouty\CRM_Individualni_heads.pageLayouts`. Jeho regiony odpovídají XFA 1:1 (Header1, Header2, Obchodnik, Zakaznik, Adresa, Misto, Datum, Body, Paticka, Zprostredkovatel, Barcode, Logo). `DefaultPageLayout` řeší přetečení Body na další strany.
- Sdílený `section\ContainerZakaznikOdberneMistoCrm.model` má IČ, DIČ a Zastoupen před místem spotřeby, CRM028 je má až za ním.
- Sdílený `section\ContainerObchodnikCrm.model` vypisuje `SALESREGISTER3` (zkrácený zápis), `out_PDF.pdf` ale zobrazuje `SALESREGISTER1, SALESREGISTER2` a DIČ na tabulátoru 3,8 cm.
- Vzor editovatelného BODY: `section\PlainEditableMultiline_v2.model` (CRM112, CRM142, CRM144). Je editovatelný jen při `ZCIN_NO_REFER` = X a má výšku 12,8 cm.
- Vzor editovatelného nadpisu: `CRM089.model` (HEADER1 a HEADER2 s `AllowInput`).
- Černobílé logo: `modely\LogoBW.model` (`innogy-logo-black.svg`). Logo MVM existuje jen jako `mvm-logo.svg`.

## 4. Rozhodnutí

| Téma | Rozhodnutí |
| --- | --- |
| Blok Zákazník | vlastní blok v `CRM028.model` přesně podle out_PDF, sdílené soubory beze změny |
| Blok Obchodník | vlastní blok (zápis v OR `SALESREGISTER1, SALESREGISTER2`, DIČ na tabulátoru 3,8 cm) |
| 2. strana | jen při přetečení textu, prázdná strana z Adobe se negeneruje |
| Prostředník | `modely\Zprostredkovatel.model` v regionu Zprostredkovatel (viditelný když `MIDD_INVISIBLE` ≠ X) |
| BODY | vždy editovatelné prosté textové pole (`AllowInput`, styl `InputArea`), výška 15,6 cm, HTML se převádí na text, `</p>` = prázdný řádek |
| Nadpis | HEADER1 editovatelný, bold 10 pt; HEADER2 editovatelný, víceřádkový, 1,2 cm |
| Logo | černobílé přes `\\CRM_Tisk\modely\LogoBW.model`; MVM logo beze změny |

## 5. Výsledné soubory

- `CRM/CRM_Tisk/modely/CRM028.model` a sidecar `.CRM028.model.testcases`
- `CRM/CRM_Tisk/testdata/CRM028_T124.xml`
- testcase `CRM028_T124` v `CRM/CRM_Tisk/sablony/.CRM_Individualni.template.testcases`

## 6. Omezení a otevřené body

- Editovatelné BODY má pevnou výšku a nepřetéká na další stranu. Formátování HTML (tučné apod.) se v poli ztrácí.
- Tři po sobě jdoucí `<br>` se sloučí do jednoho prázdného řádku.
- Loga `innogy-logo-black.svg` a `mvm-logo.svg` nejsou v tomto repozitáři. Načítají se z jiného projektu.
- Vykreslení v M/TEXT Workbench (testcase `CRM028_T124`) zatím nebylo ověřeno.
