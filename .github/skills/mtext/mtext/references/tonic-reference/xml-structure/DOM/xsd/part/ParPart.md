# ParPart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParPartType"></a>

## ParPartType (complexType)

- **Complex content**
    - **Extends** · base [`PartType`](Part.md#complexType-PartType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParExtensionDef` (1–1) · type [`ParExtensionDefType`](../extensions/ParExtensionDef.md#complexType-ParExtensionDefType)
                    - **Element** `ParPart` (1–1) · type [`ParPartType`](#complexType-ParPartType) — Paragraph part.
                    - **Element** `ParPartRef` (1–1) · type [`ParPartRefType`](ref/ParPartRef.md#complexType-ParPartRefType) — Paragraph part reference
                    - **Element** `ParPartSelector` (1–1) · type [`ParPartSelectorType`](selector/ParPartSelector.md#complexType-ParPartSelectorType)
                    - **Element** `Span` (1–1) · type [`SpanType`](../Span.md#complexType-SpanType) — A marked piece of paragraph content. Consists of span items, which are either a data reference, or a plain text.

## Catalog dependencies

[Part](Part.md) · [ParExtensionDef](../extensions/ParExtensionDef.md) · [ParPart]() · [ParPartRef](ref/ParPartRef.md) · [ParPartSelector](selector/ParPartSelector.md) · [Span](../Span.md)
