# MarkerOccurrenceEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-MarkerOccurrenceEnumType"></a>

## MarkerOccurrenceEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `first` — Print the content of the first marker of the given type in the given scope
    - **Allowed value** `last` — Print the content of the last marker of the given type in the given scope
    - **Allowed value** `previous` — Print content of the marker with the given type immediately preceding the marker reference element.
    - **Allowed value** `next` — Print content of the marker with the given type immediately following the marker reference element.
    - **Allowed value** `all_before` — Print concatenated content of all the markers with the given type and scope, preceding the marker reference element. The meaning of concatenation depends on the configured MarkerOperation
    - **Allowed value** `all` — Print concatenated content of all the markers with the given type and scope. The meaning of concatenation depends on the configured MarkerOperation
