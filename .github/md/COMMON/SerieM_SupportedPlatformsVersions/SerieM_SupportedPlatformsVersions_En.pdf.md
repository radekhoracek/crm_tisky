Serie M/ 6.26
Reference
Supported Platforms and
Versions
This manual was released at 15.04.2026

Tip: Take a look at the PDF file "Serie M/ Glossary" to find out more about terms used in the
Serie M/.
Feedback: This manual has been investigated and assembled with the utmost care. If, however,
you should come across any errors, unaccouracies or incompletenesses, we would like you to
inform us (<documentation@kwsoft.de>).
Note: The underlying databases for Serie M/ products should only be changed using official
Serie M/ products. By altering these directly we cannot guarantee that Serie M/ products will
continue to operate correctly. We reserve the right to change the database structure at any time
and without prior notice.
The symbols used in the manual:
Example System dependent
Please note Prerequisite
Background Warning
Note Cross reference
Data privacy Example video
Copyright © 2026 kühn & weyh Software GmbH
Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents
1. Serie M/ Server ...................................................................................................................... 1
1.1. Platform ...................................................................................................................... 1
1.2. Operating system ........................................................................................................ 1
1.3. Container Platforms .................................................................................................... 1
1.4. Runtime Environment ................................................................................................. 2
1.4.1. Supported Jakarta EE application servers ......................................................... 2
1.4.2. Supported databases ....................................................................................... 2
1.4.3. Supported Java versions ................................................................................... 2
1.4.4. Operating Serie M/ in Container ....................................................................... 3
2. Serie M/ Clients ..................................................................................................................... 4
2.1. M/Workbench ............................................................................................................. 4
2.2. M/TEXT Editors ........................................................................................................... 4
2.3. M/TEXT Content Hub .................................................................................................. 5
2.4. M/OMS Cockpit and M/OMS DO Cockpit ..................................................................... 5
2.5. M/OMS Input X ........................................................................................................... 5
3. Additional required software ................................................................................................. 6
4. Important Note on the Use of Third Party Software .............................................................. 7
Supported Platforms and Versions 6.26 iii

1. Serie M/ Server
1.1 Platform
As a pure Java application, the Serie M/ can run on real server hardware as well as on virtual
platforms provided that the specified requirements regarding operating system, Java version and
Jakarta EE server or for the operation of Quarkus applications are met.
1.2 Operating system
Because it has been designed as a Java application, the Serie M/ server can be run on all
platforms for which a supported Jakarta EE application server exists.
All versions of operating systems are supported for which a Java version exist that is supported
by the Serie M/. Another prerequisite is that the operating system version must also be
supported by the manufacturer. For the Jakarta EE version of the Serie M/, the operating system
must also have an application server that is supported by the Serie M/.
The Serie M/ can be used on Windows, Linux, AIX, HP-UX, Solaris, and macOS systems, among
others.
1.3 Container Platforms
The server components of the Serie M/, especially in their Quarkus version, can also be operated
in containers. The following platforms are available:
• Kubernetes (On Premise)
• Azure Cloud
• AWS Cloud
Supported Platforms and Versions 6.26 1

Serie M/ Server
1.4 Runtime Environment
The Serie M/ server is a pure Java application and is run on a Jakarta EE application server. A Java
runtime environment is required on both the server and the client. A relational database is also
required on the server.
1.4.1 Supported Jakarta EE application servers
| Application server | Versions                                   |     |     |     |
| ------------------ | ------------------------------------------ | --- | --- | --- |
| JBoss              | JBoss 8.1 EAP                              |     |     |     |
| WildFly            | WildFly 35.0.0.Final, WildFly 39.0.0.Final |     |     |     |
1.4.2 Supported databases
| DBMS                 | Versions Jakarta EE server |     | Versions Quarkus |     |
| -------------------- | -------------------------- | --- | ---------------- | --- |
| Oracle               | 19c, 23ai                  |     | 23ai, 26ai       |     |
| IBM DB/2             | 12.1                       |     | 12.1             |     |
| Microsoft SQL Server | 2022                       |     | 2025             |     |
| PostgreSQL           | 17                         |     | 17, 18           |     |
The database systems may need to be set up for distributed (XA) transactions. The
installation of MS SQL Server must be adapted and configured for this purpose.
Further information on this can be found in the Serie M/ Installation guide
(SerieM_Installation_En.pdf).
1.4.3 Supported Java versions
| Java distribution |     | Jakarta EE Server | Quarkus | Client* |
| ----------------- | --- | ----------------- | ------- | ------- |
Java (Oracle, Eclipse Temurin, IBM 17 (deprecated)**, 21, 25 25
| Semeru)                  |     | 21                 |        |     |
| ------------------------ | --- | ------------------ | ------ | --- |
| Java (Microsoft OpenJDK) |     |                    |        | 25  |
| Java (RedHat OpenJDK)    |     | 17 (deprecated)**, | 21, 25 |     |
21
* M/Workbench requires a 64bit version of the Java runtime environment.
** End of Service in September 2026
Supported Platforms and Versions 6.26 2

Serie M/ Server
1.4.4 Operating Serie M/ in Container
Support for operation in Kubernetes container environments
Product Compatibility
M/TEXT / TONIC Yes
M/OMS Yes*
M/OMS DO Yes
*Certain conditions must be met to ensure that our products function properly. When
operating the Serie M/ server in Kubernetes container environments, please also
refer to the relevant information from the chapter "Stopping server nodes" in the
'Configuring and administering output applications M/OMS' manual.
Supported Platforms and Versions 6.26 3

