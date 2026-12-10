# DataWithDefinition

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataWithDefinitionType"></a>

## DataWithDefinitionType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Definition` (0–1) · type [`DataNodeDefType`](DataNodeDef.md#complexType-DataNodeDefType) — Document data node definition. Each document data node (instance) references a data node definition, which defines its name, type, formatting and validation. Each data node definition can have children. Internal: The DataNodeDef is immutable, it can be constructed using the associated builder.
    - **Element** `Data` (0–1) · type [`UserNodeType`](UserNode.md#complexType-UserNodeType) — Represents $CurrentUser node or one of it's subnodes.

## Catalog dependencies

[DataNodeDef](DataNodeDef.md) · [UserNode](UserNode.md)
