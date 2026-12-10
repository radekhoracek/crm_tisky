# Model Composition

Use for calling models from templates or other models.

## Typed References

Call elements should match the target model root type:

- `DocumentPartRef` calls `DocumentPart` models.
- `SectionPartRef` calls `SectionPart` models.
- `ContainerPartRef` calls `ContainerPart` models.
- `TablePartRef`, `RowPartRef`, and `ParPartRef` call matching typed roots.

## Parameters

Pass data with:

    <Param name="Customer">$Customer</Param>

The `name` must match a `ParamDef` declared by the called model or part.

## Dynamic Calls

Dynamic model references may use a `DataUri` expression. Guard dynamic loading with visibility at the containing Part level when the resource may not exist.

## Same-Path Wrappers

A leaf project may overlay a model that also exists upstream. To call the upstream resource instead of the overlay, use a workspace-qualified absolute `uri` on the typed `*PartRef`. Serialization rules live in `mtext-tonic-foundation` → `references/references.md` (Absolute Form / Same-Path Overlay Bypass).

## Authoring Rules

- Match reference type to model root type.
- Keep `uri` style consistent with nearby files, and never use a single leading backslash for absolute targets.
- Do not rename parameters without updating caller and callee together.
