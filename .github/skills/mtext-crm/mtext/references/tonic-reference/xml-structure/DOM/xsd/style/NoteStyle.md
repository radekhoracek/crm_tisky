# NoteStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NoteStyleType"></a>

## NoteStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`NoteStyleVariantListType`](NoteStyleVariantList.md#complexType-NoteStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ContainerStyle` (1–1) · type [`ContainerStyleType`](ContainerStyle.md#complexType-ContainerStyleType) — Style for Container
                    - **Element** `ImageStyle` (1–1) · type [`ImageStyleType`](ImageStyle.md#complexType-ImageStyleType) — Style for Image
                    - **Element** `NoteStyle` (1–1) · type [`NoteStyleType`](#complexType-NoteStyleType) — Style for Note
                    - **Element** `NumberingStyle` (1–1) · type [`NumberingStyleType`](NumberingStyle.md#complexType-NumberingStyleType) — Style for Numbering
                    - **Element** `ParStyle` (1–1) · type [`ParStyleType`](ParStyle.md#complexType-ParStyleType) — Style for Par
                    - **Element** `TableStyle` (1–1) · type [`TableStyleType`](TableStyle.md#complexType-TableStyleType) — Style for Table
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `NumberingFormat` (0–1) · type [`NumberingFormatEnumType`](proptypes/numbering/NumberingFormatEnum.md#simpleType-NumberingFormatEnumType) — Defines supported numbering formats.
            - **Element** `NumberingPattern` (0–1)
                - **Complex type**
                    - **Text content**
                        - **Extends** · base `xs:string`
                            - **Wildcard attribute** · namespace `##local`, processContents `skip`
            - **Element** `Separator` (0–1) · type [`SeparatorTypeEnumType`](proptypes/numbering/SeparatorTypeEnum.md#simpleType-SeparatorTypeEnumType) — Separator between the bullet and the text of the first line of the paragraph.
            - **Element** `Tab` (0–1) · type [`TabType`](proptypes/Tab.md#complexType-TabType) — A tab stop definition
            - **Element** `FirstLineIndent` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `Indent` (0–1) · type `xs:string` — Stores a distance together with its unit.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [NoteStyleVariantList](NoteStyleVariantList.md) · [NumberingFormatEnum](proptypes/numbering/NumberingFormatEnum.md) · [SeparatorTypeEnum](proptypes/numbering/SeparatorTypeEnum.md) · [Tab](proptypes/Tab.md) · [ContainerStyle](ContainerStyle.md) · [ImageStyle](ImageStyle.md) · [NoteStyle]() · [NumberingStyle](NumberingStyle.md) · [ParStyle](ParStyle.md) · [TableStyle](TableStyle.md)
