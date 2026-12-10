# Cell

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-CellType"></a>

## CellType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `ColSpan` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `RowSpan` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Style` (0–1) · type [`CellStyleType`](style/CellStyle.md#complexType-CellStyleType) — Style for Cell
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Container` (1–1) · type [`ContainerType`](Container.md#complexType-ContainerType) — A container of flowing document content. Containers can be either stacked with other content in a parent container, or positioned absolutely on the page in a predefined region, static containers can only be positioned absolutely on the page in a predefined region. When formatting for paged media, containers start on a page they first appear, and may span multiple pages.
        - **Attribute** `headerCellIds` · type `xs:string`, use `optional`

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [Script](../../Data/xsd/Script.md) · [Script](../../Data/xsd/Script.md) · [CellStyle](style/CellStyle.md) · [Container](Container.md)
