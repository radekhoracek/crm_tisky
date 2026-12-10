# M/TEXT skills pro projekt crm_tisky

Vlastní verze skillů M/TEXT (Tonic), vznikla kopií z `.github/skills/mtext/`. Originál zůstává beze změny. Obecné requesty jdou přes router `mtext/`, práce v doméně přes specializované skilly `mtext-tonic-*`.

Skills:

- `mtext` (router)
- `mtext-tonic-foundation`
- `mtext-tonic-data`
- `mtext-tonic-graphical`
- `mtext-tonic-document`
- `mtext-tonic-scripting`
- `mtext-tonic-interactivity`
- `mtext-tonic-testing`

## Pravidla projektu

- Přeložené Tonic šablony se ukládají do pracovního adresáře M/TEXT (Tonic) mimo repozitář. Jeho cesta není v repozitáři uvedena.
- Každá šablona má sidecar soubory `.<název>.template.metadata` a `.<název>.template.testcases`.
- Layouty se pojmenovávají `CRMxxx_vNN`, názvy souborů jsou ASCII bez mezer a diakritiky.
- Skripty nepoužívají syntaxi ES6 a novější.
- Výsledné modely patří do `CRM/CRM_Tisk/modely`.

Závazná pravidla jsou v [AGENTS.md](../../../AGENTS.md).
