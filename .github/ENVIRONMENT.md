# Innogy M/TEXT environment

Internal reference for people working with the Innogy M/TEXT implementation workspace.

## Environments

| Stage | Serie M home | Kubernetes context | Namespace | Documented deployment |
| --- | --- | --- | --- | --- |
| DEV (`dev`) | <https://dev.innogy.omscloud.eu/> | `innogy-test` | `dev` | Combined M/TEXT and M/OMS (`seriem-dev`) |
| TEST (`test`) | <https://test.innogy.omscloud.eu/> | `innogy-test` | `test` | Separate M/TEXT (`seriem-mtext`) and M/OMS (`seriem-moms`) deployments |
| HANA (`hana`) | <https://hana.innogy.omscloud.eu/> | `innogy-test` | `hana` | Combined M/TEXT and M/OMS (`seriem-hana`) |
| PROD (`prod`) | <https://prod.innogy.omscloud.eu/> | `innogy-prod` | `prod` | Production topology undocumented in the available inventory |

Deployment names reflect the AWS snapshot from 2026-10-27. The M/TEXT REST Integration Adapter reported build `6.26.0.330-hotfix1` in DEV and TEST and `6.26.0.295` in PROD on 2026-11-27. The HANA adapter build is unknown.

## Service URLs

### DEV

- M/TEXT REST Integration Adapter — <https://dev.innogy.omscloud.eu/mtext-integration-adapter/> · [Version info](https://dev.innogy.omscloud.eu/mtext-integration-adapter/version-info)
- M/TEXT SOAP Integration Adapter WSDL — <https://dev.innogy.omscloud.eu/mtextIntegrationAdapterWS/IntegrationAdapter?wsdl>
- M/TEXT Batch Adapter — <https://dev.innogy.omscloud.eu/batch-adapter>
- Compare Web — <https://dev.innogy.omscloud.eu/compareWeb/>
- M/OMS Cockpit — <https://dev.innogy.omscloud.eu/cockpit>
- Keycloak — <https://dev.innogy.omscloud.eu/auth/>
- Kibana (shared with TEST) — <https://kibana-test.innogy.omscloud.eu/>

### TEST

- M/TEXT REST Integration Adapter — <https://test.innogy.omscloud.eu/mtext-integration-adapter/> · [Version info](https://test.innogy.omscloud.eu/mtext-integration-adapter/version-info)
- M/TEXT SOAP Integration Adapter WSDL — <https://test.innogy.omscloud.eu/mtextIntegrationAdapterWS/IntegrationAdapter?wsdl>
- M/TEXT Batch Adapter — <https://test.innogy.omscloud.eu/batch-adapter>
- Compare Web — <https://test.innogy.omscloud.eu/compareWeb/>
- M/OMS Cockpit — <https://test.innogy.omscloud.eu/cockpit>
- M/OMS Archive Browser — <https://test.innogy.omscloud.eu/archive/#/>
- Keycloak — <https://test.innogy.omscloud.eu/auth/>
- Jenkins (regression tests) — <https://jenkins-test.innogy.omscloud.eu/>
- Kibana (shared with DEV) — <https://kibana-test.innogy.omscloud.eu/>
- Grafana — <https://grafana.innogy.omscloud.eu/>

### HANA

- M/TEXT Batch Adapter — <https://hana.innogy.omscloud.eu/batch-adapter>
- Integration Adapter ingress origin recorded in the AWS snapshot — <https://api-hana.innogy.omscloud.eu>

### PROD

- M/TEXT REST Integration Adapter — <https://prod.innogy.omscloud.eu/mtext-integration-adapter/> · [Version info](https://prod.innogy.omscloud.eu/mtext-integration-adapter/version-info)
- M/TEXT SOAP Integration Adapter WSDL — <https://prod.innogy.omscloud.eu/mtextIntegrationAdapterWS/IntegrationAdapter?wsdl>
- M/TEXT Batch Adapter — <https://prod.innogy.omscloud.eu/batch-adapter>
- Compare Web — <https://prod.innogy.omscloud.eu/compareWeb/>
- M/OMS Cockpit — <https://prod.innogy.omscloud.eu/cockpit>
- M/OMS Archive Browser — <https://prod.innogy.omscloud.eu/archive/#/>
- Keycloak — <https://prod.innogy.omscloud.eu/auth/>
- Kibana — <https://kibana.prod.innogy.omscloud.eu/>
- Grafana — <https://grafana.prod.innogy.omscloud.eu/>

The AWS snapshot also records dedicated Integration Adapter ingress origins for DEV and TEST. <https://api-dev.innogy.omscloud.eu> · <https://api-test.innogy.omscloud.eu>

## AWS structure

The 2026-10-27 snapshot covers DEV, TEST and HANA in AWS account `innogy-pilot` (`405103009937`) in `eu-west-1` (Ireland). PROD uses a separate AWS account. Its account ID, region and infrastructure are unknown in the available records.

### AWS API Gateway URLs

