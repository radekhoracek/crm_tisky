# PropertyGroupModification

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PropertyGroupModificationType"></a>

## PropertyGroupModificationType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractUIModificationType`](AbstractUIModification.md#complexType-AbstractUIModificationType)
        - **Attribute** `title` · type `xs:string`, use `optional` — Property group title. The value is a JavaScript returning a String, in simplest case it is the string itself enclosed in quotes or double quotes. A null value indicates that the original title should not be modified.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractUIModification](AbstractUIModification.md)
