# Enclosure Control and WeightCalc

## Enclosure Control Modes

`EnclosureControlMode` is installation-wide and changes which document fields are authoritative:

- `0` (document fields): enclosure fields such as `ENC_1..ENC_n` select entries from the set named by `MDO_ENC_SET`. Unset set members are not inserted. Result fields and `MDO_ENC_USED` are written.
- `1` (names plus set): `MDO_ENC_CTRL` overrides the selected set by enclosure name, while omitted names follow the set defaults. The enclosure fields are also written. A set value is required for processing.
- `2` (names only): `MDO_ENC_CTRL` is authoritative; the set is ignored and enclosure fields are not written. Use `MDO_ENC_USED` for later customer-specific assignment to physical inserter sets.

`MDO_ENC_CTRL` format is `<name>:{N|M|O};...`, where `N` means not used, `M` mandatory, and `O` optional. In modes 1/2 it is input; `MDO_ENC_USED` is the semicolon-separated actual result.

Every referenced enclosure needs a physical definition (dimensions/weight/thickness) and an allowed fold factor for candidate envelopes. Optional enclosures are included only when they do not move the shipment beyond the applicable postage result. Mandatory enclosures must fit or processing fails unless the configured WeightCalc empty-envelope behavior handles them.

The check-all-enclosure-fields setting determines whether an enclosure requested outside the selected set causes an error or is reset to "not used". A document that supplies mandatory/optional enclosure fields but no required set can fail.

For M/TEXT/M/OMS integration, ensure every customer field is emitted by the document, indexed in `MOMS_SPLIT_DOC`, registered as a system enclosure/set column, and mapped to the values expected by the inserter/Marking-Extension.

## WeightCalc Purpose

WeightCalc distributes sorted document sheets (or grouped documents) into one or more physical envelopes according to tariff and envelope constraints. It can split inside an original document. New split rows and MCJs inherit M/OMS parameters; the original row becomes `REPLACED` and is excluded from later selection.

Call WeightCalc at `BEFORE_DOCUMENT_SELECT`. The original is set to `REPLACED` with null `KW_RUN_ID`; generated rows use `IN_STACK_PROCESSING` and the caller's run ID so the same stack can select them. Follow-up stacks must also exclude replaced rows.

Use mode deliberately:

- `weightcalc`: calculate weight/envelope/tariff-dependent parameters and split documents; no DO job ID, normal postage/dispatch optimization, or accounting documents.
- `full`: WeightCalc plus a normal DO job and accounting outputs.
- `default`: normal DO without WeightCalc splitting.

## Split Ordering and Address Sheets

After WeightCalc, sort the processing stack by the original recipient/business ordering plus `FRANKLFDNO` and `ENVELOPE_POS`. `ORIG_SPLIT_ID` links generated rows to their source; `ORIG_START_SHEET_NO` identifies the first original sheet in each generated part.

When a later envelope begins inside the original document, its first sheet may lack an address. Generate cover pages with `DocumentGroupCoverpageExtension` and suppress the unnecessary first-envelope cover according to the delivered `weightcalc.js` mode. The sample script expects recipient and envelope groups, `ORIG_START_SHEET_NO`, and optionally a document-has-address-sheet parameter. Inspect the delivered sample for the installed version instead of re-creating it from memory.

## Limits and Edge Cases

- WeightCalc uses the tighter of the envelope and tariff limits. A 4 mm envelope beats a 5 mm tariff limit; a 5 mm tariff limit beats a 10 mm envelope.
- Upper tariff bound means generated envelopes must not exceed that bound. Lower/upper combinations define the region to split; verify boundary semantics with a representative test because labels are easy to misread.
- The 6.16 documentation states that edge-sum constraints are not considered for Maxibrief up to 2000 g and for international letter/Dialogpost tariffs during splitting.
- Requested enclosures are consolidated so generated parts do not request the same enclosure repeatedly.
- `EmptyDocsForNonFittingEnc=false` suppresses optional enclosures that do not fit but fails on mandatory ones. Enabling it can create a separate envelope and materially changes output volume.

## Verification

Use a small test set that covers no split, exact boundary, one split, recipient grouping, mandatory/optional enclosures, and an address-sheet boundary. Verify original/generated statuses, run IDs, sheet ranges, `FRANKLFDNO`, `ENVELOPE_POS`, envelope/paper/enclosure outputs, and final stack order before production use.
