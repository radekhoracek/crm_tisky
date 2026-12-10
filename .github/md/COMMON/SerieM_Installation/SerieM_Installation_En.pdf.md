Serie M/ 6.26
Installation Guide
Serie M/ as a Jakarta EE
application
This manual was released at 29.04.2026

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
1. Assembly in the context of Serie M/ ...................................................................................... 1
1.1. Introduction................................................................................................................ 1
1.2. Quick guide assembly ................................................................................................. 1
1.3. Assembly in detail ....................................................................................................... 2
1.3.1. Step 1: Assembling Serie M/ components ........................................................ 2
1.3.2. Step 2: Deploying the assembled artifacts ...................................................... 10
1.4. Embedding Customer Specific JAR Files in the EAR Server ......................................... 10
1.5. Including a JAR File in the Server EAR for Event Logging ............................................ 11
2. Installation Scenarios........................................................................................................... 13
2.1. On Premise Operating Scenarios .............................................................................. 13
2.1.1. All-in-one........................................................................................................ 13
2.1.2. Dedicated server for M/TEXT and M/OMS ...................................................... 13
2.2. Cloud Operating Scenarios........................................................................................ 14
3. Serie M/ System Modules .................................................................................................... 15
3.1. M/USER Assembly ..................................................................................................... 15
3.1.1. M/USER module product components ............................................................ 15
3.2. M/TEXT Assembly ...................................................................................................... 17
3.2.1. M/TEXT module product components ............................................................ 17
3.3. M/OMS Assembly...................................................................................................... 31
3.3.1. M/OMS modules ............................................................................................ 31
3.4. Assembly of CloudStorage ........................................................................................ 37
3.5. M/OMS DO Assembly ................................................................................................ 38
3.5.1. M/OMS DO Server module ............................................................................. 38
3.6. Integrating Third-Party Systems ................................................................................ 40
3.6.1. Translation Service ......................................................................................... 41
3.6.2. Search-Engine................................................................................................. 42
3.6.3. Semantics ....................................................................................................... 43
4. General Requirements and Notes on the Installation of Serie M/ Modules ........................... 45
4.1. Preparing to Install the Application Server ................................................................ 45
4.1.1. Setting up the database ................................................................................. 45
4.1.2. Setting up the Java Runtime Environment ...................................................... 46
4.1.3. Server system user ........................................................................................ 46
4.1.4. Setting up the application server ................................................................... 46
4.1.5. Setting up a version control system ............................................................... 47
4.1.6. Establish client/server and server/server communication ............................... 47
4.2. Note on the Configuration Files (Ini Files) .................................................................. 48
4.2.1. Declaration and use of placeholders .............................................................. 48
4.2.2. Configuration of the Ini-file path .................................................................... 48
4.3. Special Database Settings ......................................................................................... 49
4.3.1. Shared (XA-) transactions ............................................................................... 49
4.3.2. Oracle data source ......................................................................................... 49
4.3.3. IBM DB2 page size ......................................................................................... 49
4.3.4. Index for columns in the MOMS_SPLIT_DOC table .......................................... 49
4.3.5. Data source connection pool size ................................................................... 50
4.3.6. Saving document files in M/OMS .................................................................... 50
4.3.7. Calculating physical storage space for M/OMS ............................................... 51
4.4. Configuration of Service-Pools .................................................................................. 52
5. Installing the Serie M/ Server ............................................................................................... 54
5.1. General Installation Steps ......................................................................................... 54
5.1.1. Prepare the Serie M/ home directory ............................................................. 54
5.1.2. Notes on installing the M/TEXT Server module ............................................... 54
5.1.3. Notes on installing the M/OMS Server module ............................................... 55
5.1.4. Further notes ................................................................................................. 55
5.2. Wildfly and JBoss EAP ............................................................................................... 57
5.2.1. Pool Configuration Possibilities ...................................................................... 57
Serie M/ as a Jakarta EE application 6.26 iii

Table of Contents
5.2.2. Configuring Java properties ............................................................................ 58
5.2.3. Configuring the Wildfly module ...................................................................... 58
5.2.4. Creating data sources .................................................................................... 59
5.2.5. JMS................................................................................................................. 61
5.2.6. Deploy EAR file ............................................................................................... 63
5.2.7. Starting the Web UI ........................................................................................ 63
6. Installing M/Workbench....................................................................................................... 64
6.1. Setting up the update site ........................................................................................ 64
6.1.1. Install Plugin for Team-Support ...................................................................... 65
6.1.2. Install M/TEXT TONIC Template Designer....................................................... 66
6.1.3. Install Workbench-Plugin ................................................................................ 66
6.1.4. Installing your own REST request filter or login provider ................................. 66
6.2. Starting M/Workbench .............................................................................................. 67
6.3. Create a server connection in M/Workbench ............................................................ 67
6.4. Create users ............................................................................................................. 68
6.5. M/Workbench Resource's Version Control System ..................................................... 69
6.6. Setting Up Repository Synchronization ..................................................................... 69
6.6.1. Notes on cluster operations ........................................................................... 70
6.7. Installing Additional Plugins for M/Workbench .......................................................... 71
6.8. Cockpit User Configuration ....................................................................................... 71
7. Installing the M/TEXT Client ................................................................................................. 72
7.1. Communication via Internal Connector (REST-Webservice) ........................................ 72
7.1.1. Internal Connector Client ............................................................................... 73
7.1.2. OpenID Connect (OIDC) .................................................................................. 73
7.2. M/TEXT Daemon Client ............................................................................................. 75
7.2.1. Installing the M/TEXT Daemon Client ............................................................. 75
7.2.2. General information on the Daemon Client .................................................... 76
7.3. Logging entries for the Regressions Test Tool ........................................................... 76
8. Installing M/OMS API Client Applications ............................................................................. 77
8.1. Introduction .............................................................................................................. 77
8.1.1. File client.ini ................................................................................................... 77
8.2. Notes on the configuration of log files ...................................................................... 78
9. Installation and Configuration of M/OMS DO ....................................................................... 79
9.1. Installation Requirements ......................................................................................... 79
9.2. Providing an M/OMS DO home directory .................................................................. 79
9.3. M/OMS DO components after assembly ................................................................... 80
9.3.1. Importing components to M/Workbench ........................................................ 81
9.3.2. Adapting the M/TEXT Environment ................................................................. 81
9.3.3. Adapting the M/OMS Environment ................................................................. 82
9.4. Switch to current DPAG pricelists .............................................................................. 85
10. M/OMS Input X Installation ................................................................................................ 86
10.1. Overview ................................................................................................................. 86
10.2. System Requirements ............................................................................................. 86
10.3. Assembly of the client component .......................................................................... 86
10.4. Installation components .......................................................................................... 87
10.4.1. Setting up the database tables ..................................................................... 87
10.4.2. Installation and Configuration of the Web Interface ...................................... 87
10.4.3. The configuration file client.ini ..................................................................... 87
10.5. Install InputX Client ................................................................................................. 88
10.6. Providing sample scripts ......................................................................................... 88
11. Possible further steps after installation ............................................................................. 89
11.1. Updating Serie M/ ................................................................................................... 89
11.1.1. Where can I find information about innovations? ......................................... 89
11.1.2. Update Release 6.16 to Release 6.26............................................................ 89
11.2. Serie M/ Event-Logging ............................................................................................ 91
11.2.1. M/TEXT Document Event Logging ................................................................. 91
11.2.2. M/OMS Event Logging (Event-API) ................................................................ 93
11.2.3. M/OMS DO Event Logging ............................................................................ 95
Serie M/ as a Jakarta EE application 6.26 iv

Table of Contents
11.2.4. M/USER Event Logging ................................................................................. 96
11.2.5. Sever Based Event Logging ........................................................................... 96
11.3. Import user data ..................................................................................................... 96
12. Appendix ........................................................................................................................... 98
12.1. Check Lists.............................................................................................................. 98
12.1.1. Installation requirements on the server ....................................................... 98
12.1.2. Installation requirements on the client ......................................................... 98
12.1.3. M/Workbench installation requirements ....................................................... 99
12.2. Logging in Serie M/ ................................................................................................. 99
12.2.1. Adjust Logging Settings ................................................................................ 99
12.2.2. Logging via Graylog .................................................................................... 100
12.3. FAQs...................................................................................................................... 100
12.3.1. Which client libraries do I need for my application server? .......................... 100
12.3.2. How are Naming URLs configured? ............................................................ 101
12.3.3. How can I encrypt JBoss data source passwords? ....................................... 101
12.3.4. How can several similar printers be mapped in a property file in the
M/TEXT Client?....................................................................................................... 101
12.3.5. Optional Jar files for the M/TEXT Client ....................................................... 103
12.4. Automatic Authentication for M/OMS Cockpit ....................................................... 103
Serie M/ as a Jakarta EE application 6.26 v

1. Assembly in the context of
Serie M/
1.1 Introduction
The Serie M/ system includes the two product components M/TEXT and M/OMS, as well
as several system-wide server services, such as user administration tool M/USER and the
system-wide resource store. Installing the complete system usually involves installation on
a number of physical computers and a variety of platforms. Different companies employ
different combinations of server and client operating systems, Java versions, application
servers, and database management systems (DBMS). In order to run the Serie M/ system on
this heterogeneous system infrastructure, you will require special settings or alternative system
modules in a variety of places.
The operating systems, runtime environments and software components that are
currently supported by the system can be found in the reference 'Supported Platforms
and Versions'.
1.2 Quick guide assembly
The following is a brief description of the assembly steps required to generate the directories
needed for installation. Section 1.3, “Assembly in detail” offers a more detailed description.
1. Create a directory in Windows, and give it a desired name. Copy your Serie M/ version /
Assembly folder to this directory.
2. Execute the batch file generate_profile_template.bat in the home directory.
This generates a file named profile-template.properties in the same directory.
3. Rename this file profile.properties.
All environment specific adjustments are made within this file (see Chapter 3,
Serie M/ System Modules).
4. Now start the batch file run_assembly.bat, which you will also find in the home directory.
This will create the work directory /work and the target directory /target.
In the /target directory, you will find the following folders containing the assembled
installation resources: /bin, /ear, /ddl and /ini.
5. Now execute the installation steps for your application server (see Chapter 5, Installing the
Serie M/ Server).
Serie M/ as a Jakarta EE application 6.26 1

Assembly in the context of Serie M/
1.3 Assembly in detail
In order to simplify installation on heterogeneous system infrastructure, the Serie M/ system is
installed using a two step process.
• During the first step, the Assembly Tool helps you to select the installation artifacts required
for the target system.
• During the second step, the installation artifacts created in this manner are deployed/installed
on the target processors/target platforms.
1.3.1 Step 1: Assembling Serie M/ components
1.3.1.1 Delivery structure
The Serie M/ system is delivered with a structure that can be represented schematically as
follows:
Serie M/ as a Jakarta EE application 6.26 2

Assembly in the context of Serie M/
Please note that in the following segment, the terms product components and
components have different meanings: Product components refers to M/TEXT, M/OMS
and usually also M/OMS DO and M/USER. Product components include one or more
modules. Components refers to the individual packets that can be assembled in the
module, a process that takes place during assembly with help from the assembly tool.
This means that there are several components that can be assembled available for each
product component.
The components are delivered in individual component directories:
The product components M/TEXT, M/OMS, M/OMS DO and M/USER are each delivered as a
number of individual components. There are also system-wide components belonging to the
assembly tool, and there may also be additional components that can be assembled from other
sources. The components create an interdependent network; the assembly tool automatically
takes module interdependency into account when assembling the modules.
Example: component dependency
The component moms-server-db2 depends, among others, on moms-server-database-
common and installer-ini, which in turn have further dependencies. So when moms-
server-db2 is assembled for the DB2 database, all these components and their
dependencies are included in the assembly.
Depending on the delivery, you will find components for individual product components in a
single directory (that is, all component directories for M/TEXT, M/OMS etc. in the same directory),
or they will be separated into different component directories based on the product component
(for example, one component directory for M/TEXT, one for M/OMS and so on...) It is essential to
the assembly process that you provide the assembly tool with information on which component
directories are to be used for assembly. This is done using instructions in the batch scripts
included with delivery.
Serie M/ as a Jakarta EE application 6.26 3

Assembly in the context of Serie M/
1.3.1.2 The assembly tool
The assembly tool, with help from a configuration file, creates resources from the Serie M/
®
components provided by kwsoft , which can be installed, deployed on the application server or
used for configuration. The tool is based on Apache ANT and requires an installed Java Runtime
Environment (JRE).
It is delivered in conjunction with the necessary Apache ANT version and also adds some extra
functions to this version.
Figure 1.1. assembly tool
The assembly process executes component specific assembly code for all components included
in assembly, provides platform specific resources and prepares created resources for the target
platform based on the settings selected.
This process is supported by a configuration file into which you enter environment specific
values. This allows for creation of an environmentally specific assembly result. This configuration
file is called profile.properties.
The file contains key value pairs in each line. The assembly process, which imports the source
components, calculates interdependencies and formats desired installation artifacts, is
controlled by this configuration file. The keys are known as properties and their values provide
information for the components to be assembled by the assembly tool, as well as for the
assembly tool itself.
1.3.1.3 The assembly process
To begin, please copy the Assembly directory to a writable, local partition. The scripts delivered
with the system create a working directory, work, and a target directory, target, for the assembly
process.
Figure 1.2.
Serie M/ as a Jakarta EE application 6.26 4

Assembly in the context of Serie M/
1.3.1.3.1 Creating a template for profile.properties
The control file for the assembly process (profile.properties) provides extensive configuration
options for a variety of installation scenarios. To maintain an idea of which properties are
necessary, you can create a template for this file during initial (new) installation. The template will
only contain the properties required for the selected installation scenario.
If you are carrying out an update installation and already have one or more
profile.properties files available for your installation scenario, you can skip the
preparation sections and move ahead to Section 1.3.1.3.4, “Executing assembly
steps”. Please note that between different delivered GA versions, and particularly
between different releases, you may have to change or expand the properties in
profile.properties. See Chapter 3, Serie M/ System Modules.
To generate a template for profile.properties:
1. Select the product components, platforms and resources to be assembled by editing the
product-config.properties file:
Figure 1.3. product-config.properties file
2. Generate a profile.properties template file:
c:\Assembly> generate_profile_template.bat
The assembly tool will run for a few minutes, and will create output on the screen during
the assembly process. Be sure to react to any error or warning messages.
Once the generation process is successfully completed, the assembly tool will display a
confirmation message, and the profile-template.properties file will appear in the selected
work directory.
3. Rename the profile-template.properties file as profile.properties.
The profile.properties file can be created multiple times for different assembly processes. These
files are adjusted to match the installation scenario(s) and used again when installing updates.
1.3.1.3.2 The profile.properties file
Requires a variety of general as well as module specific properties.
Serie M/ as a Jakarta EE application 6.26 5

Assembly in the context of Serie M/
General properties for the profile.properties file
| Properties | Definition | Possible values | Entry |
| ---------- | ---------- | --------------- | ----- |
required
installer.components.root-Comma separated list of Path to the components Yes
| dir | directories of components     | directory for: M/TEXT, M/OMS, |     |
| --- | ----------------------------- | ----------------------------- | --- |
|     | that are to be used during    | M/OMS DO, M/USER, assembly    |     |
|     | the assembly process. It must | tool                          |     |
include the components for
all product components to
be assembled, as well as the
M/USER components and
components for the assembly
tool itself.
installer-custom- Name of the folder which directory name Yes
| classes.foldername | contains the customer specific |     |     |
| ------------------ | ------------------------------ | --- | --- |
JAR files to be included.
installer.work-dir Temporary assembly tool Local directories on the Yes
|                          | work directory used during   | machine during assembly. |     |
| ------------------------ | ---------------------------- | ------------------------ | --- |
| installer-common.target- | the assembly process, output |                          |     |
| dir                      | directory for generated      |                          |     |
installation artifacts.
installer.product Comma separated list with mtext, moms, muser, synch- Yes
|     | product components to be      | muser, muser-manager, mtext- |     |
| --- | ----------------------------- | ---------------------------- | --- |
|     | taken into account during the | document-event-logging-      |     |
|     | assembly process.             | service, installer-custom-   |     |
classes, etc.
installer.product.exclude Comma separated list with e.g. mtext-proxy No
product components which are
not to be taken into account
during assembly.
installer.resource Comma separated list of Standard resources are: ear, Yes
|     | resources to be created during | ddl, bin, ini, client-ini. Individual |     |
| --- | ------------------------------ | ------------------------------------- | --- |
|     | the assembly process.          | components can create                 |     |
additional resources.
| installer-ear.jee-version | Version of the JavaEE | 7   | No  |
| ------------------------- | --------------------- | --- | --- |
specification that is supported
by the application server.
installer.platform Application server and database Application server : Yes
to be created for the assembly
|     | result, separated by a comma. | • wildfly |     |
| --- | ----------------------------- | --------- | --- |
Databases:
• oracle
• db2
• hana
• mssql
• postgresql
installer.insert-profile- The profile.properties file, true , false No
| properties | used during the assembly |     |     |
| ---------- | ------------------------ | --- | --- |
process, is added as file
installer.properties.1 into the
META-INF directory of the
resulting ear file.
installer-ear.name File name for EAR files (no file e.g. seriem No
extension)
Serie M/ as a Jakarta EE application 6.26 6

