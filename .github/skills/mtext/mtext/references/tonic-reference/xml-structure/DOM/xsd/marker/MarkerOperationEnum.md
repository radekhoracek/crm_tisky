# MarkerOperationEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-MarkerOperationEnumType"></a>

## MarkerOperationEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `concat` — Concatenate
    - **Allowed value** `sum` — Treat marker content as numbers and compute a sum
    - **Allowed value** `script` — Execute a JavaScript. The script will be executed for each marker found with the marker text content and a context containing the result so far.
