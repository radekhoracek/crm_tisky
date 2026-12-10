# UIElement

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-UIElementType"></a>

## UIElementType (complexType)

abstract `true`

- **Attribute** `optional` · type `xs:boolean`, use `optional` — Optional UI elements are hidden by default and only become visible in an "extended" view which can be triggered by the user (e.g. by pressing the More... button in property group heading.
- **Attribute** `name` · type `xs:string`, use `optional` — Name of the UI element, used to target a concrete element (like a scriptable button) in UI modification XML.
