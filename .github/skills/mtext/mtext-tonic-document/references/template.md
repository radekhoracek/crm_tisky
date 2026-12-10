# Template

Use for `.template` document entry points.

## Output Contract

- Root element: `RootPart`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.
- Typical location: content project `Templates/`.
- Common sidecars: `.Name.template.metadata`, `.Name.template.testcases`, translations, scripts.

## Required Structure

- `DataDefinition`: declares template parameters and local data.
- `Document`: composes document structure.
- Part references such as `DocumentPartRef`, `SectionPartRef`, or `ContainerPartRef`: call models.
- Optional `ModificationRights` and `UIContribution`: editor behavior.

## Authoring Rules

- Use `mtext-tonic-data` for exact `ParamDef` binding details.
- Use project-relative `uri` values for model refs when nearby templates do.
- Pass parameters by name with `<Param name="X">$Y</Param>`.
- Keep template IDs and descriptions consistent with nearby templates.

## Validation

Check XML well-formedness, root `RootPart`, DOM namespace, referenced model paths, and parameter names.
