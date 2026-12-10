# DataContainer

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataContainerType"></a>

## DataContainerType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `DataNode` (1–1) · type [`DataNodeType`](DataNode.md#complexType-DataNodeType) — A data node is one node in the document data tree. It has a name (which is not necessarily unique, even on the same level in the data tree), value and zero or more child data nodes. Each data node has a data node definition.
            - **Element** `DataNodeRef` (1–1) · type [`DataNodeRefType`](DataNodeRef.md#complexType-DataNodeRefType) — DataNodeRef is a reference to another instance of DataNode. Referenced nodes are produced during instantiation, e.g. as a result of running a foreach loop. Each iteration of the loop will produce a Part instance containing a reference to the concrete DataNode which was the current value of the foreach loop variable in that iteration.
            - **Element** `UserNode` (1–1) · type [`UserNodeType`](UserNode.md#complexType-UserNodeType) — Represents $CurrentUser node or one of it's subnodes.

## Catalog dependencies

[DataNode](DataNode.md) · [DataNodeRef](DataNodeRef.md) · [UserNode](UserNode.md)
