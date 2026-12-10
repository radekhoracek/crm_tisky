# DocumentStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DocumentStyleType"></a>

## DocumentStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `AttachmentSectionStyle` (1–1) · type [`AttachmentSectionStyleType`](AttachmentSectionStyle.md#complexType-AttachmentSectionStyleType) — Style for AttachmentSection
                    - **Element** `SectionStyle` (1–1) · type [`SectionStyleType`](SectionStyle.md#complexType-SectionStyleType) — Style for Section
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [AttachmentSectionStyle](AttachmentSectionStyle.md) · [SectionStyle](SectionStyle.md)
