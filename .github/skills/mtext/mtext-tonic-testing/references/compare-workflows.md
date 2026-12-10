# Compare Workflows

Use for export and manual or automated comparison of generated output.

## Workflow

1. Pick a stable testcase or raw data input.
2. Render/export to the target format.
3. Compare against a reference document or expected output.
4. Classify differences:
   - data difference,
   - layout/style difference,
   - intentional content change,
   - renderer/environment noise,
   - real regression.

## Evidence

Capture concise evidence:

- testcase name,
- input data file,
- rendered output target,
- changed pages or sections,
- suspected owning skill area.

## Handoff

- Data mismatch -> `mtext-tonic-data`.
- Style/layout mismatch -> `mtext-tonic-graphical`.
- Missing/extra content -> `mtext-tonic-document`.
- Script-driven behavior -> `mtext-tonic-scripting`.
- Editor-only behavior -> `mtext-tonic-interactivity`.

After PDF generation for style/layout work, optionally run `references/pdf-visual-integrity.md` before Visual Acceptance.
