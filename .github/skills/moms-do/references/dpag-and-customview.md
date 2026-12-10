# CustomView, DPAG Acceptance, and Postal Rules

## CustomView

`moms.mdo.customview.conf.xml` controls display labels for the Cockpit accounting-review view. A wizard is available in M/Workbench under the M/OMS DO resource types.

Safe edits are limited to the view/button and column display names. Do not change column names, data types, or `filterable`, and do not delete configured columns; users can hide columns in Cockpit. Only columns configured with `filterable="true"` can be filtered. Preserve the namespace present in the generated 6.16 file (`http://www.kwsoft.de/moms.mdo/conf/customview`).

## DPAG Acceptance Samples

DV franking requires acceptance of the installation by DPAG. The 6.16 distribution includes an M/TEXT sample project `MOMS_DO_DPAG_Mustersendungen` and coordinated example resources under the assembled M/OMS DO Workbench output. Treat all samples as examples that require environment and customer-parameter adaptation.

Before running acceptance samples:

1. Verify sample `moms.mdo.conf.xml`, `moms.conf.xml`, and `moms.parameters.xml` against the current customer workspace.
2. Adapt customer-specific `COUNTRY`, receiver postal/address parameters, application/job/partner IDs, output destinations, and credentials.
3. Import/synchronize only after review and explicit authorization.
4. Generate the supplied address test cases, send to M/OMS, and confirm initial `KW_STATUS` is the expected waiting status.
5. Run the exact acceptance stack, inspect generated accounting documents and output stream, and retain evidence required by the acceptance process.

Do not assume the sample address counts, DPAG files, or certification requirements are current outside release 6.16.

## Postal-Rule Boundary

The product contains versioned DPAG rules for Briefpost, international mail, Dialogpost, BZA/BZE partial services, additional services, dispatch optimization, DV franking, and discounts. These rules are contractual and time-dependent. Use them to explain existing product behavior, but do not encode new prices, thresholds, discounts, seasonal surcharges, minimum quantities, content-equality rules, or product eligibility from memory.

When a task depends on postal rules:

- Identify the dispatch date, provider, price-list version, tariff class, product variant, and customer contract.
- Inspect the installed provider and price-list resources without editing delivered tariff data.
- Verify DPAG certification/protocol requirements with the authoritative material applicable to that date.
- Separate technical configuration validity from postal/contractual eligibility.

## Release 6.16 Notes Relevant to Review

- CustomView moved into the workspace as `moms.mdo.customview.conf.xml`; older installations may have referenced an external `config.xml` from INI settings.
- Release 6.16 includes updated partial-service discount handling and a configurable seasonal surcharge period/amount in price-list data.
- A `getLettersToDiscount` API method reports how many extra letters reach the next discount tier and the resulting euro difference. Treat the sign/result as a planning calculation, not authorization to fabricate or send extra documents.

Always consult the deployed API Javadoc for exact method signatures and supported behavior.
