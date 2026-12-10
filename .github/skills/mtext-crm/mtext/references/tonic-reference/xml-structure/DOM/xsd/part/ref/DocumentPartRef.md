# DocumentPartRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DocumentPartRefType"></a>

## DocumentPartRefType (complexType)

- **Complex content**
    - **Extends** · base [`PartRefType`](PartRef.md#complexType-PartRefType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Param` (1–1) · type [`ParamType`](Param.md#complexType-ParamType) — Part reference parameter value.

## Catalog dependencies

[PartRef](PartRef.md) · [Param](Param.md)
