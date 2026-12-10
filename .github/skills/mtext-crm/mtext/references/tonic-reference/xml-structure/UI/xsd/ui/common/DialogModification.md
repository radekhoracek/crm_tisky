# DialogModification

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-DialogModificationType"></a>

## DialogModificationType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractUIModificationType`](AbstractUIModification.md#complexType-AbstractUIModificationType)
        - **Ordered sequence** (1–1)
            - **Element** `ActionModifications` (0–1) · type [`ActionModificationListType`](ActionModificationList.md#complexType-ActionModificationListType)
        - **Attribute** `code` · type [`DialogCodeEnumType`](../../module/DialogCodeEnum.md#simpleType-DialogCodeEnumType), use `optional` — Codes of available dialogs.
        - **Attribute** `message` · type `xs:string`, use `optional` — Dialog message. The value is a javascript returning a String, in simplest case it is the string itself enclosed in quotes or double quotes. A null value indicates that the original title should not be modified.
        - **Attribute** `title` · type `xs:string`, use `optional`
        - **Attribute** `icon` · type `xs:string`, use `optional`
        - **Attribute** `status` · type `xs:string`, use `optional`
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractUIModification](AbstractUIModification.md) · [ActionModificationList](ActionModificationList.md) · [DialogCodeEnum](../../module/DialogCodeEnum.md)
