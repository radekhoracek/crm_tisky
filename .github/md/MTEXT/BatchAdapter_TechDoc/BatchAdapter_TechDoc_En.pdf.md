Serie M/ 6.26

Technical Documentation

M/TEXT Batch Adapter

This manual was released at 27.04.2026

Tip: Take a look at the PDF file "Serie M/ Glossary" to find out more about terms used in the
Serie M/.

Feedback: This manual has been investigated and assembled with the utmost care. If, however,
you should come across any errors, unaccouracies or incompletenesses, we would like you to
inform us (<documentation@kwsoft.de>).

Note: The underlying databases for Serie M/ products should only be changed using official
Serie M/ products. By altering these directly we cannot guarantee that Serie M/ products will
continue to operate correctly. We reserve the right to change the database structure at any time
and without prior notice.

Example

Please note

Background

Note

Data privacy

The symbols used in the manual:

System dependent

Prerequisite

Warning

Cross reference

Example video

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1.  Batch  Adapter ........................................................................................................................ 1
1.1. Essential Artifacts Overview ........................................................................................ 2
1.2.  Model ......................................................................................................................... 2
1.3.  REST  API ..................................................................................................................... 4
1.3.1.  Security ............................................................................................................ 5
1.3.2. Data Input Options .......................................................................................... 5
1.4.  Metrics ........................................................................................................................ 6
1.5. For Kafka Batch Adapter ............................................................................................. 7
1.5.1.  Setup ............................................................................................................... 9
1.5.2.  Logging .......................................................................................................... 11
1.5.3. Notification Topic ........................................................................................... 11
1.5.4. Troubleshooting ............................................................................................. 12
1.5.5. Complex test cases ........................................................................................ 13
1.5.6.  Performance .................................................................................................. 14
1.5.7. Embedded Connect ........................................................................................ 14
1.5.8. Installation using Helm Charts ....................................................................... 15
1.6. For Tepine Batch Adapter ......................................................................................... 18
1.6.1.  Setup .............................................................................................................. 18
1.6.2. Complex test cases ........................................................................................ 19
1.6.3. AWS S3 Bucket as a Data Input Option for Batch Adapter Tepine .................... 20

M/TEXT Batch Adapter 6.26

iii

1. Batch Adapter

The M/TEXT Batch Adapter is a server-side module with Web UI and REST interface that allows to
create documents by automatic or batch processing in a distributed and scalable architecture in
batch runs. Main application of M/TEXT Batch Adapter is to be used in a distributed, scaled and
high performance cloud scenario using Apache Kafka as messaging system in the backend.

The M/TEXT Batch Adapter is optimized to use Apache Kafka as a highly scalable and
transactional/persistent dispatching backend, but can also be used in an in-memory variant
without an additional dispatching backend. The M/TEXT Batch Adapter offers extensive
configuration options.

This document is a technical manual containing detailed information on installation,
configuration, setup under Kafka, and logging of the M/TEXT Batch Adapter. Detailed
concepts relating to the M/TEXT Batch Adapter can be found in the manual 'Serie M/
Tools'.

The M/TEXT Batch Adapter consists of a web service API that provides a batch processing
function for M/TEXT and a simple WEB GUI for control. There are currently two implementations
of the backend:

• Batch Adapter for Apache Kafka - The batch functionality of Apache Kafka is provided here

• Batch Adapter for Tepine - This is a simple implementation with in-memory processing without

further dependencies

Figure 1.1.

M/TEXT Batch Adapter 6.26

1

Batch Adapter

1.1 Essential Artifacts Overview

BatchAdapter / BatchAdapterForKafkaJersey

BatchAdapter / BatchAdapterForTepineJersey

BatchAdapter / BatchAdapterForKafkaQuarkus

BatchAdapter / BatchAdapterForTepineQuarkus

BatchAdapter / CustomPreprocessorExample

BatchAdapterRestClient

BatchAdapterRestClientCLI

BatchAdapterIntegrationTest

BatchAdapterUI

BatchAdapterOpenAPI

Docker

docker-wildfly-ba-for-kafka

docker-wildfly-ba-for-tepine

docker-quarkus-ba-for-kafka

docker-quarkus-ba-for-tepine

1.2 Model

Batch Adapter for Kafka Batch
Processor [war]

Batch Adapter for Tepine Batch
Processor [war]

Batch Adapter for Kafka Batch
Processor [Quarkus]

Batch Adapter for Tepine Batch
Processor [Quarkus].

Example implementation of
Custom Preprocessing API

Java REST client API

Java command line tool

REST API tests that works with all
docker environments (see below)

Web interface for Batch Adapter
administration, developed in
Angular [static assets | war]

Open API definition & Swagger UI
[war]

Example of WildFly BA deployment
& test environment

