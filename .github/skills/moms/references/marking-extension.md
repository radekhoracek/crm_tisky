# MarkingExtension

Use this reference when editing M/OMS `MarkingExtension` or `CommonStackExtensionConfiguration` markings.

Primary sources: `MOMS_Administration_En.pdf`, sections 7.19 and 7.24.

## Stack And Common Configuration

- A stack `MarkingExtension` with `<MarkingConfiguration inheritAllMarkings="true">` inherits markings from a `CommonStackExtensionConfiguration` whose `name` matches the stack extension name.
- Do not name the extension `MarkingExtension`; the manual explicitly warns against that name for inheritance.
- Put reusable marking definitions in `CommonStackExtensionConfigurations`; keep stack-local marking definitions only for overrides.
- If group counters are needed, define the stack `<Group ... groupName="...">` and run `GroupValuesSaver` before the marking extension for group system parameters such as `KW_GROUP_ID`, `KW_GROUP_DOCS`, `KW_GROUP_POS`, and `KW_GROUP_SHEETS`. Enable `setGroupPosition` when the marking or following extensions need document order within the group.
- If a following extension needs the group values calculated by `GroupValuesSaver`, insert a `<NewPass />` item in the stack extension list before that following extension. `NewPass` is a stack-list item, not a normal `StackExtension` with a class name.

## Target Pages And Positioning

- `PagePositionConfiguration` controls target pages, commonly with `sheetFrontPages="true"` and/or `sheetBackPages="true"`.
- If `sheetBackPages="true"` is used only to mark existing back pages, set `onlyExistingBackPages="true"` on the `Marking`; otherwise M/OMS may insert blank back pages.
- Marking X/Y coordinates are measured from the top-left corner. For lower-left placement, calculate Y from page height minus bottom margin minus marking height.

## Text And QR Patterns

- Constant visible text is a `TextMarkingFormat` plus a `ConstantValue` command, not an M/OMS parameter.
- QR/barcode content is built from marking commands. Use `BarcodeMarkingFormat` with `BarcodeMetadata code-type="QR"` for QR output.
- Do not assume page/group sequence command classes exist in the runtime just because validators or manuals mention them. `PageOfDocumentGroup`, `SequenceOfDocumentGroup`, `SequenceOfDocumentCollection`, and JavaScript marking commands have been missing from deployed runtimes. Verify loadability in the server log before relying on them.

## Numbering Across A Document Group

Decide first whether numbering is sheet-based or page-based.

- Sheet-based: use the `SheetOfDocumentGroup` command with `GroupValuesSaver setGroupSheetCount="true"` and total sheets from `KW_GROUP_SHEETS`.
- Page-based: standard `GroupValuesSaver` provides `KW_GROUP_SHEETS` but no documented `KW_GROUP_PAGES`. `KW_GROUP_SHEETS * 2` equals the page count only for duplex output where M/OMS generates blank back pages. For exact or mixed simplex/duplex counts, add the elements in a `JavaScriptStackExtension` that traverses the generated control job (see `java-api.md`) or derive the total in a pre-pass.
- A group counter resets only at the first document of the group (`KW_GROUP_POS <= 1`). A two-document group must number `1..n` continuously, not restart at the second document. Per-document marking counters cannot produce this.

## Command Naming Pattern

Existing command namespaces/classes follow this pattern:

```xml
<CommonStackExtensionConfiguration:Command
    className="de.kwsoft.moms.server.stack.extension.extensions.marking.commands.SheetOfDocumentGroup"
    xmlns:Command="http://www.kwsoft.de/moms/ext/stack/marking/command/SheetOfDocumentGroup"
    position="1"
    length="6"
    encoding="STR_DECIMAL"
    paddingChar="'0'">
    <Command:ExtensionConfiguration
        groupName="<group-name>" />
</CommonStackExtensionConfiguration:Command>
```
