# ContainerPartRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ContainerPartRefType"></a>

## ContainerPartRefType (complexType)

- **Complex content**
    - **Extends** · base [`PartRefType`](PartRef.md#complexType-PartRefType)
        - **Ordered sequence** (1–1)
            - **Element** `DataContent` (0–1) · type [`ScriptType`](../../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Param` (1–1) · type [`ParamType`](Param.md#complexType-ParamType) — Part reference parameter value.

## Catalog dependencies

[PartRef](PartRef.md) · [Script](../../../../Data/xsd/Script.md) · [Param](Param.md)
