# NumberValueFormat

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NumberValueFormatType"></a>

## NumberValueFormatType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractTextValueFormatType`](AbstractTextValueFormat.md#complexType-AbstractTextValueFormatType)
        - **Attribute** `decimal-separator` · type `xs:string`, use `optional`
        - **Attribute** `thousand-separator` · type `xs:string`, use `optional`
        - **Attribute** `use-current-locale` · type `xs:boolean`, use `optional`
        - **Attribute** `formatting-type` · type [`NumberValueFormatTypeEnumType`](NumberValueFormatTypeEnum.md#simpleType-NumberValueFormatTypeEnumType), use `optional`
        - **Attribute** `currency-symbol` · type `xs:string`, use `optional`
        - **Attribute** `fractional-digits` · type `xs:int`, use `optional`
        - **Attribute** `leading-zeros` · type `xs:int`, use `optional`
        - **Attribute** `currency-format` · type [`CurrencyFormatTypeEnumType`](CurrencyFormatTypeEnum.md#simpleType-CurrencyFormatTypeEnumType), use `optional`

## Catalog dependencies

[AbstractTextValueFormat](AbstractTextValueFormat.md) · [NumberValueFormatTypeEnum](NumberValueFormatTypeEnum.md) · [CurrencyFormatTypeEnum](CurrencyFormatTypeEnum.md)
