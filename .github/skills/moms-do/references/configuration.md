# M/OMS DO Configuration Resources

## Resource Set

The central DO resources live in the `Configuration` project and are activated through repository synchronization:

- `moms.mdo.conf.xml`: general settings, system/document/job master data, accounting output definitions, and WeightCalc controls.
- Provider configuration: provider, tariff-class, additional-service, country, sorting-center, price-list, and BZL number-range assignments. The 6.16 documentation varies between names such as `moms.mdo.providers.xml` and `moms.mdo.providers.conf.xml`; always use the filename and schema present in the workspace.
- `pricelist.<provider-short-name>.<version>.xml`: delivered, versioned provider tariff data. Do not edit.
- `moms.mdo.customview.conf.xml`: Cockpit accounting-review labels; see the CustomView reference.

INI/server values take precedence when the same setting is available both in INI and XML. Check effective values before diagnosing an apparent XML problem.

## General Settings

Review timestamp format (6.16 default `dd.MM.yyyy HH:mm:ss`), maximum accounting number, `homeCountry`, resource destination (database, filesystem, or both), and job result root. Paths and credentials should be environment-specific.

## Master-Data Dependency Graph

System data -> document data -> job data -> application:

- System data: enclosure columns, versioned objects/remappings, paper-source mappings.
- Document data: document types, physical paper types, fold factors, envelope types, enclosure types/sets, and transport equipment.
- Job data: partners, job definitions, applications, and optional BZA/BZE contracts.
- Application: selects provider and job definition, dispatch day, Premiumadress, Dialogpost production variant, international transport service, and other processing choices.

Identifiers referenced later must exist earlier and remain stable.

## Physical Definitions

- `DOCTYPE` selects a document type. Configure an explicit default and, when correctness requires it, force the presence of a default.
- Paper weight can be derived as `length_mm * width_mm * grammage_g_per_m2 / 1,000,000` when an explicit weight is absent.
- Paper thickness can be derived as `volume_factor * grammage_g_per_m2 / 1,000` when explicit thickness is absent.
- A fold factor both multiplies effective thickness and authorizes a paper/enclosure type for a particular envelope. The documented maximum is 3.
- An envelope is usable only when authorized for the document type and for every relevant paper/enclosure type, and when size, content thickness, and weight constraints fit.
- Avoid `|`, `:`, `;`, and `,` in enclosure names because they are control separators.

Paper-source mappings translate logical M/TEXT paper names into physical DO paper types. If names already match, a mapping may be unnecessary. `MDO_PAPER_CTRL` is produced from control-job paper-source information; `MDO_PAPER_USED` records the logical-to-physical mapping used in calculation.

## Partners, Jobs, and Applications

Partners can carry optimizer, sender, submitter, and debtor roles. A job definition combines the four roles into the DPAG contract constellation; the debtor's participation/method number is used for submission orders and shipping papers. Avoid deleting a partner still referenced by historical jobs because Cockpit display becomes incomplete.

Verify provider-specific customer number/ID, submission sorting center, Premiumadress ID, bank details, and participation numbers against actual contracts. Partners with identical DPAG customer ID and participation number share the accounting-number range.

BZA production requires sufficient volume, BZA enablement plus participation number on the partner, and container production enabled on the job. Job settings that merely write BZA/BZE product keys to B2B do not themselves enable BZA/BZE production.

An application connects a stack through application ID or name to one job definition and provider. Do not select Premiumadress variants, Dialogpost/VarioPlus options, international kilogram tariff, or B2B behavior without verifying the applicable contract and mailing conditions.

## Versioned Objects and B2B

Version entries are date-effective and keyed by object name plus valid-from date. They can remap M/OMS parameters, select B2B settings, or register user exits.

B2B settings include authentication, protocol/schema version, certification date, code-table version, connection/socket timeouts, proxy, SOAP action/header, test flag, endpoint, and port. For the newer DPAG web-service gateway the 6.16 manual documents AM schema 4.4 as mandatory; discount features may require 4.4 or 5.0. Verify current installed/vendor requirements rather than freezing these numbers into customer config.

When B2B authentication is disabled, `<User>` and `<Password>` are omitted, which may be appropriate for FTP/SFTP transfer. Passwords must use supported encryption and must never be copied into reports.

## Accounting Documents

Each output rule links a DO accounting document to a Classic data binding or Tonic template, a system-defined XML data source, an optional trigger string, a filename suffix, and a MIME type. An empty trigger means the document is always produced. Confirm whether the workspace uses M/TEXT Classic or Tonic before changing rules; do not mix sample snippets blindly.

The additional-order (ZA) accounting document is required when automatic ZA creation or the `mdoza` service is used. Confirm that the corresponding delivered M/TEXT projects/templates are assembled, imported, and synchronized.

## Provider Data

Provider configuration controls tariff classes, additional services, country groups/codes, transport methods, sorting centers, price-list versions, and BZL number ranges. A custom country code has priority and can accidentally map a country to another country's group if it collides with an ISO alpha-2 code.

BZL ranges support successor ranges and warning thresholds. A customer must obtain a new range before exhaustion. Adding a supported new price list means adding the delivered tariff file and updating the provider's date-effective reference, not altering tariff rows.
