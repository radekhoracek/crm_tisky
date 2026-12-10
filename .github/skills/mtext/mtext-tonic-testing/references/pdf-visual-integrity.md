# PDF Visual Integrity

Use after a successful PDF render when layout/style changes could collide text, clip content, or shrink copy below a readable size. This is a heuristic Gate supplement, not proof that every graphic is unoccluded.

## Stages

| Stage | Purpose |
|---|---|
| Render Smoke | Destination export succeeded; file exists and opens. |
| Geometry Heuristics | Automated text-object bounds checks (see contract below). |
| Visual Acceptance | Representative human page review for chrome, alignment, and graphics. |

Do not treat Render Smoke as Visual Acceptance. Do not treat Geometry Heuristics as proof of full visual quality.

## Geometry Contract

When using PDF text-object bounds (for example via `pypdfium2`):

- Allow adjacent same-baseline runs that sit next to each other without material overprint.
- Fail material same-baseline overprint and significant cross-baseline collisions.
- Fail text whose bounds fall outside the page.
- Apply a configurable minimum readable-copy size threshold for body text.
- Exclude only documented false positives (for example a known `PREVIEW` watermark, or isolated non-alphanumeric marker glyphs). Keep single-letter codes and single-digit business values in scope.

Record page/object counts and every exclusion in machine-readable evidence beside the rendered PDF.

## When To Run

Run Geometry Heuristics after global style, page-layout, or shared-chrome changes, and after any change that previously caused overflow or collision. Run it after PDF generation when visual integrity matters.
