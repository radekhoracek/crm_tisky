# OpenTemplate

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-OpenTemplateType"></a>

## OpenTemplateType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractBenchmarkActionType`](AbstractBenchmarkAction.md#complexType-AbstractBenchmarkActionType)
        - **Ordered sequence** (1–1)
            - **Element** `Actions` (0–1) · type [`AbstractDocumentActionListType`](AbstractDocumentActionList.md#complexType-AbstractDocumentActionListType)
            - **Element** `Etalons` (0–1) · type [`EtalonListType`](EtalonList.md#complexType-EtalonListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `DataSourceConfiguration` (1–1) · type [`DataSourceConfigurationType`](DataSourceConfiguration.md#complexType-DataSourceConfigurationType)
        - **Attribute** `project` · type `xs:string`, use `optional`
        - **Attribute** `template` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractBenchmarkAction](AbstractBenchmarkAction.md) · [AbstractDocumentActionList](AbstractDocumentActionList.md) · [EtalonList](EtalonList.md) · [DataSourceConfiguration](DataSourceConfiguration.md)
