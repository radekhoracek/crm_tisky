# Marker

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-MarkerType"></a>

## MarkerType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Data` (1–1) · type [`DataType`](../Data.md#complexType-DataType) — A reference to a data node contained in a span.
            - **Element** `InlineField` (1–1) · type [`InlineFieldType`](../InlineField.md#complexType-InlineFieldType) — Inline field. Type of the field control (text, combo, check box) is determined from the field. The inline field produces an AcroForm form element in PDF output.
            - **Element** `InlineImage` (1–1) · type [`InlineImageType`](../InlineImage.md#complexType-InlineImageType) — InlineImage represents a single line image which will be formatted into line with other SpanItems content of related parent Span.
            - **Element** `InlinePushButton` (1–1) · type [`InlinePushButtonType`](../InlinePushButton.md#complexType-InlinePushButtonType) — Push button to be shown in the content.
            - **Element** `InlineRadioButton` (1–1) · type [`InlineRadioButtonType`](../InlineRadioButton.md#complexType-InlineRadioButtonType) — A radio button displayed in content. Radio buttons are grouped via their group identifier. Only a single button in a group can be selected. Radio buttons produce a corresponding AcroForm form element in PDF.
            - **Element** `InlineSignature` (1–1) · type [`InlineSignatureType`](../InlineSignature.md#complexType-InlineSignatureType) — AcroForm PDF signature field. Creates a rectangle marker in the PDF, clicking the marker opens the digital signature dialog in Acrobat.
            - **Element** `Marker` (1–1) · type [`MarkerType`](#complexType-MarkerType) — Marker defines content which can be retrieved by a MarkerRef with the same name.
            - **Element** `MarkerNumberingRef` (1–1) · type [`MarkerNumberingRefType`](MarkerNumberingRef.md#complexType-MarkerNumberingRefType) — MarkerNumberingRef defines and reserves place and space in content where will be placed numbering of a marker which is referenced by name, scope and position fields.
            - **Element** `MarkerPageRef` (1–1) · type [`MarkerPageRefType`](MarkerPageRef.md#complexType-MarkerPageRefType) — MarkerPageRef defines and reserves place and space in content where will be placed page number of a marker which is referenced by name, scope and position fields.
            - **Element** `MarkerRef` (1–1) · type [`MarkerRefType`](MarkerRef.md#complexType-MarkerRefType) — MarkerRef defines position and reserves a space in content where the content defined in a corresponding marker will be placed later.
            - **Element** `NoteRef` (1–1) · type [`NoteRefType`](NoteRef.md#complexType-NoteRefType) — NoteRef carries a reference to note body container, defines NoteInline content and specifies NoteType.
            - **Element** `PageCount` (1–1) · type [`PageCountType`](PageCount.md#complexType-PageCountType) — PageCount represents section total pages count.
            - **Element** `PageNumber` (1–1) · type [`PageNumberType`](PageNumber.md#complexType-PageNumberType) — PageNumber represents section page number value.
            - **Element** `Text` (1–1) · type [`TextType`](../Text.md#complexType-TextType) — A chunk of plain text contained in a span.
- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `rendered` · type `xs:boolean`, use `optional`

## Catalog dependencies

[Data](../Data.md) · [InlineField](../InlineField.md) · [InlineImage](../InlineImage.md) · [InlinePushButton](../InlinePushButton.md) · [InlineRadioButton](../InlineRadioButton.md) · [InlineSignature](../InlineSignature.md) · [Marker]() · [MarkerNumberingRef](MarkerNumberingRef.md) · [MarkerPageRef](MarkerPageRef.md) · [MarkerRef](MarkerRef.md) · [NoteRef](NoteRef.md) · [PageCount](PageCount.md) · [PageNumber](PageNumber.md) · [Text](../Text.md)
