# DataWithDefinitionList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataWithDefinitionListType"></a>

## DataWithDefinitionListType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `DataWithDefinition` (1–1) · type [`DataWithDefinitionType`](DataWithDefinition.md#complexType-DataWithDefinitionType) — Simple container for UserNode together with its DataNodeDef used to transfer user data nodes like CurrentUser from server to client.

## Catalog dependencies

[DataWithDefinition](DataWithDefinition.md)
