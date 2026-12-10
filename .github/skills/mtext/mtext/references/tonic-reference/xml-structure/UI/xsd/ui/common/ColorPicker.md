# ColorPicker

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-ColorPickerType"></a>

## ColorPickerType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementType`](UIElement.md#complexType-UIElementType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ColorItem` (1–1) · type [`ColorItemType`](ColorItem.md#complexType-ColorItemType) — Color with a localizable name.

## Catalog dependencies

[UIElement](UIElement.md) · [ColorItem](ColorItem.md)
