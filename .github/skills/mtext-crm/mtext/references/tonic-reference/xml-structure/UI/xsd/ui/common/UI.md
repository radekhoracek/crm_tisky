# UI

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-UIType"></a>

## UIType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `EditorAreas` (0–1) · type [`EditorAreasType`](EditorAreas.md#complexType-EditorAreasType)
    - **Element** `PropertyPages` (0–1) · type [`PropertyPagesType`](PropertyPages.md#complexType-PropertyPagesType) — Multiple property areas represented as pages
    - **Element** `Toolbars` (0–1) · type [`ToolbarsType`](Toolbars.md#complexType-ToolbarsType) — As a main element, defines the toolbars at the top of the window. Multiple Toolbar child elements can be used to group some buttons and to visually split them from the others. In the property area, the Toolbars element defines a row of controls. Although it is allowed that a Toolbars element contains multiple Toolbar children, in most cases this does not work well in the property area (depending on actual controls shown by the toolbars). It is recommended to use a single Toolbar child of a Toolbars element in a property area.
    - **Element** `ContextMenu` (0–1) · type [`ContextMenuType`](ContextMenu.md#complexType-ContextMenuType) — A context menu element defines the items shown in a popup menu. An Action child element defines a menu item, a ComplexAction child element defines a submenu. To create a menu separator, use an Action with the action code NULL and Role SEPARATOR.
    - **Element** `PredefinedColors` (0–1) · type [`PredefinedColorsType`](PredefinedColors.md#complexType-PredefinedColorsType) — Block of definitions where custom colors can be defined, making sure that users can only select colors exactly matching the company common document design rules.
    - **Element** `Shortcuts` (0–1) · type [`ShortcutsType`](Shortcuts.md#complexType-ShortcutsType) — Shortcuts element defines a list of keyboard shortcuts that should be installed. It contains a list of Action elements with the shortcut attribute set to the desired key combination.
    - **Element** `Settings` (0–1) · type [`SettingsType`](Settings.md#complexType-SettingsType) — Various settings affecting the editor.
    - **Element** `UIContributionLanguage` (0–1) · type [`ContributionLanguageEnumType`](ContributionLanguageEnum.md#simpleType-ContributionLanguageEnumType)
    - **Element** `SemanticsTextAnalysis` (0–1) · type [`SemanticsAnalysisConfigurationType`](SemanticsAnalysisConfiguration.md#complexType-SemanticsAnalysisConfigurationType)
- **Attribute** `version` · type `xs:int`, use `optional` — Version of the UI definition XML.
- **Attribute** `branding-color` · type `xs:string`, use `optional` — A custom color to be used as a background color in areas such as a toolbar.
- **Attribute** `branding-foreground-color` · type `xs:string`, use `optional` — A custom color to be used as a foreground (text) color in areas such as a toolbar.

## Catalog dependencies

[EditorAreas](EditorAreas.md) · [PropertyPages](PropertyPages.md) · [Toolbars](Toolbars.md) · [ContextMenu](ContextMenu.md) · [PredefinedColors](PredefinedColors.md) · [Shortcuts](Shortcuts.md) · [Settings](Settings.md) · [ContributionLanguageEnum](ContributionLanguageEnum.md) · [SemanticsAnalysisConfiguration](SemanticsAnalysisConfiguration.md)
