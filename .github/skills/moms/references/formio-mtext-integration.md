# Form.io and M/TEXT Integration

M/TEXT templates and models can open Form.io dialogs from UI contributions and action links.

Common pattern:

```javascript
var formFunc = $context.FormIO.createForm("FormIO\\Example.formio");
var options = {"height":"700","width":"900","title":"Dialog title"};
var dialogData = new DataNodeList();
dialogData.add($XuiDaten);
dialogData.add($Modelldaten);
$context.showForm(formFunc, dialogData, options);
```

Review checklist:

- The `.formio` resource path resolves in the current project or an inherited project.
- The template/model has `ParamDef` or model data roots matching the `DataNodeList` entries.
- Form.io component `key` paths use roots that are passed to the dialog, for example `XuiDaten.Some.Path`.
- Custom component types have JavaScript registration, usually under `Configuration/formio/js`.
- The `.formio` file is a single JSON object with `display` and `components`.
- Preserve Form.io JSON structure and existing component keys when editing.

M/OMS connection points:

- Dialog data can populate parameters or model data that later determine stack selection.
- Templates can render different M/TEXT destinations for email body, attachments, archive PDFs, print streams, or labels.
- Keep dialog keys, data model paths, template parameter definitions, and M/OMS parameter names aligned.
