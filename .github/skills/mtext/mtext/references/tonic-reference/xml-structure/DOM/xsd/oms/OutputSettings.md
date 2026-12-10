# OutputSettings

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-OutputSettingsType"></a>

## OutputSettingsType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Parameters` (0–1) · type [`ParameterListType`](ParameterList.md#complexType-ParameterListType) — Get a list of global OMS parameter definitions associated with the whole document.
    - **Element** `DataDefinition` (0–1) · type [`AbstractDataNodeDefListType`](../../../Data/xsd/AbstractDataNodeDefList.md#complexType-AbstractDataNodeDefListType) — Immutable list of generic items.
    - **Element** `RendererMetadata` (0–1) · type [`KeyListType`](KeyList.md#complexType-KeyListType)
    - **Element** `UserData` (0–1) · type [`UserDataListType`](UserDataList.md#complexType-UserDataListType)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Target` (1–1) · type [`TargetType`](Target.md#complexType-TargetType)
- **Attribute** `staple` · type `xs:boolean`, use `optional`

## Catalog dependencies

[ParameterList](ParameterList.md) · [AbstractDataNodeDefList](../../../Data/xsd/AbstractDataNodeDefList.md) · [KeyList](KeyList.md) · [UserDataList](UserDataList.md) · [Target](Target.md)
