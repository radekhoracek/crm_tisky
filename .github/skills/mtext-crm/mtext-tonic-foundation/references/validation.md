# Validation Policy

Validation must be honest. A check that only proves XML is well-formed is not schema validation.

## Available Checks

Use these checks when applicable:

- Parse XML for well-formedness.
- Parse JSON for valid JSON shape.
- Compare root element, namespace, and sidecar pattern against existing files of the same type in the target project.
- Use SIMPLEDOM content schemas only for the content scope they actually cover.
- Use domain-specific runtime or Workbench checks when a later skill defines them.

## Known Limits

The SIMPLEDOM XSD notes cover the content layer, not all resource-level files. Do not claim full XSD validation for `.template`, `.model`, `.datamodel`, `.styleCollection`, `.pageLayouts`, `.formio`, or sidecars unless a real schema and command are identified.

For cross-project reference and end-to-end acceptance, use the four-gate workflow in `mtext-tonic-testing` → `references/validation-gates.md`. Shape checks here are Gate 1 only.

## Reporting Rule

When validation is limited, say what was checked and what remains unchecked. Example:

    Checked XML well-formedness and matched the root element against workspace examples. Resource-level XSD validation was not run because no resource-level schema is available in this environment.

## Scripts

Only use a validation script if you know what it proves and how to run it. A stub validator is worse than no validator.
