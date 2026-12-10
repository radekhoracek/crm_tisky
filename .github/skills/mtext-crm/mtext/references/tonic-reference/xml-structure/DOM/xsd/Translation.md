# Translation

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TranslationType"></a>

## TranslationType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractElementType`](element/AbstractElement.md#complexType-AbstractElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Language` (0–1) · type [`LanguageType`](../../Data/xsd/Language.md#complexType-LanguageType) — Replacement of java.lang.Locale which is not supported by GWT. This class uses the same language/country/variant structure as java.lang.Locale.
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParExtensionDef` (1–1) · type [`ParExtensionDefType`](extensions/ParExtensionDef.md#complexType-ParExtensionDefType)
                    - **Element** `ParPart` (1–1) · type [`ParPartType`](part/ParPart.md#complexType-ParPartType) — Paragraph part.
                    - **Element** `ParPartRef` (1–1) · type [`ParPartRefType`](part/ref/ParPartRef.md#complexType-ParPartRefType) — Paragraph part reference
                    - **Element** `ParPartSelector` (1–1) · type [`ParPartSelectorType`](part/selector/ParPartSelector.md#complexType-ParPartSelectorType)
                    - **Element** `Span` (1–1) · type [`SpanType`](Span.md#complexType-SpanType) — A marked piece of paragraph content. Consists of span items, which are either a data reference, or a plain text.
        - **Attribute** `outdated` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractElement](element/AbstractElement.md) · [Language](../../Data/xsd/Language.md) · [ParExtensionDef](extensions/ParExtensionDef.md) · [ParPart](part/ParPart.md) · [ParPartRef](part/ref/ParPartRef.md) · [ParPartSelector](part/selector/ParPartSelector.md) · [Span](Span.md)
