# UIModification

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-UIModificationType"></a>

## UIModificationType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `ActionModifications` (0–1) · type [`ActionModificationListType`](ActionModificationList.md#complexType-ActionModificationListType) — List of modified actions. Allows e.g. to change toolbar button labels or to set a JavaScript for a scriptable button.
    - **Element** `GroupModifications` (0–1) · type [`PropertyGroupModificationListType`](PropertyGroupModificationList.md#complexType-PropertyGroupModificationListType) — List of modifications of property area groups
    - **Element** `DialogModifications` (0–1) · type [`DialogModificationListType`](DialogModificationList.md#complexType-DialogModificationListType) — List of dialog modifications. Allows to change the caption and title of some standard confirmation dialogs.
    - **Element** `InplaceFieldBackgroundColor` (0–1) · type `xs:string`
    - **Element** `InplaceFieldTextColor` (0–1) · type `xs:string`
- **Attribute** `branding-color` · type `xs:string`, use `optional` — A custom color to be used as a background color in areas such as a toolbar.
- **Attribute** `branding-foreground-color` · type `xs:string`, use `optional` — A custom color to be used as a foreground (text) color in areas such as a toolbar.

## Catalog dependencies

[ActionModificationList](ActionModificationList.md) · [PropertyGroupModificationList](PropertyGroupModificationList.md) · [DialogModificationList](DialogModificationList.md)
