# TableFooterOccurrenceEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-TableFooterOccurrenceEnumType"></a>

## TableFooterOccurrenceEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `all` — Include the footer on all pages the table spans.
    - **Allowed value** `last` — Include the footer only on the page the table ends at.
    - **Allowed value** `all_but_last` — Include the footer on all pages the table spans, except the page where the table ends.
