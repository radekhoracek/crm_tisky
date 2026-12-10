# DataNodeRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeRefType"></a>

## DataNodeRefType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Provisioning` (0–1) · type [`DataProvisioningType`](provisioning/DataProvisioning.md#complexType-DataProvisioningType) — Data provisioning fills data into data nodes by calling a custom service. This DOM class holds values of parameters that were used for the last provisioning, to be able to determine whether the provisioning has to be called again after a data model value change. An internal service is called here to run the provisioning either synchronously in a JVM implementation or asynchronously in a GWT implementation.
- **Attribute** `ref` · type `xs:string`, use `optional`
- **Attribute** `hash` · type `xs:string`, use `optional`
- **Attribute** `type` · type [`ScriptTypeEnumType`](ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional` — Type of a Script.
- **Attribute** `handle` · type `xs:string`, use `optional` — Represents the deserialized information referencing a DataNode.
- **Attribute** `loopNode` · type `xs:boolean`, use `optional` — Indicates if this data node reference is a loop node.
- **Attribute** `name` · type `xs:string`, use `optional` — Get local (non-qualified) name of this data node. Corresponds to the name of the associated data node definition. The method is needed for serialization.
- **Attribute** `valueDescription` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[DataProvisioning](provisioning/DataProvisioning.md) · [ScriptTypeEnum](ScriptTypeEnum.md)