Assembly in the context of Serie M/
Properties Definition Possible values Entry
required
installer-ear.application- The title that appears in the e.g. Serie M/ 6.26 No
title application.xml file in EAR as the
Implementation-Title and display-
name.
installer- Checks for duplicate Jar files. • none: no duplicate check No
ear.checkDuplicates Depending on the module
compilation, it may be the • jar: checks for duplicate Jar
case that kwsoft ® Jar files files and adopts the latest Jar
have different versions. This file
option allows you to select that
the latest Jar file will be used
automatically.
installer-ear.exclude-jars Comma separated list with jar name of the Jar file No
files which are excluded from
the EAR (e.g. to avoid class path
errors)
installer-ear.ibm.jvm Defines whether IBM Java is to false , true No
be used or not.
installer-ear.release-date Date entry for the assembled date No
EAR (the default value is the
time of assembly for installer-
ear.name=seriem.
installer-ear- Version of the Wildfly z. B. 33 Yes
wildfly.version Application server
(For JBoss EAP see Section 5.2,
“Wildfly and JBoss EAP”)
installer- Check for duplicate jar files in enabled, permissive, disabled No
bin.unifyJarVersions= the client directories.
If the enabled value is specified,
the assembly tool searches
for older jar files in the client
folders and tries to replace
them with current jar files
from another client folder.
This process may fail due to
inconsistencies of some jar files
and it may cause crashes during
assembly.
If the value permissive (default)
is specified, the assembly
tool does not crash in case of
a problem. The jar files are
changed where it is possible
to update them to the newer
version. The other jar files are
left unchanged.
The assembly tool uses the individual values of installer.product properties as a filter
for component names. For example, if mtext is used as a value, the tool will include
all components whose name begins with mtext. It is standard to use the short forms
of all product components (that is muser, mtext, moms,mdo) to select all product
components.
In certain cases, you might wish to be more specific as to which components are to be
assembled, for example to exclude certain individual components.
Serie M/ as a Jakarta EE application 6.26 7

Assembly in the context of Serie M/
In this case, you can enter a list with all component names for all components to be
assembled in the installer.product property. The number of components included in
the assembly process is the joint set of all components matched by one of the selected
name filters.
In addition to general properties for individually assembled components, you will find additional
optional and non-optional properties in the generated profile.properties template.
You will find a description of individual modules and their properties in the sections
Section 3.1, “M/USER Assembly”, Section 3.2, “M/TEXT Assembly”, Section 3.3, “M/OMS
Assembly” and Section 3.5, “M/OMS DO Assembly”.
1.3.1.3.2.1 Additional entries for the configuration files (Ini files)
The assembly process creates standard configuration files (e.g. server.ini) that allow for execution
of the Serie M/ system on the configured platform. However, the generation mechanism does
not create every possible Ini entry in the generated file. In individual cases, additional entries
must be added to the Ini file that has been created.
To make this possible, the assembly tool supports special properties in the profile.properties file,
which allow the generated Ini-file to adopt any number of values. These properties are compiled
as follows
ini.[Ini-Section].[Key]=[Value] resp.
clientini.[Ini-Section].[Key]=[Value]
NOTE: "ini" creates entries in the server.ini file and "clientini" creates entries in the client.ini file.
ini.M/OMS.cluster=false
clientini.M/OMS|MomsApi.technicaluser.loginId=seriem
clientini.M/OMS|MomsApi.technicaluser.password=kwsoft
If the name of the section or the entry contains a period, it must be prefixed with a
doubled escape character " \ ".
ini.section.entry\\.1=some value
creates:
[section]
entry.1=some value
This technique allows the system to generate all Ini-file entries at the time of assembly, so that,
for example, the manual compilation of 'old' and 'new' Ini-files is not necessary when executing a
version update.
• We recommend that you do not manually change or expand the generated
configuration files (Ini-files). Instead, use the method described above to generate
additional Ini-entries. You will save yourself unnecessary effort when compiling
changes to the Ini-files during version updates.
• If you use placeholders in the Ini-files, you can provide passwords or other sensitive
information in the target system via Java runtime parameters, without having to
enter this information into the profile.properties file. (See Section 4.2, “Note on the
Configuration Files (Ini Files)”)
• You will find a list of all supported Ini-entries in the reference 'Serie M/ Configuration
Files.'
Serie M/ as a Jakarta EE application 6.26 8

Assembly in the context of Serie M/
• The password encryption for the technical user is made by the program pwcrypt,
which can be found in the directory \AddOns\MTextCS\Tools\pwcrypt on your
installation medium. (For more informations please take a look in the Programmer's
Manual "Serie M/ Tools".
1.3.1.3.2.2 Additional entries for the M/TEXT Daemon Client
The profile.properties can also be used to set entries, which are then transferred to the
mtextDaemonClient (64) .vmoptions file.
mtext-client-daemon.additional-vmoptions=
-Dkw.whatever=Wert \n-Dsecondline.whatever=Wert2
This results in the following two lines:
-Dkw.whatever=value
-Dsecondline.whatever=value2
1.3.1.3.3 Path names in the profile.properties file
• Ensure that the slash ('/') is used as a separator for path elements for all path names
in the xxx.properties files. A simple backslash ('\') cannot be used and will lead to
incorrect results.
• Ensure that only full path names are used in the xxx.properties file. The current
directory will change as the assembly tool is executed.
1.3.1.3.4 Executing assembly steps
If the profile.properties file has been adjusted for the target system, the assembly can be started
as follows:
c:\Assembly> run_assembly.bat
The assembly tool will run for a few minutes, and will create output on the screen during the
assembly process.
Be sure to react to any error or warning messages. The output also contains additional useful
information.
• If non-optional properties are missing from the profile.properties file, the assembly
tool will stop running and display an appropriate error message.
• The assembly tool console output contains a list of all (optional) properties that
are not contained in the profile.properties file and are therefore filled with standard
values.
If the assembly process has run successfully, the assembly tool displays a confirmation message,
and the desired installation artifact resources are created in the selected output directory.
The profile.properties file is saved and used again for version updates. As all the settings for the
components assembled, as well as all Ini-file entries, are executed in the profile.properties file,
this process can be used to create installation artifacts that can be reproduced.
Serie M/ as a Jakarta EE application 6.26 9

Assembly in the context of Serie M/
1.3.1.3.4.1 Multiple assembly processes
For simple installation scenarios, a single assembly process (with a single profile.properties file)
may be enough to generate all required resources. For more complex scenarios, however (for
example when installing dedicated servers for M/TEXT and M/OMS), it may be necessary to carry
out several assembly processes; one separate assembly process for each EAR file to be created.
A profile.properties file must be created for each assembly. This file contains the settings for the
assembly result in question.
1.3.1.4 Generated installation artifacts
The assembly tool generates the resources that are entered into the profile.properties file
under the property installer.resource. They are archived in subfolders within the output directory.
Directories are only generated for the resources that can be provided by the assembled
components.
Figure 1.4. Directories generated by the assembly process
1.3.2 Step 2: Deploying the assembled artifacts
Once the assembly process has successfully created installation artifacts for the target system,
the artifacts can be installed and/or integrated with the relevant platform.
You will find precise installation instructions for individual artifacts under Chapter 5,
Installing the Serie M/ Server.
The target directory created during the assembly process serves as a source and root folder
for the installation artifacts described in the following section. The directory is entered into the
property installer-common.target-dir. This directory is called target/ in the following text.
1.4 Embedding Customer Specific JAR Files
in the EAR Server
The Serie M/ JEE application is deployed on a JEE server in EAR file format (Enterprise Application
Archive). This EAR file contains all program sections required for executing Serie M/ products on
the server side.
Serie M/ as a Jakarta EE application 6.26 10

Assembly in the context of Serie M/
At different points, these products can be expanded to communicate with customer specific Java
classes.
This requires that the Java classes are provided for the runtime environment.
Technically speaking, Java libraries (JAR files) must be made available in the enterprise
application classpath in order to be found by the JEE runtime system. This can be done
during the assembly process, provided the parameters described below are entered
into the assembly tool.
To embed your own JAR files, proceed as follows:
1. Bundle customer specific Java extension classes as JAR files and
2. make them available to the Serie M/ assembly process EAR file using a directory.
3. Define the following additional properties in the profile.properties file, so that the assembly
tool can add the libraries to the EAR:
Add the parameter installer.product to the installer-custom-classes product entry:
...
installer.product=...,installer-custom-classes
...
The ear resource must be included in the installer.resource parameter:
...
installer.resource=...,ear
...
In addition, add an installer-custom-classes.foldername parameter. This provides the name of
the folder in which the JAR files to be included can be found:
...
installer-custom-classes.foldername=D:/SerieM-Custom-Jars
...
The assembly process will bundle the JAR files with the EAR and provide access to their classes
and other resources for the Serie M/ server's runtime system.
For instructions on including custom JAR files in M/Workbench, see section "Embedding
Customer Specific JAR Files in M/Workbench" of the manual 'M/TEXT Classic - Text
administration'.
1.5 Including a JAR File in the Server EAR for
Event Logging
To use event logging, the Java library mtextDocumentEventLoggingService-6.x.jar must be
included in the EAR file.
1. Add the value mtext-document-event-logging-service to the Propery installer.product so that
the assembly tool can add the library to the EAR.
...
installer.product=...,mtext-document-event-logging-service
...
2. Add the following entry within your assembly routine:
Serie M/ as a Jakarta EE application 6.26 11

Assembly in the context of Serie M/
ini.MTextServer|DocumentEventLogging.LogEvents=
OPEN;CLOSE;SAVE;DELETE;EXPORT;PRINT;METADATA
All events that are specified will also be logged.
For more details please take a look in Section 11.2, “Serie M/ Event-Logging”
Serie M/ as a Jakarta EE application 6.26 12

2. Installation Scenarios
This chapter introduces established installation scenarios for different Serie M/ modules.
2.1 On Premise Operating Scenarios
If the server-side modules of the Serie M/ are operated in the self-hosted data center (On
Premise), different operating scenarios are possible depending on the requirements and
environment. The assembly tool creates the necessary server-side installation packages (EAR
files), which are installed in the application server(s).
Depending on requirements and the environment, there are a variety of Serie M/ server
operating scenarios and different integration scenarios for peripheral systems available. In the
simplest scenario, the M/TEXT Sever and M/OMS Server modules are assembled in the same EAR
and the application server is configured for both modules. However, it is also possible to run the
M/TEXT Server and the M/OMS Server on different application servers, for example, to scale the
two system parts differently under load.
2.1.1 All-in-one
In the simplest topology scenario, only one application server is in use (possibly in a cluster), and
all product components are installed on that server. Connected database and version control
system can run on the same server or on separate machines:
Figure 2.1. Installation scenario all-in-one
2.1.2 Dedicated server for M/TEXT and M/OMS
In this installation scenario, there are two application servers in operation (both may be
clustered). M/TEXT runs on one server and M/OMS runs on the other. In this installation scenario,
transfer of documents from the M/TEXT Server to the M/OMS Server is carried out via a remote
procedure call. Connected database and version control system each run on separate systems.
Serie M/ as a Jakarta EE application 6.26 13

Installation Scenarios
Figure 2.2. Installation scenario dedicated server
See also M/OMS Client.
2.2 Cloud Operating Scenarios
In the cloud, the Serie M/ modules are run as applications in the application server, as in on-
premise operation. The individual application servers run as containers and are orchestrated on
this basis via Kubernetes. Please contact our consulting team for more information.
Serie M/ as a Jakarta EE application 6.26 14

Serie M/ System Modules
3. Serie M/ System Modules
This chapter contains a description of all Serie M/ system modules that can be assembled. It also lists the standard properties that can or must be
entered into the profile.properties file. The properties listed represent common configurations from common installation scenarios.
To make it easier to Copy&Paste the properties, this chapter is formatted in landscape orientation.
There are often additional, more specific settings available for the settings listed. These can be set directly via configuration parameters in the
individual Ini-files.
These more specific settings are listed in the reference 'Serie M/ Configuration Files'.
As is described in Section 1.3.1.3.2.1, “Additional entries for the configuration files (Ini files)”, configuration parameters for Ini-files are not changed
directly within the file itself, but rather provided to the assembly process via the profile.properties file and then used to create the correct Ini-files.
If security settings are to be activated in the JEE Deployment Descriptors, they must be activated together for all modules in order to
guarantee authorizations when the products access each other using the same security role.
3.1 M/USER Assembly
3.1.1 M/USER module product components
The following table lists the modules that can be assembled, as well as the properties to be used to do so in the profile.properties file.
Name Description installer.product Created installer.resource
M/USER User administration for all Serie M/ products muser ini, ddl
Serie M/ as a Jakarta EE application 6.26 15

Serie M/ System Modules
Name Description installer.product Created installer.resource
Examples Provides example implementations. muser-examples bin
MUserManager Provides a command line tool to directly work on the M/USER muser-manager bin
database. It is most useful in cloud environments where the
setup has to run automatically, without an administrator doing
the initial configuration via M/Workbench.
Documentation is created under muser-manager\BinContent
\docs\index.html
With MUserManager, you can also delete the master user:
MUserManager delete_user param="master"
3.1.1.1 M/USER module
M/User is the user administration for all Serie M/ products. You can use the assembly tool to generate the database scripts and related entries in the
Ini-file.
M/USER is installed as part of Serie M/ installation as described in Chapter 5, Installing the Serie M/ Server.
Properties available for the profile.properties file
Name Description Entry required
muser.blob-tablespace-holder If the database BLOB-objects from M/USER need to be saved in a No
separate tablespace, the name of that tablespace can be specified
here.
muser.database-description database description No
muser.database-name database name No
muser.tablespace-holder Name of the tablespace that is to record the M/USER product No
component database objects.
synch-muser.database-driver-libs Comma separated list of the database driver jars No
Serie M/ as a Jakarta EE application 6.26 16

Serie M/ System Modules
3.2 M/TEXT Assembly
3.2.1 M/TEXT module product components
The following table lists the modules that can be assembled, as well as the properties to be used to do so in the profile.properties file.
Name Description installer.product Created installer.resource
M/TEXT server M/TEXT server mtext-server ear, ini, ddl
M/TEXT Workbench M/TEXT development and administration environment mtext-workbench bin
M/TEXT Client M/TEXT Client (swing client) mtext-client bin, client-ini
M/TEXT Tonic server part of M/TEXT (TONIC) mtext-tonic ear, bin, ini
M/TEXT Client Daemon Components for starting the M/TEXT Client as a background mtext-client-daemon bin
process and activating it via JMS or SSE
M/TEXT Offline Client Client option that allows you to work with the M/TEXT Client mtext-offline-client bin, client-ini
without connecting to the M/TEXT Server.
M/TEXT Integration Adapter Webservice implementation for the API integration adapter mtext-integration-adapter-api- ear, ini
Webservice ws
M/TEXT Integration Adapter REST webservice implementation for the integration adapter API mtext-integration-adapter-rest ear, ini
REST Webservice
This module is not assembled by default and must therefore be
specified explicitly if it is to be available.
M/TEXT Integration Adapter Web application that provides access to the client components of mtext-integration-adapter-web ear, ini
Web Application the API integration adapter.
Internal Connector (REST- M/TEXT Server web service communication interface mtext-cs-rest ear, ini
Webservice)
M/TEXT Client Jadice Integration of the Jadice viewer with the M/TEXT Client mtext-client-jadice-integration bin
Integration
M/TEXT Compare Server Web application that can be used to compare the print results mtext-compare-web ear
created by M/TEXT.
M/TEXT Tools Tools for administration and automation of M/TEXT mtext-tools bin
Serie M/ as a Jakarta EE application 6.26 17

Serie M/ System Modules
Name Description installer.product Created installer.resource
M/TEXT Counting Service The counting service allows to determine the number of pages mtext-counting-ws bin
and documents produced within a certain period of time.
M/TEXT MFD-Viewer MFD file analysis tool mtext-mfd-viewer bin
M/TEXT SSE Server Part of M/TEXT Server mtext-sse-server ear,ini,client-ini
M/TEXT ContentHub M/TEXT content management system ContentHub contenthub ear,ini,client-ini
M/TEXT BatchAdapter (Kafka) REST web service implementation of the BatchAdapter batch-adapter-kafka ear, ini
M/TEXT BatchAdapter REST web service implementation of the BatchAdapter. ("Tepine" batch-adapter-tepine ear, ini
(Tepine) stands for: "Thread Pool In-memory Batch Processor").
Javamelody Monitoring After deploying the EAR you can access the M/TEXT monitoring installer-javamelody ear
e.g. with host:port/mtext/monitoring.
M/TEXT JGit Implementation JGit plugin on the Serie M/server for better Git support mtext-jgit ear
Examples Provides example implementations. mtext-examples bin
• If you enter the value mtext for the property installer.product, then all M/TEXT and M/OMS Client server and client modules will be
integrated into the EAR file which is required for transferring the data to M/OMS . This applies to the modules M/TEXT Server, M/TEXT
Integration Adapter Webservice, M/TEXT Integration Adapter Web application, Internal Connector (REST-Webservice), M/TEXT Compare Server,
M/TEXT Web UI and M/OMS Client.
• * The installation of the editorial system M/TEXT TONIC Content Hub is described in the corresponding product description in the chapter
Installation and Setup.
3.2.1.1 M/TEXT Server module
This module contains the server section of the client/server application M/TEXT. This includes components for administration of M/TEXT resources
(such as documents, models, graphics and so on), the formatter, the renderer for creating output formats and the activation server which serves to
activate and/or synchronize resources.
You can find information on installing individual M/TEXT Server components in Chapter 5, Installing the Serie M/ Server.
Serie M/ as a Jakarta EE application 6.26 18

Serie M/ System Modules
Properties available for the profile.properties file (all application servers)
Name Description Entry required
mtext-server.blob-tablespace-holder If the database BLOB-objects from the M/TEXT Server need to be saved in a No
separate tablespace, the name of that tablespace can be specified here.
mtext-server.database-description Description used to uniquely identify the M/TEXT server instance. No
mtext-server.database-name Name of the database for identifying the M/TEXT server instance. No
mtext-server.tablespace-holder Name of the tablespace that is to record the product component M/TEXT Server's No
database objects
mtext-server-common.with-security Flag that determines whether a deployment descriptor with security settings No
should be created for the product component M/TEXT Sever.
If the value for this property is set to true, the value for the property
moms-server-engine-common. with-security and mdo-server-common. with-
security must also be set to true if these modules are to be assembled.
mtext-server-common.security-role User role on the application server that is to be used for security entries in the No
EAR file deployment descriptor for the product component M/TEXT Server.
If a role name is specified for this property, the name of the role for
the property mdo-server-common.security-role and for moms-server-
engine-common.security-role must be the same if these modules are also
assembled.
mtext-server-common.mtext-server.protocol Protocol via which the components are to create a connection to the M/TEXT No
Server. Together with the entries mtext-server-common.mtext-server-hostname and
mtext-server-common.mtext-server-port, it generates the URL used to create the
connection.
mtext-server-common.mtext-server-hostname DNS name or IP address of the server that the application server runs on. Default: No
localhost (see the Ini-entry mtext-server-common.mtext-server-protocol)
mtext-server-common.mtext-server-port Port (bootstrap port) via which the components are to create a connection to the No
application server. (see the Ini-entry mtext-server-common.mtext-server-protocol)
mtext-server-common.providerurl Contains a URL which is used by the components to create a connection with the No
M/TEXT Server. This Ini-entry can be set as an alternative to the entries mtext-
server-common.mtext-server-protocol, mtext-server-common.mtext-server-hostname
and mtext-server-common.mtext-server-port.
mtext-server.database-secret Sets the Secret for client-server communication. No
Serie M/ as a Jakarta EE application 6.26 19

Serie M/ System Modules
Name Description Entry required
The string is stored in the database. If no value is set for this property, the server
generates a random string at the first startup.
ini.DataSource|SerieM.DBSchema Name of the database schema under which the product component M/TEXT No
Server's database objects should be saved in the database.
ini.DataSource|MUser.DBSchema Name of the database schema for M/USER tables. See the module's No
muser.database-schema entry Section 3.1.1.1, “M/USER module”
ini.DataSource|SerieM.ContainerDSName JNDI data source name for accessing database objects for the product component No
M/TEXT on the application server.
ini.DataSource|MUser.ContainerDSName JNDI data source name for accessing the M/USER module's database objects on No
the application server.
ini.MTEXTClient|MText|Communication| Contains the URL which is used to create a connection with the M/TEXT SSE Yes
SSE.ProviderURL Server.
Properties available for the profile.properties file (for WildFly)
Name Description Entry required
installer-ear-wildfly.server-logging-configuration If this property is filled with the value 'seriem' (= DEFAULT), then the log4j- Yes
properties are not included.
mtext-server-wildfly.username Name of the application user to be used for creating the connection via RMI Yes
mtext-server-wildfly.password Application user's password Yes
mtext-server-wildfly.messaging-username Name of the application user to be used for creating the connection via JMS. No
Please note the information on the application server roles under Section 4.1.4,
“Setting up the application server”.
mtext-server-wildfly.messaging-password Application user's password in JBoss AS No
mtext-server-wildfly.partitionName Name of the partition (the group of servers that create a cluster) with which the No
components are to connect.
Properties available for the profile.properties file (for MS SQL Server starting with V. 15.x)
Name Description Entry required
mtext-server.collation Add this property with the value Latin1_General_100_CS_AS_SC_UTF8 to set No
the database to the UTF-8 encoding. This can prevent problems if, for example,
resource names such as models etc. contain umlauts or other diacritics.
Serie M/ as a Jakarta EE application 6.26 20

Serie M/ System Modules
Name Description Entry required
contenthub-storage.collation Add this property with the value Latin1_General_100_CS_AS_SC_UTF8 to set the No
content hub to use UTF-8 encoding. This property should be set together with
mtext-server.collation.
3.2.1.2 M/TEXT Workbench module
M/Workbench is the design and administration environment for Serie M/ products.
The assembly process generates the complete execution directory for M/Workbench in the form of a zip archive, which can later be unpacked to the
desired location. The assembly process also generates a directory with an Eclipse update site, which contains a standard connector for REST.
It is also possible to use the assembly tool to create a custom connector that contains customer-specific libraries for REST communication between
M/Workbench and the server. This is only required if communication via the standard connector is not possible and additional libraries are required
for communication.
Properties available for the profile.properties file (Custom Connector only)
Name Description Entry required
mtext-workbench-custom-connector.libs Path to a directory with application server specific client libraries. See No
Section 12.3.1, “Which client libraries do I need for my application server?”.
If there is no value entered into this property, the Custom Connector will still be
available on the M/Workbench update page, but it will not be able to function.
mtext-workbench.features Specification of the desired M/TEXT features. The specification is made as a Yes
comma separated list:
mtext-workbench.features=tonic,classic
Possible values:
• classic
• tonic
• moms-client
• git
Serie M/ as a Jakarta EE application 6.26 21

Serie M/ System Modules
Name Description Entry required
• git-localization
• subversion
• subversion-localization
The features moms-client (M/OMS Client Support), git (Git Support), git-localization
(EGit Localization Feature), subversion (Subversion Support), and subversion-
localization (Subclipse Localization Feature) can also be installed in M/Workbench
at a later time via the update site.
3.2.1.3 M/TEXT Client module
This module contains the M/TEXT Client's Java libraries (Jar files). It deals with complete implementation of the Java Swing client. This module can be
used both as a basis for integration of the M/TEXT Client via Java API and for the installation of the Client as a stand-alone interface.
You can find information on installing this module in Chapter 7, Installing the M/TEXT Client.
Properties available for the profile.properties file (all application servers)
Name Description Entry required
mtext-client.appserver-client-libs Comma separated list of full paths for individual Java libraries (Jar files) for the Yes
application server's clients. The paths cannot be enclosed with quotation marks,
even if they contain blank spaces. The paths are required at client runtime.
See Section 12.3.1, “Which client libraries do I need for my application server?”.
mtext-client.copy.appserver-client-libs If the value is set to true, then the libraries referenced by the property will be No
copied to the \mtext-client/jar/appserver-client directory.
mtext-client.dictionary-locale Defines which dictionaries are to be integrated during the M/TEXT client No
installation. Possible values:
• all: all dictionaries
• de: dictionary for the locale de_DE
• de_en: locale de_en and en_GB
Serie M/ as a Jakarta EE application 6.26 22

Serie M/ System Modules
Name Description Entry required
• ch: de_DE, de_CH, en_GB, fr_FR, it_IT
mtext-client.globalcontext Full path to the product component M/TEXT client's configuration file (client.ini) Yes
mtext-client.mtext-server-hostname DNS name or IP address of the server that the application server runs on. (see No
mtext-client.mtext-server-protocol)
mtext-client.mtext-server-port Port on the application server via which the application server client is to create No
the connection. (see mtext-client.mtext-server-protocol)
mtext-client.mtext-server-protocol Protocol used by the application server client to create a connection to the server. No
The Ini-entries mtext-client.mtext-server-hostname and mtext-client.mtext-server-port
then create a URL in order to establish a connection. (Default: remote)
mtext-client.providerurl URL used by the client to create a connection with the M/TEXT Server No
clientini.MTextClient|MText|Communication| URL to be used to connect with the M/TEXT SSE Server. Ja
SSE.ProviderURL
Properties available for the profile.properties file (Wildfly only)
Name Beschreibung Angabe erforderlich
mtext-client-wildfly.server-ear-file-name File name of the EAR file (without the '.ear' ending). This name is used to generate No
the JNDI names for the EJBs provided by the M/TEXT Server.
3.2.1.3.1 Disable local resource cache
The M/TEXT Client can be run without a local resource cache. In this case, the resources are read directly from the database via the M/TEXT Server and
then transferred to the client. The client then carries out in-memory caching for the resources. This cache mode can be controlled within the client
either using Connect via the M/TEXT API, or using the Java system property kwsoft.env.localCacheMode. Transfer of this property to the Java VM
client is automatically generated by the client start script if the mtext-client.local-cache property is active.
The following options are available:
localCacheMode settings Explanation
default As a default, a local cache is created and filled by searching for new activation
packets from the server.
Serie M/ as a Jakarta EE application 6.26 23

Serie M/ System Modules
localCacheMode settings Explanation
memoryUpdateAutomatically Models and resources are taken directly from the server and stored in the
memory. The information saved in this way is updated automatically if new
resources are activated on the server.
If you select this option, you will require a connection to the M/TEXT
Notification Service (JMS), and the client must be configured accordingly.
Access to the notification server is configured as follows:
The clients are set to the standard client communication configuration settings.
memoryUpdateAlways Models and resources are taken directly from the server and stored in the
memory. The cache is emptied completely each time a new document is opened
in the editor.
memoryUpdateNever Models and resources are taken directly from the server and stored in the
memory. The cache will not be updated until the M/TEXT Client is closed.
You can find more information in the M/TEXT API documentation at de.kwsoft.mtext.api.client.MTextFactory#connect().
3.2.1.4 Modul M/TEXT Tonic
This module includes a web application that provides an editor in HTML5 architecture for creating and editing documents based on declarative
document templates.
The editor has a standalone user interface, but can also be integrated into a customized application via Javascript/URL.
You can find detailed information in the chapter "JavaScript API for integrating the M/TEXT TONIC Editor" in the manual 'M/TEXT Interfaces'.
If this HTML5-based editor is to be used in the integration adapter API, this module must also be integrated in the EAR file.
3.2.1.4.1 Logging Settings for M/TEXT TONIC
The M/TEXT TONIC server and the M/TEXT TONIC user editor write their LOG information to the loggers listed below.
Serie M/ as a Jakarta EE application 6.26 24

Serie M/ System Modules
[Logging|Logger|TonicServer]
[Logging|Logger|TonicClient]
If specific LOG outputs are desired, you must provide additional properties to the assembly process in the profile.properties file.
As name of the appender you can use an existing appender, e.g. Appender=MText or you can create a new appender, e.g. Appender=MTextTonic,
depending on whether you want to have a separate logfile for Tonic or if you want to store the entries for Tonic in a logfile of another component (e.g.
M/TEXT Server).
ini.Logging|Logger|TonicServer.Level=DEBUG
ini.Logging|Logger|TonicServer.Appender=MTextTonic
ini.Logging|Appender|MTextTonic.class=de.kwsoft.logging.appender.RollingFileAppender
ini.Logging|Logger|TonicClient.Level=DEBUG
ini.Logging|Logger|TonicClient.Appender=MTextTonic
....
Detailed information about Serie M/ logging can be found in Section 11.2, “Serie M/ Event-Logging” or in the reference 'Serie M/ Configuration
Files' in chapter "Serie M/ Logging Configuration".
3.2.1.4.2 Protection against unauthorized JavaScript changes security
JavaScript code that is sent to the editor as part of a document is protected against unauthorized changes as follows:
When sending a document from the TONIC web service to the browser, each element containing a script is provided with a checksum attribute (hash)
containing a checksum of the script content calculated and encrypted on the server. The same applies to each module that can be inserted and
resolved in the document.
As soon as the document is saved in the editor, the current DOM is checked in the TONIC web service and all script checksums directly contained in
the document are validated, with an error message if some of the script contents do not match.
The hash includes a standard seed that can be customized via the scriptHashSeed=<string> ini entry.
If a document with invalid hash is sent to the TONIC Editor web service, the request fails with HTTP error 403 (Forbidden) and the error Invalid script
hash detected appears in the log. Additionally, a dump of the document content containing the incorrect hash is stored. The dump directory can be
customized using the invalidHashDumpDir=<path> ini entry.
The Title property of PartSelector and the Title, Id, and ParentId properties of Guide and Input Area entries, as well as
Metadata.DefaultDocumentName and Metadata.DefaultDocumentDescription, can only contain simple references to data nodes in the form
Serie M/ as a Jakarta EE application 6.26 25

Serie M/ System Modules
$x.y.instance(0) after this change, not a general JS expression. This could cause compatibility issues in documents that would use a more
complex JS expression in one of these properties.
3.2.1.5 M/TEXT Daemon Client module
The M/TEXT Daemon Client is a background process on the client and is currently available for Windows (mtextDaemonClient.exe).
The client allows the user to edit a document with the M/TEXT Editor, and to view template selection dialogs, document lists and print previews.
It is opened by supplying a URL generated by the 'Edit' function of the M/TEXT Integration Adapter. This can take place either 'remotely' (by sending a
JMS message) or locally (procedure call with command line parameter).
Once the editor window has been opened and then closed for the first time, the Daemon Client will remain active and visible as a tray icon. In this
state, the Daemon Client keeps a JVM and an initialized M/TEXT Client open as a background process. These will be put to use when additional
documents are opened, so that there is no time-consuming initialization required.
Although the Daemon Client is a Windows executable, internally it is the 'normal' M/TEXT Java client. mtextDaemonClient.exe is thus a starter
application for mtextDaemonClient.jar.
You can find information on installing this module in Chapter 7, Installing the M/TEXT Client.
3.2.1.5.1 Embedding the TONIC Editor in the DaemonClient
The TONIC Editor must be embedded in the DaemonClient via the Chromium engine.
There are situations in which it is necessary to set options in the Chromium engine. You can do this via the SystemProperty
kwsoft.chromium.switches.
If, for example, GPU acceleration in the Chromium engine causes problems on your computer, you can turn it off via an entry in
mtextDaemonClient64.vmoptions:
-Dkwsoft.chromium.switches=--disable-gpu
Serie M/ as a Jakarta EE application 6.26 26

Serie M/ System Modules
3.2.1.6 M/TEXT Offline Client module
This module offers an M/TEXT Client variation that, among other things, allows the user to access the M/TEXT Editor without an active connection to
the M/TEXT Server.
You can find information on installing this module in Chapter 7, Installing the M/TEXT Client.
3.2.1.7 M/TEXT Integration Adapter Webservice module
This module provides the integration adapter API in the form of a Webservice integrated into the EAR file.
This module is installed during installation of the Serie M/ Server, see Chapter 5, Installing the Serie M/ Server.
Properties available for the profile.properties file
Name Description Entry required
ini.IntegrationAdapter.technicalUser Login Id of an M/USER user to be used as a technical user for logging in to M/TEXT. No
ini.IntegrationAdapter.Password User password No
The password must be encrypted using the pwcrypt program. (Detailed
information about the encryption tool pwcrypt can be found in the
manual "Serie M/ Tools".
ini.IntegrationAdapter.MTextServer Prefix of the URL to be used to create the connection to the M/TEXT Client variant No
that is used in the integration adapter.
• M/TEXT Server-URL: http://<server>:<port>
• Daemon: mtxdc://
ini.IntegrationAdapter.require Authentification Flag that indicates whether the M/TEXT Integration Adapter Webservice module Yes
should work with a technical user or whether the login information is to be
transferred separately as a parameter of the program call when opening the
Webservice.
• true: the login information must be transferred with every method call.
Serie M/ as a Jakarta EE application 6.26 27

Serie M/ System Modules
Name Description Entry required
• false: a technical user is used. If this is the case, the entries
ini.IntegrationAdapter.TechnicalUser and ini.IntegrationAdapter.Password
are mandatory. (default)
3.2.1.8 Internal Connector (REST-Webservice) module
This module contains the server section of the Webservice communication layer.
This module is installed during installation of the Serie M/ Server, see Chapter 5, Installing the Serie M/ Server.
3.2.1.9 M/TEXT Batch-Adapter
This module provides a web service and web interface for creating, managing and monitoring high-volume batch jobs for document production. Note
that there is also a client application called Batch Processor, which is well suited e.g. if the specialist application writes XMLs for jobs to be executed to
the file system, since the Batch Processor can search and process the corresponding directory.
The batch adapter is available in two variants: one that uses Apache Kafka as the dispatching backend and one that uses an in-memory thread pool
for document dispatching.
Available properties for the profile.properties file (common properties for all variants of the batch adapter)
Name Description Specification required
ini.BatchAdapter.BatchAdapterMTextUrl URL to the M/TEXT Integration Adapter, e.g.https://[Server-Name]/ Yes
mtext-integration-adapter
ini.BatchAdapter.BatchAdapterMTextUser Login of the technical user in the M/TEXT Integration Adapter Yes
ini.BatchAdapter.BatchAdapterMTextPasswordEncrypted Password of the technical user in the M/TEXT Integration Yes
Adapter.
ini.BatchAdapter.BatchAdapterCustomPreprocessors Use of special preprocessors for the M/TEXT batch adapter. No
Please contact our consulting department.
Serie M/ as a Jakarta EE application 6.26 28

Serie M/ System Modules
Available properties for the profile.properties file (additional for Apache Kafka variant)
Name Description Specification required
ini.BatchAdapter.BatchAdapterKafkaBootstrapServers Name and port of the Apache Kafka bootstrap servers (from Yes
the context of the M/TEXT batch adapter), e.g. kafka:9092. Use a
comma as separator if there are multiple bootstrap servers, e.g.
kafka1:9092,kafka2:9092.
ini.BatchAdapter.BatchAdapterKafkaConnectServerUrl URL of the Apache Kafka connection server, e.g. http://[server- Yes
name]:8083
ini.BatchAdapter.BatchAdapterKafkaConnectBootstrapServers Name and port of the Apache Kafka bootstrap servers (from the Yes
context of the Apache Kafka connection server), e.g. kafka:9092.
Use a comma as a separator if there are multiple bootstrap
servers, e.g. kafka1:9092,kafka2:9092.
Available properties for the profile.properties file (properties for WildFly Security)
Name Description Specification required
ini.BatchAdapter.batch-adapter-wildfly.with-security Flag indicating whether to create a deployment Yes
descriptor with security settings for the M/TEXT Batch
Adapter product component.
NOTE: If the property is used and is set to true, the
other properties are mandatory.
ini.BatchAdapter.batch-adapter-wildfly.security-role User role in the application server to be used for the Yes
security entries in the deployment descriptor of the
EAR file for this product component.
ini.BatchAdapter.batch-adapter-wildfly.web-resource- Name that will be used for this resource. (e.g. batch). Yes
name The usage is optional.
The value of the variable is inserted into the web.xml
file in the web-resource-name element.
ini.BatchAdapter.batch-adapter-wildfly.security-auth- This property can be used to specify any name for No
method authentication methods and security realms.
To secure the Batch Adapter on Wildfly, a security method must be selected, such as BASIC auth or OIDC via KeyCloak. Wildfly must be configured
accordingly. Subsequently, a change must be made to the web.xml file.
Serie M/ as a Jakarta EE application 6.26 29

Serie M/ System Modules
EXAMPLE:
batch-adapter-wildfly.with-security=true
batch-adapter-wildfly.security-role=*
batch-adapter-wildfly.web-resource-name=mtext
batch-adapter-wildfly.security-auth-method=OID
Above settings will cause the following configuration to be added to the web.xml file:
<security-constraint>
<web-resource-collection>
<web-resource-name>mtext</web-resource-name>
<url-pattern>/*</url-pattern>
<http-method>GET</http-method>
<http-method>POST</http-method>
<http-method>PUT</http-method>
<http-method>DELETE</http-method>
</web-resource-collection>
<auth-constraint>
<role-name>*</role-name>
</auth-constraint>
</security-constraint>
<login-config>
<auth-method>OIDC</auth-method>
</login-config>
<security-role>
<role-name>*</role-name>
</security-role>
We can provide you with a complete example of a Batch Adapter secured with KeyCloak if required. Please contact us.
3.2.1.10 M/TEXT Client Jadice integration module
This module integrates the Jadice Viewer with the M/TEXT Client installation.
3.2.1.11 M/TEXT Compare Server module
This module provides a web application that can be used to compare output results created using M/TEXT.
Serie M/ as a Jakarta EE application 6.26 30

Serie M/ System Modules
3.2.1.12 M/TEXT Tools module
This module provides utilities for administration and automation of M/TEXT. It does so using a variety of Java libraries.
3.3 M/OMS Assembly
The RUN-AS value may no longer be used for the various *.security-auth-method properties. (See also Security methods)
Please create always a new profile-template.properties template before reassembling. If you are unable to do this, be sure to remove the
RUN-AS value from the existing template. (6.11 or smaller)
3.3.1 M/OMS modules
The following table lists the modules that can be assembled, as well as the properties to be used to do so in the profile.properties file.
Name Description installer.product Created installer.resource
M/OMS Server Standard M/OMS EAR server with WebGui, Integration Adapter moms ear, ini, ddl
Webservice, M/TEXT MFD resource adapter, server.ini, database
DDL script and application server specific configuration files
M/OMS Sender M/OMS Sender EAR, server.ini, database DDL script and sender ear, ini, ddl
application server specific configuration files
momscmd momscmd Commandline Tool start scripts, libraries and client.ini moms-momscmd bin, client-ini
M/OMS Post Processor Adds the M/OMS Post Processor EAR, including Oms mtext-moms-client ear
PostProcessor and OCL CommandHandler for delivery of input
documents to the M/OMS server or sender.
There are two alternative assembly tool components for this
purpose that provide alternative communication techniques. The
mtext-moms-client component communicates with the M/OMS
server via EJB and is used when both M/TEXT and M/OMS servers
are deployed in the same application server instance.
Serie M/ as a Jakarta EE application 6.26 31

Serie M/ System Modules
Name Description installer.product Created installer.resource
The mtext-moms-ext-client component communicates with
the M/OMS server via the REST interface and is used when the
M/TEXT and M/OMS server are deployed in different application
server instances.
CAUTION:
Only one of the two components may be assembled into the
same EAR.
M/OMS APIs Provides libraries, JavaDocs, examples and scripts for the M/OMS moms-api bin
API, M/OMS extension API, M/OMS PostProcessor API and the
M/OMS Integration Adapter.
M/OMS-API external client Provides libraries, environment scripts and client.ini for external moms-ext-client bin, client-ini
programs that use the M/OMS API.
M/OMS XF Provides start scripts, libraries and ressources xformats bin, client-ini
Examples Provides examples of M/OMS configurations, cover sheets, Java moms-samples bin
scripts and print scripts.
Custom-Classes Include custom JAR files in the EAR classpath. installer-custom-classes ear
3.3.1.1 M/OMS Server module
The M/OMS Server module creates the part of the EAR file containing both the M/OMS Server as well as the relevant DDL and INI fragments for
running M/OMS.
You can assemble only one of either the M/OMS Server or the M/OMS Sender in an EAR.
You will find information on installing the individual M/OMS Server components in Chapter 5, Installing the Serie M/ Server.
Properties available for the profile.properties file
Name Description Entry required
moms-server.tablespace-holder Tablespace in which the M/OMS DDL scripts create tables and indexes. No
moms-server.blob-tablespace-holder Tablespace in which the M/OMS DDL scripts create tables with BLOB values. No
Serie M/ as a Jakarta EE application 6.26 32

Serie M/ System Modules
Name Description Entry required
moms-server-database-common.sequence- The sequences used to generate new IDs can be created with an Increment No
increment-... Setting greater than one.
• input-id This reduces database access.
• split-id
• run-id
• collectfile-id
• printjob-id
• timed-stackrun-id
• timed-eraser-id
moms-server-engine-common.security-role User role on the application server that is to be used for security entries in the No
EAR file deployment descriptor for the product component M/OMS.
If a role name is specified for this property, the name of the role for
the property mdo-server-common.security-role and for mtext-server-
engine-common.security-role must be the same if these modules are also
assembled.
moms-server-engine-common.with-security Flag that indicates whether a deployment descriptor with security settings should No
be created for the M/OMS server product component.
If the value for this property is set to true, the value for the property
mtext-server-common.with-security and mdo-server-common.with-security
must also be set to true if these modules are to be assembled.
moms-api-rest-api.security-auth-method These properties can be used to specify any number of different names for No
authentication methods and security realms for each individual M/OMS web
moms-rest-api.security-auth-method application.
moms-integration-adapter-rest.security-auth-method
moms-api-rest-api.security-realm
moms-rest-api.security-realm
moms-integration-adapter-rest.security-realm
Serie M/ as a Jakarta EE application 6.26 33

Serie M/ System Modules
Name Description Entry required
moms-api-rest-api.security-domain Specifies the name of the security domain. If this property is configured, a WEB- No
INF/jboss-web.xml file is created with the specified security domain for the M/OMS
Cockpit backend API.
moms-server-engine-common.web-app-auth- These properties can be used to set default values for use with individual web No
method-default applications, provided that no value has been set via the web application specific
properties named above.
moms-server-engine-common.web-app-realm-default
If EJB method access is secured via the property moms-server-engine-
common.with-security=true, then the authentication data transferred via the
web authentication methods listed above will be used for the M/OMS EJB method
calls.
If no web authentication methods are set, the RUN-AS roll, set via the moms-
server-engine-common.security-role property, will be used.
moms-rest-security-auth-method If the parameter moms-server-engine-common.with-security is set to TRUE, No
this parameter configures how the role is transferred to the application server.
moms-receiver-service-rest.security-auth-method Property for the custom REST service of the M/OMS PostProcessor API. No
ini.M/OMS.cluster Determines whether or not M/OMS is operated in cluster mode. Yes
ini.M/OMS.MuserDatasourceJndiName Provides the JNDI name that is defined for the M/USER data source in the No
application server.
ini.M/OMS.DBSchema Provides the name of the database schema in which the M/OMS tables are No
archived.
ini.M/OMS.DatasourceJndiName Provides the JNDI name that is defined for the M/OMS data source on the No
application server.
ini.M/OMS.deleteChunkSize Provides the technical transaction size when deleting data records. No
ini.M/OMS.MuserSchemaName Provides the name of the database schema in which the M/USER tables are No
archived.
Properties available for the profile.properties file (MSSQL only)
Name Description Entry required
moms-server-mssql.support-sequence indicates wether the Microsoft SQL server supports sequences. Yes
ini.M/OMS.MssqlSequenceTableIncrement Specifies the default increment for IDs generated and stored in the sequence Yes
tables used for Microsoft SQL Server versions which do not support sequences.
Serie M/ as a Jakarta EE application 6.26 34

Serie M/ System Modules
3.3.1.2 momscmd module
The momscmd module is a M/OMS Client via which the command line is opened. It controls administrative functions for M/OMS, such as starting and
stopping stacks.
To authenticate momscmd on the M/OMS Server, you have to configure a technical user in the client's Ini file (client.ini).
You can find information on installing this module in Chapter 8, Installing M/OMS API Client Applications.
Properties available for the profile.properties file (all application servers)
Name Description Entry required
moms-ext-client.appserver-client-classpath Comma separated list of full paths for individual Java libraries (Jar files) for the Yes
application server's clients. The paths are required at client runtime.
See Section 12.3.1, “Which client libraries do I need for my application server?”.
clientini.M/OMS|MomsApi.technicaluser.loginId Login Id for the technical user in M/USER, which is generated in the Client Ini-file. Yes
clientini.M/OMS|MomsApi.technicaluser.password Technical user's password. Yes
The password must be encrypted using the pwcrypt program. (You can
find detailed information on the pwcrypt encryption tool in the manual
"Serie M/ Tools".
Properties available for the profile.properties file (for Wildfly)
Name Description Entry required
moms-ext-client-wildfly.moms-server-hostname M/OMS server host name Yes
moms-ext-client-wildfly.moms-server-port M/OMS server remoting port that momscmd is to communicate with. Yes
moms-ext-client-wildfly.application-user-name JBoss application user name that the momscmd uses for authentication on the Yes
server
moms-ext-client-wildfly.application-userpassword JBoss application user's password Yes
Serie M/ as a Jakarta EE application 6.26 35

Serie M/ System Modules
3.3.1.3 M/OMS Client module
The M/OMS Client module provides the M/TEXT system with the interface used to send data to M/OMS via the oms printer. These components contain
the Oms PostProcessor and OCL CommandHandler for delivery of input documents to the M/OMS Server or Sender.
You can find information on installing this module in Chapter 8, Installing M/OMS API Client Applications.
3.3.1.4 M/OMS API module
This module provides libraries, JavaDocs, examples and scripts for the M/OMS API, M/OMS extension API, M/OMS PostProcessor API and the M/OMS
Integration Adapter.
You can find information on installing this module in Chapter 8, Installing M/OMS API Client Applications.
3.3.1.5 M/OMS API external client module
This module provides libraries, environment scripts and client.ini for external programs that use the M/OMS API.
You can find information on installing this module in Chapter 8, Installing M/OMS API Client Applications.
Properties available for the profile.properties file (all application servers)
Name Description Entry required
moms-ext-client.appserver-client-classpath Comma separated list of full paths for individual Java libraries (Jar files) for the Yes
application server's clients. The paths are required at client runtime.
For JBoss 7.1.1 final, for example, the path can be found under Windows c:/
Programme/jboss-as-7.1.1.Final/bin/client/jboss-client.jar.
ini.M/OMS|IntegrationAdapter.requireAuthentication Controls calling of the integration adapter. Yes
FALSE=user name/password must be transferred with every call.
If Webservice is in use, this entry must be included in the server.ini,
along with the Java API in the Ini referenced by the client.
Serie M/ as a Jakarta EE application 6.26 36

Serie M/ System Modules
Properties available for the profile.properties file (for Wildfly)
Name Description Entry required
moms-ext-client-wildfly.moms-server-hostname M/OMS Server host name Yes
moms-ext-client-wildfly.moms-server-port M/OMS Server remoting port that the M/OMS Client is to communicate with. Yes
moms-ext-client-wildfly.application-user-name JBoss application user name to be used for authentication on the M/OMS Server. Yes
moms-ext-client-wildfly.application-user-password JBoss application user's password Yes
3.3.1.6 Example modules
This module provides examples of standard M/OMS configurations, cover sheets, Java scripts and print scripts.
3.4 Assembly of CloudStorage
This module provides the libraries required for integrating and using cloud storage services.
The following table lists the modules that can be assembled, as well as the properties to be used for the profile.properties file.
Name Description installer.product Created
installer.resource
AWS S3 Client Java client for accessing AWS S3 storage moms-cloudstorage-s3 ear
Google Client Java client for accessing Google Cloud moms-cloudstorage-gcloud ear
Azure Client Java client for accessing Azure moms-cloudstorage-azure ear
For more details, see the “Integration and Use of Cloud Storage” chapter in the M/OMS Administration Manual.
Serie M/ as a Jakarta EE application 6.26 37

Serie M/ System Modules
3.5 M/OMS DO Assembly
The following table lists the modules that can be assembled, as well as the properties to be used to do so in the profile.properties file.
Name Description installer.product Created installer.resource
M/OMS DO Server Standard M/OMS DO Server EAR with WebGui, server.ini, mdo ear, ini, ddl
database DDL script and application server specific configuration
files
3.5.1 M/OMS DO Server module
The M/OMS DO Server module creates the part of the EAR file containing both the M/OMS DO Server and the relevant DDL and INI fragments for
running M/OMS DO.
Properties available for the profile.properties file
Name Description Entry required
mdo-server-common.mtext-technical-user-password Technical user's password Yes
The password must be encrypted using the pwcrypt
program. (Detailed information about the encryption tool
pwcrypt can be found in the manual "Serie M/ Tools".
mdo-server-common.enclosure-control-mode Defines control of enclosures. No
mdo-server-common.configuration-url Directory to the M/OMS DO configuration file (\\Configuration No
\moms.mdo.conf.xml)
mdo-server-common.providers-configuration-url Directory to the M/OMS DO postal provider configuration file (\ No
\Configuration\moms.mdo.providers.conf.xml).
mdo-rest-api.security-realm M/OMS DO Cockpit REST web application can be composed with any No
authentication methods set in web.xml login-config. The realm name
can also be set. Both can be set independently of the enabled EJB
security.
Serie M/ as a Jakarta EE application 6.26 38

Serie M/ System Modules
Name Description Entry required
mdo-server-common.with-security Flag that indicates whether a deployment descriptor with security No
settings should be created for the M/OMS DO server product
component.
If the value for this property is set to true, the value for the
property mtext-server-common.with-security sowie für moms-
server-engine-common.with-security must also be set to true
if these modules are to be assembled.
mdo-server-common.security-role User role on the application server that is to be used for security No
entries in the EAR file deployment descriptor for the product
component M/OMS DO. (Default=mtextrole)
If a role name is specified for this property, the name of the
role for the property mtext-server-common.security-role and
moms-server-engine-common.security-role must be the same
if these modules are also assembled.
mdo-server.datasource-section-momsdo Ini section entry from which the data source settings for access to the Yes
M/OMS DO database are read.
Generally M/OMS DO use the Datasource-Section
[Datasource|SerieM].
mdo-server.datasource-section-momsdo-ds-name Data source entry for access to the M/OMS DO database. Yes
mdo-server.datasource-section-momsdo-schema M/OMS DO database schema name No
mdo-server.datasource-section-moms Ini section entry from which the data source settings for access to the No
M/OMS database are read.
If not specified M/OMS DO uses the M/OMS Datasource-
Section.
mdo-server.datasource-section-moms-ds-name Data source entry for access to the M/OMS database No
mdo-server.datasource-section-moms-schema M/OMS database schema name No
mdo-server.db-update-chunksize Sets the maximum number of requests that can be sent to the No
database in a bundle.
mdo-server.tablespace-holder Tablespace name No
mdo-server.blob-tablespace-holder Tablespace in which the M/OMS DDL scripts create tables with BLOB No
values.
Serie M/ as a Jakarta EE application 6.26 39

Serie M/ System Modules
Name Description Entry required
mdo-server.track-jdbc-operations.mandatory Ability to write information about JDBC method calls to the log file. No
mdo-rest-api.datasource-section-muser Name of the ini section for the data source configuration for accessing No
the M/User database.
mdo-rest-api.datasource-section-muser-ds-name Data source entry for access to the M/USER database. Yes
mdo-rest-api.datasource-section-muser-schema M/USER database schema name No
ini.M/OMS\\.DO|Client|Communication|EJB.NamingURLs JNDI naming service URL Yes
ini.M/OMS\\.DO|GUI.CustomViewConfiguration Entry of the directory in which the configuration file config.xml, used to Yes
define the customer-specific view, is saved.
clientini.M/OMS\\.DO|Client|Communication|EJB.NamingURLs JNDI naming service URL Yes
ini.M/OMS\\.DO|AmServer|Cert.Username or ini.M/OMS\\.DO| user name No
AmServer|Prod.Username
The differentiation between Prod or Cert is defined with the
entry B2BTESTCASE within the M/OMS DO configuration.
ini.M/OMS\\.DO|AmServer|Cert.Password or ini.M/OMS\\.DO| Password encrypted with pwcrypt No
AmServer|Prod.Password
The Password parameter must be set if the Username
parameter is set.
If the default user name is to be used, the parameter can be
set without the Username parameter.
You find the M/OMS DO installation described in Chapter 9, Installation and Configuration of M/OMS DO.
3.6 Integrating Third-Party Systems
You can expand the functionality of the Serie M/ by integrating third-party systems.
Serie M/ as a Jakarta EE application 6.26 40

Serie M/ System Modules
3.6.1 Translation Service
You can have document content and user interface elements for the M/TEXT TONIC User Editor in M/Workbench and M/TEXT TONIC Content Hub
translated automatically. To do this, you must connect a translation service to the Serie M/.
3.6.1.1 Prerequisite
DeepL and other AI systems supported by the LangChain4j library, such as OpenAI, are supported. To use the automatic translation feature, you must
have a valid license from a translation service.
3.6.1.2 Set up
Integration into the Serie M/ takes place at the following points:
1. Specify which translation service is used in the file profile.properties:
ini.TONIC.TranslationService.TranslationProvider=DeepL|LangChain
2. Specify the translation service's API key in the profile.properties file when using DeepL:
ini.TONIC.TranslationService.DeepL.APIKey=<deepl-api-key>
When using other AI systems supported by the LangChain4j library, you must also specify the model to be used:
ini.TONIC.TranslationService.LangChain.APIKey=<openai-api-key>
ini.TONIC.TranslationService.LangChain.ModelID=<openai-model-name>
3. You can provide a glossary for translations using DeepL:
ini.TONIC.TranslationService.DeepL.GlossaryID=<glossary-id>
4. For the translations supported by LangChain4j, there is an entry in the M/TEXT configuration file mtext.conf.xml (Translation Service – LangChain4j
Configuration – Translation Prompt). In this field, you can specify the prompt used for the translation. If you do not make any changes, the default
prompt will be used. For more details, see the manual 'M/Workbench for M/TEXT - Administration and Configuration'.
Serie M/ as a Jakarta EE application 6.26 41

Serie M/ System Modules
The entries can be modified in the server.ini configuration file after assembly. However, this approach is not recommended.
[TONIC|TranslationService]
TranslationProvider=DeepL|LangChain
[TONIC|TranslationService|DeepL]
APIKey=<deepl-api-key>
GlossaryID=<glossary-id>
[TONIC|TranslationService|LangChain]
APIKey=<openai-api-key>
ModelID=<openai-model-name>
3.6.2 Search-Engine
You can set up a full-text search for the TONIC User Editor and M/TEXT TONIC Content Hub, and a reference search for M/TEXT TONIC Content Hub.
In both cases, you need a search engine instance: either ElasticSearch or OpenSearch. M/TEXT requires all indices privileges in the search engine
instance.
Furthermore, the following entries are required in the server.ini file:
[Tonic|ContentHub|ReferenceSearch]
EngineURL=<URL>
AuthMode=NONE | BASIC | BEARER | ELASTIC_APIKEY | ELASTIC_OAUTH_CLIENT_CREDENTIALS
AuthUser=<user>
AuthPass=<password>
AuthToken=<token>
IndexNamePrefix=<prefix>
In EngineURL, specify the URL of the search engine instance that you want to use. In IndexNamePrefix, specify a prefix to be used for the indexes of the
content hub instance (for example, contenthub-ref-search). In AuthMode, specify the method of authentication to the search engine. The following list
provides details about the possible values:
• NONE - no authentication
• BASIC - Login with user and password. Enter these under AuthUser and AuthPass.
• BEARER - Use of OAuth Bearer Token / Service Token
Tokens are created and renewed in the search engine. You enter the token under AuthToken.
Serie M/ as a Jakarta EE application 6.26 42

Serie M/ System Modules
Information on creating tokens in ElasticSearch can be found here: https://www.elastic.co/guide/en/elasticsearch/reference/current/
security-api-get-token.html und https://www.elastic.co/guide/en/elasticsearch/reference/current/security-api-create-service-token.html
• ELASTIC_APIKEY
This option is only available for ElasticSearch. The creation and renewal of “Api Keys” is done in the search engine. You enter the “Api Key” under
AuthToken.
Instructions for creating “Api Keys” in ElasticSearch can be found here: https://www.elastic.co/guide/en/elasticsearch/reference/current/
security-api-create-api-key.html
• ELASTIC_OAUTH_CLIENT_CREDENTIALS
This option is only available for ElasticSearch. Client credentials for OAuth are created and renewed in the search engine. You enter these under
AuthUser and AuthPass.
Instructions for creating client credentials for OAuth in ElasticSearch can be found here: https://www.elastic.co/guide/en/elasticsearch/
reference/current/security-api-get-token.html
3.6.3 Semantics
You have the option to have texts checked for grammatical and semantic accuracy in the TONIC User Editor and Content Hub Editor. To this end, there
is an interface with the company semantics, which specializes in linguistic text analysis. The actual installation and configuration of the solution is not
®
handled by kwsoft , but is a paid service provided by semantics.
3.6.3.1 Prerequisite
The prerequisite for using the semantic text analysis and grammar check tool is the purchase of a corresponding package from semantics. In addition
to a basic package, there are also various extensions available that enable more extensive checks. Please contact our sales department for more
information.
Serie M/ as a Jakarta EE application 6.26 43

Serie M/ System Modules
3.6.3.2 Connecting
After purchasing a package for semantic text analysis and grammar checking, integration within Serie M/ takes place in the following places:
1. Specify the URL provided by semantics in the file profile.properties:
ini.Tonic.SemanticsTextAnalysis.url=<url>
2. Specify the URL provided by semantics in the file wb.ini:
[Tonic|SemanticsTextAnalysis]
url=<url>
3. Configuration via entries in the default.editor.layout.xml or default.contenthub.layout.xml (see manual 'M/TEXT TONIC - Text administration').
Serie M/ as a Jakarta EE application 6.26 44

4. General Requirements and Notes
on the Installation of Serie M/
Modules
4.1 Preparing to Install the Application
Server
4.1.1 Setting up the database
You have to create a database user with local database admin rights (create, read, update, delete
and alter) and ensure that this user has access to the database. In addition you must have a
database schema ready within which to create the necessary tables.
Have a user name and password ready for the installation.
Note on PostgreSQL database in context of create a database schema:
Please only use lower case letters for the name of the schema. When creating a schema
using the' New Schema' dialog in the pgAdmin, the name is automatically surrounded
by "" when upper case letters are used, meaning that case-insensitive access is not
possible at a later time. In turn, this causes errors when creating database objects and
accessing these objects from the Serie M/.
If the SEARCH_PATH has to contain more than one schema name, the schema with
tables for M/OMS and M/OMS DO must be the first schema in the database user’s
SEARCH_PATH!
4.1.1.1 Create the database tables
1. Use the relevant SQL scripts within the target/ddl/<Name of the product> directory to create
the required tables and triggers within your database.
For a new installation, use scripts with create in the name. Use update scripts for an update
installation.
When installing M/OMS DO, the script all_create.sql must be executed in addition to
the script all_data.sql.
- If automatic schema updating is deactivated in M/OMS, the database script
create_moms_parameters.sql can be used to create columns for M/OMS
parameters in the table MOMS_SPLIT_DOC.
Serie M/ as a Jakarta EE application 6.26 45

General Requirements and Notes on the Installation of Serie M/ Modules
2. Ensure that all placeholders left over from the assembly process have been replaced.
Placeholders may be present in some scripts in the format ${Placeholder-name}. To make
this easier, search for the character sequence ${ in a text editor.
3. Optimize the settings for the MOMS_RESOURCE table for saving document files as BLOBs.
If necessary, set additional specific settings for your database system, as described under
Section 4.3, “Special Database Settings”.
4. Make sure you have enough physical storage (see also Section 4.3.7, “Calculating physical
storage space for M/OMS”)
5. Execute the database scripts for all product components to be installed (M/USER, M/TEXT,
M/OMS,M/OMS DO)
If you are using Oracle, you should check in advance whether, when entering the length
of type varchar2 table columns, you need to use the Byte or Character semantic. To
do this, add "CHAR" to the DDL script after the column length or set the Oracle Server
or Session Parameter NLS_LENGTH_SEMANTICS. Use of the Byte semantic can, in
combination with multi-byte character sets (e.g. UTF-8), mean that fewer characters can
be entered than were originally defined for the length.
4.1.2 Setting up the Java Runtime Environment
Installing a supported Java Runtime Environment is a prerequisite both for the server(s) and for
the clients and work stations on which the administration programs are to be run.
Please note the supported Java Versions - you can find a list in the reference 'Supported
Platforms and Versions'.
Remember that applications released for Java in 64 Bit do not automatically run on 32
Bit and vice versa. You may have to install the Java Runtime Environment on the system
in both 64 and 32 Bit.
4.1.3 Server system user
The operating system user for the server hardware which executes the application server must
have adequate access rights for the following areas:
Resource Required by modules
Printer/Printer Queues M/OMS Server
Network M/TEXT Server, M/OMS Server
Full access to the application administration M/TEXT Server, M/OMS Server
directory (Serie M/ Home directory)
4.1.4 Setting up the application server
• Your desired application server must be installed on the server hardware and be capable of
starting without errors.
Serie M/ as a Jakarta EE application 6.26 46

General Requirements and Notes on the Installation of Serie M/ Modules
• A server user must be set up, under which the Serie M/ System is executed on the application
server. This user must have the right to communicate via RMI and JMS.
In JBoss, use the files standalone-XXX.xml and/or domain.xml to define the
application server roles for the hornetq-server. Users with these roles are allowed
to carry out actions within the messaging subsystem. Guest is the role entered as a
standard. If you keep the standard settings, you are assigning a guest role to the JMS
messaging user.
Have a user name and password ready for the installation.
4.1.5 Setting up a version control system
• You must first install the version control system of your choice.
• You must also have set up a user with read rights for this version control system in order to
install Repository Synchronization, which is used by the Serie M/ Server to check out resources
to be synchronized.
• You must also install a client for the VCS to be used on the M/TEXT Server(s) (e.g. SVN client
with svn.exe).
Make sure you have both the connection data for the VCS as well as the user name and
password prepared at the time of installation.
4.1.6 Establish client/server and server/server
communication
Depending on the installation scenario, there are a variety of communication options for
communication between the clients and the server or between servers.
Establish communication between computers using the following communication protocols:
• HTTP (if using the modules M/TEXT Web UI, M/TEXT Integration Adapter Webservice, M/TEXT
Integration Adapter Web application and M/OMS Cockpit between client and server, also when
using Webservice communication between client and server)
• RMI (when using RMI communication between M/Workbench and the client and server, and
between servers if clusters are in use)
• JMS (when using M/Workbench and the M/TEXT Daemon Client, between client and server in
each case, also between servers if clusters are in use)
• Access to the version control system from M/Workbench and from the M/TEXT Server(s) (when
using Repository Synchronization)
Serie M/ as a Jakarta EE application 6.26 47

General Requirements and Notes on the Installation of Serie M/ Modules
4.2 Note on the Configuration Files (Ini
Files)
4.2.1 Declaration and use of placeholders
In the Serie M/ system, configurable values are mostly announced using entries in the Ini-
files. Static values are entered directly (or generated by the Assembly Tool in the Ini-file
template), however, it is also possible to use placeholders as values in individual entries. These
placeholders are then filled with current values from the system at runtime.
Placeholders with the format ${Placeholder} can be entered into the Ini-file:
[Section]
Path=${CSHome}/...
There are two ways to define values for replacing placeholders in the runtime system.
• Using an Environment-Variable for the executing system:
Windows example
set CSHome=D:\SerieM
• Using the Java- runtime parameter. The placeholder name must be set in front of kwsoft.env.:
Example for opening an Serie M/ Client started directly with the
Java VM:
java -classpath=... -Dkwsoft.env.CSHome=D:\SerieM de.example.Main
Java runtime parameters that need to be available for the Serie M/ System are configured in
the application server using application server instruments, for example via an administration
console or in JBoss 7 directly using the JBoss start parameter.
4.2.2 Configuration of the Ini-file path
Every Serie M/ Java module (both clients and servers) reads its settings from an Ini-file. The path
to this Ini-file is communicated to the Java runtime system using the mechanism described
above:
• Either via the Serie M/ environment variable:
set SerieM=D:\SerieM\ini\server.ini
• Or via the Java runtime parameter kwsoft.env.globalcontext:
Example for opening a Serie M/ client started directly with the
Java VM:
java -classpath=... -Dkwsoft.env.globalcontext=D:\SerieM\ini\server.ini
... de.example.Main
Serie M/ as a Jakarta EE application 6.26 48

General Requirements and Notes on the Installation of Serie M/ Modules
4.3 Special Database Settings
4.3.1 Shared (XA-) transactions
In certain situations, M/OMS requires an XA-capable data source. If a XA-capable data source is
necessary, depends on the one hand from the used application server, on the other hand from
the usage of further data sources through the SQL-Splitter-Extension. The extension is called in a
transaction in which the entries for the split targets in the database are stored as well.
If the SQL splitter extension uses the M/OMS server datasource, no XA datasource is required.
If the SQL splitter extension uses a different datasource, it must be an XA datasource. This also
applies to other SQL splitter extensions with other datasources.
4.3.2 Oracle data source
For Oracle versions earlier than 10.1.0.2m the OCI JDBC driver (jdbc:oracle:oci) must be used in
the data source as the thin driver (jdbc:oracle:thin) causes errors with BLOBs larger than 4KB (see
also section "Datasource" for the server in question).
4.3.3 IBM DB2 page size
When using many indexed M/OMS parameters, stack run parameters, or collectfile parameters,
you may have to select a larger page size for the database or a larger tablespace, as otherwise
no additional columns can be created for the tables MOMS_SPLIT_DOC, MOMS_STACKRUN or
MOMS_COLLECTFILE.
4.3.4 Index for columns in the MOMS_SPLIT_DOC
table
Creating database indexes for relevant columns in the MOMS_SPLIT_DOC table can increase
the speed of document selection if indexed parameters, that is M/OMS parameters created as
columns in the table MOMS_SPLIT_DOC, are used for the following actions:
• document selection conditions for stacks or erasers
• sorting document selection in stacks
• as filters in the WebGui
• by applications that select documents using the M/OMS-API
SQL statement on generating an index for the M/OMS parameter
KW_MEDIUM:
create index KW_MEDIUM_IDX on MOMS_SPLIT_DOC (KW_MEDIUM);
Serie M/ as a Jakarta EE application 6.26 49

General Requirements and Notes on the Installation of Serie M/ Modules
Before generating a database index, please check which indexes have already been
created by execution of the M/OMS SQL scripts.
Detailed information can be found in the chapter "Indexes for database columns" in the
manual 'Configuring and Administrating of M/OMS'.
4.3.5 Data source connection pool size
There are a series of resources created in M/Workbench that are relevant to M/OMS and are
described in the M/TEXT database. This includes the M/OMS configuration files, cover sheets,
fonts, Java scripts and other resources. M/OMS loads this data when the program is started.
As the resources named above are loaded from the M/TEXT database, as well as the M/TEXT
modules during rendering, it may be necessary to adjust the size of the connection pool for the
M/TEXT data source.
One data source connection is used for rendering during every parallel stack run. In addition,
various M/OMS modules require a short-term connection to load resources such as the M/OMS
configuration file.
The M/TEXT data source is used not just by the M/TEXT Server but also by the
M/OMS MFDRessourceAdapter. It is thus important to take the size of the M/OMS
MFDRessourceAdapter pool into account when defining the size of the connection pool.
The size of the connection pool for the database connections used by the M/OMS Server can be
estimated as follows:
• One connection per M/OMS WebGUI session,
• One connection for each parallel stack starter and one connection for each parallel stack
(online stacks do not require a connection between Timeouts).
• One connection for each receiver and splitter. The number of EJBs that can be active
simultaneously depends on the application server specific settings for the maximum pool
size for (message driven) EJBs that can be reached by mass parallel delivery of documents to
M/OMS.
• Additional (short term) connections (e.g. printing collect print files, M/OMS API calls, file display
in the M/OMS WebGUI, deleting documents and stack runs and activating new configurations).
4.3.6 Saving document files in M/OMS
The document files (MFD, Controljob, print files) are saved as BLOBs (binary large objects) in the
RESOURCE_DATA column of the MOMS_RESOURCE table. MFDs and Controljobs are compressed
as a default.
There are different optimization options available for improving performance when accessing
this data, depending on the database in use:
• In Oracle and IBM DB2, BLOBs up to a certain size can be saved in the table if desired (keyword
for Oracle: Disable Storage In Row, DB2: Inline).
• The BLOB column or table can also be stored in a separate tablespace, for which you can
configure a different page size. This depends on the size of your documents.
Serie M/ as a Jakarta EE application 6.26 50

General Requirements and Notes on the Installation of Serie M/ Modules
• After deleting many documents, it may be necessary to reorganize the tablespace in the event
that saving takes longer for new documents.
• For the SAP HANA database, the THRESHOLD argument can be adjusted to control up to which
size data should be stored in the memory.
4.3.7 Calculating physical storage space for M/OMS
There are too many important customer specific factors for us to accurately calculate the storage
space required by M/OMS on the database and the hard drive, however there are factors that
allow for rough calculations:
• Number of documents
• Number of document pages
• Number of split targets
• Number of M/OMS parameters
• Type and number of resources generated by stack runs, such as MFDs, stack control jobs and
(batch) print files
• Retention period for documents and stack runs
• Database in use
• Whether resources are saved on the database or the hard drive
• Non-linear increase in size regarding the pages in compressed resources such as control jobs
and MFDs
You can use the following information to estimate the actual physical storage space required:
| Pos | Resource                   | Unit                           | KB    |
| --- | -------------------------- | ------------------------------ | ----- |
| A   | Input document (MFD)       | Page                           | 0.7   |
| B   | Input control job (MCJ)    | Page                           | 0.3   |
| C   | Split control job (MCJ)    | Page                           | 0.3   |
| D   | Stack control job          | Page                           | 0.5   |
| E   | Print file Postscript      | Page                           | 30    |
| F   | Print file PCL             | Page                           | 15    |
| G   | Print file PDF             | Page                           | 4     |
|     |                            |                                |       |
| H   | Input document data record | Document                       | 0.1   |
| I   | Split document data record | Split target                   | 1 *   |
| J   | Stack run data record      | Stack, parallel stack, reprint | 6.5 * |
stack
| K   | Collectfile data record | Collect print file         | 460 * |
| --- | ----------------------- | -------------------------- | ----- |
| L   | Printjob data record    | Print a collect print file | 471   |
*) You must use the customer specific M/OMS, stack run and collectfile parameters to calculate
the size of the data record for every split document, collect print file and stack run. These depend
Serie M/ as a Jakarta EE application 6.26 51

General Requirements and Notes on the Installation of Serie M/ Modules
on data type, for example for Oracle for Boolean, Integer, Long and Float 22 Byte, for Timestamp
11 Byte, and for Character the length entered - although these numbers may also vary.
The requirement for a data record for the MOMS_RESOURCE table is, in the tables above,
calculated with the resources in question.
Example calculation:
Assume 1000 input documents per day, each with two split targets and 10 pages.
Customer specific M/OMS parameters are in use, with a total of 0.5KB. There are two
stacks running, one of which generates PDF output, the other generates PCL output.
The PCL output is saved for reprinting the stack control job, and three parallel stacks
are started. A collect print file is printed once per day. Documents are deleted once a
month.
(For simplicity, in this example we provide the position in the table instead of the values
listed above.)
Input size-/Database split-Documents and stackrun resources- =
(( (A + B + (Number of split targets * C) + D + G) * Number of pages +
H + (Number of split targets * (I + customer specific M/OMS-Parameters))) *
Number of documents per day +
J * (Number of stacks + Number of Parallel-Stacks) + K + L) *
Storage time in days
Size of collect print files in file system =
F * Number of pages * Number of documents per day * Storage time in days
Results: in this example, you have to reserve at least 2 GB for the database and at least
4.5 GB of memory in the file system.
4.4 Configuration of Service-Pools
For certain services and service clients, pools are used to avoid having to create new instances
for each request. The existing services for which pools are used and can be configured are listed
in the following table.
This table shows the specific service names required for the configuration and for which ini file
they can be used (client.ini or server.ini).
Please note that the pool sizes should only be limited for the purpose of limiting
memory consumption if more memory cannot be provided. The limit should not be set,
for example, to limit the number of database connections used simultaneously or to
limit the use of other pooled instances.
Service Service name Available in Available in JEE- Quarkus
server.ini client.ini Server
REST Service ReceiverClientRest v v v v
Client of M/OMS
PostProcessor API
Splitting of input Splitter v - - v
documents
Providing resources MtextResourceProvider v - v v
from the M/TEXT
resource database
Access to server ClusterManager v - - v
nodes in the cluster
Serie M/ as a Jakarta EE application 6.26 52

General Requirements and Notes on the Installation of Serie M/ Modules
Service Service name Available in Available in JEE- Quarkus
server.ini client.ini Server
Rendering of MFDDocumentProcessorFactory v - - v
documents, analysis
of attachments,
merging of parallel
batch print files
The following properties and the resulting ini parameters can be entered in the profile.properties
file. If the parameters are intended for client.ini, replace ini with clientini. Service name is to be
replaced with the service name specified in the table above for a service/module.
• ini.M/OMS|Servicename|Pool.maxTotal
Maximum number of objects in the pool, both available and used objects.
For details see:
https://javadoc.io/static/org.apache.commons/commons-pool2/2.2/org/apache/commons/
pool2/impl/BaseGenericObjectPool.html#setMaxTotal(int)
• ini.M/OMS|Servicename|Pool.minIdle
Target minimum number of available objects.
For details see:
https://javadoc.io/static/org.apache.commons/commons-pool2/2.2/org/apache/commons/
pool2/impl/GenericObjectPool.html#setMinIdle(int)
• ini.M/OMS|Servicename|Pool.maxIdle
Aimed for maximum number of available objects.
For details see:
https://javadoc.io/static/org.apache.commons/commons-pool2/2.2/org/apache/commons/
pool2/impl/GenericObjectPool.html#setMaxIdle(int)
Serie M/ as a Jakarta EE application 6.26 53

5. Installing the Serie M/ Server
This chapter describes the installation of the Serie M/ server on various application servers as
well as some basic concepts and approaches for deployment with Quarkus. The necessary steps,
system requirements and configuration options are explained to ensure smooth integration
into the respective environment. It also describes the necessary settings for the M/TEXT Server,
M/OMS Server and M/OMS DO Server modules.
Detailed information on operating the Serie M/ under Quarkus can be found in the
manual 'Serie M/ with Quarkus'.
Depending on the installation scenario, different application servers must be started with
different Serie M/ module configurations.
In each case, you should configure the JEE resources (data sources, JMS, etc.) on each application
server for the module that is going to be run from that server. Each individual segment in this
chapter identifies which resources must be installed for the Serie M/ module in question.
5.1 General Installation Steps
5.1.1 Prepare the Serie M/ home directory
Before installing the Serie M/ module, you must have set up an application server using a version
supported by the program.
1. At runtime, the Serie M/ Server will require access to a directory in which the configuration,
data and work files have been archived. To this end, an Serie M/ Home Directory is
provided for the application server. The path to this directory will be supplied to the
application server later using the Java runtime parameter kwsoft.env.CSHome. It is labeled
${CSHome} in the following sections.
Possible directories include /opt/serie-m/ under Unix/Linux, or, for example D:
\SerieM\ under Windows.
2. Create the ${CSHome}/server directory
3. Create the ${CSHome}/server/data directory and copy the directory target/bin/mtext-client/
data/spell to ${CSHome}/server/data/spell
4. Create the ${CSHome}/server/ini directory and copy the file target/ini/server.ini to it
5.1.2 Notes on installing the M/TEXT Server module
5.1.2.1 Preparing repository synchronization
Text resources and configuration files are transported via a version control system (VCS) from
M/Workbench to a resource store on the Serie M/ Server. This repository synchronization
Serie M/ as a Jakarta EE application 6.26 54

Installing the Serie M/ Server
procedure accesses an installed Apache ANT on the server in order to check out resource stores
from the VCS. In addition, there must be a VCS client installed on the server that matches the
current version control system installed.
You will find more information on setting up repository synchronization under
Section 6.6, “Setting Up Repository Synchronization”.
5.1.3 Notes on installing the M/OMS Server module
5.1.3.1 File system
The M/OMS Server requires a file system for saving collect print files and other files, which are
created and read by specific modules as output or temporarily.
If M/OMS is run in a cluster whose individual nodes run on separate operating systems, the file
system must be available to all nodes and shared so that the M/OMS Server can access all nodes
in all directories and files.
If M/OMS is run in a container environment or in the cloud, there may be other storage systems
available (e.g. Amazon S3) that can be embedded into the container or the operating system
using special drivers. These can be used if they allow M/OMS transparent access via the Java IO
System. Whether or not this is the case must be tested for each individual storage system. It may
be the case that the performance of read and write operations is not adequate for satisfactory
M/OMS performance, e.g. when creating large collect print files in a stack run. In this case, it is
best to test the use of local file systems (on the computer or in the network) via the operating
system.
5.1.3.2 Application server as a Windows service
If the application server deployed in M/OMS is run as a Windows service, the user under whose
name the server runs must have access to the printer in order to be used by M/OMS and also on
the directory shared in cluster operations for the batch print file.
5.1.4 Further notes
• Access to database tables takes place via JEE data sources that are configured on the
application server. It is important that you configure different data sources for M/Text, M/OMS
and M/User on your application server. Database connections from a data source's connection
pool cannot be exchanged between Serie M/ product components for technical reasons.
Depending on the application server and the use of additional data sources by the SQL Splitter
Extension, you may need an XA-capable data source for M/OMS, which is operated by an XA-
capable JDBC driver. (see Section 4.3.1, “Shared (XA-) transactions”)
• You can find information on running the Serie M/ using a single sign-on scenario in the manual
'Single Sign On with Serie M/' and in the Programmer's Manual 'M/TEXT Interfaces'.
Serie M/ as a Jakarta EE application 6.26 55

Installing the Serie M/ Server
5.1.4.1 Notes on cluster operation within Serie M/
5.1.4.1.1 Interdependency with M/TEXT
M/OMS registers with the M/TEXT notification client at every deployment and at server
start, so that it can receive notification when the M/OMS configuration file is updated
and reactivated.
If M/OMS and M/TEXT are run on different server instances and use different JMS
resources for the M/TEXT notification client (e.g. no cluster), then messages must
be forwarded using an application server specific store-and-forward mechanism
configuration, or using a JMS bridge.
5.1.4.1.2 Joint use of directories during cluster operations
The working directory (WORK) or even the temporary directory (TMP/TMP) in the Java VM do
not have to be shared between the nodes of a cluster. (Temporary) files are written to these
directories, and only need to be used on the relevant node.
Access time for these directories should be relatively short. Neither Java VM nor the Serie M/
are prepared for two instances to share these directories. Therefore, naming conflicts cannot be
ruled out.
The M/OMS Collect directory, as well as the M/OMS DO directory for results must be shared for
all servers. This can also be achieved via different paths for individual servers by using different
server.ini entries.
5.1.4.2 Optimizing the server runtime environment
Depending on the Java Runtime in use, it may make sense to create special memory settings in
order to achieve better performance.
These parameters are not standardized. They may change depending on the VM version in
question and may not be present on all VMs.
The options for optimization must be determined individually, as there are many factors that
influence performance, such as the number of simultaneous clients, the version, or the Java
runtime in use.
Optimization Example:
A server application uses a JIT Compiler to translate Java Classes into executable code.
The JIT uses a cache to do this, and it makes sense to adjust the size of the cache. You
can find the correct parameters for doing so in the documentation pertaining to your
application server's VM.
-XX:ReservedCodeCacheSize=256m (for JREs from Oracle) or
-XX:codecachetotal=256m (for JREs from IBM)
Serie M/ as a Jakarta EE application 6.26 56

Installing the Serie M/ Server
5.2 Wildfly and JBoss EAP
This section describes the configuration process for Wildfly Application Server example in the
version 33. The corresponding JBoss EAP 8.0 is configured in the same way.
• Prerequisite: You must have Wildfly installed. The JBoss' home directory must be
defined in the environmental variable JBOSS_HOME
The required configuration for operating the Serie M/ Server can be found in the configuration
template standalone-full.xml. This manual assumes that you are running Wildfly with this
configuration file (--server-config=standalone-full.xml).
There are a variety of options for configuring Wildfly:
• Administration web console (http://localhost:9990/console/)
• Commandline tools (jboss-cli.bat, add-user.bat and so on, in the directory ${JBOSS_HOME}/bin)
• Manually editing the configuration files (standalone-full(-ha).xml and/or domain.xml/host.xml,
application-users.properties, application-roles.properties in the ${JBOSS_HOME}/standalone/ and/
or ${JBOSS_HOME}/domain/ directories)
This manual describes configuration for the standalone option, using the XML configuration file
standalone-full.xml and the administration web console. The instructions are analog to those for
the file domain.xml when operating in domain mode. If you are running the system in a cluster,
the instructions are analog to those for the relevant configuration files with HA support.
The configuration options listed above can be used in parallel, as all configuration options work
on the same files.
• Please note that the XML file is also adjusted by JBoss AS itself. In particular, you
cannot write any comments to the XML file, as these will be removed by JBoss AS.
• As part of the assemblying the file jboss-ejb-client.properties is generated using JBoss
as application server. This file contains parameter for connecting to the application
server and is necessary for all Serie/M Clients.
• Please make sure that the correct version of the Wildfly server is specified during the
assembly process.
Wildfly EAP
33 8.0
5.2.1 Pool Configuration Possibilities
The system uses different ressource adapter which are administrated in different pools by the
application server.
You can configure those pools using the following properties:
Properties default value
moms-mfd-resource-adapter.min-pool-size
moms-mfd-resource-adapter.max-pool-size 32
Serie M/ as a Jakarta EE application 6.26 57

Installing the Serie M/ Server
Properties default value
momsEmailAdapter.min-pool-size
momsEmailAdapter.max-pool-size 100
momsFileSystemAdapter.min-pool-size
momsFileSystemAdapter.max-pool-size 100
momsProcessStartAdapter.min-pool-size
momsProcessStartAdapter.max-pool-size 100
momsFtpAdapter.min-pool-size
momsFtpAdapter.max-pool-size 100
momsCupsAdapter.min-pool-size
momsCupsAdapter.max-pool-size 100
mtext-server-jboss.min-pool-size 1
mtext-server-jboss.max-pool-size 10
The minimum values of the listed properties applies to the default values' application
server if nothing is set.
5.2.2 Configuring Java properties
You must define the following Java runtime properties in order to operate the Serie M/ Server:
• kwsoft.env.globalcontext=<Path to CSHome directory>/ini/server.ini
• kwsoft.env.CSHome=<Path to CSHome directory>
• Additional properties for the placeholders used in the Ini-file (see Section 4.2.1, “Declaration
and use of placeholders”)
Java runtime properties can be configured in the administration web console under GENERAL
CONFIGURATION/SYSTEM PROPERTIES or in the standalone-full.xml file.
An example XML fragment is also included in the generated XML file under target/ear/
configuration/ and can be copied (and then adjusted) from there.
5.2.3 Configuring the Wildfly module
5.2.3.1 Preparing the JDBC driver module for the database in
use
1. Create a Wildfly module for your database driver by creating a module descriptor.
Example for the file ${JBOSS_HOME}/modules/org/postgresql/
main/module.xml on the PostgreSQL driver:
<module xmlns="urn:jboss:module:1.1" name="org.postgresql">
<resources>
<resource-root path="postgresql-42.7.3.jar"/>
Serie M/ as a Jakarta EE application 6.26 58

Installing the Serie M/ Server
</resources>
<dependencies>
<module name="javax.api"/>
<module name="javax.transaction.api"/>
</dependencies>
</module>
2. Copy the JDBC driver JAR file to the appropriate module directory.
For PostgreSQL, for example, copy postgresql-42.7.3.jar to the ${JBOSS_HOME}/
modules/org/postgresql/main/ directory
You will require different driver libraries (JAR files) depending on the database in use. Please
consult your database system documentation to discover which files must be copied for which
database.
5.2.3.2 Preparing the JDBC driver for the database in use
After the JDBC driver module has been provided for the installation, the JDBC driver has to be
defined in the Wildfly configuration. To do this, add the relevant section to the standalone-full.xml
file.
Configuration of a JDBC driver in the file standalone-full.xml
<subsystem xmlns="urn:jboss:domain:datasources:4.0">
...
<drivers>
<driver name="postgres" module="org.postgresql">
<driver-class>org.postgresql.Driver</driver-class>
<xa-datasource-class>org.postgresql.xa.PGXADataSource</xa-datasource-class>
</driver>
</drivers>
...
</subsystem>
For the class names to be used, please take a look to the documentation of your database
system.
5.2.4 Creating data sources
Create the following data sources via the administration web console under PROFILE/
CONNECTOR/DATASOURCES for the M/OMS server to access the M/OMS tables in your database
and a second one for the M/OMS server to access.
The JNDI names of the data sources must match those specified during the assembly
process.
Data source entries in profiles.properties (with default value for JNDI- Specifics
Name)
M/USER ini.M/OMS.MuserDatasourceJndiName=java:/MUserDS
ini.DataSource|MUser.ContainerDSName=java:/MUserDS
M/TEXT ini.DataSource|SerieM.ContainerDSName=java:/SerieMDS
M/OMS ini.M/OMS.DatasourceJndiName=java:/MomsDS XA-capable data source
(see Section 4.3.1,
Serie M/ as a Jakarta EE application 6.26 59

Installing the Serie M/ Server
Data source entries in profiles.properties (with default value for JNDI- Specifics
Name)
“Shared (XA-)
transactions”).
The data source JNDI names must match those entered during the assembly process.
It is standard in JBoss to add the prefix java: to the name of a data source, so that, for
example, a data source declared with the JNDI name /DS must be addressed as java:/DS.
Therefore it must be entered as java:/DS in the server's Ini file. To avoid confusion, we
recommend that you use this prefix when configuring the data source in the application
server. So, for example, you would use java:/DS both for data source configuration on
the application server and for the relevant properties during the assembly process.
5.2.4.1 Resource references in EJB deployment descriptors for
Wildfly
When shutting down the Wildfly server, errors may occur if EJBs attempt to access the database
using the data source provided for M/OMS, but Wildfly has already closed the database.
To avoid this, data source resource references are entered into the EJB deployment
descriptors during assembly as a default. The value of the assembly tool profile properties
ini.M/OMS.DatasourceJndiName and ini.M/OMS.MuserDatasourceJndiName are used as the
JNDI name for the data source in the resource references.
The JNDI name of the data source is, despite its entry in deployment descriptors,
read by all M/OMS modules from the server.ini (section M/OMS, Parameter
DatasourceJndiName and MuserDatasourceJndiName) and cannot be changed there.
Assembled EAR files cannot be deployed in the application server if the relevant data
source has not also been created on the server.
If an EAR is used in servers with different environments (e.g. Test, Production), then
the data source must exist in all these environments. Entry into the deployment
descriptors can be deactivated by the assembly tool profile.properties moms-server-
engine-wildfly.add-datasource-res-ref=false and moms-server-muser-wildfly.add-
datasource-res-ref=false .
5.2.4.2 Settings for EJB and thread pools
The application server-specific configurations of the pools for session beans, message-driven
beans and asynchronous EJB method calls may need to be increased for the delay-free execution
of the maximum number of simultaneously running M/OMS processes.
5.2.4.2.1 Thread pool for asynchronous EJB method calls
Asynchronous EJB methods are called in M/OMS for the following purposes:
• For instant stacks to be started asynchronously.
• To restart batches after a failed start via JMS.
Serie M/ as a Jakarta EE application 6.26 60

Installing the Serie M/ Server
• For print jobs for which a switch-off time has been configured in the print type (except for print
type External print program).
<subsystem xmlns="urn:jboss:domain:ejb3...">
<async thread-pool-name="default"/>
<thread-pools>
<thread-pool name="default">
<max-threads count="10"/>
<keepalive-time time="100" unit="milliseconds"/>
</thread-pool>
</thread-pools>
5.2.4.2.2 Message-Driven-Bean-Pools
Message-driven beans are used for all processes to be called asynchronously for which clusters
are to be load-balanced.
Example: Batches, parallel batches, printing of collective print files, time-controlled batches and
eraser.
5.2.4.2.3 Session-Bean-Pools
In Wildfly 8 and 9, the pool for stateless session beans is switched off by default (from version 10
it is switched on again). This can impair the performance of M/OMS, especially when receiving
documents using splitter extensions.
Der Pool kann über Einfügen folgendem markiertem Element aktiviert werden:
<subsystem xmlns="urn:jboss:domain:ejb3...">
<session-bean>
<stateless>
<bean-instance-pool-ref pool-name="slsb-strict-max-pool"/>
</stateless>
…
Since an asynchronous EJB call must be made from the EJB PrinterSB to another instance of the
PrinterSB for each print from a print extension when the switch-off time is set (since the call is
not executed asynchronously on the asynchronous EJB method on the same instance), twice
the number of EJBs is required. Therefore, the session bean pool must be increased accordingly,
otherwise a print will be delayed until the completion of a previously started one.
<subsystem xmlns="urn:jboss:domain:ejb3...">
<session-bean>
<stateless>
<bean-instance-pool-ref pool-name="slsb-strict-max-pool"/>
</stateless>
</session-bean>
<pools>
<bean-instance-pools>
<strict-max-pool name="slsb-strict-max-pool" max-pool-size="20" instance-acquisition-
timeout="5"/>
5.2.5 JMS
Copy the relevant elements for the JMS ConnectionFactories, queues and topics from the XML
file created by the assembler under target/ear/configuration/ to the Wildfly configuration file you
are using (e.g. standalone-full.xml or standalone-full-ha.xml for running a cluster).
Serie M/ as a Jakarta EE application 6.26 61

Installing the Serie M/ Server
5.2.5.1 Connection factories
Create the following connection factories for M/OMS:
| "entry name"                 | Type  | Required by modules       |     |
| ---------------------------- | ----- | ------------------------- | --- |
| java:/ConnectionFactory      | In-VM | M/OMS Server (standalone) |     |
| java:/TopicConnectionFactory | In-VM | M/OMS Server (standalone) |     |
| java:/QueueConnectionFactory | In-VM | M/OMS Server (standalone) |     |
Create the following connection factories for M/TEXT
| JNDI addresses |     | Type | Required by |
| -------------- | --- | ---- | ----------- |
modules
java:/kwsoft/MTextTopicConnectionFactory Remote M/TEXT Server
java:jboss/exported/jms/kwsoft/
MTextTopicConnectionFactory
java:/kwsoft/MTextDCTopicConnectionFactory Remote M/TEXT Daemon
Client
java:jboss/exported/jms/kwsoft/
MTextDCTopicConnectionFactory
In-VM connection factories use the in-vm-connector, while remote connection factories use the
netty-connector.
An example XML fragment for the configuration of the ConnectionFactory is contained
in the generated files target/ear/configuration/moms-standalone-full.xml as well as
mtext-standalone-full.xml and can be copied (and completed) from there.
5.2.5.2 JMS destinations
Configure the following JMS destinations:
| Resource | JNDI name(s) | Required for module |     |
| -------- | ------------ | ------------------- | --- |
MTextNotificationTopic • java:/kwsoft/ M/TEXT Server, M/OMS Server
MTextNotificationTopic
• java:jboss/exported/
jms/kwsoft/
MTextNotificationTopic
MTextDCTopic • java:/kwsoft/MTextDCTopic M/TEXT Daemon Client
• java:jboss/exported/jms/
kwsoft/MTextDCTopic
| MOmsStackQueue         | queue/MOmsStackQueue | M/OMS server |     |
| ---------------------- | -------------------- | ------------ | --- |
| MOmsParallelStackQueue | queue/               | M/OMS Server |     |
MOmsParallelStackQueue
| MOmsEraserQueue  | queue/MOmsEraserQueue  | M/OMS server |     |
| ---------------- | ---------------------- | ------------ | --- |
| MOmsPrinterQueue | queue/MOmsPrinterQueue | M/OMS server |     |
M/OMS Server
| MOmsReplyQueue   | queue/MOmsReplyQueue   |              |     |
| ---------------- | ---------------------- | ------------ | --- |
| MOmsNodeComTopic | topic/MOmsNodeComTopic | M/OMS server |     |
MOmsParallelStackTopic topic/MOmsParallelStackTopic M/OMS Server
Serie M/ as a Jakarta EE application 6.26 62

Installing the Serie M/ Server
5.2.6 Deploy EAR file
Deploy the EAR file created (e.g. target/ear/seriem-6.26.0.ear), by copying it to the
${JBOSS_HOME}/standalone/deployments directory.
5.2.7 Starting the Web UI
The web UIs and web services can be found under the following URLs; enter the URLs into your
browser to test them:
Web UI URL
M/TEXT TONIC Editor http://<Hostname>:<port>/mtext
M/TEXT TONIC Content Hub http://<Hostname>:<port>/contenthub
M/OMS Cockpit http://<Hostname>:<port>/cockpit/#!/moms
M/OMS DO Cockpit http://<Hostname>:<port>/cockpit/#!/mdo
M/TEXT Integration Adapter Webservice http://<IP-Adresse>:<port>/
mtextIntegrationAdapterWS/IntegrationAdapter?
wsdl
M/TEXT Integration REST http://<Hostname>:<port>/mtext-integration-
adapter/version-info
The API documentation for the web services can be found at kwconnect.
Serie M/ as a Jakarta EE application 6.26 63

6. Installing M/Workbench
You must have set up a Java Runtime Environment.
Perform the following steps to work with M/Workbench:
1. You must create the directory SerieM on the computer that you want to set up
M/Workbench on.
2. Unzip the file target/bin/Workbench/MTextWorkbench-win32.win32.x86_64 from your
assembly output directory into the SerieM directory.
This will create a workbench directory.
3. Set up the Serie M/ Update site.
4. Use M/Workbench to configure your application server for repository synchronization.
6.1 Setting up the update site
Programs based on Eclipse generally download new functions and updates via an update site
(labeled a repository in the interface).
The update site has two important functions in M/Workbench:
• Providing additional functions such as server connectors, team support for different VCS', and
other functions that can be installed at any time.
• Providing updates and bug fixes for installed functions made available with delivery of a
Release's new GA version.
To configure the update site in M/Workbench:
1. Ensure that the directory target/bin/Workbench/updateSite, created during the assembly
process, is shared centrally and available to all PCs that run M/Workbench, or copy the
directory locally to every one of these PCs.
(In the following, this directory is called UpdateSite.)
2. In M/Workbench, open the menu WINDOW/USER DATA and select INSTALL/UPDATE/
WEBSITES WITH AVAILABLE SOFTWARE.
3. Use the button ADD to create a new update site. To do this, select the directory
UpdateSite. Name it (e.g. Serie M/).
Serie M/ as a Jakarta EE application 6.26 64

Installing M/Workbench
If the files in the UpdateSite directory are replaced by those of a newer assembly,
M/Workbench recognizes this and can then automatically update all Serie M/
plugins in the Workbench.
If the assembly tool target directory is available via a shared network, it may be
the case that, in certain configurations, M/Workbench is not able to read the list of
available software components if certain path lengths are exceeded. In this case,
the displayed list will remain empty. If this is the case, make sure that the directory
containing the update site is located on a local partition or, if on a shared network,
close to a root folder, in order to keep the path name shorter.
6.1.1 Install Plugin for Team-Support
1. In M/Workbench, from the HELP menu, select the INSTALL NEW SOFTWARE... menu item
and select the M/ Updatesite series that you created under Section 6.1, “Setting up the
update site”.
2. Install the Team-Support.
3. Restart M/Workbench.
Serie M/ as a Jakarta EE application 6.26 65

Installing M/Workbench
6.1.2 Install M/TEXT TONIC Template Designer
Install the template designer plugin for M/TEXT TONIC.
6.1.3 Install Workbench-Plugin
The plugins from the Workbench category provide core functionality for configuring the Serie M/.
• The M/OMS client support adds functions for directly sending documents from M/Workbench to
M/OMS.
• The M/Workbench Classic Features add functions for editing M/TEXT Classic templates, models,
1
and documents .
6.1.4 Installing your own REST request filter or login
provider
M/Workbench supports adding your own classes such as a custom Jax-RS request filter or a login
provider for integrating M/Workbench with Single Sign-On. You can add such custom classes to
the classpath of M/Workbench by providing your libraries in an assembly library directory during
the assembly process. This directory must be specified in the assembly property named mtext-
workbench-custom-connector.libs. See Section 3.2.1.2, “M/TEXT Workbench module” for more
information.
The steps are as follows:
• Create your library (or libraries) (.jar file). This library contains your compiled Java classes.
• Copy your library along with any referenced API libraries (such as the Jax-RS API, javax.ws.rs-
api-2.0.jar, or login provider API) to the assembly library directory.
1Support for M/TEXT Classic will only be available for a limited time.
Serie M/ as a Jakarta EE application 6.26 66

Installing M/Workbench
• The assembly process will integrate your libraries into the generated update site in the Custom
Connector plugin. Therefore, you should set up the update site generated by the assembly in
M/Workbench and install the Custom Connector from there.
• Important: After deploying/updating your own classes, run workbench.exe -clean once to
ensure that the classes are recognized correctly.
If you update the Custom Connector by reassembling it, M/Workbench can load this
update from the update site without requiring you to reinstall M/Workbench.
6.2 Starting M/Workbench
• Start the program using SerieM\workbench\workbench.exe.
To start M/Workbench, you will need the license file license.xml in the M/Workbench
assembled directory. It contains important information, such as the licensed product
components and the number of users. You can find license details in M/Workbench
under Help - License.
Important: In future versions, the license file must be available as a resource in the
Configuration project and deployed to the server. At startup, M/Workbench checks
whether this is already the case. If applicable, a dialog offers to copy the file accordingly.
Note that the Java Flight Recorder (JFR) diagnostic tool stores data in the .\log directory by
default (Serie M/workbench\log). If the directory is not writable or does not exist - for example,
because you have configured a different directory for the wb logging appender in the wb.ini file -
M/Workbench will not be able to start. Ensure that the following directories match:
The directory specified in the [Logging|Appender|wb|options] File entry in the wb.ini file:
[Logging|Appender|wb|options]
File=.\log\workbench.log
The directory specified in the filename entry in the workbench.ini file:
-XX:StartFlightRecording=disk=false,dumponexit=true,filename=./log/recording-
basic.jfr
To disable JFR, delete the following lines from the workbench.ini file:
-XX:StartFlightRecording=
-XX:FlightRecorderOptions=
6.3 Create a server connection in
M/Workbench
1. Open M/Workbench.
The welcome page will automatically open the first time you start the program.
2. On the welcome page, select the option CREATE STANDARD CONFIGURATION. This will
create the standard project Configuration.
Serie M/ as a Jakarta EE application 6.26 67

Installing M/Workbench
You will find more information in the manual "M/Workbench for M/TEXT -
Administration and Configuration" under "Welcome Dialog".
3. Create a new server configuration in the Configuration project by selecting the option
NEW/SERVER in the context menu.
4. Assign a file name that allows you to determine what the server is for (e.g. Development),
and select your server type.
5. If necessary, adjust the connection URL on your server.
6. Use FINISH to create the server descriptor for the Serie M/ Server. This will open the
serverconfig file.
The server perspective displays all servers defined within the Workspace, and allows you to
create a connection.
You will find more information in the manual "M/Workbench for M/TEXT - Administration
and Configuration" under "The *.serverconfig file".
6.4 Create users
The Serie M/ Server must be set up and M/Workbench must be open.
1. In M/Workbench, select the perspective M/USER.
If this perspective is not displayed, open it using WINDOW/OPEN PERSPECTIVE/
OTHER/M/USER.
2. Select a server in the SERVER view (located in the bottom left hand corner).
3. Click CONNECT in the view's context menu.
4. Log in to the server (for the initial log in) using the login master/master or use the login
credentials of the user you initially created via MUserManager. You can define an individual
password in the personal data section of the M/USER plugin at a later time.
Please note at this point the processing of personal data.
The user master can be deleted using MUserManager (if MUserManager was
assembled during installation):
MUserManager delete_user param="master"
To create user definitions ...
1. Create a company and a department in the FIRM view.
2. Within the department, define the user by adding information on the person, as well as
attributes and roles for allocating rights when working with M/TEXT.
You will find more information in the chapter "The M/USER Plugin" in the manual "M/
Workbench for M/TEXT - Administration and Configuration".
Serie M/ as a Jakarta EE application 6.26 68

Installing M/Workbench
6.5 M/Workbench Resource's Version
Control System
M/Workbench generally supports any version control system that is Teamsupport capable (e.g.
Git, SVN, PVCS, and so on).
Within M/Workbench, all files in the version control system are saved centrally on the server.
Resources are then edited locally on the clients.
The update site delivered with the program includes plugins for several version
control systems, including Subversion. To use Subversion it is required to install
the "Subversion JavaHL Native Library Adapter" from the 'http://subclipse.tigris.org/
update_1.12.x' update site.
Subclipse contains documentation that can be opened after installation via the Eclipse
Help menu.
6.6 Setting Up Repository Synchronization
Each Serie M/ Server must be prepared once only for repository synchronization. This is done
by providing both an ANT and a client for the VCS to be used, and then adjusting the local server
synchronization script to the server environment.
Function call
1. Switch to the M/TEXT Server perspective in M/Workbench
2. Connect to the M/TEXT Server using the SERVER view in the context menu:
3. In the connected server's context menu, select the option CREATE REPOSITORY
SYNCHRONIZATION SCRIPT FROM TEMPLATE.
4. Select the template you wish to use for your version control system: Subversion, Git or Local.
Serie M/ as a Jakarta EE application 6.26 69

Installing M/Workbench
This will create a script and open it for editing. The script contains the commands with which the
selected version control system creates and/or updates the synchronization workspace.
You may need to add expansions to the script, and the target server must have a
matching installation and configuration. The scripts contain short documentation on
this subject as an XML comment.
Requirements:
• SVN: the template script for the SVN version control system anticipates installation
of an SVN client. The path to the SVN executable (e.g. svn.exe in Windows) must be
available in the system search path.
• Git: The JGit implementation is already contained within the server (thanks to the
"mtext-jgit Assembly Tool Components") and can be used immediately.
• Local: to simplify local resource development by locally installing an Serie M/
Server, the local synchronization script does not include the update step, and allows
the Serie M/ Server direct access to the M/Workbench workspace directory for
synchronization. This does not require any additional server preparation.
6.6.1 Notes on cluster operations
If the servers are operating in a cluster, the synchronization script only has be be prepared once
per cluster, or per logical Serie M/ Server, as it will be archived in the Serie M/ resource store and
can therefore be accessed by all physical servers within the cluster. At runtime, the script will be
executed on a physical server in the cluster selected by the load distributor. This means that the
script must be assembled in such a way that if necessary, all queried paths can be accessed from
all physical cluster nodes.
The standard scripts delivered with the program for the version control system use a directory
relative to the server work directory as a Workspace directory (Ini entry Work in the area
[M/TEXT]).
In addition, Apache ANT, together with the expansions described above, must be available on all
physical cluster nodes and the environmental variables described must be set.
Serie M/ as a Jakarta EE application 6.26 70

Installing M/Workbench
6.7 Installing Additional Plugins for
M/Workbench
M/Workbench is an Eclipse based application. This means that you can use software (plugins)
available for Eclipse with M/Workbench.
The Eclipse version that M/Workbench is based on can be found in the reference
''Supported Platforms and Versions".
To install these plugins, use the function HELP/INSTALL NEW SOFTWARE
You can find a description of how to install new software using Eclipse in the Eclipse
documentation: http://www.eclipse.org/documentation/.
6.8 Cockpit User Configuration
Users who wish to work with the M/OMS Cockpit must have two M/USER attributes assigned to
them:
1. Attribute.Config.MOMS.MOMSWebGUISettings2
2. Attribute.Rights.MOMS.MOMSAllowWebGUI
Users who wish to work with the M/OMS DO Cockpit must have these two M/USER attributes
assigned to them:
1. Attribute.Config.MOMS.MDO.MDOWebGUISettings
2. Attribute.Rights.MOMS.MDO.MDOAllowWebGUI
You can find instructions on how to import attributes to the M/USER perspective in the
guide 'M/Workbench for M/TEXT - Administration and Configuration', Chapter "Importing
M/User Data'".
Serie M/ as a Jakarta EE application 6.26 71

7. Installing the M/TEXT Client
To run the Serie M/ Client you must have set up a Java runtime environment, and you
must have a supported application server set up, with an application server client on
the target computer (for more information, see Section 12.3.1, “Which client libraries do
I need for my application server?”).
The assembly process generates one directory each for both standalone versions of the M/TEXT
Client (M/TEXT Client and M/TEXT Offline Client). This directory contains all necessary libraries,
scripts and resources required for execution in the runtime system, and must be copied to the
relevant target client computers.
If you wish to use the M/TEXT Daemon function, there are additional steps to take as
described in Section 7.2, “M/TEXT Daemon Client”.
Figure 7.1. Assembled M/TEXT Clients
Depending on the application server client there are additional manual changes that must be
made to the generated client directory:
Notes on special settings:
• In earlier M/TEXT versions, JAR archives with classes addressed by .PGM Java calls
were added to the M/TEXT Client CLASSPATH. This is no longer necessary; the archives
are now archived directly to project directories via M/Workbench.
• Per default, commas are used as separators in CSV files. To change this setting (e.g. to
a semicolon) add the following system parameter to the M/TEXT Client start script:
set VMARGS=%VMARGS% -Dkwsoft.csv.default_separator=;
7.1 Communication via Internal Connector
(REST-Webservice)
The Internal Connector communication interface (REST web service) is used for communication
between the M/TEXT(-Activation) client and M/TEXT(-Activation) server.
This communication interface is for example installed as follows:
The assembly tool component name is mtext-cs-rest and has the following configuration:
Serie M/ as a Jakarta EE application 6.26 72

Installing the M/TEXT Client
Name Description Default
mtext-cs-server-security-realm Configures Internal Connectors security realm
realm
mtext-cs-rest-auth-method Configures Internal Connectors auth-method BASIC
This option is only used with mtext-server-common.with-security=true.
7.1.1 Internal Connector Client
The M/TEXT(-Activation) client can be configured via client.ini for communication via Internal
Connector (REST-Webservice) as follows:
[MTextClient]
Defaults=REST
[MTextClient|MText|Communication|REST]
url=
ComponentClass=
[MTextClient|ActivationServer|Communication|REST]
url=
ComponentClass=
If the [MTextClient|ActivationServer|Communication|REST] section is not specified, the
corresponding MText section is used to activate the client.
Parameter Description Default
url Defines the server URL where http://
mtextInternalConnector is located. localhost:8080
ComponentClass[x] Defines custom JAX-RS components that are
registered before each REST communication
request.
(see also https://docs.oracle.com/
javaee/7/api/javax/ws/rs/core/
Configurable.html#register-
java.lang.Class-)
This option is usually used with SSO. One can define
several component classes.
ComponentClass0=class1
ComponentClass1=class2
Communication via Internal Connector (REST web service) supports SSO both on the
client and on the server, i.e. for the communication between TONIC and the CS Server.
You can find detailed information about this in the manual "Single Sign On with Serie M/"
in the REST WEBSERVICE section.
7.1.2 OpenID Connect (OIDC)
Optionally, OpenID Connect can be used and configured for authentication. OpenID Connect
enables single sign-on (SSO) for communication between an M/TEXT client and the M/TEXT
Serie M/ as a Jakarta EE application 6.26 73

Installing the M/TEXT Client
Server via the REST interface. The configuration is done via the following entries in the
[MTextClient|OIDC] section of the M/TEXT client configuration file client.ini.
The following information about the OIDC server and the M/TEXT server is required for
configuration:
1. The base URL of the OpenID Connect (OIDC) server, e.g. https://host:port/auth
2. The client ID and, optionally, a secret defined for this client ID.
3. The base URL of the M/TEXT server
Two configuration parameters for the M/TEXT client can now be determined via the base URL
of the OpenID Connect (OIDC) server. To do this, call up the following URL, which returns a JSON
file with the configuration of the OIDC server: <URL of the OIDC server>/.well-known/
openid-configuration. The information under the keys authorization_endpoint and
token_endpoint is required from this JSON file.
The following excerpt from such a JSON file shows the response from a Keycloak server used as
an OIDC identity provider:
{
"issuer": "http://keycloak.hq.kwsoft.de:16004/realms/seriem",
"authorization_endpoint": "http://keycloak.hq.kwsoft.de:16004/realms/seriem/protocol/
openid-connect/auth",
"token_endpoint": "http://keycloak.hq.kwsoft.de:16004/realms/seriem/protocol/openid-
connect/token",
"introspection_endpoint": "http://keycloak.hq.kwsoft.de:16004/realms/seriem/protocol/
openid-connect/token/introspect",
"userinfo_endpoint": "http://keycloak.hq.kwsoft.de:16004/realms/seriem/protocol/openid-
connect/userinfo",
...
}
Here is another example that demonstrates the use of Google's OpenID Identity Provider
(https://accounts.google.com/.well-known/openid-configuration).
{
"issuer": "https://accounts.google.com",
"authorization_endpoint": "https://accounts.google.com/o/oauth2/v2/auth",
"device_authorization_endpoint": "https://oauth2.googleapis.com/device/code",
"token_endpoint": "https://oauth2.googleapis.com/token",
"userinfo_endpoint": "https://openidconnect.googleapis.com/v1/userinfo",
"revocation_endpoint": "https://oauth2.googleapis.com/revoke",
...
}
The information obtained in this way is then transferred to the configuration of the M/TEXT
client.
[MTextClient|OIDC]
useOidc=true endpointUri=<URL unter dem Schlüssel "authorization_endpoint">
tokenUri=<URL unter dem Schlüssel "token_endpoint">
Now you can insert the URL of the M/TEXT server or the complete URL of the M/TEXT Internal
Connector module within the M/TEXT server into the client configuration.
[MTextClient|OIDC]
useOidc=true
endpointUri=<URL unter dem Schlüssel "authorization_endpoint">
tokenUri=<URL unter demSchlüssel "token_endpoint">
redirectUri=<Basis-URL des M/TEXT-Servers>/mtext-internal-connector
Next, enter the information for the client ID and the optional secret assigned to this client
ID. If no secret is defined in the OIDC client for this client ID, the corresponding entry in the
configuration should exist but be empty (secret=).
Serie M/ as a Jakarta EE application 6.26 74

Installing the M/TEXT Client
[MTextClient|OIDC]
useOidc=true endpointUri=<URL unter dem Schlüssel"authorization_endpoint">
tokenUri=<URL unter dem Schlüssel "token_endpoint">
redirectUri=<Basis-URL des M/TEXT-Servers>/mtext-internal-connector
clientId=<Client-ID aus dem OIDC-Server> secret=<Geheimnis für diese Client-ID>
Finally, the entry “accessCode” is added to the configuration. When using OIDC, this must always
have the value code.
[MTextClient|OIDC]
useOidc=true
endpointUri=<URL unter dem Schlüssel "authorization_endpoint">
tokenUri=<URL unter dem Schlüssel "token_endpoint">
redirectUri=<Basis-URL desM/TEXT-Servers>/mtext-internal-connector
clientId=<Client-ID aus dem OIDC-Server>
secret=<Geheimnis für diese Client-ID>
accessCode=token
Parameter Beschreibung Default
useOidc true|false: Flag that specifies whether an
OIDC identity provider should be used for REST
communication.
endpointUri URL under the key “authorization_endpoint”, which
can be determined by calling <base URL of the OIDC
server>/.well-known/openid-configuration
tokenUri URL under the key “token_endpoint”, which can
be determined by calling <base URL of the OIDC
server>/.well-known/openid-configuration
redirectUri URL des Moduls M/TEXT Internal Connector,
usually<Basis-URL des M/TEXT Servers>/mtext-internal-
connector
clientId Client ID within the OIDC server.
secret Secret assigned to the client ID (optional) in the OIDC
server.
accessCode Parameter in the HTTP response of the OIDC server
that contains the authorization code for the user,
which is used in further communication. When using
OIDC, this entry has the fixed value code.
7.2 M/TEXT Daemon Client
The M/TEXT Daemon Client is licensed separately from the M/TEXT Client. Please check whether
you have a valid license for the use of the M/TEXT Daemon Client.
7.2.1 Installing the M/TEXT Daemon Client
From a technical standpoint, the M/TEXT Daemon Client consists of the M/TEXT Client as well as
additional frame components that provide special Daemon functions to the M/TEXT Client, as a
Windows executable.
To install the client, please use the directory target/mtext-client-daemon and expand it by adding
the contents of the target/mtext-client directory. The resulting directory now contains a complete
M/TEXT Daemon Client and can be shared on the target client computer in the same manner as
the M/TEXT Client.
Serie M/ as a Jakarta EE application 6.26 75

Installing the M/TEXT Client
7.2.2 General information on the Daemon Client
The program mtextDaemonClient.exe is a starter application for mtextDaemonClient.jar.
Although the Daemon Client is a Windows executable, internally it is the 'normal' M/TEXT Java
Client. This means that the Daemon Client has the same installation requirements as the M/TEXT
Java Client.
You can integrate additional .vmoptions files using the following command line
parameters:
-include-options <Path to additional .vmoptions files>
You will find more detailed information about the Daemon Client in the manual and 'M/
TEXT Interfaces'.
7.3 Logging entries for the Regressions Test
Tool
To activate the logging for the Regressionstest-Tool , the client.ini which is used from the tool ,
has to be expanded to include the following entries:
[Logging|Appender|RegressionTestLogger]
class=de.kwsoft.logging.appender.FileAppender
Logging|Appender|RegressionTestLogger|options]
File=log\RegressionTestLogger.log
Layout=fileLayout
For extended logging, the LOG-LEVEL can be set to TRACE or DEBUG.
For detailed information please take a look in the chapter "The Regressionstest-Tool" in
the manual 'Serie M/ Tools'.
Serie M/ as a Jakarta EE application 6.26 76

8. Installing M/OMS API Client
Applications
8.1 Introduction
Applications running outside of the M/OMS application server that use the Java API integration
adapter as well as the M/OMS API (e.g. momscmd) or the M/OMS Post Processor (e.g. M/OMS
Input X) must be configured.
The resources required for this, such as libraries, start scripts, Ini and configuration files are
created within the directory /target/bin/moms-ext-client, which is in turn created by the assembly
process.
8.1.1 File client.ini
M/OMS]
MomsApiServiceRestConnectionUrl=http://<hostname:port>/moms-api-service-rest
ReceiverServiceRestConnectionUrl=http://<hostname:port>/moms-receiver-service-rest
[M/OMS|MomsServerApiRest]
ClientRequestFilter=<comma-separated list with names of Java classes which implement
javax.ws.rs.client.ClientRequestFilter, e.g. for HTTP request enrichment
for M/OMS API calls, e.g. with authentication header>
[M/OMS|ReceiverRest]
ClientRequestFilter=<Comma-separated list with names of Java classes which implement
implement javax.ws.rs.client.ClientRequestFilter, e.g. for enriching the HTTP request
for receiver calls, e.g. with authentication header>
A pool configuration is possible for the REST service client of the M/OMS PostProcessor API. (See
also Section 4.4, “Configuration of Service-Pools”).
Note for the M/OMS Client and JBoss:
Filter options were introduced in JBoss EAP version 7.4 and later. The default
value of these filters prevents the deserialization of large M/OMS configurations
Serie M/ as a Jakarta EE application 6.26 77

Installing M/OMS API Client Applications
(moms.conf.xml) and results in the error "java.io.InvalidClassException: filter status:
REJECTED".
The entry [M/OMS] JDKSerialFilter=* allows all sizes.
8.2 Notes on the configuration of log files
[Logging|Logger|MOMSAPI] and [Logging|Logger|MOMS|CLIENT] are used as loggers.
The M/OMS Integration Adapter uses loggers that are all either in or below the
de.kwsoft.moms.adapters package.
For the REST integration adapter, the logger name is as follows:
public static final String MOMS_IA_REST_LOGGER_NAME = "MOMS.SERVER.IAREST";
For SOAP, the class name starting with de.kwsoft.moms.adapters is still used.
If several Java processes are running simultaneously that use the Integration Adapter
Java API (as well as the Integration Adapter Web Service), the M/OMS API (such as
momscmd), or the M/OMS Post Processor (such as M/OMS Input X), you must ensure
that they do not write to the same log file at the same time.
Therefore, in the log configuration of the server.ini or client.ini file, either
an appender that supports writing from multiple processes (e.g., the
appender class de.kwsoft.logging.appender.ConcurrentFileAppender or
de.kwsoft.logging.appender.ConcurrentRollingFileAppender) for the above-mentioned
logger, or different file names for the log file by using different ini files per process.
Serie M/ as a Jakarta EE application 6.26 78

9. Installation and Configuration of
M/OMS DO
Configuration of M/OMS DO and all other settings described in the following document are
carried out in the central configuration file moms.mdo.conf.xml.
Installing M/OMS DO requires generating database tables, creating directories, importing
projects to M/Workbench, adjusting the M/TEXT and M/OMS environments, and adjusting
settings in the M/OMS DO configuration file.
You can find an overview of all setting options in this configuration file in the chapter
"Definition und Konfiguration der moms.mdo.conf.xml" in the manual 'M/OMS Dispatch
Optimizer' (MOMS_DO_Administration_De.pdf, only available in german).
9.1 Installation Requirements
M/OMS DO requires that the following products be installed:
Serie M/ required for:
Products
M/OMS server the calling of M/OMS DO from the stack. The splitlist (MOMS_SPLIT_DOC) is served as
data source.
M/TEXT Shipping documents are created in M/TEXT
M/Workbench The following components must be imported during the M/OMS DO installation:
• Models and graphics for creating shipping documents
• M/OMS DO example configurations with additional required M/OMS parameters
• a stack that calls M/OMS DO using the relevant extensions and attaches franking
notes
9.2 Providing an M/OMS DO home directory
The M/OMS DO server requires a directory at runtime from which control files are read and
to which output files are written. This directory is called ${MDO_HOME} in the following. The
directory must be accessible from the application server.
• During calculation runs, the M/OMS DO Server can write the accounting documents both to
the database and to the file system. If you decide on file system output, then you will need an
output directory.
Create the output directory ${MDO_HOME}/Jobs.
Enter this directory in the M/OMS DO configuration under Output Target for Accounting
Documents.
This parameter can also be configured to be environmentally specific. (You can find
more details in the manua 'M/Workbench for M/TEXT - Administration and Configuration',
Chapter "Defining Environmentally Specific Parameters").
Serie M/ as a Jakarta EE application 6.26 79

Installation and Configuration of M/OMS DO
9.3 M/OMS DO components after assembly
After successful assembly, the following components, which are required for the installation
of M/OMS DO, are located in the folder /target/mdo-workbench. These components and their
contents are briefly explained in the following table.
Directory Components
\target\bin\mdo-workbench\Configuration • M/OMS DO Configurationfile
moms.mdo.conf.xml
• M/OMS Example Configurationfile
moms.conf.xml to call M/OMS DO from the stack
• Postal service providers' Configuration file
moms.mdo.providers.conf.xml
• XML file moms.parameters.xml, which contains
the M/OMS parameters required by M/OMS DO
• Example Template-XML-File
mdo_convertrules_template.xml for the two
variants for the creation of the accounting
documents.
\target\bin\mdo-workbench\MOMS_DO General • M/OMS DO project containing resources for all
projects.
\target\bin\mdo-workbench\MOMS_DO Classic • M/OMS DO project required for creating
accounting documents (for use with M/TEXT
CLASSIC)
\target\bin\mdo-workbench\MOMS_DO Tonic • M/OMS DO project required for creating
accounting documents (for use with M/TEXT
TONIC)
\target\bin\mdo-workbench • optional project which can be used to generate
\MOMS_DO_DPAG_Mustersendungen sample mailings for DPAG
• The project
"MOMS_DO_DPAG_SampleShipments"
includes models and templates from
M/TEXT TONIC and M/TEXT Classic.
\target\bin\mdo-workbench\Pricelists • current price lists of postal service providers as
XML files
\target\bin\mdo-workbench\Scripts • JavaScript, which is required for the Example
®
implementation of DV franking by kwsoft
\target\bin\mdo-customview • XML file config.xml for the column configuraton
of the DPAG's accounting data.
Serie M/ as a Jakarta EE application 6.26 80

Installation and Configuration of M/OMS DO
9.3.1 Importing components to M/Workbench
Work with M/OMS DO is based on M/Workbench. All required resources are managed by
M/Workbench and provided to the Serie M/ resource store via repository synchronization.
The following resources from the component list mentioned above must be provided to
M/Workbench.
To do this, carry out steps 1 - 5.
1. Import the assembled M/OMS DO configuration file moms.mdo.conf.xml as well as
the postal service provider configuration file moms.mdo.providers.conf.xml into the
Configuration project.
If the file moms.mdo.conf.xml is opened, but the file
moms.mdo.providers.conf.xml does not exist, the program will throw the error
java.io.FileNotFoundException.
2. Create a Pricelists folder in the Configuration project and copy the current pricelist from
the assembled directory /target\bin\mdo-workbench\Pricelists into the folder. (See also
Section 9.4, “Switch to current DPAG pricelists”)
3. You can use M/TEXT TONIC templates or M/TEXT CLASSIC templates to create the
documents to be sent. Import the relevant project into your working environment based on
which version you wish to use. The projects do not have to be unzipped. They can simply be
imported into M/Workbench.
The M/OMS DO configuration file moms.mdo.conf.xml has dependencies to data
connections with the MOMS_DO project. If the file is opened but the MOMS_DO
Classic project does not exist, you will see validation errors in the error view: Error
when loading the data connection.
4. Create a Scripts folder in the configuration project and copy the JavaScript
checkMarkingsDPAG.js from the assembled directory /target\bin\mdo-workbench\Scripts
into the folder.
You only need to carry out this step if you are working with the example stacks
®
provided by kwsoft .
5. Import the project MOMS_DO_DPAG_Mustersendungen to M/Workbench.
You only have to carry out this step if you wish to create sample documents for
®
the DPAG and use them as part of the kwsoft example implementation.
9.3.2 Adapting the M/TEXT Environment
M/OMS DO accounting documents are created using M/TEXT Classic. Starting with Version 6.12,
these shipment documents can also be created using M/TEXT TONIC.
• The resources required to use M/TEXT Classic can be found in the MOMS_DO General project
and the MOMS_DO Classic project. After successful assembly, these can be found in the \target
\bin\mdo-workbench directory.
• For M/TEXT TONIC, the required resources can be found in the MOMS_DO General and
MOMS_DO Tonic projects.
Serie M/ as a Jakarta EE application 6.26 81

Installation and Configuration of M/OMS DO
The project will be created in M/Workbench. If you rename this project, you must
adapt the data connection in M/OMS DO configuration file moms.mdo.conf.xml
under Konfiguration der Ausgabeformate.
The billing documents are generated using the symbolic fonts DPAGFont and DPAGMono. These
must be mapped in the mtext.conf.xml file, within the standard-fonts character set, via an alias
to a font defined in the configuration. If you have licensed the Arial, CourierNew, or Courier
fonts, use those. Otherwise, you can also use the license-free fonts DejaVuSansCondensed or
DejaVuMono.
The warning in the model code stating that the DPAG fonts are not available in the
editor is intentional and can be ignored.
To communicate with M/TEXT, the [M/OMS.DO|MText] section must be included in the server.ini
file, containing the user name and password.
[M/OMS.DO|MText]
User=Name
Password=encrypted password
9.3.3 Adapting the M/OMS Environment
1. M/OMS DO requires a series of indexed parameters (i.e. parameters with values saved in
the database) located in the M/OMS configuration file moms.conf.xml.
Add to these M/OMS parameters in the M/OMS configuration file by copying from the
moms.parameters.xml file.
Serie M/ as a Jakarta EE application 6.26 82

Installation and Configuration of M/OMS DO
Versioning (CONFIGURATION| SYSTEM MASTER DATA|VERSIONS) can also be used
to instruct M/OMS DO to use M/OMS parameters other than those specified.
This can be helpful, for example, if names overlap or if other M/OMS parameters
already provide the required values.
| Name | Type | Display | Description |
| ---- | ---- | ------- | ----------- |
name
| ADDSERVICE | Character/40 | MSS | Mail special services in use |
| ---------- | ------------ | --- | ---------------------------- |
ADDSERVICETRANSNO Long/10 MSS Sequential numbers for shipments
|     |     | transaction | with MSS |
| --- | --- | ----------- | -------- |
number
| BOXNO | Integer/10 | Container | Number of the box to be shipped |
| ----- | ---------- | --------- | ------------------------------- |
number
BUNDLENO Integer/10 Bundle Number of the bundle to be shipped
number
| COUNTRY | Character/255 | Country | Country code |
| ------- | ------------- | ------- | ------------ |
Default:DE
| DOCTYPE  | Character/40 | Document | Name of the type of document  |
| -------- | ------------ | -------- | ----------------------------- |
|          |              | type     | Default:ANY                   |
| ENC_1... | Integer/1    |          | Enclosure control/information |
ENC_X The names of these
parameters can be selected
freely
| ENVELOPE_POS | Integer/10 | Shipping |     |
| ------------ | ---------- | -------- | --- |
position
| FEEACCOUNTNO | Integer/10 | Fee | Sequential fee accounting number |
| ------------ | ---------- | --- | -------------------------------- |
accounting
number
| FRANKLFDNO  | Integer /10  |     | Sequential franking number |
| ----------- | ------------ | --- | -------------------------- |
| MDO_ENC_SET | Character/40 |     | Name of the enclosure set  |
The name of this
parameter can be freely
selected.
| MDO_ENC_CTRL | Character/256 |     | M/OMS DO requires a series of |
| ------------ | ------------- | --- | ----------------------------- |
indexed parameters (i.e. parameters
with values saved in the database)
located in the M/OMS configuration
file moms.conf.xml.
Add to these M/OMS parameters
in the M/OMS configuration
file by copying from the
moms.parameters.xml file.
| MDO_ENC_USED | Character/256 |     | After the M/OMS DO run, this |
| ------------ | ------------- | --- | ---------------------------- |
contains a list of enclosures that
were actually set, provided that they
were controlled by MDO_ENC_CTRL.
MDO_ENVELOPE_USED Character/50   M/OMS DO internal name or ID of
the envelope used
MDO_FRANK_ID Character / 25   The Frank ID is calculated after the
M/OMS DO run for every shipment
Serie M/ as a Jakarta EE application 6.26 83

Installation and Configuration of M/OMS DO
| Name | Type | Display | Description |
| ---- | ---- | ------- | ----------- |
name
and saved for each document in the
M/OMS parameter MDO_FRANK_ID.
MDO_PAPER_CRTL Character/256   Contains information on the type of
paper used in a document.
MDO_PAPER_USED Character/256   Name of the paper type used for
calculations in the format:<paper
source name>:<mdo phys. paper
name>,<id>[;…]
| MDO_PROVIDER | Character/5 |     | Short name of the postage service |
| ------------ | ----------- | --- | --------------------------------- |
provider
| MDO_UNIT_WEIGHT | Long / 10 |     | Weight in Gramm           |
| --------------- | --------- | --- | ------------------------- |
| MDOJOBID        | Long/10   |     | Sequential number for the |
M/OMS DO run
| OPTIMIZERTIMESTAMP | Time stamp/0 | Time | Optimization time |
| ------------------ | ------------ | ---- | ----------------- |
stamp
optimization
| ORIG_START_SHEET_NO | Integer | Original | for Weightcalc |
| ------------------- | ------- | -------- | -------------- |
start page
| ORIG_SPLIT_ID | Long / 0 |     | KW_SPLIT_ID of the original |
| ------------- | -------- | --- | --------------------------- |
document
PALETTENO Integer/10 Pallet Number of the pallet to be shipped
number
| POSTAGE          | Integer/10 | Fee       | Postage for IT franking |
| ---------------- | ---------- | --------- | ----------------------- |
| POSTAGEEFFECTIVE | Integer/10 | Effective | Postage after discount  |
fee
| RECEIVER_NAME       | Character/30 | Name     |     |
| ------------------- | ------------ | -------- | --- |
| RECEIVER_PLACE      | Character/30 | Location |     |
| RECEIVER_POSTALCODE | Character/20 | Postal   |     |
code
| RECEIVER_STREET | Character/30 | Street   |     |
| --------------- | ------------ | -------- | --- |
| SENDDAY         | Long /2      | Shipment |     |
date
| SENDER_POSTALCODE | Character/5 | Postal |     |
| ----------------- | ----------- | ------ | --- |
code
(Sender)
| SENDMONTH | Long /2 | Shipment |     |
| --------- | ------- | -------- | --- |
month
| SENDYEAR | Long /4 | Shipment |     |
| -------- | ------- | -------- | --- |
year
| TARIFFID | Long/10 | Tariff (ID) |     |
| -------- | ------- | ----------- | --- |
TARIFFRESULTID Long/10 Tariff Id in the TarifResult table, that is the
|     |     | result (ID) | actual postal cost |
| --- | --- | ----------- | ------------------ |
Parameters for creating sample shipments so that Deutsche Post AG can approve IT franking
| SENDER_COMPANY    | Character / 255 |     | Sender's company name |
| ----------------- | --------------- | --- | --------------------- |
| SENDER_COMPANY_ID | Character / 10  |     | Sender's company ID   |
SENDER_NAME Character / 255   Contact at the sender's company
Default value: John Smith
| SENDER_STREET | Character / 30 |     | Sender's street   |
| ------------- | -------------- | --- | ----------------- |
| SENDER_PLACE  | Character / 30 |     | Sender's location |
Serie M/ as a Jakarta EE application 6.26 84

Installation and Configuration of M/OMS DO
Name Type Display Description
name
SENDER_PHONE Character / 255 Contact's telephone number
SENDER_FAX Character / 255 Contact's fax number
SENDER_MAIL Character / 255 Contact's e-mail address
2. In the M/OMS example configuration file moms.conf.xml, there are example stacks in the
project MOMS DO.
If you wish to use these example stacks, copy the stacks into your M/OMS configuration file.
3. As a default, the IT franking output position is only available for documents output with the
page orientation portrait, and has to be adjusted to a customer-specific position. If the page
orientation is to be landscape, then this setting must also be adjusted.
9.4 Switch to current DPAG pricelists
From time to time, the Deutsche Post AG adds new price lists. DPAG price list changes are
®
transferred by kwsoft to an internal price-list configuration XML and provided to the customer.
To import a new price list into M/Workbench, copy it from the assembled directory \target\bin
\mdo-workbench\Pricelists to your Workspace, project Configuration, and Pricelists folder, and then
follow these steps:
1. Open the file moms.mdo.providers.conf.xml
2. Under POSTAL SERVICE PROVIDER /DEUTSCHE POST AG/ PRICE LISTS/ adjust the name of
the price list.
3. Synchronize with the repository the following resources:
• Current price list (e.g. pricelist.dpag.54.xml)
• Customized moms.mdo.providers.xml
How exactly the resources to be synchronized are transferred to the Serie M/
resource repository can be found in the chapter "Triggering repository
synchronization via M/Workbench" in the manual 'Ressource management in
Serie M/'.
Serie M/ as a Jakarta EE application 6.26 85

10. M/OMS Input X Installation
10.1 Overview
To use M/OMS INPUT X, follow the installation steps described in this chapter.
The installation of M/OMS INPUT X essentially includes:
• the assembly of the client component,
• the setup of the necessary database tables,
• the installation and configuration of the web interface.
The following sections describe each component of the installation in detail.
For information on setting up the associated web interface, see the Quarkus Serie M/
Manual.
10.2 System Requirements
The installation and operation of M/OMS Input X require a functional installation of M/OMS.
Before you begin the installation, make sure that:
• M/OMS is fully installed and operational,
• sufficient permissions are in place to create directories and run scripts,
• the resources generated by the assembly are available.
10.3 Assembly of the client component
First, copy the \Assembly directory from the installation media to a writable local partition. The
included scripts will create a working directory named work and a target directory named target
in this directory for the assembly process.
To do this, run the batch file:
run_assembly.bat
After the batch file is run, the following directories are automatically created:
/work
/target
Afterwards, the compiled installation resources will be available in the /target directory.
Serie M/ as a Jakarta EE application 6.26 86

M/OMS Input X Installation
There you will find the following subdirectories:
/bin
/ddl
/ini
The /bin/inputx-runner-cli directory contains the resources for the InputX CLI client. The /target/ddl
directory contains the scripts for creating or updating the database.
10.4 Installation components
The following sections describe the individual components of the M/OMS Input X installation.
10.4.1 Setting up the database tables
As part of the installation, the database tables required for M/OMS Input X must be set up. After
assembly, the resources needed for this are located in the directory:
/target/ddl
10.4.2 Installation and Configuration of the Web
Interface
The installation of M/OMS Input X includes the client part as well as the deployment and
configuration of the associated web interface.
The setup of the web interface is not part of this document. You can find the relevant
description in the Quarkus Serie M/ Manual.
10.4.3 The configuration file client.ini
After successful assembly, the client.ini file is located in the Input X Client directory (e.g.,
under ..\target\bin\inputx-runner-cli). The file contains the client-side configuration of the
application.
• Changes and additions should be made using the assembly tool and the
‘profile.properties’ file.
• A list of all supported Ini entries can be found in the reference 'The Serie M/
Configuration Files'
Beispiel:
[InputX]
working_directory=
[InputX|Datasource]
Serie M/ as a Jakarta EE application 6.26 87

M/OMS Input X Installation
db-kind=postgresql
username=qa
password=qa
schema=mxcs
jdbc_url=jdbc:postgresql://docker-3.hq.kwsoft.de:8065/seriem
[M/OMS]
ReceiverServiceRestConnectionUrl=http://docker-3:8060/moms-receiver-service-rest/
[M/OMS|ReceiverRest]
ClientRequestFilter=
technicaluser.loginId=qa
technicaluser.password=B094D42723FFDFAB
[Logging|Appender|ixFile]
class=de.kwsoft.logging.appender.FileAppender
[Logging|Appender|ixFile|options]
File=logs/inputx.log
Layout=ixLayout
Append=false
[Logging|Layout|ixLayout]
class=de.kwsoft.logging.layout.PatternLayout
[Logging|Layout|ixLayout|options]
ConversionPattern=%d %-5p %-25c{1} - %m%n
[Logging|Logger|inputx]
Appender=ixFile
Level=INFO
[Logging|Log4jLogger]
Appender=ixFile
Level=WARN
Under /InputX/Environment at https://ftp.kw-data.de/release/_Documentation/6.26/
exampleFiles/DocsExampleFiles626.zip, you will find helpful sample files for setting up
M/OMS Input X.
10.5 Install InputX Client
The assembly process creates a directory containing all the libraries, scripts, and resources
required for operation in the runtime system. This directory must be copied to the respective
target client computers; Input X is launched from there.
For details on how to use M/OMS Input X, please refer to the manual M/OMS Input X.
10.6 Providing sample scripts
Sample scripts are provided to assist with installation and operation. These can be used as a
basis for customer-specific setup.
Serie M/ as a Jakarta EE application 6.26 88

11. Possible further steps after
installation
In this chapter you will find information about the possibilities of individual configuration after
Serie M/ installation.
This includes topics such as an update from version 6.16 to 6.26 or the logging of certain user-
interactive events.
The topic SingleSignOn in the environment of the Serie M/ can be found in the manual
'Single Sign On with Serie M/'.
11.1 Updating Serie M/
Updating the Serie M/ implies the update from version to version which e.g. means from version
6.15 to version 6.16 to version 6.26.
Before carrying out the update to the next version, ensure that the server is stopped.
Running OMS processes and Online-Eraser have to be stopped also.
11.1.1 Where can I find information about
innovations?
In these places, you will find information about the new items and subjects of each release.
1. Some manuals is a chapter called "What is new" placed before. New features of the
according Serie M/ product are listed there.
2. The Releasenotes provide a technical overview about new features, enhancements and
solved bugs. They can be downloaded by our Jira-Download area.
3. Serie M/- Trainings also consider new features compared to former release versions.
11.1.2 Update Release 6.16 to Release 6.26
The Update from Release 6.16 to 6.26 has to be done in the following four steps:
11.1.2.1 Step 1: New-Assembling
Just like with every update within a release a new assembly process has to be run. Beforehand,
check the selected components that are to be included during the process. (see Chapter 3,
Serie M/ System Modules).
Serie M/ as a Jakarta EE application 6.26 89

Possible further steps after installation
• We generally recommend the creation of a new template file profile-
template.properties. Between the different GA versions and especially between
different releases, new properties can always be added for working with the Serie M/.
11.1.2.2 Step 2: Database Update
• Before updating your database please take care about the according notes within the
SQL update scripts.
• M/OMS Server, database: To improve system stability in case of messaging problems,
parallel stacks now also send their response via a database table. For this purpose,
the SQL script <database type>_317.sql is available in the Assembly Tool directory
ddl/MOms/update.
• When using the DB2 database, in addition to the last executed script
DB2UpdateXX.sql, the script DB2CreateTempTables.sql needs to be executed.
1. Use the following SQL statements to determine your database version. Replace the
placeholder <schema> with your M/TEXT, M/OMS as well as M/OMS DO corresponding
database schema.
Database Statement
M/TEXT Database select SIDATABASEVERSION from <schema>.MXCSSERVERINFO;
M/OMS Database select DBVERSION from <schema>.MOMS_SYSDATA;
M/OMS DO Database select DBVERSION FROM <schema> MDOSYSDATA;
2. Execute the relevant update scripts for M/TEXT, M/OMS and M/OMS DO from the respective
directory to get to the last actual version of the new release.
Product Explanation
M/TEXT Directory: target/ddl/MText/
If your database version is, for example, 27, execute all scripts
starting from <database>-Update28.sql one after another.
M/OMS Directory: target/ddl/MOms/Update
If, for example, your database version is 3.05, execute all scripts
starting from <database> Update_306.sql one after another.
M/OMS DO Directory: target/ddl/MDO/Update.
If, for example, your database version is 6.701 , execute the
scripts starting from <database> t-update6.701to6.702.sqlone
after another
11.1.2.3 Step 3: Deployment
• Deploy the EAR file(s) created by the assembly tool in accordance with your installation
scenario (see Chapter 2, Installation Scenarios).
Serie M/ as a Jakarta EE application 6.26 90

Possible further steps after installation
11.1.2.4 Step 4: M/Workbench Update
Unpack the created Zip-File by the assembly tool from the directory /target/bin/Workbench/ and
continue as described in Chapter 2, Installation Scenarios.
11.2 Serie M/ Event-Logging
The Serie M/ offers the option of logging certain user interactive events. To make this possible,
the relevant settings must be set in advance. This process is described for each product below.
Please ensure that all parties who have access to personal data handle said data
confidentially. We strongly recommend that all parties are required to keep such data
confidential and secret and to comply with data protection regulations as set out in the
GDPR.
11.2.1 M/TEXT Document Event Logging
All operations connected to the creation, processing, output, and deletion of documents are
executed centrally on the M/TEXT server in the form of jobs. M/TEXT supports logging of these
document operations using 'Document Event Logging'.
Relevant events are transferred to an implementation of an interface designed for this purpose
during the execution of document operations. M/TEXT includes a standard implementation of
this interface, which logs the document operations based on Log4j (kühn & weyh uses Log4j
in version 2). The interface is realized as an open Java Service Provider interface and can be
implemented individually per customer in order to carry out logging in a different format.
There are functions available for the following events:
• Open document
• Close document
• Save/change document
• Finalize/print document
• Export document
• Delete document
• Change of document metadata
The following parameters are transferred:
• Document ID
• User ID
• Time
• Metadata values new and old (for changes to document metadata)
• An error message will be output if there is one.
Serie M/ as a Jakarta EE application 6.26 91

Possible further steps after installation
11.2.1.1 Standard Implementation
The product M/TEXT includes a standard implementation of the EventListener interface (=Event
Logging Service), that writes information regarding a variety of events to a log file, e.g. the file
mtext-document-event-logging-service.log.
The default implementation is called de.kwsoft.mtext.server.event.DocumentEventListenerImpl.
To ensure that the document actions you want logged are logged, proceed as follows:
1. Adjust the profile.properties accordingly before assembly.
2. Define the LOG events you want to record, e.g.
OPEN;CLOSE;SAVE;DELETE;EXPORT;PRINT;METADATA
You can find specific descriptions of possible LOG events in the Javadoc located in
the \target\bin\API\mtext-API\javadoc directory.
3. Use LogUserID= to determine whether logging will be based on the user name (=true)
or be anonymous (=false). As a default and to ensure data protection, the user name
"anonymous" will be recorded, i.e. the standard logger will only record the user ID if
explicitly instructed to do so.
4. Ensure that the LOG-LEVEL is set to DEBUG in the server.ini, or no logging will take place.
5. Expand an appropriate appender for Document Event Logging.
Excerpt from the profile.properties file
## zu installierende Komponenten ##
installer.product=moms,mdo,mtext,muser,mtext-document-event-logging-service
; ----------------------------------------------------------------------------
; Defines events of DocumentLogging
; ----------------------------------------------------------------------------
ini.MTextServer|DocumentEventLogging.LogEvents=OPEN;PRINT;CLOSE;DELETE;
EXPORT;SAVE;METADATA
ini.MTextServer|DocumentEventLogging.LogUserId=true
; ----------------------------------------------------------------------------
; Logs entries for DocumentEvent
; ----------------------------------------------------------------------------
ini.Logging|Logger|DocumentEventLoggingService.level=DEBUG
ini.Logging|Logger|DocumentEventLoggingService.Appender=
DocumentLoggingAppender
ini.Logging|Logger|DocumentEventLoggingService.Additivity= false
; ----------------------------------------------------------------------------
; Appender: DocumentLoggingAppender
; ----------------------------------------------------------------------------
ini.Logging|Appender|DocumentLoggingAppender.class=de.kwsoft.logging
.appender.FileAppender
ini.Logging|Appender|DocumentLoggingAppender|options.File=${CSHome}/server/
log/DocumentEventLogger.log
ini.Logging|Appender|DocumentLoggingAppender|options.Layout=fileLayout
As an alternative to the entries in profile.properties, you can also make entries directly
in server.ini:
; Defines events of DocumentLogging
; ----------------------------------------------------------
[MTextServer|DocumentEventLogging]
LogEvents=OPEN,PRINT,CLOSE,DELETE,EXPORT,SAVE,METADATA
LogUserId=true
; ------------_----------------------------------------------
; Logs entries for DocumentEvent
Serie M/ as a Jakarta EE application 6.26 92

Possible further steps after installation
; ------------------------------------------------------------
[Logging|Logger|DocumentEventLoggingService]
Level=DEBUG
Appender=DocumentLoggingAppender
Additivity= false
; ------------------------------------------------------------
; Appender: DocumentLoggingAppender
; ------------------------------------------------------------
[Logging|Appender|DocumentLoggingAppender]
class=de.kwsoft.logging.appender.FileAppender
[Logging|Appender|DocumentLoggingAppender|options]
File=${CSHome}/server/log/DocumentEventLogger.log
Layout=fileLayout
11.2.1.2 Customized implementation
EventListeners can also be implemented individually so that they carry out customized actions
for the events. They are loaded using the Java Service Provider Interface (SPI).
To ensure that the EventListener implementation is loaded during the M/TEXT Server run-time,
you must enter the fully qualified Java class name for the implementation into the fileMETA-INF
\services\de.kwsoft.mtext.api.server.event.DocumentEventListener. And of course it must
also be available in the Jar file.
1. To do this, implement the Java
interfacede.kwsoft.mtext.api.server.event.DocumentEventListener.
2. Embed the file mtextAPI-6.26.0.jar, from the directory \target\bin\API\mtext-api\jar\ into the
Java classpath.
The JAR file is then added into the assembled EAR via the assembly tool component installer-
custom-classes. (See also Section 1.4, “Embedding Customer Specific JAR Files in the EAR
Server”)
11.2.2 M/OMS Event Logging (Event-API)
Implementation of a logging mechanism makes it possible to log actions triggered by a user
in the Cockpit. Relevant callback methods can also be called. During execution of user actions,
specific events are transmitted to implementations of what is known as an EventListener.
The EventListeners can be called, as an example, for the following events:
• deletion of collect print files, documents, and stack runs
• display of collect print files, editing jobs, stack runs, active stacks, eraser information, user
settings, configurations, document previews, control jobs, and print jobs
• creation and editing of filters that can be set in a variety of locations
• edit implementation: renewed document splitting, changes to values for split lists, changes to
runtime parameters, changes to document selections, turning split documents on and off with
or without resetting filters
• downloading collect print files, documents, and configurations
• printing documents, collect print files
Serie M/ as a Jakarta EE application 6.26 93

Possible further steps after installation
• starting a stack: timed stacks and stacks that start immediately
• starting an eraser: timed erasers and erasers that start immediately
®
kwsoft offers a standard implementation for event logging. It is also possible to program a
customized implementation.
11.2.2.1 Standard Implementation
The product M/OMS includes a standard implementation of the EventListener interface (=Event
Logging Service) that writes information regarding a variety of events to a log file, e.g. moms-
cockpit-event-logging-service.log
To ensure that the user actions you want logged are logged, proceed as follows:
1. Adjust the profile.properties file accordingly before assembly, by, among other actions, giving
the installer.product property the additional value moms-event-logging-service.
2. Define the desired LOG events for this value, e.g.
SET_PASSWORD;DELETE_COLLECT_FILES;DELETE_DOCUMENTS, etc.
The possible LOG events are listed in the Javadoc located in the directory \target
\bin\API\momsEventAPI\javadoc.
3. Use LogUserID= to determine whether logging will be based on the user name (=true)
or be anonymous (=false). As a default and to ensure data protection, the user name
"anonymous" will be recorded, i.e. the standard logger will only record the user ID if
explicitly instructed to do so.
4. Ensure that the LOG-LEVEL is set to DEBUG in the server.ini, or no logging will take place.
5. If the server.ini does not include a relevant appender, add one for Event-Logging.
Excerpt from the profile.properties file
## zu installierende Komponenten ##
installer.product=moms,mdo,mtext,muser,moms-event-logging-service
ini.M/OMS|MomsCockpitEventLoggingService.LogEvents=
ini.M/OMS|MomsCockpitEventLoggingService.LogUserId=false
ini.Logging|Logger|MomsCockpitEventLoggingService.level=DEBUG
[Logging|Appender|fileMomsCockpitEventLoggingService]
class=de.kwsoft.logging.appender.RollingFileAppender
[Logging|Appender|fileMomsCockpitEventLoggingService|options]
Append=true
Layout=fileLayout
MaxFileSize=100MB
MaxBackupIndex=10
File=${CSHome}/server/log/moms-cockpit-event-logging-service.log
11.2.2.2 Customized implementation
EventListeners can also be implemented individually so that they carry out customized logging of
events. They are loaded using the Java Service Provider Interface (SPI).
Serie M/ as a Jakarta EE application 6.26 94

Possible further steps after installation
To ensure that the EventListener implementation is loaded during the M/TEXT Server run-time,
you must enter the fully qualified Java class name for the implementation into the fileMETA-INF
\services\de.kwsoft.moms.api.event.cockpit.EventListener. And of course it must also be
available in the Jar file.
1. Implement the Java interfacede.kwsoft.moms.api.event.cockpit.EventListener.
2. Embed the file momsEventAPI-6.26.0.jar from the directory target\bin\API\momsEventAPI
\jar\ into the Java classpath. (You can view an example implementation in the directory
\target\bin\API\momsEventAPI\example.)
The JAR file is then added into the assembled EAR via the assembly tool component installer-
custom-classes. (see also Section 1.4, “Embedding Customer Specific JAR Files in the EAR
Server”)
Implementations may not execute any long running actions that worsen Cockpit
reaction times for the user. In addition, the EventListener callback methods may not
throw any runtime exceptions, e.g. regarding controlling access rights.
11.2.3 M/OMS DO Event Logging
A logging mechanism is implemented that allows programs triggered by a user in the M/OMS DO
Cockpit to be logged. Relevant callback methods can also be called. During execution of
user actions, specific events are transmitted to implementations of what is known as an
EventListener.
The relevant events must be located in a line, separated by semicolons, and the Log level must
be set to DEBUG.
Potential log events include, e.g.
DELETE_MDO_JOBS;GET_CONFIGURATION_FILE;GET_ACCOUNTING_VIEW_DATA_SETS;
The possible LOG events are listed in the Javadoc, located in the directory \target\bin\API
\mdoEventAPI\javadoc.
Excerpt from the profile.properties file
## zu installierende Komponenten ##
installer.product=....,mdo-event-logging-service
ini.M/OMS\\.DO|MdoCockpitEventLoggingService.LogEvents=
ini.M/OMS\\.DO|MdoCockpitEventLoggingService.LogUserId=false
ini.Logging|Logger|MdoCockpitEventLoggingService.level=DEBUG
[Logging|Appender|fileMdoCockpitEventLoggingService]
class=de.kwsoft.logging.appender.RollingFileAppender
[Logging|Appender|fileMdoCockpitEventLoggingService|options]
Append=true
Layout=fileLayout
MaxFileSize=100MB
MaxBackupIndex=10
File=${CSHome}/server/log/mdo-cockpit-event-logging-service.log
The same conditions described in Section 11.2.2, “M/OMS Event Logging (Event-API)”
apply to implementing M/OMS DO event logging.
Serie M/ as a Jakarta EE application 6.26 95

Possible further steps after installation
11.2.4 M/USER Event Logging
The default implementation de.kwsoft.muser.server.event.MUserChangeEventListenerImpl writes
messages with the LogLevel=DEBUG.
Before assembly, please add the following entry to theprofile.properties file:
installer.product = ......,muser-event-logging-service
Customized implementation is also possible.
11.2.5 Sever Based Event Logging
A Java Service provider interface (ActivationEventListener) makes logging of server based
resource changes possible.
A log is made both when sending activation packets and when activating resources from
activation packets.
The following information will be logged:
• name of the activation packet, user ID of the user that executed the repository synchronization
or created the activation packet, time stamp
• Name of the activation packet, name of the resource to be created/updated, ID + version of the
installed resource in the database, user ID (technical activation user), time stamp
There are three types of activation events:
1. package sent event
The event is called when the activation packet is received by the server. It contains the date
on which the event was called, the packet name, the packet version, the document user ID,
and a simple event message.
2. resource activation event
The event is called during the activation process and reports every individual resource from
the packet to be activated. It contains the date on which the event was called, the resource
name, the resource version currently installed in the database, the packet name, the packet
version, the ‘activation server’ user ID, and a simple event message.
3. package activation event
The event is called after all resources from the packet have been processed and packet
activation is complete. It contains the date on which the event was called, the packet name,
the packet version, the ‘activation server’ user ID, and a simple event message.
The standard implementation is provided in the ActivationEventLoggingService project. To activate
it, you have to activate de.kwsoft.mtext.api.server.event.ActivationEventListener in the EAR.
11.3 Import user data
In the process of Serie M/ installation, previously exported user data (companies, departments,
users, attributes and roles - or combinations thereof) can be re-imported into Serie M/.
Serie M/ as a Jakarta EE application 6.26 96

Possible further steps after installation
This can be done in two ways.
1. Via the M/USER perspective in M/Workbench or alternatively
2. via the command line.
The exact procedure is described in the chapter "Importing M/USER data" in the user
manual "M/Workbench for M/TEXT - Administration and Configuration".
Serie M/ as a Jakarta EE application 6.26 97

12. Appendix
12.1 Check Lists
12.1.1 Installation requirements on the server
| ToDo                            | When? | Who? | Done! |
| ------------------------------- | ----- | ---- | ----- |
| Set up Java Runtime Environment |       |      |       |
Operating system user for the application server has access
to the printer/printer queues
Operating system user for the application server has access
to the network
Operating system user for the application server has access
to the application administration directory (Serie M/ Home
Directory)
| Application server installation/preparation |     |     |     |
| ------------------------------------------- | --- | --- | --- |
MS SQL Server: Installation/Configuration XA capability
| Create database users + prepare database schema. The |     |     |     |
| ---------------------------------------------------- | --- | --- | --- |
database users require the following local DB admin rights:
• create
• read
• update
• delete
• alter
| Version control system is tethered/installed          |     |     |     |
| ----------------------------------------------------- | --- | --- | --- |
| Version control system user has been created          |     |     |     |
| VCS client has been installed on the M/TEXT Server(s) |     |     |     |
12.1.2 Installation requirements on the client
| ToDo                            | When? | Who? | Done! |
| ------------------------------- | ----- | ---- | ----- |
| Set up Java Runtime Environment |       |      |       |
Network access to the application server is set up (network
topology, firewalls, etc.)
Serie M/ as a Jakarta EE application 6.26 98

Appendix
12.1.3 M/Workbench installation requirements
ToDo When? Who? Done!
Set up Java Runtime Environment
Network access to the application server and version
control system is set up (network topology, firewalls, etc.)
12.2 Logging in Serie M/
The assembly process creates a standard logging configuration automatically for every Serie M/
module.
12.2.1 Adjust Logging Settings
There are a variety of ways to change this configuration:
1. If you want to make basic changes to the configuration, it is best to do so via the
profile.properties file.
To write logging information about the Cockpit to your own log file, open the file
and allow the assembly process to access the following properties:
#LOGGING für MomsDataProviderRest
ini.Logging|Logger|de|kwsoft|moms|rest.Level=DEBUG
ini.Logging|Logger|de|kwsoft|moms|rest.Appender=MomsRestFile
ini.Logging|Logger|de|kwsoft|moms|rest.Additivity=false
ini.Logging|Appender|MomsRestFile.class=
... de.kwsoft.logging.appender.FileAppender
ini.Logging|Appender|MomsRestFile|options.Append=false
ini.Logging|Appender|MomsRestFile|options.Layout=iaLayout
ini.Logging|Appender|MomsRestFile|options.File=
... /opt/serie-m/server/log/MomsDataProviderRest.log
ini.Logging|Layout|iaLayout.class=de.kwsoft.logging.layout.PatternLayout
ini.Logging|Layout|iaLayout|options.ConversionPattern=%d%-5p %-25c{1} - %m%n
As result you got the following entries within the file server.ini:
[Logging|Logger|de|kwsoft|moms|rest]
Additivity=false
Appender=MomsRestFile
Level=DEBUG
[Logging|Appender|MomsRestFile]
class=de.kwsoft.logging.appender.FileAppender
[Logging|Appender|MomsRestFile|options]
Append=false
File=/opt/serie-m/server/log/MomsDataProviderRest.log
Layout=iaLayout
[Logging|Layout|iaLayout]
class=de.kwsoft.logging.layout.PatternLayout
[Logging|Layout|iaLayout|options]
ConversionPattern=%d%-5p %-25c{1} - %m%n
2. If you wish to change the logging behavior in the short term, for example in order to get
more information on an error, you can adjust the Ini file accordingly.
Serie M/ as a Jakarta EE application 6.26 99

Appendix
You will find more information in the reference 'Serie M/ Configuration Files'.
12.2.2 Logging via Graylog
The Serie M/ supports the use of the logstash-gelf appender. With this appender it is possible to
send log messages to the Graylog Log Management System.
Example configuration:
; ----------------------------------------------------------------------------
; Appender graylogAppender
; ----------------------------------------------------------------------------
[Logging|Appender|graylogAppender]
class=biz.paluch.logging.gelf.log4j2.GelfLogAppender
[Logging|Appender|graylogAppender|options]
Host=udp:localhost
Port=12201
Version=1.1
MaximumMessageSize=8192
;AdditionalFieldTypes=fieldName1=String,fieldName2=long,fieldName3=Long,
fieldName4=double,fieldName5=Double,fieldName6=discover
PatternFields=patternFields
LiteralFields=literalFields
MdcFields=mdcFields
[Logging|Fields|patternFields]
timestamp=%d{dd MMM yyyy HH:mm:ss,SSS}
level=%level
simpleLoggerName=%c{1}
loggerName=%c
server=%host
server.fqdn=%host{fqdn}
[Logging|Fields|literalFields]
greetings=Hello
[Logging|Fields|mdcFields]
mdc1=mdcValue
If you have specific questions about this, please contact our consulting team.
12.3 FAQs
12.3.1 Which client libraries do I need for my
application server?
To run Serie M/ Client applications, you must first install client libraries for the application server
you wish to use. The libraries must be copied from the application server's installation directory
to the client computer.
Serie M/ as a Jakarta EE application 6.26 100

Appendix
Examples of application server client libraries
Application server Example of required client libraries
WildFly The following library is required in the client's CLASSPATH:
• wildfly/bin/client/jboss-client.jar
The path to the client libraries must be entered at various points during installation. Please
ensure that the client libraries are accessible from the clients. In addition, please ensure that
these libraries are compatible with the relevant version of your application server, and ensure
that new versions of the libraries are shared on the clients after updating the application server.
12.3.2 How are Naming URLs configured?
The Serie M/ System communicates using EJB and JMS messages. Messages are exchanged
between individual modules on the Serie M/ Server, between client and server, and,
when operating in a cluster, between different server nodes. It is necessary to provide EJB
communication URLs (naming URLs or provider URLs) and other messaging settings at various
points so that the system can address the message targets.
The naming URLs are different depending on the type of application server in use. For Wildfly,
the naming URLs are created by the assembly tool, so that in this case, in most places, the
naming URLs are not entered directly as properties.
Example of naming URLs/provider URLs
Application server Example for parameter naming URLs
Wildfly http-remoting://localhost:8080
12.3.3 How can I encrypt JBoss data source
passwords?
There are several ways to encrypt passwords stored in the JBoss AS configuration file for
data sources.
12.3.4 How can several similar printers be mapped
in a property file in the M/TEXT Client?
A practical example:
The insurance salesman Luis has a local Kyocera 2000d printer. It is called 'Printer_Luis'.
The insurance salesman Andreas has a Epson 4711 printer in his office. It is called
'Printer_Andreas'. Both printers have the same paper tray settings.
Unsurprisingly, the insurance company wants the ability to adjust the settings for both
printers' paper trays using a single property file.
To make this possible, they must use the following procedure:
Serie M/ as a Jakarta EE application 6.26 101

Appendix
Function call
1. Open the following directory:
• in Windows: %USERPROFILE%\.kwsoft
• in Unix: $HOME/.kwsoft
2. Open the mtext.cs.properties file from this directory.
3. Adjust the properties PrinterNameSearchPattern= and PrinterNameReplacePattern=.
In the example above, this looks as follows:
• PrinterNameSearchPattern=(.*)_.*
• PrinterNameReplacePattern=$1
The syntax for regular expressions depends on the structure of the printer names
selected. Alternatively, you could define the regular expression with help from a list:
• PrinterNameSearchPattern=(Printer_Luis|Printer_Andreas)
• PrinterNameReplacePattern=Printer
4. Open the M/TEXT Editor.
5. Enter the menu command FILE/CONFIGURATION/PRINTER.
6. Select either Printer_Luis or Printer_Andreas and confirm by clicking OK.
7. This will create a mtext.cs.printers.Printer.properties file that will be saved to the following
directory:
• in Windows: %USERPROFILE%\.kwsoft
• in Unix: $HOME/.kwsoft
The file is structured as follows:
# Input tray for .OCL ((9))
Tray9=Form-Source
# Input tray for .OCL ((8))
Tray8=Form-Source
# Input tray for .OCL ((7))
Tray7=Form-Source
# Input tray for .OCL ((6))
Tray6=Form-Source
# Input tray for .OCL ((5))
Tray5=manual
# Input tray for .OCL ((4))
Tray4=Cassette 2
# Input tray for .OCL ((3))
Tray3=Cassette 1
# Input tray for .OCL ((2))
Tray2=Automatic
# Input tray for .OCL ((1))
Tray1=Form-Source
# Unique printer name.
PrinterName=Printer_Luis
At this point, the important thing is that the last file entry (PrinterName) is ignored, so that the file
can be used generally for a variety of printer names.
8. Share the mtext.cs.properties file with the users that are to have access to this general property
file.
9. Each user then copies the file into the following directory on their computer:
• in Windows: %USERPROFILE%\.kwsoft
• in Unix: $HOME/.kwsoft
Serie M/ as a Jakarta EE application 6.26 102

Appendix
... and opens it.
10. They then adjust the properties PrinterNameSearchPattern= and
PrinterNameReplacePattern= as follows:
• PrinterNameSearchPattern=(.*)_.*
• PrinterNameReplacePattern=$1
Now, if the users select the printer Printer_Luis or Printer_Andreas from the PRINT dialog
of either printer, in both cases the paper tray settings from the mapped property file
mtext.cs.printers.Drucker.properties will be used.
12.3.5 Optional Jar files for the M/TEXT Client
Some of the Jar files delivered with the M/TEXT Client are only required for certain functions. It is
therefore possible, in the interest of saving memory, to remove individual Jar files from the client
installation. If in doubt, please discuss this with the kühn & weyh service department.
Attempting to use the functions in question during operation my cause application
errors (ClassNotFoundException).
Optional Jar files required for
batik-all-1.7.jar • Use of SVG graphics
• Use of ribbon menus
flamingo-6.4.0.jar • Use of ribbon menus
trident-1.3.0.jar
zxing-core-2.0.jar • Use of QR codes
mtextConvert-6.x.0.jar • Use of Open XML export/import
ooxml-schemas-1.1.jar
xmlbeans-2.3.0.jar
poi-3.8-beta3.jar
poi-ooxml-3.8-beta3.jar
dom4j-1.6.1.jar
bcprov-jdk14-138.jar • PDF signatures
itext-2.1.7.jar
12.4 Automatic Authentication for M/OMS
Cockpit
For cases where no login is required in the M/OMS Cockpit, a fixed user can be configured in the
server.ini file.
This is a security risk and should only be used in environments in which unauthorized
access is not possible.
Serie M/ as a Jakarta EE application 6.26 103

Appendix
Automatic authentication is turned off using the Ini entries BypassLogin, LoginName4Bypass,
LoginPassword4Bypass as well as LoginPassword4BypassEncrypted.
Individual values for the entries can be found in the reference Serie M/ Configuration
Files.
Serie M/ as a Jakarta EE application 6.26 104