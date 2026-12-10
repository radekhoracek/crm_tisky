# WrapTextEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-WrapTextEnumType"></a>

## WrapTextEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `after` — The default, following content is placed after the space occupied by the image
    - **Allowed value** `through` — Image is printed behind text
    - **Allowed value** `start` — Text flows at the start side of the image, i.e. in the left-to-right writing, the image is aligned to the right side and text flows at its left side.
    - **Allowed value** `end` — Text flows at the end side of the image, i.e. in the left-to-right writing, image is placed at the left side with text flowing around its right side.
