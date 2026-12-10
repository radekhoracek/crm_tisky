# OpenDocument

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-OpenDocumentType"></a>

## OpenDocumentType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractBenchmarkActionType`](AbstractBenchmarkAction.md#complexType-AbstractBenchmarkActionType)
        - **Ordered sequence** (1–1)
            - **Element** `Actions` (0–1) · type [`AbstractDocumentActionListType`](AbstractDocumentActionList.md#complexType-AbstractDocumentActionListType)
            - **Element** `Etalons` (0–1) · type [`EtalonListType`](EtalonList.md#complexType-EtalonListType)
        - **Attribute** `documentName` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractBenchmarkAction](AbstractBenchmarkAction.md) · [AbstractDocumentActionList](AbstractDocumentActionList.md) · [EtalonList](EtalonList.md)
