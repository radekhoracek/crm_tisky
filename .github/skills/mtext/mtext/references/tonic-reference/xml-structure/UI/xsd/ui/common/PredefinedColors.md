# PredefinedColors

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PredefinedColorsType"></a>

## PredefinedColorsType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ColorPicker` (1–1) · type [`ColorPickerType`](ColorPicker.md#complexType-ColorPickerType) — A color picker element defines a set of colors that should be offered in a color selection dialog displayed by an action (color selection is shown by actions with the role COLOR_PICKER and BORDER_EDITOR). It is possible to define multiple color picker elements. In that case, the action parameter value will be used to search a color picker with the same name. The first color picker of the list will be used if there is no match or if the action parameter is not set.

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [ColorPicker](ColorPicker.md)