2. Serie M/ Clients
Java clients are Java runtime environments (see table). Clients, specifically for Microsoft Windows,
run Windows 11, in 32 and 64 bit. Web clients run in all supported web browsers:
Supported Web browsers
| Webbrowser              | M/TEXT TONIC | M/TEXT TONIC Content | M/OMS Cockpit /  |
| ----------------------- | ------------ | -------------------- | ---------------- |
|                         |              | Hub                  | M/OMS DO Cockpit |
| Microsoft Edge (current | x            | x                    | x                |
version)*
| Mozilla Firefox ESR    | x   | x   | x   |
| ---------------------- | --- | --- | --- |
| Google Chrome (current | x   | x   | x   |
version)*
*The latest browser security patches are tested in our environments. Nevertheless, it is possible
that a new browser update may lead to incompatibilities with our products.
2.1 M/Workbench
M/Workbench runs under Microsoft Windows and requires an installed Java runtime
environment in 64 bit.
Supported Windows versions
| Operating system                |     | Supported versions |     |
| ------------------------------- | --- | ------------------ | --- |
| Microsoft Windows x86_64        |     | 11                 |     |
| Microsoft Windows Server x86_64 |     | 2022, 2025         |     |
*May be deprecated in the next version.
For M/Workbench it is sufficient to use the Java Runtime Environment (JRE).
M/Workbench is based on Eclipse 2025_09 (4.37). Administrating resources can thus take place
in any sourcecode management system for which an Eclipse Team Provider exists (e.g. Git,
Subversion, ...).
2.2 M/TEXT Editors
Supported Runtime Environments for M/TEXT Editors
| Editor Variants | Supported Runtime Environments |     |     |
| --------------- | ------------------------------ | --- | --- |
M/TEXT Java Editor The M/TEXT Java editor runs everywhere a Java Runtime Environment is
installed. (so where java swing applications are running)
M/TEXT Daemon Client The M/TEXT daemon client runs in Windows and requires an installed
Java runtime environment.
M/TEXT TONIC The M/TEXT TONIC client runs in the supported web browsers and does
not require an installed Java runtime environment
Supported Platforms and Versions 6.26 4

Serie M/ Clients
2.3 M/TEXT Content Hub
The M/TEXT Content Hub content management system runs on any application server that is
also supported by M/TEXT.
2.4 M/OMS Cockpit and M/OMS DO Cockpit
The M/OMS Cockpit and M/OMS DO Cockpit run in the supported web browsers and do not
require an installed Java runtime environment. JavaScript execution has to be switched on in the
browser.
2.5 M/OMS Input X
As a pure Java application, M/OMS Input X runs wherever a runnable Java runtime environment is
installed. (See also Section 1.4, “Runtime Environment”)
Supported Platforms and Versions 6.26 5

3. Additional required software
Additional software products are required to operate the Serie M/ products. These include, for
example, a source code management system, also known as a version management system, or
a message broker. This chapter describes the requirements for these software systems for the
operation of the Serie M/.
The following requirements apply to the version management system:
1. There must be a plugin for the version of the Eclipse development environment on which
the M/Workbench product of the Serie M/ is based.
2. There should be a plugin for Apache Ant for this version management system. Alternatively,
it may also be sufficient in individual cases if a command line client is available for the
operating system on which the M/TEXT server is operated.
It is strongly recommended to use the open source tool Git or a compatible product as the
version management system.
In some scenarios, the use of an external message broker is recommended for the operation of
Serie M/ products, via which the JMS communication between the individual components of the
Serie M/ is realized. For the Quarkus version of the Serie M/ in particular, such a message broker
is essential if modules running on different server instances (nodes) or in different Java VMs are
to communicate with each other. However, the use of an external message broker can also be
advantageous for the use of a cluster of the Jakarta EE version in container environments. The
following requirements apply to the message broker used:
1. The message broker used must support at least version 1.0 of the AMQP protocol.
2. For use in the Jakarta EE environment, the message broker must be able to be integrated
into the application server used.
There are a number of message brokers that fulfill the above requirements, e.g. Apache
ActiveMQ Artemis, RabbitMQ or IBM MQ Series. However, it is recommended to use the product
Apache ActiveMQ Artemis.
In order to use the reference and full-text search in M/TEXT TONIC Content Hub, it is necessary
to provide a search engine. The following table shows the respective versions of the supported
products.
Unterstützte Versionen für Such-Engines
Search engine Version
OpenSearch 3.x
Elasticsearch 8.19
The Git mode of M/TEXT TONIC Content Hub requires a Git hosting platform that is compatible
with Git 2.x. There are a number of platforms that can be used for this purpose, such as Gitea,
GitLab, or GitHub.
Supported Platforms and Versions 6.26 6

4. Important Note on the Use of
Third Party Software
The customer is responsible for the purchase and licensing, as well as installation, set-up and
operation of their operating systems, runtime environments, databases and any other software
components from third parties (third party software). Even in the event that kühn & weyh
Software GmbH or a third party hired by them installs third party software for the customer,
and/or sets up this software, the customer remains responsible for the purchase and licensing
as well as the operation of said third party software. kühn & weyh Software GmbH thus does
not accept liability for any possible software defect or defect in title pertaining to third party
software, or for any use by the customer of third party software without a license. This applies to
both proprietary third party software and open source third party software.
Supported Platforms and Versions 6.26 7