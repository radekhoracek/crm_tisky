# TranslationList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TranslationListType"></a>

## TranslationListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `Translation` (0–many) · type [`TranslationType`](Translation.md#complexType-TranslationType) — Representation of a localization of Spans in a Par. The Translation has a Language and contains Spans prepared in that language. Whenever its parent Par is visited, the Translation content is visited instead of the Par content if its language matches the document language retrieved from the LanguageContext.

## Catalog dependencies

[Translation](Translation.md)
