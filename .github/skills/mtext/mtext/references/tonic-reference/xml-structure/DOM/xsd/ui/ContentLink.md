# ContentLink

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ContentLinkType"></a>

## ContentLinkType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractLinkType`](AbstractLink.md#complexType-AbstractLinkType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ActionLink` (1–1) · type [`ActionLinkType`](ActionLink.md#complexType-ActionLinkType) — A guide contribution representing an action. It can display input area group in modal dialog, then execute script with $context parameter - with methods to set data resp. metadata nodes and functions to close, save, print to destinations, export using destination
                    - **Element** `ContentLink` (1–1) · type [`ContentLinkType`](#complexType-ContentLinkType) — Guide contribution representing a link to a content element with a given ID and/or to a field in the input connected to a given data node.
                    - **Element** `Folder` (1–1) · type [`FolderType`](Folder.md#complexType-FolderType) — A guide contribution representing a folder which just groups other contributions.
        - **Attribute** `targetId` · type `xs:string`, use `optional`
        - **Attribute** `dataNode` · type `xs:string`, use `optional`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional` — Type of a Script.
        - **Attribute** `showReferencedOnly` · type `xs:boolean`, use `optional` — If true, only the target field or field group will be shown in the data input area after the user clicks this link in the guide.
        - **Attribute** `preselect` · type `xs:boolean`, use `optional`
        - **Attribute** `inputAreaGroupID` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractLink](AbstractLink.md) · [ActionLink](ActionLink.md) · [ContentLink]() · [Folder](Folder.md) · [ScriptTypeEnum](../../../Data/xsd/ScriptTypeEnum.md)
