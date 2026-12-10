# DataNode

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeType"></a>

## DataNodeType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Value` (0–1) · type `xs:string` — Get the value as stored in the object, without triggering any computation, data provisioning or validation.
    - **Element** `Provisioning` (0–1) · type [`DataProvisioningType`](provisioning/DataProvisioning.md#complexType-DataProvisioningType) — Data provisioning fills data into data nodes by calling a custom service. This DOM class holds values of parameters that were used for the last provisioning, to be able to determine whether the provisioning has to be called again after a data model value change. An internal service is called here to run the provisioning either synchronously in a JVM implementation or asynchronously in a GWT implementation.
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `DataNode` (1–1) · type [`DataNodeType`](#complexType-DataNodeType) — A data node is one node in the document data tree. It has a name (which is not necessarily unique, even on the same level in the data tree), value and zero or more child data nodes. Each data node has a data node definition.
            - **Element** `DataNodeRef` (1–1) · type [`DataNodeRefType`](DataNodeRef.md#complexType-DataNodeRefType) — DataNodeRef is a reference to another instance of DataNode. Referenced nodes are produced during instantiation, e.g. as a result of running a foreach loop. Each iteration of the loop will produce a Part instance containing a reference to the concrete DataNode which was the current value of the foreach loop variable in that iteration.
            - **Element** `UserNode` (1–1) · type [`UserNodeType`](UserNode.md#complexType-UserNodeType) — Represents $CurrentUser node or one of it's subnodes.
- **Attribute** `name` · type `xs:string`, use `optional` — Get local (non-qualified) name of this data node. Corresponds to the name of the associated data node definition. The method is needed for serialization.
- **Attribute** `valueDescription` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `valueChanged` · type [`DataNodeValueChangedEnumType`](DataNodeValueChangedEnum.md#simpleType-DataNodeValueChangedEnumType), use `optional` — Indicates if the value of this node has been set from an input area field via #setValue(Object).
- **Attribute** `alreadyComputed` · type `xs:boolean`, use `optional` — Used by the serializer.
- **Attribute** `accessingPublishedData` · type `xs:boolean`, use `optional`
- **Attribute** `addedBySelf` · type `xs:boolean`, use `optional`
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[DataProvisioning](provisioning/DataProvisioning.md) · [DataNode]() · [DataNodeRef](DataNodeRef.md) · [UserNode](UserNode.md) · [DataNodeValueChangedEnum](DataNodeValueChangedEnum.md)
