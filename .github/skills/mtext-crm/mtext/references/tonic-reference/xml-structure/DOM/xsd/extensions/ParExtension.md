# ParExtension

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParExtensionType"></a>

## ParExtensionType (complexType)

- **Complex content**
    - **Extends** · base [`ExtensionType`](Extension.md#complexType-ExtensionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParExtensionDef` (1–1) · type [`ParExtensionDefType`](ParExtensionDef.md#complexType-ParExtensionDefType)
                    - **Element** `ParPart` (1–1) · type [`ParPartType`](../part/ParPart.md#complexType-ParPartType) — Paragraph part.
                    - **Element** `ParPartRef` (1–1) · type [`ParPartRefType`](../part/ref/ParPartRef.md#complexType-ParPartRefType) — Paragraph part reference
                    - **Element** `ParPartSelector` (1–1) · type [`ParPartSelectorType`](../part/selector/ParPartSelector.md#complexType-ParPartSelectorType)
                    - **Element** `Span` (1–1) · type [`SpanType`](../Span.md#complexType-SpanType) — A marked piece of paragraph content. Consists of span items, which are either a data reference, or a plain text.

## Catalog dependencies

[Extension](Extension.md) · [ParExtensionDef](ParExtensionDef.md) · [ParPart](../part/ParPart.md) · [ParPartRef](../part/ref/ParPartRef.md) · [ParPartSelector](../part/selector/ParPartSelector.md) · [Span](../Span.md)