Example of WildFly BA deployment
& test environment

Example of Quarkus BA
deployment & test environment

Example of Quarkus BA
deployment & test environment

• Document (MXCS_BATCH_DOCUMENT) – Tracked document with an id (random UUID), job

id, name (based on the input file), status (QUEUED, COMPLETED, FAILED), datasource, print
configuration, error message, etc.

• Job (MXCS_BATCH_JOB)

• When a new Job is created, it can be associated with an existing Queue and Config, allowing
multiple Jobs to share the same Queue and Config. This can be useful in situations where
multiple batch processing jobs require the same configuration settings or share the same
processing queue.

• By reusing the Queue and Config entities, the Batch Adapter service can reduce the

overhead of creating new Queues and Configs for each new Job and improve the efficiency
of the batch processing system.

M/TEXT Batch Adapter 6.26

2

Batch Adapter

• The Job entity further contains document counters for each state. These counters keep

track of the number of documents in each state, allowing to monitor progress of the batch
processing job.

• Task (MXCS_BATCH_TASK)

• It is created automatically by BatchAdapter server for every `POST /api/jobs/{job-id}/

process` call and the Task ID is returned in a response.

• Like the Job entity, the Task entity further contains document counters for each state. These
counters keep track of the number of documents in each state, allowing to monitor progress
of the batch.

• Additionally, it also contains state of the enqueue process.

• Queue (MXCS_BATCH_QUEUE) – Queue is an entity that represents a queue of documents to be

processed by Batch Adapter.

• When a new document is added to the queue, it is assigned a status of QUEUED, and the

document counter in the corresponding Job entity is incremented. Then the batch processor
picks up a document from the queue for processing. Once the processing is complete,
the status is changed to either COMPLETED or FAILED, depending on the outcome of the
processing.

• Kafka: queue is mapped to Kafka topic and Kafka Connector, 1:1:1 (if not manually set

otherwise).

• Tepine : queue is mapped to java.util.concurrent.ThreadPoolExecutor, 1:1.

• The DB entity itself only stores a configuration (depending on the batch processor used). See

Section 1.5, “For Kafka Batch Adapter” and Section 1.6, “For Tepine Batch Adapter”.

• Config (MXCS_BATCH_CONFIG) – Contains a document print configuration and optionally a

splitting configuration .

• Document print configuration

• In .properties file format.

• Properties:

• template-name

• document-name – overrides default document name (which comes from the input

filename)

• mtext.folder.path: It would prefix the default document name; overridden by

document-name

• mtext.print.enabled: If true the /template/{template-name}/print will be

selected, /template/{template-name}/create otherwise, default: true

• batch-adapter_store-datasources – ALL/NONE/FAILED_ONLY, default: ALL

• Query parameters M/TEXT IntegrationAdapter REST API, endpoint: /template/

{template-name}/print, see docs

• Available placeholders:

• ${DOCUMENT_ID} – document id

M/TEXT Batch Adapter 6.26

3

Batch Adapter

• ${DOCUMENT_NAME} – input name in the raw format (legacy)

• ${INPUT} – input file, including the path if available

• ${INPUT_FILE} – input file that was actually parsed, including the path if available (for

files inside a zip, this means the in-zip path)

• ${INPUT_FILE_INDEX} – splitting index (within the input file) or empty string; a default

value can be specified: ${INPUT_FILE_INDEX:000000}

• ${TASK_ID} – task id

• ${JOB_ID} – job id

• ${$<datasource>.<x>.<y>.<z>} - a value from the data source

• Use cases/examples:

• Template name can be extracted from datasource: template-name=

${$DATA.document.template}

• Set metadata: mtext.documentMetaDataParameter.BA_ID=${DOCUMENT_ID}

Figure 1.2. Entity relationship model

1.3 REST API

• Swagger API definition: For details, see JavaDoc in the assembled directory \target\bin\API

\mtextBatchAdapterRest\doc or on  kwconnect

• REST API Client: BatchAdapterRestClient project

• Used by: BatchAdapterRestClientCLI project

M/TEXT Batch Adapter 6.26

4

Batch Adapter

• Used by: BatchAdapterIntegrationTest project

• Java CLI Client: BatchAdapterRestClientCLI project

• Example TypeScript/Angular client can be found in BatchAdapterUI project

1.3.1 Security

Batch Adapter server does not handle authentication itself, but it is possible to use the
capabilities of the application server (Wildfly/Quarkus) to restrict access to the API. Batch Adapter
CLI and Batch Adapter Integration Tests have support for working with the API secured by BASIC
or OIDC authentication.

Examples (auth is disabled by default, see READMEs to enable it):

• docker-wildfly-ba-for-kafka – example of WildFly with Keycloak auth

