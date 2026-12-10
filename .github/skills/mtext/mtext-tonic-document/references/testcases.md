# Template Testcases

Use for `.template.testcases` sidecars.

## Output Contract

- Root element: `TestCases`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.
- Filename pattern: `.Name.template.testcases` beside `Name.template`.

## Structure

- `TestCase`: one named scenario.
- `includeInRegressionTool`: marks regression participation.
- `isDefault`: identifies the default scenario; normally only one should be true.
- `Root` and `RootPartInstance`: store testcase state and manual data overrides.
- `DataSourceProperties`: maps data sources to raw data files.

## Authoring Rules

- Do not confuse this file with raw XML/JSON/CSV data fixtures.
- `DataSourceProperties` property names should match template `ParamDef` names, for example `<ParamName>.FILE_NAME`.
- Store only testcase state here; raw data files belong to `mtext-tonic-data`.
- Before editing this sidecar outside Workbench, close or reload the owning template editor without saving a stale in-memory testcase model. An open dirty template can rewrite the sidecar back to the cached case set. After the external edit, re-open/process in Workbench and re-check testcase count plus datasource references.

## Validation

Check XML well-formedness, root `TestCases`, DOM namespace, exactly one default when practical, and valid data-source file references.
