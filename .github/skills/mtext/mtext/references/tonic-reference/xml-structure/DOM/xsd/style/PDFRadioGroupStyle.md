# PDFRadioGroupStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PDFRadioGroupStyleType"></a>

## PDFRadioGroupStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`PDFRadioGroupStyleVariantListType`](PDFRadioGroupStyleVariantList.md#complexType-PDFRadioGroupStyleVariantListType)
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `Shape` (0–1) · type [`RadioButtonShapeEnumType`](proptypes/RadioButtonShapeEnum.md#simpleType-RadioButtonShapeEnumType) — Radio button shape
            - **Element** `InteractiveShape` (0–1) · type [`RadioButtonShapeEnumType`](proptypes/RadioButtonShapeEnum.md#simpleType-RadioButtonShapeEnumType) — Radio button shape

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [PDFRadioGroupStyleVariantList](PDFRadioGroupStyleVariantList.md) · [RadioButtonShapeEnum](proptypes/RadioButtonShapeEnum.md) · [RadioButtonShapeEnum](proptypes/RadioButtonShapeEnum.md)