• docker-wildfly-ba-for-tepine – example of WildFly with Keycloak auth

• docker-quarkus-ba-for-kafka – example of Quarkus with BASIC auth

• docker-quarkus-ba-for-tepine – example of Quarkus with BASIC auth

1.3.2 Data Input Options

• HTTP Multipart/Form-Data (/api/jobs/{job-id}/process)

• Filesystem (/api/jobs/{job-id}/process-from-fs)

• To enable filesystem input option, there are two configuration

entries in batch-adapter.properties; by default they
are exposed as BatchAdapterFilesystemInputDir and
BatchAdapterFilesystemInputEnqueuedDir.

• AWS S3 Bucket (/api/jobs/{job-id}/process-from-s3)

• To enable AWS S3 input option, environment variables introduced by the AWS SDK need to

be set: AWS_ACCESS_KEY_ID,  AWS_SECRET_ACCESS_KEY,  AWS_REGION (opt).

• Furthermore, there are some configuration entries in batch-adapter.properties; by
default, they are exposed as BatchAdapterAwsBucket and BatchAdapterAwsRegion
(opt.).

• For an example configuration see Section 1.6.3, “AWS S3 Bucket as a Data Input Option for

Batch Adapter Tepine”.

Supported File Types:

• XML - with or without splitting

• CSV

• ZIP – with XML or CSV files inside

M/TEXT Batch Adapter 6.26

5

Batch Adapter

Batch Adapter provides a Custom Preprocessing API that was introduced to handle situations
where input transformation to a supported data source format (CSV, XML) is needed.
See BatchAdapterCustomPreprocessors exposed parameter. See BatchAdapter /
CustomPreprocessorExample.

1.3.2.1 Handling High Data Volumes

These are some tips for installations with high data volumes:

• Batch Adapter is designed for batches – enqueueing documents one by one is not efficient.

This applies especially for the Kafka version. There are many ways to avoid calling /api/jobs/
{job-id}/process for each individual document – for example, using CSV, a large XML with
splitting, packaging documents into a ZIP, or process-from-fs.

• Use the Kafka version. During the enqueue process, input data is streamed to Kafka, and at the
end, a commit confirms them, preventing memory overflow. Tepine also supports processing
large inputs by leveraging the new queue properties transactionalEnqueueDisabled and
queueSize.

• Use /api/jobs/{job-id}/process-from-fs or /api/jobs/{job-id}/process-from-

s3 instead of sending data in large HTTP requests, as there are often some limitations.

• Consider different data source storing strategies. This can be configured via the document
config property batch-adapter_store-datasources, which accepts ALL, NONE, or
FAILED_ONLY. The default is ALL.

• Regularly clean up the database. You can use the REST API to delete old jobs or tasks.

• Set Kafka log retention (delete policy) appropriately.

• If you have extra large batches so that the duration of /process or /process-from-* may

approach or exceed one minute, you will need to increase Kafka's transaction.timeout.ms;
See batch-adapter.properties

• If you have large datasources, you should check https://www.confluent.io/learn/kafka-

message-size-limit; Then see batch-adapter.properties

1.4 Metrics

Micrometer / OpenTelemetry

batchadapter.document.queued.count [job_id, task_id]
      - Count of documents with status QUEUED.
batchadapter.document.queued.datasources.bytes.count [job_id, task_id]
      - Count of bytes of all enqueued documents (datasources).
batchadapter.document.completed.count [job_id, task_id]
      - Count of documents with status COMPLETED.
batchadapter.document.completed.processing.time [job_id, task_id]
      - Time it took to create/print a document.
batchadapter.document.failed.count [job_id, task_id]
      - Count of documents with status FAILED.
batchadapter.task.created.count [job_id]
      - Count of tasks created.

The task_id tag is optional and disabled by default
(de.kwsoft.mtext.batch.adapter.metrics.task_id.enabled). The reason for this is that it can have a

M/TEXT Batch Adapter 6.26

6

Batch Adapter

significant impact when there are a large number of tasks - for example, in the case of short,
frequent batches or high data traffic - since a time series is created for each combination, which
can make the overall view less clear.

BatchAdapter for Apache Kafka

• The Kafka server can be monitored independently - for example, using kafka_exporter,

KMinion, Strimzi Prometheus Metrics Reporter etc.

BatchAdapter for Tepine

batchadapter.threadpool.pool_size.current
      - Current number of threads in all thread pools (active and idle).
batchadapter.threadpool.active_count.current
      - Current number of active threads in all thread pools.

1.5 For Kafka Batch Adapter

Kafka Batch Adapter stacking structure:

• BatchAdapterForKafka – Server with REST API, further containing:

• Batch Adapter Kafka Producer – Used to enqueue documents into Kafka;

• Batch Adapter Kafka Document Consumer – Used for writing enqueued and committed

