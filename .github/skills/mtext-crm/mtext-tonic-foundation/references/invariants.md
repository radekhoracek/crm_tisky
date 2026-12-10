# Common Invariants

These rules apply to every M/TEXT Tonic domain skill.

## Output Rules

- Read existing artifacts before modifying them.
- Preserve nearby project placement, naming, reference style, and sidecar conventions.
- Write large XML or JSON artifacts to files. Do not dump large payloads into chat unless the user explicitly asks for raw content.
- Prefer the smallest file-ready artifact that matches neighbouring resources in the target project.
- Do not invent resource-level XSD validation. State the real validation limit when schemas are unavailable.

## Namespace Rules

Authored Tonic resources in current workspaces use:

    urn:kwsoft:mtext:tonic:dom

Examples include `.model`, `.template.testcases`, `.styleCollection`, `.pageLayouts`, `.responsiveLayout`, and `.outputSettings`.

The SIMPLEDOM XSD notes still matter for vocabulary and content-schema tooling, but do not blindly serialize real `.model` files with `urn:kwsoft:mtext:tonic:simpledom` when existing workspace files show `urn:kwsoft:mtext:tonic:dom`.

Other observed roots:

- `.datamodel` uses plain `<DataModel>` with no default Tonic namespace in existing workspaces.
- `project.metadata` and dot-prefixed resource metadata sidecars use plain `<content>` style roots in existing workspaces.
- Formatter configuration uses its own formatter configuration namespace and is outside this foundation skill's authoring scope.

## Scope Rules

Foundation owns shared rules only. Domain skills own detailed authoring syntax:

- Data skill: `.datamodel`, `.mapping`, `.xslt`, data-source fixtures, binding.
- Graphical skill: styles, style collections, page layouts, responsive layouts, regions, style constants (`const(name)`), SVG font triplets. Constants syntax lives in `mtext-tonic-graphical` → `references/stylecollection.md`.
- Document skill: `.template`, `.model`, `.template.testcases`, model composition, markers, numbering, notes.
- Scripting skill: Rhino/ES5, `DataNode`, scripts, validation expressions (`validationError(node, message)`).
- Interactivity skill: Form.io, inline fields, UI contribution, action links, permissions.
- Testing skill: regression and editor/runtime verification workflows.
