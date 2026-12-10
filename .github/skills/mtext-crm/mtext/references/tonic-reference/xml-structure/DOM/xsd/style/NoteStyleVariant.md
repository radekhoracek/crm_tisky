# NoteStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NoteStyleVariantType"></a>

## NoteStyleVariantType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleVariantType`](AbstractStyleVariant.md#complexType-AbstractStyleVariantType)
        - **Ordered sequence** (1–1)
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

[AbstractStyleVariant](AbstractStyleVariant.md) · [NumberingFormatEnum](proptypes/numbering/NumberingFormatEnum.md) · [SeparatorTypeEnum](proptypes/numbering/SeparatorTypeEnum.md) · [Tab](proptypes/Tab.md)
