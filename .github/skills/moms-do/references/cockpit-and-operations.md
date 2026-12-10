# Cockpit and Operations

## Access and Observability

The documented Cockpit URL is `http://<host>:<port>/cockpit/#!/mdo/`. The M/USER BLOB needs `MDOWebGUISettings` and `MDOAllowWebGUI`. After an upgrade, clear stale browser resources or reset user settings if removed columns remain configured. The reset page documented for 6.16 is `http://<host>:<port>/cockpit/resetmuser.html`; adapt host and port to the deployment.

Cockpit tables are snapshots. Refresh manually or configure an interval before concluding that a server action did not occur. Useful evidence includes:

- Job list and job details.
- Tariff results and discount list.
- B2B protocols and generated XML.
- BZL number-range consumption.
- System information, product implementation/version, and last activation timestamps.
- M/OMS DO, M/OMS, and M/TEXT logs from every cluster node.

An activation timestamp does not prove validity. A rejected configuration may show the timestamp, display a red error banner, and leave the server using an empty configuration.

## Job Statuses (6.16)

- `UNKNOWN` 0
- `CREATED` 1
- `RUNNING` 2
- `FINISHED` 3
- `ERROR` 4
- `PROCESSED_NO_DOCUMENT` 5
- `B2B_SEND` 10; partial 11
- `B2B_STORNO` 20; partial 21
- `B2B_ERROR` 30; partial 31

Treat codes as version-specific and prefer symbolic status names in explanations.

## B2B Send and Cancellation

B2B transfer/cancellation can be initiated from Cockpit or the supported API. Both are external operations against DPAG order management. Before acting, verify environment (certification vs production), exact job/order, sender/submission partner, earliest/latest submission date, XML content, credentials, and current protocol status.

Cockpit can rewrite earliest/latest submission values into the XML before sending. After a successful response, order number and submission date can update accounting documents. Cancellation is valid only for a previously sent order and must target the exact order.

Typical generated B2B files start with `AM_` and encode customer/date/time/job information. Treat customer numbers and message IDs as sensitive operational data.

## Result Resources

Depending on configuration, results are stored in the database, filesystem, or both. Common source/output patterns include:

- `accounting_*.xml`: accounting/submission documents.
- `sendplan_*.xml`: dispatch lists.
- `pallist_*.xml`: pallet slips/lists.
- `boxlist_*.xml`: container lists.
- `posting_dp_*.xml`: Dialogpost submission list.
- `addservice_*.xml`: additional-service submissions/lists.
- `AM_*.xml`: B2B order, including ZA orders.

Verify the configured result root and environment override, then inspect representative resources and rendered documents. For DV marking or layout questions, render the produced document visually.

## Deletion

Deleting a job removes its associated entries and resources. Require explicit authorization and identify exact job IDs/criteria first.

Supported routes are Cockpit, Call-Extension, and API. Call-Extension deletion accepts exactly one of job ID, job status, or age; no criterion means no deletion. Do not combine criteria or broaden a requested single-job deletion into age/status deletion.

The 6.16 documentation states a default age of 366 days because DPAG result data must be retained for at least 12 months. Cockpit may still delete younger jobs that are in error or empty (`DocCount=0`). Report that exception before executing. The API exposes supported single/multi-job deletion methods and symbolic outcomes `DELETE_SUCCESS`, `DELETE_FAILED`, and `DELETE_ERROR`; use the deployed Javadoc for signatures.

## Diagnostic Order

1. Confirm installed DO version and the active environment.
2. Inspect activation errors and effective configuration without exposing secrets.
3. Check job status and document count.
4. Check tariff results and DO resources.
5. Check B2B protocol status only when B2B is involved.
6. Correlate DO, M/OMS, and M/TEXT logs across cluster nodes by job ID/time.
7. Compare input and output `MOMS_SPLIT_DOC` parameters through supported views/APIs.

Do not "repair" status or result rows with SQL.
