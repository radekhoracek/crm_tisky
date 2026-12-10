# RootPartInstance

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RootPartInstanceType"></a>

## RootPartInstanceType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractPartInstanceType`](AbstractPartInstance.md#complexType-AbstractPartInstanceType)
        - **Ordered sequence** (1–1)
            - **Element** `FrozenCurrentUser` (0–1) · type [`DataWithDefinitionType`](../../../Data/xsd/DataWithDefinition.md#complexType-DataWithDefinitionType) — Simple container for UserNode together with its DataNodeDef used to transfer user data nodes like CurrentUser from server to client.
            - **Element** `ResourceHashes` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `ResourceHash` (0–many) · type `xs:string`
            - **Element** `FragmentsInstance` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `Fragment` (0–many) · type `xs:string`
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ContainerPartInstance` (1–1) · type [`ContainerPartInstanceType`](ContainerPartInstance.md#complexType-ContainerPartInstanceType) — A Container part instance.
                    - **Element** `DocumentPartInstance` (1–1) · type [`DocumentPartInstanceType`](DocumentPartInstance.md#complexType-DocumentPartInstanceType) — A Document part instance.
                    - **Element** `ParPartInstance` (1–1) · type [`ParPartInstanceType`](ParPartInstance.md#complexType-ParPartInstanceType) — An instance of a Par (paragraph) part.
                    - **Element** `RootPartInstance` (1–1) · type [`RootPartInstanceType`](#complexType-RootPartInstanceType) — A root part instance holds the document data and child part instances. The instance tree is stored separately from the content directly under the root element.
                    - **Element** `RowPartInstance` (1–1) · type [`RowPartInstanceType`](RowPartInstance.md#complexType-RowPartInstanceType) — An instance of a Row part.
                    - **Element** `SectionPartInstance` (1–1) · type [`SectionPartInstanceType`](SectionPartInstance.md#complexType-SectionPartInstanceType) — An instance of a Section part.
                    - **Element** `TablePartInstance` (1–1) · type [`TablePartInstanceType`](TablePartInstance.md#complexType-TablePartInstanceType) — An instance of a Table part.
        - **Attribute** `systemDestination` · type `xs:string`, use `optional` — Returns the last used Destination (used in SystemScriptable). If the recent Destination is different from the last (stored in RootPartInstance) in InstantiateVisitor.PartInfo#checkNeedRecompute(), then instances should be recomputed.
        - **Attribute** `currentUser` · type `xs:string`, use `optional` — Returns the last used current user (used in CurrentUserScriptableDecorator). If the recent current user is different from the last (stored in RootPartInstance) in InstantiateVisitor.PartInfo#checkNeedRecompute(), then instances should be recomputed.
        - **Attribute** `documentName` · type `xs:string`, use `optional` — Returns the last used documentName (used in SystemScriptable). If the recent documentName is different from the last (stored in RootPartInstance) in InstantiateVisitor.PartInfo#checkNeedRecompute(), then instances should be recomputed.
        - **Attribute** `regressionTest` · type `xs:boolean`, use `optional` — Returns the last used regressionTest value (used in RegressionTestScriptable). If the recent regressionTest value is different from the last (stored in RootPartInstance) in InstantiateVisitor.PartInfo#checkNeedRecompute(), then instances should be recomputed.
        - **Attribute** `systemEnvPropertiesHash` · type `xs:string`, use `optional` — Return calculated hash of systemEnvironment properties when it was last time accessed.
        - **Attribute** `needRecomputeChildren` · type `xs:boolean`, use `optional`
        - **Attribute** `needRecomputeOnJvm` · type `xs:boolean`, use `optional`
        - **Attribute** `documentCreationAuditInfoTimestamp` · type `xs:dateTime`, use `optional`
        - **Attribute** `documentCreationAuditInfoUserId` · type `xs:string`, use `optional`
        - **Attribute** `documentLastModificationAuditInfoTimestamp` · type `xs:dateTime`, use `optional`
        - **Attribute** `documentLastModificationAuditInfoUserId` · type `xs:string`, use `optional`
        - **Attribute** `forceInstantiate` · type `xs:boolean`, use `optional` — When set to true, the call to Root.instantiateFrozen() is forced after the associated Root deserialization. This is needed to make sure the part instance index is properly initialized, when local data nodes have been set in nested extension definition instances.

## Catalog dependencies

[AbstractPartInstance](AbstractPartInstance.md) · [DataWithDefinition](../../../Data/xsd/DataWithDefinition.md) · [ContainerPartInstance](ContainerPartInstance.md) · [DocumentPartInstance](DocumentPartInstance.md) · [ParPartInstance](ParPartInstance.md) · [RootPartInstance]() · [RowPartInstance](RowPartInstance.md) · [SectionPartInstance](SectionPartInstance.md) · [TablePartInstance](TablePartInstance.md)
