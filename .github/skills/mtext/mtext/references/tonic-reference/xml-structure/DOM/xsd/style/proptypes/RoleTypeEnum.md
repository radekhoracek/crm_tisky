# RoleTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-RoleTypeEnumType"></a>

## RoleTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `Part`
    - **Allowed value** `Art`
    - **Allowed value** `Sect`
    - **Allowed value** `Div`
    - **Allowed value** `BlockQuote`
    - **Allowed value** `Caption`
    - **Allowed value** `P`
    - **Allowed value** `H`
    - **Allowed value** `H1`
    - **Allowed value** `H2`
    - **Allowed value** `H3`
    - **Allowed value** `H4`
    - **Allowed value** `H5`
    - **Allowed value** `H6`
    - **Allowed value** `Table`
    - **Allowed value** `TH`
    - **Allowed value** `TF`
    - **Allowed value** `TB`
    - **Allowed value** `TD`
    - **Allowed value** `THC`
    - **Allowed value** `THR`
    - **Allowed value** `THB`
    - **Allowed value** `Figure`
    - **Allowed value** `Span`
    - **Allowed value** `Quote`
    - **Allowed value** `Note`
    - **Allowed value** `Reference`
    - **Allowed value** `Code`
    - **Allowed value** `Link`
    - **Allowed value** `Annot`
    - **Allowed value** `Artifact`
    - **Allowed value** `Aside` — Grouping level, encloses content that is distinct from other content within its parent structure element.
    - **Allowed value** `Title` — Grouping or block level, encloses content that is usually referred to as the title of a document or high-level division of content.
    - **Allowed value** `Sub` — Inline, sub-division of a block level element. Encloses content typically perceived as a sub-division inside a block level structure element. If a Sub structure element is used, all other content inside the same block level element that is the parent of the Sub structure element, should also be enclosed in Sub structure elements. Example: A poem might consist of P (paragraph) elements where each verse is a Sub element.
    - **Allowed value** `Em` — Inline, encloses content for the purpose of emphasis.
    - **Allowed value** `Strong` — Inline, encloses content for the purpose of strong importance, seriousness or urgency for its contents.
