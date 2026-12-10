# Par

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParType"></a>

## ParType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Translations` (0–1) · type [`TranslationListType`](TranslationList.md#complexType-TranslationListType) — Immutable list of generic items.
            - **Element** `NumberingRef` (0–1) · type [`NumberingRefType`](style/proptypes/numbering/NumberingRef.md#complexType-NumberingRefType) — Used by paragraphs to reference a numbering and numbering level.
            - **Element** `Style` (0–1) · type [`ParStyleType`](style/ParStyle.md#complexType-ParStyleType) — Style for Par
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParExtensionDef` (1–1) · type [`ParExtensionDefType`](extensions/ParExtensionDef.md#complexType-ParExtensionDefType)
                    - **Element** `ParPart` (1–1) · type [`ParPartType`](part/ParPart.md#complexType-ParPartType) — Paragraph part.
                    - **Element** `ParPartRef` (1–1) · type [`ParPartRefType`](part/ref/ParPartRef.md#complexType-ParPartRefType) — Paragraph part reference
                    - **Element** `ParPartSelector` (1–1) · type [`ParPartSelectorType`](part/selector/ParPartSelector.md#complexType-ParPartSelectorType)
                    - **Element** `Span` (1–1) · type [`SpanType`](Span.md#complexType-SpanType) — A marked piece of paragraph content. Consists of span items, which are either a data reference, or a plain text.

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [TranslationList](TranslationList.md) · [NumberingRef](style/proptypes/numbering/NumberingRef.md) · [ParStyle](style/ParStyle.md) · [ParExtensionDef](extensions/ParExtensionDef.md) · [ParPart](part/ParPart.md) · [ParPartRef](part/ref/ParPartRef.md) · [ParPartSelector](part/selector/ParPartSelector.md) · [Span](Span.md)
