# Settings

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-SettingsType"></a>

## SettingsType (complexType)

- **All members, in any order** (1–1)
    - **Element** `Autosave` (0–1) · type `xs:integer` — An interval for an automatic saving of the document in editor in minutes. The default is an empty value which turns the automatic saving off.
    - **Element** `GuideHintAsBubble` (0–1) · type `xs:boolean` — Show guide hint in a bubble when hovering over a guide element label. Default value is false in which case hints are shown using a smaller font directly in the guide area.
    - **Element** `AllowSaveAnywayInConflict` (0–1) · type `xs:boolean`
    - **Element** `PasteUnformattedTextOnly` (0–1) · type `xs:boolean`
    - **Element** `OpenInResponsiveMode` (0–1) · type `xs:boolean`
    - **Element** `ValidateTextInsertion` (0–1) · type [`TextInsertionCheckOptionType`](TextInsertionCheckOption.md#complexType-TextInsertionCheckOptionType) — Configuration of text insertion validation. Depending on the options, the editor can ensure that the user only enters printable characters.
    - **Element** `ShowRuler` (0–1) · type `xs:boolean`
    - **Element** `ModelPreviewType` (0–1) · type [`ModelPreviewTypeEnumType`](ModelPreviewTypeEnum.md#simpleType-ModelPreviewTypeEnumType) — Model insertion preview settings - show the preview inline in the document or in a separate popup panel.
    - **Element** `TextAnalysisEnabled` (0–1) · type `xs:boolean`
    - **Element** `ShowSpinnerThreshold` (0–1) · type `xs:long` — Display of the loading spinner if a part selector is selected in the input area and the duration of the previous data calculation and document reformatting exceeds a given limit. Default value is 1000ms. Use -1 to turn off the spinner.
    - **Element** `UpdateOnInputTyping` (0–1) · type `xs:boolean` — Sets when update is being triggered. When this is set to true, update will be performed after every change in input. False means that update will be performed after enter key or input focus lost. Default is false.
    - **Element** `InputUpdateDelay` (0–1) · type `xs:integer` — Sets update delay in milliseconds when editing input. During this time all changes are collected and delay is refreshed. Changes are executed after delay is finished. Default is 850ms.
    - **Element** `Zoom` (0–1) · type `xs:integer`
    - **Element** `InplaceFieldBackgroundColor` (0–1) · type `xs:string`
    - **Element** `InplaceFieldTextColor` (0–1) · type `xs:string`
    - **Element** `AnnotationsEnabled` (0–1) · type `xs:boolean`
    - **Element** `ExportDownloadAlways` (0–1) · type `xs:boolean`
    - **Element** `AutoCollapseSidebar` (0–1) · type [`AutoCollapseSidebarOptionEnumType`](AutoCollapseSidebarOptionEnum.md#simpleType-AutoCollapseSidebarOptionEnumType)
    - **Element** `ShowModelFrameAlways` (0–1) · type `xs:boolean`
    - **Element** `ShowConfirmationOnCloseAlways` (0–1) · type `xs:boolean`
    - **Element** `ShowRepoAndBranchInProjectExplorer` (0–1) · type `xs:boolean`
    - **Element** `ShowRepoAndBranchInPublishDialog` (0–1) · type `xs:boolean`

## Catalog dependencies

[TextInsertionCheckOption](TextInsertionCheckOption.md) · [ModelPreviewTypeEnum](ModelPreviewTypeEnum.md) · [AutoCollapseSidebarOptionEnum](AutoCollapseSidebarOptionEnum.md)
