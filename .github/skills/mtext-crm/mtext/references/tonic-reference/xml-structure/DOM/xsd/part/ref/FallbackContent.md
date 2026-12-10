# FallbackContent

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-FallbackContentType"></a>

## FallbackContentType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `ContainerPart` (1–1) · type [`ContainerPartType`](../ContainerPart.md#complexType-ContainerPartType) — Container part.
            - **Element** `DocumentPart` (1–1) · type [`DocumentPartType`](../DocumentPart.md#complexType-DocumentPartType) — Document part.
            - **Element** `ParPart` (1–1) · type [`ParPartType`](../ParPart.md#complexType-ParPartType) — Paragraph part.
            - **Element** `RootPart` (1–1) · type [`RootPartType`](../RootPart.md#complexType-RootPartType) — Template of the document content. Like all Parts, can contain data definition, input area and guide contribution.
            - **Element** `RowPart` (1–1) · type [`RowPartType`](../RowPart.md#complexType-RowPartType) — Table row part.
            - **Element** `SectionPart` (1–1) · type [`SectionPartType`](../SectionPart.md#complexType-SectionPartType) — Document section part.
            - **Element** `TablePart` (1–1) · type [`TablePartType`](../TablePart.md#complexType-TablePartType) — Table part.

## Catalog dependencies

[ContainerPart](../ContainerPart.md) · [DocumentPart](../DocumentPart.md) · [ParPart](../ParPart.md) · [RootPart](../RootPart.md) · [RowPart](../RowPart.md) · [SectionPart](../SectionPart.md) · [TablePart](../TablePart.md)
