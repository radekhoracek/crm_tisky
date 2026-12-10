# Mapping And XSLT

Use for `.mapping` resources and `.xslt` companions that transform business input data into a Tonic data model.

## Concepts

Tonic mappings connect an input data source to a `.datamodel`.

- Simple mappings are designed in Workbench and produce XSLT.
- Complex mappings are hand-written XSLT.
- Partial mappings can map a repeated substructure and be reused by other mappings.

## Output Contract

Follow nearby workspace examples for the `.mapping` root and sidecars. If a mapping delegates logic to `.xslt`, keep both files together and preserve naming conventions.

## Authoring Rules

- Identify the source data format first: XML, JSON, CSV, or external data source.
- Identify the target `.datamodel` and relative root node.
- Keep mapping parameters explicit; in XSLT they appear as variables.
- Do not rewrite simple mappings as hand XSLT unless the transformation requires it.

## Cross-References

Templates bind mappings through `ParamDef dataMappingRef="\\Project\Path\File.mapping"`. See `binding.md`.

Raw test data used to exercise mappings belongs in `testdata.md`.
