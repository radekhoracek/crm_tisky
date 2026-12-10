# ExtensionList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ExtensionListType"></a>

## ExtensionListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `ContainerExtension` (0–many) · type [`ContainerExtensionType`](ContainerExtension.md#complexType-ContainerExtensionType)
        - **Element** `DocumentExtension` (0–many) · type [`DocumentExtensionType`](DocumentExtension.md#complexType-DocumentExtensionType)
        - **Element** `ParExtension` (0–many) · type [`ParExtensionType`](ParExtension.md#complexType-ParExtensionType)
        - **Element** `RowExtension` (0–many) · type [`RowExtensionType`](RowExtension.md#complexType-RowExtensionType)
        - **Element** `SectionExtension` (0–many) · type [`SectionExtensionType`](SectionExtension.md#complexType-SectionExtensionType)
        - **Element** `TableExtension` (0–many) · type [`TableExtensionType`](TableExtension.md#complexType-TableExtensionType)

## Catalog dependencies

[ContainerExtension](ContainerExtension.md) · [DocumentExtension](DocumentExtension.md) · [ParExtension](ParExtension.md) · [RowExtension](RowExtension.md) · [SectionExtension](SectionExtension.md) · [TableExtension](TableExtension.md)
