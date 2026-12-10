# LineSpacingTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-LineSpacingTypeEnumType"></a>

## LineSpacingTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `proportional` — Line spacing is given as a proportion of its highest font.
    - **Allowed value** `at_least` — Given value is ensured as a minimal spacing between two lines. Spacing can be exceeded if the largest font in line is a higher than given value. Given spacing is a combination of the largest font and additional space which is added to to reach the final spacing value.
    - **Allowed value** `leading` — Fixed spacing which is added as leading space to the height of the largest font in each line.
    - **Allowed value** `fixed` — Fixed spacing to be used in each line, regardless of fonts used in it.
