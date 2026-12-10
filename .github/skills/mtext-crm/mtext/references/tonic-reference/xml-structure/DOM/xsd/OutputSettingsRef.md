# OutputSettingsRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-OutputSettingsRefType"></a>

## OutputSettingsRefType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Param` (1–1) · type [`ParamType`](part/ref/Param.md#complexType-ParamType) — Part reference parameter value.
- **Attribute** `uri` · type `xs:string`, use `optional` — Returns URI

## Catalog dependencies

[Param](part/ref/Param.md)
