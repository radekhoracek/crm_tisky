# DateValueFormat

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DateValueFormatType"></a>

## DateValueFormatType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractValueFormatType`](AbstractValueFormat.md#complexType-AbstractValueFormatType)
        - **Attribute** `date-format` · type `xs:string`, use `optional`
        - **Attribute** `date-style` · type `xs:int`, use `optional`
        - **Attribute** `use-current-locale` · type `xs:boolean`, use `optional`
        - **Attribute** `date-type` · type [`DateValueTypeEnumType`](DateValueTypeEnum.md#simpleType-DateValueTypeEnumType), use `optional` — Specifies, how to format and parse date/time values. Possible values are: DATE = date only, TIME = time only, DATE_TIME = date and time together.

## Catalog dependencies

[AbstractValueFormat](AbstractValueFormat.md) · [DateValueTypeEnum](DateValueTypeEnum.md)
