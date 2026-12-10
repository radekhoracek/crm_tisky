# Span

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SpanType"></a>

## SpanType (complexType)

- **Complex content**
    - **Extends** · base [`ContentElementType`](ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Annotations` (0–1) · type [`AnnotationsType`](annotations/Annotations.md#complexType-AnnotationsType) — Represents lits of AnnotatedElement annotations. Contains only AnnotationStart and AnnotationEnd annotations.
            - **Element** `Hyperlink` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Alt` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Style` (0–1) · type [`SpanStyleType`](style/SpanStyle.md#complexType-SpanStyleType) — Style for Span
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Data` (1–1) · type [`DataType`](Data.md#complexType-DataType) — A reference to a data node contained in a span.
                    - **Element** `InlineField` (1–1) · type [`InlineFieldType`](InlineField.md#complexType-InlineFieldType) — Inline field. Type of the field control (text, combo, check box) is determined from the field. The inline field produces an AcroForm form element in PDF output.
                    - **Element** `InlineImage` (1–1) · type [`InlineImageType`](InlineImage.md#complexType-InlineImageType) — InlineImage represents a single line image which will be formatted into line with other SpanItems content of related parent Span.
                    - **Element** `InlinePushButton` (1–1) · type [`InlinePushButtonType`](InlinePushButton.md#complexType-InlinePushButtonType) — Push button to be shown in the content.
                    - **Element** `InlineRadioButton` (1–1) · type [`InlineRadioButtonType`](InlineRadioButton.md#complexType-InlineRadioButtonType) — A radio button displayed in content. Radio buttons are grouped via their group identifier. Only a single button in a group can be selected. Radio buttons produce a corresponding AcroForm form element in PDF.
                    - **Element** `InlineSignature` (1–1) · type [`InlineSignatureType`](InlineSignature.md#complexType-InlineSignatureType) — AcroForm PDF signature field. Creates a rectangle marker in the PDF, clicking the marker opens the digital signature dialog in Acrobat.
                    - **Element** `Marker` (1–1) · type [`MarkerType`](marker/Marker.md#complexType-MarkerType) — Marker defines content which can be retrieved by a MarkerRef with the same name.
                    - **Element** `MarkerNumberingRef` (1–1) · type [`MarkerNumberingRefType`](marker/MarkerNumberingRef.md#complexType-MarkerNumberingRefType) — MarkerNumberingRef defines and reserves place and space in content where will be placed numbering of a marker which is referenced by name, scope and position fields.
                    - **Element** `MarkerPageRef` (1–1) · type [`MarkerPageRefType`](marker/MarkerPageRef.md#complexType-MarkerPageRefType) — MarkerPageRef defines and reserves place and space in content where will be placed page number of a marker which is referenced by name, scope and position fields.
                    - **Element** `MarkerRef` (1–1) · type [`MarkerRefType`](marker/MarkerRef.md#complexType-MarkerRefType) — MarkerRef defines position and reserves a space in content where the content defined in a corresponding marker will be placed later.
                    - **Element** `NoteRef` (1–1) · type [`NoteRefType`](marker/NoteRef.md#complexType-NoteRefType) — NoteRef carries a reference to note body container, defines NoteInline content and specifies NoteType.
                    - **Element** `PageCount` (1–1) · type [`PageCountType`](marker/PageCount.md#complexType-PageCountType) — PageCount represents section total pages count.
                    - **Element** `PageNumber` (1–1) · type [`PageNumberType`](marker/PageNumber.md#complexType-PageNumberType) — PageNumber represents section page number value.
                    - **Element** `Text` (1–1) · type [`TextType`](Text.md#complexType-TextType) — A chunk of plain text contained in a span.

## Catalog dependencies

[ContentElement](ContentElement.md) · [Annotations](annotations/Annotations.md) · [Script](../../Data/xsd/Script.md) · [Script](../../Data/xsd/Script.md) · [SpanStyle](style/SpanStyle.md) · [Data](Data.md) · [InlineField](InlineField.md) · [InlineImage](InlineImage.md) · [InlinePushButton](InlinePushButton.md) · [InlineRadioButton](InlineRadioButton.md) · [InlineSignature](InlineSignature.md) · [Marker](marker/Marker.md) · [MarkerNumberingRef](marker/MarkerNumberingRef.md) · [MarkerPageRef](marker/MarkerPageRef.md) · [MarkerRef](marker/MarkerRef.md) · [NoteRef](marker/NoteRef.md) · [PageCount](marker/PageCount.md) · [PageNumber](marker/PageNumber.md) · [Text](Text.md)
