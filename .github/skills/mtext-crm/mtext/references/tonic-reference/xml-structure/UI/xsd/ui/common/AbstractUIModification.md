# AbstractUIModification

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-AbstractUIModificationType"></a>

## AbstractUIModificationType (complexType)

abstract `true`

- **Attribute** `visibleIf` · type `xs:string`, use `optional` — Visibility of the UI element. The value is a JavaScript returning a boolean, in simplest case the boolean value itself (i.e. true or false). A null value indicates the original action visibility should not be modified.
- **Attribute** `name` · type `xs:string`, use `optional`
