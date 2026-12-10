# ActionLink

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ActionLinkType"></a>

## ActionLinkType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractLinkType`](AbstractLink.md#complexType-AbstractLinkType)
        - **Ordered sequence** (1–1)
            - **Element** `Script` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ActionLink` (1–1) · type [`ActionLinkType`](#complexType-ActionLinkType) — A guide contribution representing an action. It can display input area group in modal dialog, then execute script with $context parameter - with methods to set data resp. metadata nodes and functions to close, save, print to destinations, export using destination
                    - **Element** `ContentLink` (1–1) · type [`ContentLinkType`](ContentLink.md#complexType-ContentLinkType) — Guide contribution representing a link to a content element with a given ID and/or to a field in the input connected to a given data node.
                    - **Element** `Folder` (1–1) · type [`FolderType`](Folder.md#complexType-FolderType) — A guide contribution representing a folder which just groups other contributions.
        - **Attribute** `runOnClose` · type [`ExecutionStrategyEnumType`](ExecutionStrategyEnum.md#simpleType-ExecutionStrategyEnumType), use `optional` — Execution strategy for action links - determines whether action link is executed automatically by editor opening/closing
        - **Attribute** `showInToolbarAs` · type `xs:string`, use `optional`
        - **Attribute** `inputAreaGroupID` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractLink](AbstractLink.md) · [Script](../../../Data/xsd/Script.md) · [ActionLink]() · [ContentLink](ContentLink.md) · [Folder](Folder.md) · [ExecutionStrategyEnum](ExecutionStrategyEnum.md)
