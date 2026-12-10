# TableHeaderOccurrenceEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-TableHeaderOccurrenceEnumType"></a>

## TableHeaderOccurrenceEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `all` — Include the header on all pages the table spans.
    - **Allowed value** `all_but_first` — Include the header on all pages except the first one the table spans.
    - **Allowed value** `first` — Include the header only on the page the table starts at.