documents into DB;

• Batch Adapter Kafka Status Consumer – Status processing (updating documents to status:

COMPLETED);

• Batch Adapter Kafka Dead Letter Queue (DLQ) Consumer – Failed document processing

(updating documents to status: FAILED);

• Kafka server – That contains all the queues (topics);

• Kafka connect server, further containing:

• Group of Batch Adapter Kafka Connectors (one per queue if not manually set otherwise);

• M/TEXT Integration Adapter

Kafka consumer == interface / Kafka concept; Batch Adapter Kafka Document
Consumer == implementation

M/TEXT Batch Adapter 6.26

7

Batch Adapter

Figure 1.3. HTTP communication view

The Queue entity is mapped to a Kafka topic and a Batch Adapter Kafka Connector (they are
associated by name).

When a new document is accepted by the Batch Adapter API (POST /api/jobs/{job-id}/
process) and preprocessed/split successfully, it is serialized into a message and sent (using
Batch Adapter Kafka Producer) to the Kafka topic associated with the Queue entity. After all
the documents within the API request are enqueued successfully, thr commit is made and new
messages in the topic can be processed. Also, Job's QUEUED documents counter is updated. The
whole load of documents can be either successfully enqueued or rejected due to an error. The
API call is blocked until everything is stored in Kafka and DB.

Simultaneously Batch Adapter Kafka Document Consumer and Batch Adapter Kafka Connector
poll the Kafka topic for new (committed) messages to be processed:

• The Batch Adapter Kafka Document Consumer: The message containing the document
is deserialized and indexed in the DB (MXCS_BATCH_DOCUMENT). This asynchronous way of
storing documents has a side effect: API calls like GET /api/documents/{document-id}
could temporarily return 404 – not strong consistency but eventual consistency!

• The Batch Adapter Kafka Connector: The message containing the document is deserialized
and the document is send to M/TEXT Integration Adapter, then the result is serialized back
into a message and sent to another Kafka topic – Status topic. Failed documents and broken
messages are send to the Dead letter queue (DLQ). The DLQ is a standard way how to handle
exceptions in Kafka.

The Status topic is monitored by Batch Adapter Kafka Status Consumer. The Dead letter
queue is monitored by Batch Adapter Kafka DLQ Consumer. They retrieve results from the
topics and depending on the outcome of the processing, document statuses and counters on
corresponding Job entities are updated.

Batch Adapter Connectors and consumers are fail-proof – they will be automatically (by default)
restarted on any failure and messages will be processed again.

Document status meaning:

• QUEUED – accepted by Kafka

• COMPLETED – print successful

M/TEXT Batch Adapter 6.26

8

Batch Adapter

• FAILED – print failed

1.5.1 Setup

Install Kafka server

Example configuration: See Docker examples

Install Kafka Connect server

• Place the BatchProcessorKafkaConnector .jar file in the correct

location, so it can be loaded by Kafka Connect server.

Database configuration

Environment variables: (the highest priority)

• Example configuration: See Docker examples

• BATCH_ADAPTER_DATA_SOURCE

• BATCH_ADAPTER_DB_SCHEMA

• BATCH_ADAPTER_DB_TYPE

For JEE deployment: It can be also set in the BatchAdapter|Database
section in server.ini:

[BatchAdapter|Database]
DataSource=DataSource|MTEXT

[DataSource|MTEXT]
ContainerDSName=java:/MTEXTDS
Database=postgresql
DBSchema=mtext

for Quarkus deployment: It can be also set in the Quarkus
configuration:

• Data source: datasource.seriem.containerdsname

> quarkus.datasource.seriem.jdbc.url >
quarkus.datasource.jdbc.url

• Schema: datasource.seriem.dbschema >
datasource.dbschema > "mtext" (default)

• DB type: datasource.seriem.database >
quarkus.datasource.seriem.db-kind >
datasource.database > quarkus.datasource.db-kind

Batch Adapter configuration:

Exposed properties:

• BatchAdapterKafkaBootstrapServers

Comma-separated list of host and port pairs that are the addresses
of the Kafka brokers in a "bootstrap" Kafka cluster that a Kafka client
connects to initially to bootstrap itself. It will be accessed from the
context of Batch Adapter server.

• BatchAdapterKafkaConnectServerUrl

URL of Kafka Connect server. It will be accessed from the context of
Batch Adapter server.

• BatchAdapterKafkaConnectBootstrapServers

Kafka bootstrap servers. It will be accessed from the
context of Kafka Connector (the only difference from
BatchAdapterKafkaBootstrapServers above).

• BatchAdapterMTextUrl

M/TEXT Batch Adapter 6.26

9

Batch Adapter

URL to M/TEXT Integration server. It will be accessed from the
context of Kafka Connector.

