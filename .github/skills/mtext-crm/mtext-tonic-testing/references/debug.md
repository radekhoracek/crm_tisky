# Debugging

Use for JavaScript debugger, logs, image inspection, and stubborn runtime issues.

## JavaScript Debugging

- Use the Tonic JavaScript debugger where available.
- Inspect `DataNode` values with `.valueOf()` when comparing primitive values.
- Use `print()` for targeted debug output, then remove noisy prints.
- Watch scope: computed-node scripts, Part scripts, and action scripts expose different variables.

## Image And Layout Debugging

- Use image inspection for missing, wrong, or oversized images.
- Verify region assignment when content appears on the wrong page area.
- Check style names before assuming renderer failure.
- `Table width ... exceeds parent's available width ...` — see `mtext-tonic-document` -> `references/content.md` (Table Width).
- `The defined paragraph indentations are too big...` — see `mtext-tonic-graphical` -> `references/styles.md` (Narrow Table Cells).

## Error Triage

1. Parse/build errors first.
2. Missing resource/reference errors second.
3. Data/mapping population third.
4. Rendering/layout differences last.

A LocalEngine failure that looks like a null `DataNode.getPath()` inside validation often means `validationError` was called without the required data-node first argument. See `mtext-tonic-document` → `references/validation.md`.
