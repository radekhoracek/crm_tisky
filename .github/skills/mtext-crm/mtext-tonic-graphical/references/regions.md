# Regions

Regions are the positioning primitive for paginated Tonic output.

## Key Rules

- Content can render only inside regions.
- `Body` is the normal flow region and implicit fallback for unassigned flowing content in real examples.
- Static regions such as headers, footers, logos, addresses, and watermarks do not flow like `Body`.
- Region order affects stacking and form-field tab order.

## Authoring Rules

- Reuse established region names such as `Body`, `Header`, `Footer`, `Watermark`, `Logo`, or project-specific names from nearby layouts.
- Assign fixed/repeating content to explicit named regions.
- Let normal body content use the Body fallback unless a specific region is required.
- Multi-column layout is represented by multiple positioned regions, not by inventing a generic column attribute.

## Cross-Skill Use

Use `mtext-tonic-document` for the content that targets a region. Use this skill for the region definitions and page layout behavior.