• BatchAdapterMTextUser

M/TEXT user.

• BatchAdapterMTextPasswordEncrypted

M/TEXT encrypted password.

• BatchAdapterCustomPreprocessors

Optional list of custom preprocessor class names separated by
comma.

• BatchAdapterFilesystemInputDir

To enable filesystem input option.

• BatchAdapterFilesystemInputEnqueuedDir

To enable MOVE operation after filesystem input.

These can be set as environment properties (the highest priority) or
in server.ini configuration (BatchAdapter section) or in Quarkus
configuration file.

Advanced options (optional):

There are many things to configure in Batch Adapter and in complex
scenarios the exposed properties (above) may not be enough. But
there is a way to override the default base configuration and/or expose
what is needed.

• Path to config .properties file. Default config with an explanation
can be downloaded through the link in the footer of the Batch
Adapter UI or: BatchAdapter/BatchAdapterForKafka/src/main/
resources/batch-adapter.properties

• How to set:

• Environment property (the highest priority):

BATCH_ADAPTER_CONFIG

• server.ini configuration (BatchAdapter section): ConfigPath

• Quarkus property:

de.kwsoft.mtext.batch.adapter.config.file

• How often the config should be loaded from the file (Default =

Long.MAX_VALUE)

• How to set:

• Environment property (the highest priority):
BATCH_ADAPTER_CONFIG_CACHE_TTL_MS

• server.ini configuration (BatchAdapter section): ConfigTTL.ms

• Quarkus property:

de.kwsoft.mtext.batch.adapter.config.cache.ttl.ms

• Most of the Batch Adapter properties could be modified without a

server restart.

• (!) The configuration change does not affect Kafka consumers

M/TEXT Batch Adapter 6.26

10

Batch Adapter

• To reload configuration, running Kafka consumers could be

restarted using Batch Adapter REST API.

• (!) The configuration change does not affect already created

connectors on the Kafka Connect server.

Create a queue, a config and a job
– using REST API or Batch Adapter
UI

• Queue

• Connector and topic are both created automatically if

de.kwsoft.mtext.batch.processor.kafka.connect.managed
is set to true.

• It could be further configured. Example config:

# Kafka Topic configuration
topic.partitions=1
topic.replication.factor=1

# Optional Kafka Topic properties (see Kafka docs)
# - prefixed by "topic.properties.":
topic.properties.compression.type=gzip
# Optional Kafka Connector properties (see Kafka docs)
# - prefixed by "connector.properties.":
connector.properties.tasks.max=1

• Default config is equivalent to:

topic.partitions=1
topic.replication.factor=1

• Config – See Section 1.2, “Model”.

• Job – Just link up the created queue and the config.

1.5.2 Logging

Unlike other M/TEXT projects, Batch Adapter is using SLF4J for logging. This is due to historical
reasons (Batch Adapter was a standalone service) but also because Kafka libraries and Kafka
Connect use it internally anyway.

Tip: Set de.kwsoft.mtext.batch to DEBUG and org.apache.kafka to WARN.

In case of Quarkus deployment, logging could be configured in the https://quarkus.io/guides/
logging#loggingConfigurationReference.

In case of a WAR deployment, a SLF4J proxy implementation is included and logs will end up in
the KW Logging system. But the application server may have its own implementation of SLF4J
and a way to configure logging. In this case, you may need to take some actions or simply accept
the application server's logging configuration method.

1.5.3 Notification Topic

Set Notification Topic name to enable Batch Adapter Kafka notifications. It provides a more
suitable and efficient alternative to the REST API & active waiting. A message will be generated on
a task status change – ENQUEUE_RUNNING, ENQUEUE_FAILED, QUEUED, FAILED, COMPLETED. In
the future, there could be more types of notifications.

M/TEXT Batch Adapter 6.26

11

Batch Adapter

Batch Adapter server config (Advanced options / batch-adapter.properties) example:

de.kwsoft.mtext.batch.processor.kafka.producer.notification.topic.name=ba-notifications

# Kafka properties - prefixed with \
de.kwsoft.mtext.batch.processor.kafka.producer.notification.property
#     https://docs.confluent.io/platform/current/installation/configuration/producer-
configs.html
de.kwsoft.mtext.batch.processor.kafka.producer.notification.property.compression.type=gzip

Example messages:

./kafka-console-consumer --bootstrap-server localhost:9092 --topic ba-notifications
{"notificationType":"TASK_STATUS_CHANGE","data":{"taskId":1111,"status":"ENQUEUE_RUNNING"}}
{"notificationType":"TASK_STATUS_CHANGE","data":{"taskId":1111,"status":"QUEUED"}}
{"notificationType":"TASK_STATUS_CHANGE","data":{"taskId":1111,"status":"FAILED"}}

