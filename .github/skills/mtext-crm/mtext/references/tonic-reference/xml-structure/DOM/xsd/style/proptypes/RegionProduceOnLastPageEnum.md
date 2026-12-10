# RegionProduceOnLastPageEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-RegionProduceOnLastPageEnumType"></a>

## RegionProduceOnLastPageEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `only` — The region will be produced only, if the current layout is used for the last document page.
    - **Allowed value** `avoid` — The region will not be produced, if the current layout is used for the last document page.
    - **Allowed value** `default` — The region will be produced, independent from the current layout being used on the last or any other document page. This the default value if the property is empty or not set at all.
