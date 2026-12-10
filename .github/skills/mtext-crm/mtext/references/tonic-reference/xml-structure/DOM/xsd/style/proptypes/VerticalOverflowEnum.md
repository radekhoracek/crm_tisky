# VerticalOverflowEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-VerticalOverflowEnumType"></a>

## VerticalOverflowEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `default` — Do whatever is the default for the element For a static container: produce a formatting error For a non static container: produce a page break and continue in at the next page
    - **Allowed value** `error` — Produce a formatting error
    - **Allowed value** `truncate` — Truncate the element
    - **Allowed value** `grow` — Allow the container to grow beyond its fixed height. When reaching the region height, the behavior is the same as in DEFAULT.
    - **Allowed value** `shrink` — Produce a formatting error if the container grows bigger than its configured height. Shrink it to the actual content size if the content does not completely fill the configured height.
