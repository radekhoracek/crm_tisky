# PDFFormEventsStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PDFFormEventsStyleType"></a>

## PDFFormEventsStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `PdfOnLoad` (0–1) · type `xs:string`
            - **Element** `PdfOnBeforeSave` (0–1) · type `xs:string`
            - **Element** `PdfOnAfterSave` (0–1) · type `xs:string`
            - **Element** `PdfOnBeforeClose` (0–1) · type `xs:string`
            - **Element** `PdfOnBeforePrint` (0–1) · type `xs:string`
            - **Element** `PdfOnAfterPrint` (0–1) · type `xs:string`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md)
