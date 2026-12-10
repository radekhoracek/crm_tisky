# Hybrid PDF / Factur-X Verification

Use after rendering a destination configured for Factur-X / ZUGFeRD (for example `<renderer:zugferd>true</renderer:zugferd>`). A successful export exit code, PDF/A-3 output, or destination name alone does **not** prove hybrid-invoice conformance.

## Required Checks

1. The PDF has an embedded invoice XML file and an `/AF` (associated files) entry with a defined `/AFRelationship`.
2. Embedded XML bytes match the expected invoice fixture (byte-for-byte when the fixture is exact).
3. MIME type and embedded filename match the destination contract.
4. Factur-X identification properties are present (`DocumentType`, `DocumentFileName`, `Version`, `ConformanceLevel`, and the matching `pdfaExtension` schema properties).

Negative shape: a destination named for Factur-X can still produce a PDF/A-3 file with zero attachments and no `/AF` entry. Treat that as a failed hybrid invoice.

## Accessibility / XMP Collision

In tested LocalEngine versions (1.0.1 and later; re-verify after upgrades), a dedicated PDF/A-3b Factur-X destination must keep `<renderer:accessibility>false</renderer:accessibility>` so the custom Factur-X extension schema survives XMP assembly. When accessibility is enabled, the engine may replace the Factur-X `pdfaExtension` schema with a PDF/UA schema while leaving identification properties in place — easy to miss if you only skim metadata names.

## Reporting

Report hybrid-invoice success only after the checks above pass.