Each environment has a regional REST API with a deployed stage named `v1`.

| Environment | REST API ID | AWS execute-api base URL | Custom base URL |
| --- | --- | --- | --- |
| DEV | `j399kqgykd` | <https://j399kqgykd.execute-api.eu-west-1.amazonaws.com/v1> | <https://api-gw-dev.innogy.omscloud.eu/v1> |
| TEST | `1310926sfd` | <https://1310926sfd.execute-api.eu-west-1.amazonaws.com/v1> | <https://api-gw-test.innogy.omscloud.eu/v1> |
| HANA | `x4pvchvbq1` | <https://x4pvchvbq1.execute-api.eu-west-1.amazonaws.com/v1> | No custom domain recorded |

### Architecture and environment boundaries

DEV, TEST and HANA share the `innogy-test` Amazon EKS cluster, application VPC, worker nodes, `innogy-test-lb` Application Load Balancer, NGINX ingress controller, EFS filesystem, and Kafka infrastructure. The application workloads run in separate Kubernetes namespaces. Network and IAM isolation policies were outside the scope of the snapshot.

```mermaid
flowchart LR
  Client --> GW["API Gateway: dev / test / hana"]
  GW --> Lambda["Environment-specific Lambda functions"]
  GW --> ALB["Shared ALB / application HTTP integrations"]
  ALB --> Ingress["NGINX ingress on EKS nodes :31032"]
  Ingress --> Dev["dev namespace"]
  Ingress --> Test["test namespace"]
  Ingress --> Hana["hana namespace"]
  Dev --> EFS["Shared EFS with separate access points"]
  Test --> EFS
  Hana --> EFS
  SNS["SNS topics by environment"] --> SQS["SQS queues by environment"]
  SQS --> Update["OmsEmlStateUpdate functions"]
```

#### Plain-text architecture diagram

```text
Client
  |
  v
API Gateway (DEV / TEST / HANA)
  |
  +--> Stage-specific Lambda functions
  |
  +--> Shared Application Load Balancer (HTTP integrations)
         |
         v
       NGINX ingress on EKS workers (port 31032)
         |
         +--> DEV namespace  --> Shared EFS (DEV access point)
         +--> TEST namespace --> Shared EFS (TEST access point)
         +--> HANA namespace --> Shared EFS (HANA access point)

Email status flow (one chain per stage)
  SNS topic --> SQS queue --> OmsEmlStateUpdate Lambda function
```

- **Request routing.** API Gateway routes requests to stage-specific Lambda functions or to application HTTP integrations. The application load balancer forwards traffic to NGINX ingress on EKS worker port `31032`. NGINX routes requests to the services in the corresponding namespace.
- **Application storage.** Each stage’s Serie M persistent volume claim (PVC) uses a separate access point on the shared EFS filesystem. Each API stage references its own S3 archive bucket. The snapshot also records an Aurora PostgreSQL cluster named `innogy-test`. Its database-to-stage assignments are unknown.
- **Email status.** Each stage has its own SNS topic, which publishes to that stage’s SQS queue. The queue triggers the corresponding Lambda function to update email status.

| Component | DEV | TEST | HANA |
| --- | --- | --- | --- |
| Cognito user pool | `updev` | `uptest` | `uphana` |
| Serie M PVC | `seriem-dev` | `seriem-backend` | `seriem-hana` |
| S3 archive bucket referenced by the API stage | `innogy-omsarchive-dev` | `innogy-omsarchive-test` | `innogy-omsarchive-hana` |
| SNS topic | `SnsNotificationDev` | `SnsNotificationTest` | `SnsNotificationHana` |
| SQS consumer queue | `SqsNotificationDev` | `SqsNotificationTest` | `SqsNotificationHana` |
| Email-status Lambda | `OmsEmlStateUpdateDev` | `OmsEmlStateUpdateTest` | `OmsEmlStateUpdateHana` |

The snapshot verified the load balancer’s ingress targets and the PVC-to-EFS mappings. It recorded API Gateway integrations from their configuration. End-to-end availability was outside the scope of the snapshot.

## M/TEXT implementation workspace

**Example workspace root** `C:\Workspaces\Innogy\MText`

Replace the example path with the actual location of your Innogy M/TEXT checkout. Select the local checkout and the server stage independently.

The workspace groups projects under folders such as `crm/` and `framework/`. A project's `.project` descriptor identifies its M/TEXT project name. For example, the Calc template's M/TEXT resource path is `CRM_Calc/sablony/Calc.template`.

### DEV and TEST repositories

The endpoint inventory records these AWS CodeCommit repositories in `eu-west-1`. Branches and production repository mappings are unspecified.

- `attachments` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/attachments>
- `CRM` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/CRM>
- `Framework` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/Framework>
- `ISU_BI` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/ISU_BI>
- `ISU_CS` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/ISU_CS>
- `mtext` — <https://git-codecommit.eu-west-1.amazonaws.com/v1/repos/mtext>
