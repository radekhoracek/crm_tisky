# AbstractValueFormatDerivedTypes

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractValueFormatDerivedTypesType"></a>

## AbstractValueFormatDerivedTypesType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractValueFormatType`](AbstractValueFormat.md#complexType-AbstractValueFormatType)
        - **Attribute** `text-prefix` · type `xs:string`, use `optional`
        - **Attribute** `text-suffix` · type `xs:string`, use `optional`
        - **Attribute** `true-value` · type `xs:string`, use `optional`
        - **Attribute** `false-value` · type `xs:string`, use `optional`
        - **Attribute** `date-format` · type `xs:string`, use `optional`
        - **Attribute** `date-style` · type `xs:int`, use `optional`
        - **Attribute** `use-current-locale` · type `xs:boolean`, use `optional`
        - **Attribute** `date-type` · type [`DateValueTypeEnumType`](DateValueTypeEnum.md#simpleType-DateValueTypeEnumType), use `optional` — Specifies, how to format and parse date/time values. Possible values are: DATE = date only, TIME = time only, DATE_TIME = date and time together.
        - **Attribute** `decimal-separator` · type `xs:string`, use `optional`
        - **Attribute** `thousand-separator` · type `xs:string`, use `optional`
        - **Attribute** `formatting-type` · type [`NumberValueFormatTypeEnumType`](NumberValueFormatTypeEnum.md#simpleType-NumberValueFormatTypeEnumType), use `optional`
        - **Attribute** `currency-symbol` · type `xs:string`, use `optional`
        - **Attribute** `fractional-digits` · type `xs:int`, use `optional`
        - **Attribute** `leading-zeros` · type `xs:int`, use `optional`
        - **Attribute** `currency-format` · type [`CurrencyFormatTypeEnumType`](CurrencyFormatTypeEnum.md#simpleType-CurrencyFormatTypeEnumType), use `optional`

## Catalog dependencies

[AbstractValueFormat](AbstractValueFormat.md) · [DateValueTypeEnum](DateValueTypeEnum.md) · [NumberValueFormatTypeEnum](NumberValueFormatTypeEnum.md) · [CurrencyFormatTypeEnum](CurrencyFormatTypeEnum.md)
