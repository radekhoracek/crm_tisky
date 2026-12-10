# BreakTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-BreakTypeEnumType"></a>

## BreakTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `none` — Do not care
    - **Allowed value** `page` — Produce a page break if current page is not empty
    - **Allowed value** `page_forced` — Produce a page break even if current page is empty
    - **Allowed value** `column` — Produce a new column in a multiple column container formatting. Ignored if the container has a single column.
    - **Allowed value** `page_front` — Produce a page break and make sure that in duplex mode the following content starts on a front page. Does the same as break type PAGE if formatting in simplex mode.
    - **Allowed value** `page_back` — Produce a page break and make sure that in duplex mode the following content starts on a back page. Does the same as break type PAGE if formatting in simplex mode.
