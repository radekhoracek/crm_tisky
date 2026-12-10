# ColorItem

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-ColorItemType"></a>

## ColorItemType (complexType)

- **Attribute** `value` · type `xs:string`, use `optional` — Color value as rgb(r,g,b\[,alpha\]) or cmyk(c,m,y,k\[,alpha\]). All values are from 0 to 255, default for the optional alpha component is 255 (opaque).
- **Attribute** `name` · type `xs:string`, use `optional` — Localizable color name which shall be used in UIs such as the color selection dialog.
- **Wildcard attribute** · namespace `##local`, processContents `skip`