1.5.4 Troubleshooting

General warning: Batch Adapter property change will affect newly created Kafka
Connectors, but it will not affect those already created. Make sure that connector
is recreated every time a related property like BatchAdapterMTextUrl or
BatchAdapterKafkaConnectBootstrapServers is changed.

1) When documents are not processed and remain in the QUEUED status...

• Open Batch Adapter UI and check the queue status.

• Browse Kafka Connect server and Batch Adapter server logs for more details.

Common problems:

• Kafka Connect server or M/TEXT Integration Adapter is not reachable...

• Make sure that host is set correctly when assigning URL properties.

• For example when running Kafka and Kafka Connect inside Docker with standard (host

machine) M/TEXT server installation, host.docker.internal instead of localhost may
be used to address M/TEXT Integration Adapter from context of Kafka Connect.

• Kafka Connector cannot be initialized because its implementation

BatchProcessorKafkaConnector .jar file is not configured on the Kafka Connect server.

• Related Kafka Connector cannot be found (was deleted, etc.) – use edit button and submit the

dialog to re-create it.

• Kafka Connect server is not configured properly. There may be a problem with message

parsing etc.

• The related Document database entry was not found – delete the task/job and all such

documents will be dropped.

2) Job statistics in negative values

• This should not happen. Only due to unexpected memory/power failure or manually deleted

document.

• Job statistics could be changed (corrected) manually through the UI or the API.

M/TEXT Batch Adapter 6.26

12

Batch Adapter

1.5.5 Complex test cases

How various challenges were solved and also a baseline for testers.

1.5.5.1 Related to document enqueuing (Kafka producer)

• Error while enqueuing documents (error while splitting, connection problem, etc.)

• /api/jobs/{job-id}/process is transactional (use Kafka transactions while working with

Kafka producer)

• The whole load of documents can be either successfully enqueued or rejected due to an

error

• The API call is blocked until everything is stored in Kafka & DB (if not se otherwise using

`async` query parameter).

1.5.5.2 Related to document processing (Kafka connector)

• Deleted/corrupted Kafka Connector could be re-created using PUT /queues/{queue-id}

• Kafka Topic properties cannot be modified using PUT /queues/{queue-id}

• Document processing result can be saved into a file as an alternative to the DLQ (if not

available)

• To test this unset

de.kwsoft.mtext.batch.processor.kafka.connector.property.errors.
deadletterqueue.topic.name, and send a document that will fail (without correct path
to a template etc.).

1.5.5.3 Related to document status processing (Kafka
consumers)

• A consumer fails to write documents / message status into DB

• Possible reasons: configuration, DB down

• Messages won't be lost, they would remain in Kafka

• Resolution: messages will be (re)fetched and processed after consumer restart (restart is

automatic by default)

• Attempt to write COMPLETE/FAILED status before document is stored in DB

• This is exceptional but could happen naturally because of the nature of distributed system

• Exception will be thrown and messages will be processed later – after consumer restart

(restart is automatic by default)

• A consumer can't see Kafka server (Kafka server started after BatchAdapter server)

M/TEXT Batch Adapter 6.26

13

Batch Adapter

• Messages just won't be processed and remain in Kafka

• Resolution: messages will be fetched and processed after consumer restart (restart is

automatic by default)

• Corrupted consumer configuration

• Consumer won't start, messages would remain in Kafka

• Resolution: configuration needs to be fixed and followed by consumer restart (restart is

automatic by default)

1.5.5.4 Related to deleting

• DELETE /configs/{configId} while the config is used by a job

• Returns status: 400

• DELETE /queues/{queueId} while the queue is used by a job

• Returns status: 400

• DELETE /jobs/{jobId} with QUEUED documents

• Returns status: 400

• Note that this may be modified by adding ?force=true

1.5.6 Performance

• Batch Adapter is designed for large batches of documents - posting documents one by one is

not efficient - use Integration Adapter API directly instead

• Kafka producers/consumers/connectors properties need to be set precisely if the usage
deviates from the standard. For example, if there are a very large number of very small
documents or, conversely, if the documents are very large.

1.5.7 Embedded Connect

While the solution with Kafka Connect Server is robust, it has proven to be problematic for
several reasons:

• Requires setting up and managing an additional server.

• Kafka Connect requires specific configurations.

• Deployment involves managing the custom JAR within Kafka Connect.

• Updates are error-prone; forgetting to update either the JAR or configuration can lead to

issues.

• Kafka Connect is cumbersome to work with.

M/TEXT Batch Adapter 6.26

14

Batch Adapter

Embedded Connect is a lightweight replacement for the Kafka Connect server. It can be
considered in cases of low data volumes where load distribution is not necessary. For a single
queue, one Kafka Consumer with connector functionality is created and managed within the
Batch Adapter server.

