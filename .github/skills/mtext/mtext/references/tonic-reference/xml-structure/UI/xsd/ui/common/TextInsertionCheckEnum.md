# TextInsertionCheckEnum

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="simpleType-TextInsertionCheckEnumType"></a>

## TextInsertionCheckEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `none` — Do not validate user input, this is the default.
    - **Allowed value** `auto` — Check that all characters entered by a user are available in the font used at the insertion location.
    - **Allowed value** `codepage` — Use a fixed codepage configured in a separate attribute (CP1252 by default) and only allow to enter characters from that codepage.
