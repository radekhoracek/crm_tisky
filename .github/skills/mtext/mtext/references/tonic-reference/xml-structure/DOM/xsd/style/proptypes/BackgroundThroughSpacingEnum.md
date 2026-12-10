# BackgroundThroughSpacingEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-BackgroundThroughSpacingEnumType"></a>

## BackgroundThroughSpacingEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `always` — The background color will be used to fill the gaps occupied by spaceBefore/spaceAfter.
    - **Allowed value** `never` — The background color will not be used to fill the gaps occupied by spaceBefore/spaceAfter.
    - **Allowed value** `auto` — The gaps occupied by spaceBefore/spaceAfter is filled by the background color only if the background of the preceding/next element is filled as well.