Figure 1.4. HTTP communication view

You can enable it easily by not specifying BatchAdapterKafkaConnectServerUrl and
BatchAdapterKafkaConnectBootstrapServers. However, make sure you are not using an
outdated batch-adapter.properties file.

When switching an existing instance, it is best to delete all queues. Otherwise, caution is
required. The main risk is the duplication of all documents due to the auto.offset.reset =
earliest consumer setting. Furthermore, if there are queued documents, the group.id must
be handled.

• Kafka Connect Server >> Embedded Connect... is usually not problematic.

• Embedded Connect >> Kafka Connect Server... may be problematic because

auto.offset.reset = earliest

is the default setting for consumers on Kafka Connect Server.

Embedded connectors are single thread. So there is no connector.properties.tasks.max

1.5.8 Installation using Helm Charts

The Batch Adapter can be installed using the Helm chart provided by kwsoft®. Make sure to use a
Docker image tagged with -mtext-batch-adapter-kafka.

M/TEXT Batch Adapter 6.26

15

Batch Adapter

An example deployment is provided in values-batch-adapter.yaml. This example is
prepared for Apache Kafka 4.1.0 deployed using the Strimzi Operator 0.51.0 and may not be
compatible with other versions.

Before installing the Batch Adapter, replace all placeholders marked with <> in the values file.

After updating the configuration, deploy the Batch Adapter using:

helm install batch-adapter seriem-quarkus -n quarkus -f values-batch-adapter.yaml

The example also contains a Kafka Sink Connector configuration provided as an extra manifest,
which can be deployed as a separate resource. This connector includes a build process that
downloads the connector JAR from the Batch Adapter endpoint (batch-adpater.domain/batch-
adapter/api/ba-connector.jar), builds a Kafka Connect image with the connector, and pushes the
resulting image to a container registry.

It is also possible to use a Kafka Connect deployment provided by Apache Kafka or Bitnami
instead of the Strimzi-based example.

In such cases, you can reuse the Batch Adapter connector JAR and:

• manually build your own Kafka Connect image, or

• mount the JAR into an existing Kafka Connect deployment.

Make sure the connector JAR is available to the Kafka Connect runtime and properly referenced
in the plugin path.

The example includes several Kafka security options:

PLAINTEXT

Default unsecured communication:

• security.protocol=PLAINTEXT

• Kafka bootstrap server typically uses port

9092

TLS / SSL

Encrypted communication using trusted cluster certificates:

• security.protocol=SSL

• Kafka bootstrap server typically uses port

9093

• Requires mounting the Kafka cluster CA certificate

• Requires:

• ssl.truststore.type=PEM

• ssl.truststore.location=/etc/kafka/ca/ca.crt

• ssl.endpoint.identification.algorithm=HTTPS

TLS + SCRAM

Encrypted communication with username/password authentication:

• security.protocol=SASL_SSL

M/TEXT Batch Adapter 6.26

16

Batch Adapter

• sasl.mechanism=SCRAM-SHA-512

• Requires mounting the Kafka cluster CA certificate

• Requires SCRAM credentials in:

• sasl.jaas.config=org.apache.kafka.common.security.scram.ScramLoginModule

required username="<REPLACE_USER>" password="<REPLACE_PASSWORD>";

For KafkaConnect, SCRAM authentication is configured as:

• authentication.type: scram-sha-512

• username: <user>

• passwordSecret

referencing the Kubernetes secret with the password

TLS + OAuth (Keycloak)

Encrypted communication with OAuth bearer token authentication:

• security.protocol=SASL_SSL

• sasl.mechanism=OAUTHBEARER

• Requires mounting both the Kafka cluster CA certificate and the Keycloak CA certificate

• Requires:

• sasl.login.callback.handler.class=io.strimzi.kafka.oauth.client.

JaasClientOauthLoginCallbackHandler

• sasl.jaas.config=org.apache.kafka.common.security.oauthbearer.

OAuthBearerLoginModule required oauth.client.id="<REPLACE_CLIENT_ID>"
oauth.client.secret="<REPLACE_SECRET>"
oauth.token.endpoint.uri="<REPLACE_TOKEN_URI>"
oauth.ssl.truststore.location="/etc/keycloak/ca/ca.crt"
oauth.ssl.truststore.type="PEM";

For KafkaConnect, OAuth authentication is configured as a custom SASL authentication with:

• sasl.mechanism: OAUTHBEARER

• sasl.login.callback.handler.class:

io.strimzi.kafka.oauth.client.JaasClientOauthLoginCallbackHandler

• sasl.jaas.config

containing the OAuth client ID, client secret, and token endpoint URI

When TLS is enabled, additional volumes and volume mounts must be configured for the Kafka
CA certificate. When OAuth is enabled, an additional Keycloak CA certificate volume and mount
must also be configured.

