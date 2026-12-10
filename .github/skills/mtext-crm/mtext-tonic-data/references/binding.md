# Data Binding

Use for `DataDefinition`, `ParamDef`, and `DataNodeDef` inside `.template` or `.model` resources.

## Key Rule

Tonic data binding is embedded in the template or model. There is no separate Tonic `.databinding` resource in the normal pattern.

## `ParamDef`

`ParamDef` declares data available to a part:

- `name`: parameter name used as `$Name` in content and scripts.
- `ref`: referenced `.datamodel`, usually `\\Project\Data\File.datamodel`.
- `dataMappingRef`: mapping used to populate the data model.
- `dataSourceName`: runtime data source name when used.
- `constantDataRef`: static test or constant data source when used.
- `provided="true"`: model parameter may be supplied by caller or surrounding scope.

## `DataNodeDef`

Use `DataNodeDef` for local or computed data nodes. Non-trivial scripts belong to `mtext-tonic-scripting`.

## Authoring Rules

- Keep parameter names stable; document and model content refer to `$ParamName`.
- Use absolute project-qualified references for `ref` and `dataMappingRef` unless nearby examples use another style.
- Do not duplicate the same binding in multiple places unless the resource really has separate data scopes.

## Domain Boundary

This reference explains binding fields. The XML placement inside `RootPart`, `DocumentPart`, `SectionPart`, or another Part belongs to `mtext-tonic-document`.
