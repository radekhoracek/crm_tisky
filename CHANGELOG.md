# Changelog

Záznam veškeré komunikace a změn v dokumentech projektu. Nejnovější záznamy jsou nahoře.

## 2026-12-10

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
