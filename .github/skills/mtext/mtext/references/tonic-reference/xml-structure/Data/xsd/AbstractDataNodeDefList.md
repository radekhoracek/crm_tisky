# AbstractDataNodeDefList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractDataNodeDefListType"></a>

## AbstractDataNodeDefListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `DataNodeDef` (0–many) · type [`DataNodeDefType`](DataNodeDef.md#complexType-DataNodeDefType) — Document data node definition. Each document data node (instance) references a data node definition, which defines its name, type, formatting and validation. Each data node definition can have children. Internal: The DataNodeDef is immutable, it can be constructed using the associated builder.
        - **Element** `ParamDef` (0–many) · type [`ParamDefType`](ParamDef.md#complexType-ParamDefType) — Part or template parameter definition.

## Catalog dependencies

[DataNodeDef](DataNodeDef.md) · [ParamDef](ParamDef.md)
