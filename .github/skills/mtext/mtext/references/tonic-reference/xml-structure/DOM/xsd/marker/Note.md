# Note

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NoteType"></a>

## NoteType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](../NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`NoteStyleType`](../style/NoteStyle.md#complexType-NoteStyleType) — Style for Note
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Container` (1–1) · type [`ContainerType`](../Container.md#complexType-ContainerType) — A container of flowing document content. Containers can be either stacked with other content in a parent container, or positioned absolutely on the page in a predefined region, static containers can only be positioned absolutely on the page in a predefined region. When formatting for paged media, containers start on a page they first appear, and may span multiple pages.
                    - **Element** `ContainerExtensionDef` (1–1) · type [`ContainerExtensionDefType`](../extensions/ContainerExtensionDef.md#complexType-ContainerExtensionDefType)
                    - **Element** `Image` (1–1) · type [`ImageType`](../Image.md#complexType-ImageType) — Bitmap or vector image, or a custom pluggable image-like content (for example barcode, OMR marks, dynamic chart...). Can be either stacked with other content in the parent container, or positioned absolutely on the page in a predefined region. Defines either an URI to external image data using uri property, or embeds the image data. Can have a type property that defines what handler classes should be used for editing and rendering the image content (for example, type="de.kwsoft.mtext.dom.Barcode"). The embedded inline image data may either be a base64 encoded binary, or an XML in any other namespace (for example xmlns="http://www.w3.org/2000/svg").
                    - **Element** `Note` (1–1) · type [`NoteType`](#complexType-NoteType) — Note carries elements which represent note body content.
                    - **Element** `Numbering` (1–1) · type [`NumberingType`](../Numbering.md#complexType-NumberingType) — Defines a numbering collection. Paragraphs which participate in this numbering collection refer to it using its identifier (attribute "id").
                    - **Element** `Par` (1–1) · type [`ParType`](../Par.md#complexType-ParType) — A paragraph of content. Consists of one or more spans.
                    - **Element** `ContainerPart` (1–1) · type [`ContainerPartType`](../part/ContainerPart.md#complexType-ContainerPartType) — Container part.
                    - **Element** `ContainerPartRef` (1–1) · type [`ContainerPartRefType`](../part/ref/ContainerPartRef.md#complexType-ContainerPartRefType) — Container part reference
                    - **Element** `ContainerPartSelector` (1–1) · type [`ContainerPartSelectorType`](../part/selector/ContainerPartSelector.md#complexType-ContainerPartSelectorType)
                    - **Element** `Table` (1–1) · type [`TableType`](../Table.md#complexType-TableType) — Defines a table. A table consists of rows. In addition, a table can contain a definition of a table header, table footer and table columns.
        - **Attribute** `type` · type [`NoteTypeEnumType`](NoteTypeEnum.md#simpleType-NoteTypeEnumType), use `optional` — Defines a type of a Note.

## Catalog dependencies

[NonLeafContentElement](../NonLeafContentElement.md) · [NoteStyle](../style/NoteStyle.md) · [Container](../Container.md) · [ContainerExtensionDef](../extensions/ContainerExtensionDef.md) · [Image](../Image.md) · [Note]() · [Numbering](../Numbering.md) · [Par](../Par.md) · [ContainerPart](../part/ContainerPart.md) · [ContainerPartRef](../part/ref/ContainerPartRef.md) · [ContainerPartSelector](../part/selector/ContainerPartSelector.md) · [Table](../Table.md) · [NoteTypeEnum](NoteTypeEnum.md)
