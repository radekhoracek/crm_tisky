# Collection Map

This map routes broad M/TEXT Tonic requests to the specialized skills in this collection.

Always apply `mtext-tonic-foundation` before a domain skill when creating, editing, or reviewing Tonic artifacts.

## Route Table

| User intent | Primary skill | Secondary skill when needed |
|---|---|---|
| Workspace placement, project ownership, sidecars, namespaces, references, validation policy | `mtext-tonic-foundation` | none |
| Create or review `.datamodel`, `.datamodel.js`, `.mapping`, `.xslt`, XML/JSON/CSV data-source fixtures, `DataDefinition`, or `ParamDef` | `mtext-tonic-data` | `mtext-tonic-scripting` for computed-node scripts |
| Create or review `Default.styleCollection`, embedded styles, style resolution, `.pageLayout`, `.pageLayouts`, `.responsiveLayout`, or regions | `mtext-tonic-graphical` | `mtext-tonic-document` when section content placement is involved |
| Author or embed Tonic Chart XML / plots | `mtext-tonic-graphical` (`charts.md`) | `mtext-tonic-document` (`images.md`) for placement / LocalEngine limits |
| Author barcode `Image` (`de.kwsoft.mtext.tonic.barcode`) or `mtx://` graphics refs | `mtext-tonic-document` | `mtext-tonic-graphical` for Chart XML assets only |
| Create or review `.template`, `.model`, `.template.testcases`, typed Parts, model refs, content extensions, markers, numbering, notes, or attachments | `mtext-tonic-document` | `mtext-tonic-data` for binding details; `mtext-tonic-scripting` for expressions |
| Write or review Rhino/ES5 scripts, `DataNode.valueOf()` use, computed nodes, Part scripts, `VisibleIf`, `ForEach`, `Switch`, or validation scripts | `mtext-tonic-scripting` | owning domain skill for file placement |
| Create or review `.formio`, `.formio.i18n`, inline PDF/HTML fields, UIContribution, Guide/InputArea, action links, or permissions | `mtext-tonic-interactivity` | `mtext-tonic-scripting` for action script logic |
| Run or design regression checks, Workbench preview, user-editor tests, Errors view/build cleanup, debugging, or compare workflows | `mtext-tonic-testing` | owning domain skill for the resource being tested |

## Route Tests

- "Create a `.datamodel` from this JSON" -> `mtext-tonic-foundation` + `mtext-tonic-data`.
- "Build a `Default.styleCollection`" -> `mtext-tonic-foundation` + `mtext-tonic-graphical`.
- "Author a bar/pie Chart XML asset" -> `mtext-tonic-foundation` + `mtext-tonic-graphical` (`charts.md`); place via `mtext-tonic-document`.
- "Create an `Address.model`" -> `mtext-tonic-foundation` + `mtext-tonic-document`.
- "Fix this `VisibleIf` expression" -> `mtext-tonic-foundation` + `mtext-tonic-scripting`.
- "Create a `.formio` dialog" -> `mtext-tonic-foundation` + `mtext-tonic-interactivity`.
- "Add template test cases" -> `mtext-tonic-foundation` + `mtext-tonic-document`.
- "Run a regression check" -> `mtext-tonic-foundation` + `mtext-tonic-testing`.

## Non-Goals

There is no separate migration or metadata skill in this collection. Requests outside the skills listed above are out of scope; say so instead of improvising.

The umbrella does not own detailed XML or JSON syntax.
