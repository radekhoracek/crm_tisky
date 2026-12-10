# Datamodel

Use for `.datamodel` resources and their computed-node companions.

## Output Contract

- Root element: `DataModel`.
- Namespace: none.
- Extension: `.datamodel`.
- Orient on existing `.datamodel` files in the same project's `Data/` folder.

## Shape

A data model is a hierarchical tree of `Node` elements. Container nodes use `hierarchical="HIERARCHICAL"`; leaf nodes use `hierarchical="FLAT"`.

Common node attributes:

- `name`: stable PascalCase node name.
- `data-type`: usually `TEXT`, `NUMBER`, `DATETIME`, or `BOOLEAN`.
- `multiple`: `true` for repeatable groups or values.
- `searchable`: set only when search/indexing is useful.

Leaf nodes normally carry `Settings`, `Description`, `Validation`, `Format`, and optional `Script`.

## Validation Field Types

`Validation @dialog-field` is a Tonic enum. Do not use Form.io component names here.

Values seen in existing workspaces:

- `EDITFIELD`: normal text/date/number entry field. Use this for single-line and multi-line text unless existing project files show a more specific Tonic enum.
- `CHECKBOX`: boolean checkbox.

Known invalid value:

- `TEXTAREA`: invalid in `.datamodel`; Workbench throws `No enum constant ... DataModelNodeFieldType.TEXTAREA`.

## LIST Values And Locale Sidecars

`__VAL_LI_VALUE__N` entries in a `.datamodel` translation sidecar participate in locale-specific LIST validation. Translating a LIST value changes the accepted runtime input for that locale.

For externally mapped stable codes (enum codes delivered by the host system), every locale must keep the same code string unless inbound data is deliberately localized too. Translate display labels through the mechanisms meant for labels; do not replace stable codes with placeholder prose in `__VAL_LI_VALUE__*` entries.

When changing LIST translations, validate at least one non-default locale render with the same mapped code.

## Authoring Rules

- Model the business data shape first; do not mirror presentation order unless the source data is already presentation-shaped.
- Keep names stable because templates, models, Form.io dialogs, and scripts refer to them.
- Use `multiple="true"` for lists and line items.
- Keep Form.io component types such as `textarea` in `.formio` JSON only; never copy them into `.datamodel` `dialog-field`.
- Computed nodes must be reviewed with `mtext-tonic-scripting`.

## Validation

Check XML well-formedness and confirm the root is plain `<DataModel>` with no namespace. Compare node style with nearby `.datamodel` files.
