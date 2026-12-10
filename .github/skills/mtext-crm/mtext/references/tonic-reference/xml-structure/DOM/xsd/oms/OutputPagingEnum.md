# OutputPagingEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-OutputPagingEnumType"></a>

## OutputPagingEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `unknown` — Default value, used when the paging of the output is not known at the template design time, and is only determined in the OMS.
    - **Allowed value** `paged` — Output produces pages.
    - **Allowed value** `pageless` — Output has no pages, for continuous media.
