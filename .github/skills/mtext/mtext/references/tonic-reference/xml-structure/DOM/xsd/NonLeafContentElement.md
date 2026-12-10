# NonLeafContentElement

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NonLeafContentElementType"></a>

## NonLeafContentElementType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`ContentElementType`](ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Language` (0–1) · type [`ScriptableLanguageType`](ScriptableLanguage.md#complexType-ScriptableLanguageType) — Language property which can be computed by a script or set to a fixed value.

## Catalog dependencies

[ContentElement](ContentElement.md) · [ScriptableLanguage](ScriptableLanguage.md)
