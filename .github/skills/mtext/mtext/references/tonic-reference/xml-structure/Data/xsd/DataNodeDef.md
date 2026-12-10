# DataNodeDef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeDefType"></a>

## DataNodeDefType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractDataNodeDefType`](AbstractDataNodeDef.md#complexType-AbstractDataNodeDefType)
        - **Ordered sequence** (1–1)
            - **Element** `ResolvedParams` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `Param` (0–many) · type [`ResolvedParamType`](ResolvedParam.md#complexType-ResolvedParamType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `DataNodeDef` (1–1) · type [`DataNodeDefType`](#complexType-DataNodeDefType) — Document data node definition. Each document data node (instance) references a data node definition, which defines its name, type, formatting and validation. Each data node definition can have children. Internal: The DataNodeDef is immutable, it can be constructed using the associated builder.
        - **Attribute** `published` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractDataNodeDef](AbstractDataNodeDef.md) · [DataNodeDef]() · [ResolvedParam](ResolvedParam.md)