extraVolumes:
  - name: kafka-cluster-ca
    secret:
      secretName: kafka-cluster-ca-cert
  - name: keycloak-ca
    secret:
      secretName: keycloak-ca-cert

M/TEXT Batch Adapter 6.26

17

Batch Adapter

extraVolumeMounts:
  - name: kafka-cluster-ca
    mountPath: /etc/kafka/ca
    readOnly: true
  - name: keycloak-ca
    mountPath: /etc/keycloak/ca
    readOnly: true

1.6 For Tepine Batch Adapter

Tepine is minimalistic Thread Pool In-memory Batch Adapter. Compared to the Batch Adapter
for Kafka, it is lightweight and easy to configure and to set up. It may be viewed as a starting
batch processing solution. It does not store all documents in MXCS_BATCH_DOCUMENT table,
only the failed ones.

Tepine also supports processing large inputs by leveraging the new queue properties
transactionalEnqueueDisabled and queueSize

1.6.1 Setup

Database configuration

See Section 1.5, “For Kafka Batch Adapter”

Batch Adapter configuration

See Section 1.5, “For Kafka Batch Adapter”

Exposed properties:

• BatchAdapterMTextUrl

URL to M/TEXT Integration server.

• BatchAdapterMTextUser

M/TEXT user.

• BatchAdapterMTextPasswordEncrypted

M/TEXT encrypted password.

• BatchAdapterCustomPreprocessors

Optional list of custom preprocessor class names separated by
comma.

• BatchAdapterDocumentCache

Document cache size. Default: 100000.

• BatchAdapterFilesystemInputDir

To enable filesystem input option.

Create a queue, a config and a job
– using REST API or Batch Adapter
UI

• BatchAdapterFilesystemInputEnqueuedDir

To enable MOVE operation after filesystem input.

• Queue

• For every queue an

java.util.concurrent.ThreadPoolExecutor instance is
created.

M/TEXT Batch Adapter 6.26

18

Batch Adapter

• It could be further configured. Example config:

# this is default config

# thread pool config
corePoolSize=1
maximumPoolSize=1
keepAliveTime=30000
keepAliveTime.unit=MILLISECONDS

# other properties
transactionalEnqueueDisabled=false
queueSize=2147483647

• For more information read the ThreadPoolExecutor javadoc.

• Config – see Section 1.2, “Model”

• Job – just link up the created queue and the config

1.6.1.1 Logging

See Section 1.5, “For Kafka Batch Adapter”

[Logging|Logger|de|kwsoft|mtext|batch|adapter]
Level=DEBUG
Appender=consoleAppender

1.6.2 Complex test cases

How various challenges were solved and also a baseline for testers.

1.6.2.1 Related to document enqueuing

• Error while enqueuing documents (error while splitting, etc.)

• /api/jobs/{job-id}/process is transactional

• The whole load of documents can be either successfully enqueued or rejected due to an

error

• The API call is blocked until everything is enqueued

1.6.2.2 Related to deleting

• DELETE /configs/{configId} while the config is used by a job

• Returns status: 400

• DELETE /queues/{queueId} while the queue is used by a job

• Returns status: 400

M/TEXT Batch Adapter 6.26

19

Batch Adapter

• DELETE /jobs/{jobId} with QUEUED documents

• Returns status: 400

• Note that this may be modified by adding ?force=true

1.6.3 AWS S3 Bucket as a Data Input Option for
Batch Adapter Tepine

To use AWS S3 Bucket as a data input option for Batch Adapter Tepine (/api/jobs/{job-id}/process-
from-s3), the environment variables for the container running the Batch Adapter introduced
by the AWS SDK need to be set: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_REGION
(optional).

If you use Kubernetes it is ideal to set the access as follows using a secret:

        - name: AWS_ACCESS_KEY_ID
        valueFrom:
        secretKeyRef:
        name: aws-s3-secret
        key: AWS_ACCESS_KEY_ID
        - name: AWS_SECRET_ACCESS_KEY
        valueFrom:
        secretKeyRef:
        name: aws-s3-secret
        key: AWS_SECRET_ACCESS_KEY
        ---
        apiVersion: v1
        kind: Secret
        metadata:
        name: aws-s3-secret
        namespace: dev
        type: Opaque
        data:
        AWS_ACCESS_KEY_ID: -
        AWS_SECRET_ACCESS_KEY: -

Furthermore, there are two configuration entries in batch-adapter.properties:

• Bucket name, for example:

de.example.mtext.batch.adapter.aws.bucket=batch-data-exchange

• Bucket region, for example:

de.example.mtext.batch.adapter.aws.region=eu-west-1

M/TEXT Batch Adapter 6.26

20

