---
name: moms-do
description: M/OMS Dispatch Optimizer (M/OMS DO) 6.16 administration: configure, review, or troubleshoot moms.mdo.conf.xml, provider/price-list files, Call-Extension modes, DO parameters, Cockpit jobs, B2B orders, enclosures, WeightCalc, CustomView, or DPAG acceptance. Delegate general M/OMS stack or marking work to moms.
---

# M/OMS DO Administration

Operate, configure, and review M/OMS Dispatch Optimizer resources for Serie M/ 6.16. Verify behavior against workspace resources and installed runtime versions; do not project 6.16 specifications onto older or newer product releases.

## Workflow

Follow these phases sequentially. Each phase ends on a strict completion criterion:

1. **Workspace Discovery**
   - Locate workspace configuration under `Configuration/`.
   - Identify `moms.mdo.conf.xml`, `moms.conf.xml`, and the active provider configuration file (preserve workspace naming, e.g. `moms.mdo.providers.xml` vs `moms.mdo.providers.conf.xml`).
   - If property placeholders exist, read matching property files.
   - *Completion criterion:* Active configuration files identified and secret keys verified by name only without exposing values.

2. **Data-Flow Tracing**
   - Trace each parameter through the entire pipeline: Source application / M/TEXT -> `MOMS_SPLIT_DOC` -> M/OMS DO Call-Extension -> Follow-up stack / output.
   - Ensure sorting and grouping criteria match between DO and follow-up output stacks (`FRANKLFDNO`, `ENVELOPE_POS`).
   - *Completion criterion:* Every affected parameter has an identified origin column, DO processing mode, and follow-up consumer.

3. **Domain Legwork**
   - Load only the relevant reference file from [Reference Router](#reference-router) for the task at hand.
   - For general stack marking, image, paper-source, or cover-page rules, consult `$moms`.
   - *Completion criterion:* All domain rules relevant to the active mode (`default`, `weightcalc`, `full`, or B2B) verified against references.

4. **Verification & Diff Quality**
   - Keep XML changes minimal: preserve formatting, element order, namespaces, and IDs.
   - Validate XML schema compliance and cross-resource references (Application -> Job -> Partners -> Provider -> Pricelist).
   - Distinguish local file validity from server activation; an activation timestamp alone does not guarantee a valid runtime configuration.
   - *Completion criterion:* All modified XML elements pass schema validation with zero dangling ID references.

## Reference Router

Load only the reference file needed for the immediate branch:
- Architecture, Call-Extension modes, sorting/grouping, and parameters: [references/stack-and-data-flow.md](references/stack-and-data-flow.md)
- `moms.mdo.conf.xml`, provider data, partner roles, applications, and accounting outputs: [references/configuration.md](references/configuration.md)
- Cockpit monitoring, job statuses, B2B send/cancel, deletion, and log diagnosis: [references/cockpit-and-operations.md](references/cockpit-and-operations.md)
- Enclosure control modes (0, 1, 2) and WeightCalc splitting rules: [references/enclosures-and-weightcalc.md](references/enclosures-and-weightcalc.md)
- CustomView, DPAG acceptance test runs, and postal-rule boundaries: [references/dpag-and-customview.md](references/dpag-and-customview.md)

## Positive Safety Guardrails

- **Read-Only Databases:** Access M/OMS DO runtime data strictly through Cockpit, official product APIs, or configured extensions. Treat database tables as read-only.
- **Explicit Mutation Authorization:** Execute repository synchronization, server activation, batch starts, B2B transmission/cancellation, and job deletions only upon explicit user instruction specifying the target environment.
- **Immutable Pricelists:** Treat vendor-provided `pricelist.<provider>.<version>.xml` files as immutable. Register new versions alongside existing ones and point provider configuration to the new file.
- **Credential Protection:** Redact all B2B passwords, bank accounts, proxy credentials, and encrypted hash values in output reports.
- **Result Retention:** Retain DPAG-related job results for at least 366 days unless an explicit customer retention policy mandates otherwise.
- **Authoritative Tariffs:** Verify postal rates, product codes, and certification deadlines directly against installed vendor files or current provider documentation; never fabricate tariff thresholds from memory.

## Review Verification Gates

When auditing an M/OMS DO configuration, verify:
- Application ID/name maps cleanly to a valid job definition, four distinct partner roles, and a provider.
- Document selection criteria are explicitly bound; verify that unselected documents are not unintentionally processed.
- Physical paper dimensions, envelope capacities, and fold factors are fully compatible; verify fold factor <= 3.
- Call-Extension mode (`default`, `weightcalc`, `full`) matches downstream stack requirements and output definitions.
- B2B credentials use supported product encryption and point to the designated test or production endpoint.
