# DataNodeSubtype

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeSubtypeType"></a>

## DataNodeSubtypeType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Settings` (0–1) · type [`DataNodeSubtypeSettingsType`](DataNodeSubtypeSettings.md#complexType-DataNodeSubtypeSettingsType) — Settings of the DataNodeSubtype
- **Attribute** `data-type` · type [`DataTypeEnumType`](DataTypeEnum.md#simpleType-DataTypeEnumType), use `optional` — The type of a data node. Affects the data node formatting and validation.
- **Attribute** `name` · type `xs:string`, use `optional`

## Catalog dependencies

[DataNodeSubtypeSettings](DataNodeSubtypeSettings.md) · [DataTypeEnum](DataTypeEnum.md)
