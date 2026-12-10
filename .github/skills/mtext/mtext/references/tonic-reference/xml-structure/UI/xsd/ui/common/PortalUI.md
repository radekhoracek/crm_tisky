# PortalUI

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PortalUIType"></a>

## PortalUIType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Toolbars` (0–1) · type [`ToolbarsType`](Toolbars.md#complexType-ToolbarsType) — As a main element, defines the toolbars at the top of the window. Multiple Toolbar child elements can be used to group some buttons and to visually split them from the others. In the property area, the Toolbars element defines a row of controls. Although it is allowed that a Toolbars element contains multiple Toolbar children, in most cases this does not work well in the property area (depending on actual controls shown by the toolbars). It is recommended to use a single Toolbar child of a Toolbars element in a property area.
    - **Element** `DocumentList` (0–1) · type [`DocumentListType`](DocumentList.md#complexType-DocumentListType) — Document list UI related configuration.
- **Attribute** `version` · type `xs:int`, use `optional`

## Catalog dependencies

[Toolbars](Toolbars.md) · [DocumentList](DocumentList.md)
