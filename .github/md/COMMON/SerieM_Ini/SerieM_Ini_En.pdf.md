Serie M/ 6.26
Reference
Serie M/ Configuration Files
This manual was released at 30.04.2026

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
1. Introduction........................................................................................................................... 1
1.1. Placeholders in Ini Files .............................................................................................. 1
1.2. General Section [SerieM] ............................................................................................ 2
2. M/TEXT INI Entries ................................................................................................................. 3
2.1. M/TEXT Server ............................................................................................................ 3
2.2. M/TEXT Client ............................................................................................................ 14
2.3. M/TEXT Offline Client................................................................................................ 34
2.4. M/TEXT Integration Adapter ...................................................................................... 36
2.5. M/Workbench ........................................................................................................... 40
2.6. M/TEXT BatchAdapter............................................................................................... 41
2.7. M/TEXT ContentHub .................................................................................................. 42
3. M/OMS INI Entries ............................................................................................................... 46
3.1. M/OMS Server........................................................................................................... 46
3.1.1. Section [M/OMS] ............................................................................................ 46
3.1.2. M/OMS Cluster Communication ..................................................................... 58
3.2. M/OMS Integration Adapter ...................................................................................... 60
3.2.1. Section [M/OMS|IntegrationAdapter] ............................................................. 60
3.3. M/OMS API Client Applications ................................................................................. 61
3.3.1. Section [M/OMS] ............................................................................................ 61
3.3.2. Section [M/OMS|MomsApi] ............................................................................ 63
3.3.3. Section [M/OMS|MomsServerApiRest] ........................................................... 63
3.3.4. Section [M/OMS|ReceiverRest] ....................................................................... 64
3.3.5. Section [M/OMS|DataStorage] ....................................................................... 64
3.3.6. M/OMS Client ................................................................................................. 66
3.3.7. M/OMS JoblistReader ..................................................................................... 67
3.4. Single Sign-On (SSO) ................................................................................................. 68
3.5. Disable login providers for M/OMS modules ............................................................. 69
4. M/OMS DO INI Entries ......................................................................................................... 70
4.1. M/OMS DO ................................................................................................................ 70
4.1.1. Section [M/OMS.DO|SERVER] ......................................................................... 70
4.1.2. Section [M/OMS.DO|MOMS] .......................................................................... 71
4.1.3. Section [M/OMS.DO|MText] ........................................................................... 72
4.1.4. Section [M/OMS.DO] ...................................................................................... 72
4.1.5. Section [M/OMS.DO|AmServer|Cert] ............................................................. 73
4.1.6. Section [M/OMS.DO|AmServer|Prod] ............................................................ 73
4.1.7. Section [M/OMS.DO|Client|Communication|EJB] .......................................... 74
4.1.8. Section [M/OMS.DO|Client|moms] ................................................................ 74
4.1.9. Section [M/OMS.DO|SERVER|Database] ......................................................... 75
4.1.10. Section [M/OMS.DO|MOMS|Database] ........................................................ 76
4.1.11. Section [M/OMS.DO|MUser|Database] ........................................................ 76
4.1.12. Section [DataSource|SerieM] ........................................................................ 77
4.1.13. Section [DataSource|MUser] ........................................................................ 77
4.1.14. Section [DataSource|MDO ........................................................................... 77
5. M/OMS INPUT X INI Entries ................................................................................................. 79
5.1. InputX ....................................................................................................................... 79
5.1.1. Section [InputX] .............................................................................................. 79
5.1.2. Section [InputX|Datasource] .......................................................................... 80
5.1.3. Section [M/OMS] ............................................................................................ 80
5.1.4. Section [M/OMS|ReceiverRest] ....................................................................... 80
5.1.5. Section [M/OMS|DataStorage] ....................................................................... 81
6. Serie M/ Logging Configuration ............................................................................................ 82
6.1. Logging Settings........................................................................................................ 83
6.1.1. Log-Level Configuration .................................................................................. 83
6.1.2. Output file Configuration ............................................................................... 84
6.1.3. Sending E-Mails When Errors Occur ............................................................... 84
Serie M/ Configuration Files 6.26 iii

Table of Contents
6.1.4. Ini Entries for logging, in detail ....................................................................... 86
6.2. Serie M/ INI Entries for the Event-Logging ................................................................. 87
6.2.1. M/TEXT Server ................................................................................................ 87
6.2.2. M/OMS Cockpit .............................................................................................. 89
6.2.3. M/OMS DO ..................................................................................................... 89
Serie M/ Configuration Files 6.26 iv

1. Introduction
Since the introduction of the Serie M/ Quarkus application, the technical settings for Serie M/
have been made available in different ways depending on the system. In the Serie M/ client
programs (M/Workbench, Input X, various Java APIs, etc.) as well as in the various Serie M/ JEE
applications, the settings are still provided via INI files. The Serie M/ Quarkus application obtains
its settings in a different way.
For information on configuring the Serie M/ Quarkus application, please refer to the
Serie M/ Quarkus documentation.
The notes below apply to Java processes that read INI files.
For each Java runtime system (Java VM), a configuration INI file can be specified, from which the
Serie M/ modules running on it read their settings.
The file path to the relevant INI file is specified to the Java VM in which the Serie M/ module is
running via the Java runtime parameter kwsoft.env.globalcontext:
java -classpath=... -Dkwsoft.env.globalcontext=D:\SerieM\client\ini\client.ini
...de.example.SerieMExampleProgram
If you use the assembly tool to install the Serie M/ System, the configuration files server.ini
and client.ini can be generated automatically. If there are no special parameters defined, the
assembly process initially creates standard configuration Ini files. These files allow the configured
platform to execute the Serie M/ System.
You can adjust the configuration individually by modifying or expanding these parameters. This
is done by adding the relevant entries to the profile.properties input file during the assembly
process.
Do not manually adjust or expand the configuration files (Ini files) generated in this
manner. If you do need to make changes to the generated Ini files, you should change
the profile.properties file and use it to generate new Ini files. This avoids extra work when
consolidating changes during version updates. (You will find more information on this
subject in the Serie M/ Installation Guide).
If you require a number of distinct Ini files on the server or client side (for example because
you wish to run more than one client instance using different settings, or if you require server
specific settings for individual cluster nodes), there are two ways to set this up. The first is by
using placeholders in the Ini file, which are replaced by actual values at runtime (for example file
system paths or passwords). The second is by running the assembly process and the assembly
tool several times, using a different input profile.properties file, each containing the relevant
settings for the environment, for every assembly tool run. The Ini files created in this manner can
then be executed in the appropriate environments.
You will find more information in the manual 'M/Workbench for M/TEXT - Administration
and Configuration', in the chapter "Server Specific Properties".
The path names listed in this Guide refer to a Windows-based installation. If you are
running a Unix-based system, please modify the path names as required.
1.1 Placeholders in Ini Files
It is possible to make use of placeholders within the Serie M/ Ini files. These placeholders are
then replaced with actual values at runtime.
Serie M/ Configuration Files 6.26 1

Introduction
Placeholders with the format ${Placeholder} can be entered into the Ini-file:
[Section]
Path=${CSHome}/...
This can be used, for example, to use the same client.ini file for distinct client instances, but keep
the paths or other values variable and dependent on runtime variables on the client computer.
There are two ways to define values for replacing placeholders in the runtime system.
• Using an Environment-Variable for the executing system:
Example for Windows:
set CSHome=D:\SerieM
• Using the Java- runtime parameter. The placeholder name must be set in front of kwsoft.env.:
Example for calling a Serie M/ Client, directly started with the Java-
VM:
java -classpath=... -Dkwsoft.env.CSHome=D:\SerieM de.example.Main
Java runtime parameters whose availability is required by the Serie M/ System are
configured in the application server using application server instruments, for example via an
administration console or in Wildfly directly using the JBoss start parameter.
1.2 General Section [SerieM]
Iin this section you can find entries relating to all Serie M/ products.
Function Entry Explanation/Values
Java class of the Login Provider for LoginProvider= Defines the Login Provider for all products of
all products of Serie M/ Serie M/. This entry can be overridden per product
and per component, see the entries in the specific
sections.
The LoginProvider is an application server specific
and customer specific Java class which implements
the interface LoginProvider.
Depending on the component of the
Serie M/, different implementations of
the Login Provider might be necessary.
Therefore you can globally configure a
Login Provider class in section SerieM,
which can be overridden for several
products for those specific parts.
Furthermore, the entry often can also be
overridden for several components of a
product. The search priority is Component
-> Product -> SerieM
LoginProvider=de.kwsoft.
loginprovider.
ServerWildFlyLoginProvider
Serie M/ Configuration Files 6.26 2

M/TEXT INI Entries
2. M/TEXT INI Entries
2.1 M/TEXT Server
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
Section [M/TEXT]
| Temporary working files | Work= | <path> |
| ----------------------- | ----- | ------ |
points to a local directory with the termporary working files.
.\work
| Runtime files | Data= | <path> |
| ------------- | ----- | ------ |
points to the directory with the files that are changed during runtime.
.\data
| Reference to a directory (eg. stylesheet | Resource= | <path> |
| ---------------------------------------- | --------- | ------ |
for PlainText-Export)
points to a directory with non-executable read only files.
| Specification of the parser to be used | MappingTransformerFactory= | <class name> |
| -------------------------------------- | -------------------------- | ------------ |
MappingTransformerFactory=net.sf.saxon.TransformerFactoryImpl
Size of the StaticSection cache StaticSectionCacheSize= Numeric value indicating the maximum number of elements that a StaticSection
cache can hold.
Default : 1024
Section [M/Spell]
| Runtime files | Data= | <path> |
| ------------- | ----- | ------ |
Serie M/ Configuration Files 6.26 3

M/TEXT INI Entries
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
points to the directory with the files that are changed during runtime.
${CSHome}/server/data/spell
| Alternative word set implementation | Wordset.implementation= |     |
| ----------------------------------- | ----------------------- | --- |
de.kwsoft.mspell.impl.
     CompressedWordSetZippedHyphenation
With this optional entry an alternative word set implementation is used. It needs
less memory - but also is a bit slower than the standard solution.
Section [DataSource|SerieM]
| Database type | Database= | ORACLE|DB2|MSSQL|PostgreSQL |
| ------------- | --------- | --------------------------- |
Type of Database server. If not indicated the entry under DBServer is used.
| Container DataSource | ContainerDSName= | <JNDI name> |
| -------------------- | ---------------- | ----------- |
The Container DataSource is called via JNDI and not via the kwsoft ®  JDBC
Connection Pool. If you use a container all entries except Database and
DBSchema are ignored.
/MTEXTCS
Under JBoss, the JNDI name must be prefixed with java: by default (e.g.
java:/DS).
| Database schema | DBSchema= | <database schema> |
| --------------- | --------- | ----------------- |
Database schema (prefix).
This entry is not used for Oracle.
Section [DataSource|MUser]
| Database type | Database= | ORACLE|DB2|MSSQL|PostgreSQL |
| ------------- | --------- | --------------------------- |
Database server type. If not indicated the DBServer entry is used.
Serie M/ Configuration Files 6.26 4

M/TEXT INI Entries
| Function             | Entry            | Values / Explanation |
| -------------------- | ---------------- | -------------------- |
| Container DataSource | ContainerDSName= | java: containername  |
®
The Container DataSource is called via JNDI and not via the kwsoft  JDBC
Connection Pool. If you use a container all entries except Database and
DBSchema are ignored.
java:MTEXTCS
| Database schema | DBSchema= | <database schema> |
| --------------- | --------- | ----------------- |
Database schema (prefix).
This entry is not used for Oracle.
Section [MTextServer]
| Application server type | Defaults= | JBoss7 |
| ----------------------- | --------- | ------ |
The Defaults= entry is used to set the type of communication with the application
server. Serie M/ only supports the JBoss (WildFly) application server.
| Access rights for local printing of | MOMSDocumentOwner= | <parameter name> |
| ----------------------------------- | ------------------ | ---------------- |
documents stored in M/OMS
The parameter name is a name of an existing M/OMS parameter. It has to be
stored in the database and filled via a corresponding .OCL MSPLIT PARAM.
If the option is set on the server when retrieving MFD from M/OMS for local print
in DaemonClient or in API, the server will attempt to read the parameter value
from M/OMS.
• No further checks are done if the value is null.
• If it is not null then the value must match current user login id or GUID.
• If it does not match any of them, then the server will refuse to retrieve the MFD
and the DaemonClient will show an error.
JNDI names for M/TEXT objects ResourceAdapterName= Name of the resource adapter in the event that the default is not in use.
| Connecting to M/OMS | useMOMSTechnicalUser= | true|false |
| ------------------- | --------------------- | ---------- |
True: The MOMS API login method is called without parameter.
Serie M/ Configuration Files 6.26 5

M/TEXT INI Entries
Function Entry Values / Explanation
In the ini file, there is a technical user defined for M/OMS.
Setting the EJB timers after starting a UpdateErasersAtStartup= true|false
new container
true: The Server Resource Adapter waits for the availability of the Eraser EJB
in the JNDI at startup (as it already does with the M/TEXT Server EJB) and then
performs the Eraser update with the Eraser EJB.
The update looks for the eraser configuration in mtext.conf.xml, updates or
creates the appropriate lines in the database, and schedules the next execution of
each eraser timer (before that, all pending scheduled executions are canceled).
To enable this, the JNDI names of the EraserBean and the EraserMonitorBean
must be defined, e.g. in the server.ini, as follows:
[MTextClient|MText|Communication|EJB]
EraserBeanName=ejb:seriem-6.26.0/mtextEraser/EraserBean!
de.kwsoft.mtext.eraser.ejb.api.EraserEJB
EraserMonitorBeanName=ejb:seriem-6.26.0/mtextEraser/EraserMonitorBean!
de.kwsoft.mtext.eraser.ejb.api.EraserMonitorEJB
Section [MTextServer|Database]
Temporary Blobs for Oracle UseTemporaryBlobs= true|false
In certain combinations of Oracle databases and application servers the Orcale
TEMP Tablespace was not automatically set free when temporary blobs were used.
false: With this entry you can completely switch off the usage of temporary blobs.
Section [MTextServer|MText]
Encoding definition MTextEncoding= It is possible to define different Java encodings (eg. for export and import).
Default: UTF-8
Section [MTextServer|CountingService]
Interval in minutes FlushInterval= Values between 1 and 5 (Modifications only after consultation with kwsoft).
Default: 5
Number of pages FlushPagesCount= Values between 1 and 1000 ( Modifications only after consultation with kwsoft).
Default: 1000
Serie M/ Configuration Files 6.26 6

M/TEXT INI Entries
Function Entry Values / Explanation
Number of documents FlushDocumentsCount= Values between 1 and 1000 ( Modifications only after consultation with kwsoft).
Default: 1000
Section [MTextActivationServer]
Application server type Defaults= JBoss7
The Defaults= entry is used to announce the application server. Only JBoss/
WildFly is supported.
Automatic deletion of propagation KeepSynchronisationWorkspaces= integer|all
workspaces
Use this entry to make the repository synchronization service automatically delete
older workspaces after synchronization. Like this it is possible to save disk space
in scenarios where many different workspace locations are used.
If specified, the integer determines the number of workspaces that are kept in the
WorkspaceRoot directory. The least recently used workspace is discarded first. The
list of workspaces is kept in the recentWorkspaces.properties file which is located in
the WorkspaceRoot directory as well.
Default value is 10.
With the value all no repository synchronization workspaces are
deleted.
JNDI names for M/TEXT objects ResourceAdapterName= Name of the resource adapter in the event that the default is not in use.
java:eis/de.kwsoft.mtext. MTextActivationServerAdapter
Temporary Blobs for Oracle UseTemporaryBlobs= true|false
In certain combinations of Oracle databases and application servers the Orcale
TEMP Tablespace was not automatically set free when temporary blobs were used.
false: With this entry you can completely switch off the usage of temporary blobs.
Transferring empty directories FolderKeepFileName= Specifies the name of the keep file that is stored in otherwise empty directories so
that the directory is synchronized to the server during repository synchronization.
This is relevant when using Content Hub. If the keep file exists, both the .keep
file and the directory in which it is located are created in the database during
synchronization.
Serie M/ Configuration Files 6.26 7

M/TEXT INI Entries
Function Entry Values / Explanation
Default: .keep
Section [MTEXT|CS|TemporaryFiles]
Handling AWT Font Loading when uniqueFontFiles= true|false
rendering
False (default): The font stream is transferred to Java AWT which creates a
temporary file and takes care that it is deleted when not needed any more.
True: The font name is calculated as SHA-1 hash from the font stream content
and the file is created in a temporary directory. With the Java shutdown the file is
deleted again. Thus, there will always only one temporary file be created for each
unique font.
trackFontUsage= true|false
Option to turn on tracking of used fonts. The default is false.
True: The font tracking maintains a list of fonts created and, if there are too many
already and a new font is being created, it attempts to delete files for those that
are not in use any more.
Only valid if uniqueFontFiles=true.
maxFontCacheSize= <nnn>
This option is used together with trackFontUsage=true. The default is 512.
When the number of created files reaches this amount, the font cache tries to
delete some font files before creating a new one.
Note that font files can only be deleted if the associated font object has
already been garbage collected, i.e. the number of font files in the font
directory can actually grow bigger if the JVM has enough memory and
does not attempt to run a garbage collection.
Only valid if uniqueFontFiles=true.
Serie M/ Configuration Files 6.26 8

M/TEXT INI Entries
Function Entry Values / Explanation
fontCacheChunkSize= <nnn>
Maximum number of font files the cache attempts to delete when the maximum
from above (maxFontCacheSize=) has been reached.
The default is 64.
Only valid if uniqueFontFiles=true.
removeFontsAtShutdown= true|false
This option tells the JVM that it should attempt to delete font files which have
been created at shutdown.
The default is true.
Note that even this mechanism does not manage to delete files which
are still in use.
Only valid if uniqueFontFiles=true.
Section [MText|Renderers|ImageCache]
Optional Image Cache Configuration RootDir= Directory in which the cache is to be created
MaxHeapNumEntries= Maximum approximate number of objects kept in the heap memory. A few
objects should remain in the memory just in case they will be read back
immediately.
MaxDiskNumEntries= Maximum approximate number of cache files. The number is only approximate
because of the parallel processing.
MaxDiskDataSizeMB= Maximum total size of cached data in megabytes. The number is only
approximate because of the parallel processing.
MaxQueueLength= Maximum length of the background queue.
NumBackgroundThreads= Number of threads used for background writing.
Section [MText|Renderers|SoftReferences]
Cache configuration for the original MinFreeMemoryMB= MinFreeMemoryMB= The minimum main memory size in MB that should be kept
graphics free. If this size is fallen short of, entries are deleted from the cache.
Serie M/ Configuration Files 6.26 9

M/TEXT INI Entries
Function Entry Values / Explanation
MaxAgePerMegabyteMillis= The maximum age of the entries for each megabyte
MaxAgePerMegabyteMillis= above the limit set in milliseconds.
For example, if MinFreeMemoryMB=150 and MaxAgePerMegabyteMillis=20
and only 160MB of memory is free, any entries older than (160-150) *
20ms = 200ms will be converted to WeakReferences, and on the next
garbage collection they will be removed.
Section [SSEServer|Database]
DataSource für SSE-Resend DataSource= Datasource for caching SSE events that could not be delivered to clients. If
this entry is missing, the function for resending SSE client events is switched
off. The same DataSource can be used here as in the [MTextServer|Database]
section.Ensure that the system times of the cluster nodes are synchronised with
each other for this function.
DataSource|SerieM
Section [TONIC]
Java class of the M/TEXT TONIC specific LoginProvider= Class of the Login Provider which should be used for the M/TEXT TONIC
Login Provider components. The meaning is analogous to LoginProvider in section [SerieM].
None can also be set as the value. This way the login provider for M/TEXT TONIC
can be deactivated independently of the general login provider.
Document javascript protection against scriptHashSeed= <string>
unauthorized changes in the editor Specification of the checksum attribute
The hash contains a default seed that can be customized.
Dump directory for document content invalidHashDumpDir= <path>
with invalid hash
Points to the directory with the document contents that contain an incorrect hash
and are sent to the TONIC Editor web service.
Default is the system temp directory
invalidHashDumpDir=c:\Temp\dump
Dump directory for debugging responseDumpDir= If this option is set, the body of the response for each resource request is saved
in a temporary file in the configured dump directory. The name of the file
Serie M/ Configuration Files 6.26 10

M/TEXT INI Entries
Function Entry Values / Explanation
corresponds to the name of the resource path of the requested resource. The
dump directory must already be created.
responseDumpDir=c:\temp\dump
TONIC-Editor: Option to set the retry of retryFailedRequests= Specifies the maximum number of retries of HTTP requests that fail with HTTP
HTTP requests status 0, indicating a possible temporary network error.The value 0 means no
retries. This is the default value. So, by default, no requests are repeated.
Use of encrypted security tokens in requireSecurityToken= The parameter use-security-token in the call of TONIC or Daemon Client URLs via
URLs the integration adapter can be used to define that a security token is generated
instead of a user/password combination in the URL (see API documentation, e.g.
on kwconnect).
Here, requireSecurityToken=true is used to configure the M/TEXT TONIC server page
so that it only accepts URLs that contain a security token.
TONIC-Editor: Setting the cookie cookiesSameSiteNone= Default: By default, the SameSite cookie attribute is sent with the values None;
directive SameSite Secure when the TONIC web server is called via https. This is required if the TONIC
editor is integrated inplace in the calling web application in an IFrame via the
JavaScript API (tonicEditor.js). In this scenario, the cookies it requires are only
transmitted to the web server by the browser if the SameSite directive is set to
"none".
This behavior can be deactivated using the parameter cookiesSameSiteNone= false.
It is not necessary to set the cookie directive if the TONIC Editor is called up in a
separate browser window without using the JavaScript API (tonicEditor.js).
The SameSite cookie attribute is not sent by default with the values
None; Secure if the client sending the request is one of the clients known
not to support SameSite=None.
TONIC UI and Content Hub: Insert prefix rootPathPrefix= <prefix>
into generated links and references
Prefix added to each reference generated by M/TEXT TONIC UI or M/TEXT TONIC
Content Hub: https://server:port/<prefix>/mtext/ resp. https://
server:port/<prefix>/contenthub/
rootPathPrefix=example generates http://localhost:9888/
example/mtext/
Serie M/ Configuration Files 6.26 11

M/TEXT INI Entries
Function Entry Values / Explanation
Section [TONIC|FileUpload]
Possibility to configure the maximum maxFileSize= Specifies the maximum size of a single uploaded file. The default value is 64
number of file blocks received in a single megabytes. (maxFileSize=<Value>)
request. maxRequestSize=
Specifies the maximum size of a complete file upload request. The default value is
maxFileCount= 64 megabytes. (maxRequestSize=<Value>)
These ini entries apply to the TONIC
web server as well as to the Content Specifies the maximum number of files that will be uploaded in a single request.
Hub web server. The default setting is 5. (maxFileCount=<Value>)
The <Value> is a number, optionally followed by M for megabytes or k for
kilobytes, e.g. 32M or 128k
The limits are taken into account,
• when a user uploads an XML data source in the template selection user
interface
• when a user uploads an attachment or an image to the end-user editor
• when a user uploads an attachment or an image to Content Hub
Exceeding the limits will result in an error in the user interface and a message like
this in the server log:
WARN - Internal server error: UNKNOWN/UNKNOWN:
Exception java.io.IOException:
org.apache.commons.fileupload.FileUploadBase
$SizeLimitExceededException:
the request was rejected because its size(186223270)exceeds
the configured maximum (67108864)
Section [TONIC|SemanticsTextAnalysis]
Feature for semantic text analysis in url= Specifies the URL provided by the company semantics
M/TEXT TONIC user editor and M/TEXT
Content Hub The semantic and grammatical text analysis of german text is performed by the
company semantics, which also handles the actual installation and configuration
of the solution. For more information, refer to the german version of the manual
M/TEXT TONIC - Text administration or contact our sales department.
Section [TONIC|TranslationService]
Serie M/ Configuration Files 6.26 12

M/TEXT INI Entries
Function Entry Values / Explanation
Configuring a translation service TranslationProvider= DeepL|LangChain
for the TONIC template designer in
M/Workbench and for M/TEXT TONIC Specify the translation service you want to use for translating paragraph texts and
Content Hub elements of user guidance.
• DeepL or
• other AI systems supported by the LangChain4j library
Section [TONIC|TranslationService|DeepL]
Information about translation with APIKey= <deepl-api-key>
DeepL
If a valid DeepL API key is entered, the translation service is available in
translation dialogs in both the Content Hub and the TONIC template designer in
M/Workbench.
GlossaryID= <glossary-id>
By specifying a valid DeepL glossary ID, the specified glossary will be used. For
more information on glossaries, please refer to the DeepL documentation.
Currently, M/TEXT does not support glossary management. You must set up your
glossary yourself before starting the M/TEXT server and specify the glossary ID
here.
Optional information
SendPlatformInfo= true|false
By specifying false, you can disable the sending of information about your
platform to DeepL in the user agent header.
Example of the user agent header entry for SendPlatformInfo=true
kwsoft-deepl-java-client/1.0 (Linux-6.6.87.2-microsoft-
standard-WSL2-amd64) java/21.0.8 deepl-partner-integration-
kwsoft/6.26
Example of the user agent header entry for SendPlatformInfo=false
kwsoft-deepl-java-client/1.0 deepl-partner-integration-
kwsoft/6.26
Section [TONIC|TranslationService|LangChain]
Serie M/ Configuration Files 6.26 13

M/TEXT INI Entries
| Function                           | Entry   | Values / Explanation |
| ---------------------------------- | ------- | -------------------- |
| Information on translation with AI | APIKey= | <openai-api-key>     |
systems supported by the LangChain4j
library A prerequisite for using the translation service in both the Content Hub and
the TONIC template designer in M/Workbench in translation dialogs is the
specification of a valid OpenAI API key.
|     | ModelID= | <openai-model-name> |
| --- | -------- | ------------------- |
A prerequisite for using the translation service in both the Content Hub and
the TONIC template designer in M/Workbench in translation dialogs is the
specification of a valid OpenAI model name. Information on possible values can
be found on the OpenAI Website.
|     | BaseURL= | <custom-base-url> |
| --- | -------- | ----------------- |
Optional information
The custom base URL can be used to change the URL of the OpenAI API for the
translation call. If nothing is specified, the URL is https://api.openai.com/v1.
However, if you have a custom AI model that meets the API requirements, this
model can be used.
2.2 M/TEXT Client
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
Section [EditGUI]
| Favorites settings | FavouritesLimit= | <nn> |
| ------------------ | ---------------- | ---- |
(The favourites are stored in the M/TEXT This entry defines the maximum number of favourites that a user may save.
server database per default.)
If the entry is missing there is no limit.
|     | FavouritesPropertyStorage= | <path> |
| --- | -------------------------- | ------ |
This entry in the client.ini points to the directory where the group favourites are
stored.
Serie M/ Configuration Files 6.26 14

M/TEXT INI Entries
Function Entry Values / Explanation
With this entry being set the user's favourites are handled as group-specific instead
of user-specific and the definitions are not saved in single property files any more
but in a zip file for performance reasons.
To guarantee the compability with former versions the existing property files will be
read anyway if the entry is missing.
See entry UseCentralFavourites in chapter [MTEXT|CS].
Warning when inserting large ImgLimitSize= If this entry is set, a warning message will be displayed if the user attempts to insert
attachments and images into an image from the file system into the document, provided the size of the image is
documents larger than the value set here. (If this entry is not set, no warning will be displayed).
To enter larger values, you can add k (kilo), m (mega) or g (giga) to the size indicator.
Default: 1024 k
AttachmentLimitSize= If this entry is set, a warning message will be displayed if the user attempts to
attach an attachment from the file system to the document, provided the size of the
attachment is larger than the value set here. (If this entry is not set, no warning will
be displayed).
To enter larger values, you can add k (kilo), m (mega) or g (giga) to the size indicator.
Default: 1m
ModelPreviewFont= <font_name, font_size>
Font used to represent the model in the model search tree and in the model
browser.
• font_name: logical Font Name (Dialog, DialogInput, Monospaced, Serif, SansSerif)
or Font Name
Arial, Times New Roman
• font_size: Point size (optional)
ARIAL,12
Serie M/ Configuration Files 6.26 15

M/TEXT INI Entries
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
Default: Java dialog font (dependent on the current Look&Feel and the Java
Version), point size 12
Section [M/TEXT]
| Runtime files | Data= | <path> |
| ------------- | ----- | ------ |
points to the directory with the files that are changed during runtime.
D:/serie-m/client/data
| Activate extra features | ExtraFeaturesEnabled= | <true|false> |
| ----------------------- | --------------------- | ------------ |
You can use this entry to activate a variety of functions in the M/TEXT Editor. In
particular, the option FILE/OPEN TEST-DOCUMENT.
| temporary working files | Work= | <path> |
| ----------------------- | ----- | ------ |
points to a local directory with the termporary working files.
D:/serie-m/client/work
| Model dialog - formats | ImgCursorJump= | <yes|no> |
| ---------------------- | -------------- | -------- |
This option produces the following effect: in the model dialog, the cursor
immediately jumps to the next field once the previous field is filled to its maximum
length.
|     | ImgFontHeight= | <font height> |
| --- | -------------- | ------------- |
Defines the height of the font within model dialogs (in points).
Default: 12
|     | ImgFontName= | <font name> |
| --- | ------------ | ----------- |
Defines the font for model dialogs.
Default: MS Sans Serif
|     | ImgFontSize= | <font size> |
| --- | ------------ | ----------- |
defines the font size in graphic model dialogs (pixel).
Serie M/ Configuration Files 6.26 16

M/TEXT INI Entries
Function Entry Values / Explanation
Default: 8
ImgFontStyle= Text within a model dialog, as a default setting, has no special formatting. You can
use this entry to determine a particular style.
Example: bold
Text is bolded within the model dialog.
ImgFontWeight= Text within a model dialog, as a default setting, is not bold.
You can use the value X to bold the text.
This entry is still supported for compatibility reasons. Please use the entry
ImgFontStyle instead.
ImgHideProtFields= <true|false>
Entry fields that have been assigned the read only attribute are not displayed as a
default.
This applies to all entries that are assigned the parameters P (=protected)
or S (=blocked) in the code under .IMG.
Show TONIC Documents TonicServerUrl= <url >
If the Url to the M/TEXT TONIC web server is specified here, TONIC documents can
be displayed in the daemon client.
http://localhost:8888/mtext
Close TONIC Editor TonicWindowClosing= <true|false>
To enforce that a TONIC editor window can only be closed using an action link
button, the Daemon Client can be configured to prevent closing the editor window
using the standard [X] button.
If closing is not allowed (false), a message appears indicating that an existing
document finalisation must be used for closing.
Section [M/Spell]
Serie M/ Configuration Files 6.26 17

M/TEXT INI Entries
Function Entry Values / Explanation
Runtime files Data= <path>
points to the directory with the files that are changed during runtime.
D:/serie-m/client/data/spell
Section [MTEXTClient]
The M/TEXT client supports communication via REST. When deployed in an EAR (e.g. with Integration Adapter or M/TEXT TONIC Web UI), communication takes place
directly via the resource adapter. In Quarkus applications with bundled client and server modules, a direct call is always used.
Application server type Defaults= REST|JEE|JBoss7
The entry Defaults= is optional. If nothing is specified, a default value is
automatically recognized - if a configured REST communication is available, this is
used. Otherwise, direct resource adapter communication is used on the server (if
the resource adapter is available) and REST communication with the default URL
(http://localhost:8080) is used on the client.
The entries Defaults=JEE or Defaults=JBoss7 are aliases and mean direct
communication with the resource adapter. They can only be used in the server.ini if
the client is provided together with the server in the EAR.
If an unsupported value is configured for Defaults=, a warning is written to the log
file and the automatically recognized default value is used instead.
If the value is set to REST, you need mtextInternalConnector (mtext-
cs-rest) on the server and the corresponding entry in the [MTEXTClient|
MText|Communication|REST] section.
Derby-Backup backupDerbyDb= true|false
After each resource activation, the client makes a backup of local cache so that it is
prepared if another jvm using the M/TEXT Client starts at the same time.
false: The backup creation is turned off.
The Derby cache can only be used by one process at a time. If,
in exceptional cases, several M/TEXT client processes are started
simultaneously on a client system, these processes cannot both access
the same cache, and a copy of the cache is automatically created based
on this backup (true). If no backup is available (false), an empty database
is created and the data is read from the server.
Serie M/ Configuration Files 6.26 18

M/TEXT INI Entries
Function Entry Values / Explanation
Selecting a server environment for env-name= <ServerIdentifier>
M/TEXT Daemon Client
If there are several working environments defined for the M/TEXT Daemon Client
you can use the command line parameter -env to start the Daemon Client on a
selected server environment.
env-name=TestEnvironment
Sharing the persistent cache SharedPersistentCache= hostName[:portNumber]
The persistent cache used by the M/TEXT clients can be shared between multiple
instances of java virtual machines. This feature is mainly targeted on hosted
environments (like Citrix), where many clients are running on a single physical
machine.
Sharing the persistent cache requires a server to administrate the caches. Here,
the name of the Derby server is indicated. The portNumber is optional, if it is not
mentioned the default port is used. The database on the server will be created
automatically by the first client that accesses it. The automatic schema evolution
(when a new client first time connects to the Derby server with an older version of
the database) works the same way.
The shared cache of a standalone Derby server only works when
localCacheMode is set to default.
[MTextClientGwt]
Access restriction for M/TEXT Web user embeddedMode= true|false
interface
• True: In embedded mode, only OPEN/NEW/SAVE document is allowed.
Logging into the application with user name/password is not possible.
PDF export from the M/TEXT Web user exportToPdfIntoNewWin= true|false
interface
• True (default): The HTML editor opens a new browser window for calling the
export servlet and displaying the exported pdf documents.
• False: The pdf download of the document is initiated.
Serie M/ Configuration Files 6.26 19

M/TEXT INI Entries
Function Entry Values / Explanation
With this setting, the pdf export to SAP is supported.
Section [MTEXTClient|MText|Communication|REST]
M/TEXT Client-Connection to the server url= Defines the server URL where mtextInternalConnector (mtext-cs-rest) is located.
if connected via REST
Default: http://localhost:8080
ComponentClass[x]= Defines custom JAX-RS components that are registered before each REST
communication request.
(see also https://docs.oracle.com/javaee/7/api/javax/ws/rs/core/
Configurable.html#register-java.lang.Class-)
This option is usually used with SSO. One can define several component classes.
ComponentClass0=class1
ComponentClass1=class2
connectTimeout= Numerical value in ms
Specifies the amount of time to wait for the connection to the server to be
established. The value 0 corresponds to a timeout value of infinity (no timeout). The
default value is 0.
connectTimeout=1000
readTimeout= Numerical value in ms
Specifies the amount of time to wait to read data from a connection to the server.
The value 0 corresponds to a timeout value of infinity (no timeout). The default
value is 0.
readTimeout=1000
MaxConnectionRetries= Number of retries to attempt when building the HTTP or HTTPS connection The
default value is 30.
Serie M/ Configuration Files 6.26 20

M/TEXT INI Entries
| Function | Entry                    | Values / Explanation  |
| -------- | ------------------------ | --------------------- |
|          | ConnectionRetryInterval= | Numerical value in ms |
Time to wait between retries. The implementation waits some random time close to
the given value to make sure that, if multiple threads fail a connect, they do not re-
attempt it at the same time. The default value is 250.
Section [MTEXTClient|ActivationServer|Communication|REST] => The possible options are identical to [MTextClient|MText|Communication|REST].
Section [MTEXTClient|MText|Communication|SSE]
| M/TEXT Client-connection to the server | ProviderURL= | Service-URL |
| -------------------------------------- | ------------ | ----------- |
at Communication via SSE
http://localhost:8080/MTextSSEServer/MTextSSE
|     | synchronousClusterDelivery= | true|false |
| --- | --------------------------- | ---------- |
Enables JMS cluster delivery support when using an M/TEXT server cluster.
|     | synchronousDeliveryTimeout= | Time specification in seconds |
| --- | --------------------------- | ----------------------------- |
Specifies the amount of time in seconds to wait for message delivery during cluster
operation. The web service call is blocked for this time. The exception Client not
found is thrown if the client is not registered on any cluster node.
Default: 5
synchronousDeliveryTimeoutMs= Same meaning as synchronousDeliveryTimeout, but in the unit (ms) milliseconds.
If both values are set, synchronousDeliveryTimeoutMs has priority.
|     | connectionAliveTimeout= | Time specification in ms |
| --- | ----------------------- | ------------------------ |
Specifies the time interval after which the SSE server attempts to send a Keep-Alive-
Message to those clients that have not received a message from the server within
the last interval. This way the client can detect when the connection to the server is
interrupted and will then try to reconnect, see the timeoutMargin entry.
Default: 30 000
|     | timeoutMargin= | Time specification in ms |
| --- | -------------- | ------------------------ |
Additional time that the client waits for a message from the server after
connectionAliveTimeout expires before attempting to re-establish the connection.
If the client does not receive a message or Keep-Alive-Message from the server
Serie M/ Configuration Files 6.26 21

M/TEXT INI Entries
Function Entry Values / Explanation
after connectionAliveTimeout + timeoutMargin expires, it informs the user that the
connection was interrupted and tries to reconnect to the server. The connection
attempt is then triggered every 60 seconds until the connection is successfully
established.
Default: 2000
maxPendingMessageAge= Time in ms
Maximum age of client messages that are stored on the server. After this
period of time, cached messages can be deleted from the server. See also
pendingMessageCleanupInterval.If a client connection is lost, messages can be
redelivered to this client within a limited period of time. This increases the reliability
of message transmission to the clients connected via SSE if the connection is lost.
Default: 3 * (connectionAliveTimeout + timeoutMargin)
pendingMessageCleanupInterval= Time in ms
Length of the time cycle after which a clean-up thread in the database cleans up
the cached client messages. Shorter intervals mean more server load, but may be
necessary with a large number of clients connected via SSE in order to limit the
number of cached messages. See also maxPendingMessageAge.
Default: 60000
trace= Switches on detailed trace logging for the SSE server.
Default: false
connectionCheckParallel= Number of parallel SSE client notification threads for the keep-alive messages, 0 for
"no parallelisation".
Default: 12
Section [MTEXTClient|LocalMText]
Export encoding Encoding= Encoding of the local M/TEXT. Is used when exporting documents to the file system.
Default: UTF-8
MtextEncoding entry in the [MTextServer|MText] section.
Section [MTEXTClient|WSSecurity]
Serie M/ Configuration Files 6.26 22

M/TEXT INI Entries
| Function                           | Entry          | Values / Explanation |
| ---------------------------------- | -------------- | -------------------- |
| WS Security settings on the M/TEXT | UseWSSecurity= | true|false           |
Client
If you use WS communication, you can use this entry to define whether or not WS
security is also used.
|     | handler1=... , handlern=... | WS-Security Handler |
| --- | --------------------------- | ------------------- |
Full value for WSSecurity Handlers in use.
The list can contain as many entries as desired. It must be filled out
without gaps in ascending order.
Section [MTextClient|OIDC]
Configuring the OpenID Connect useOidc= true|false: Flag that specifies whether an OIDC identity provider should be used for
| integration |     | REST communication. |
| ----------- | --- | ------------------- |
endpointUri= URL under the key “authorization_endpoint”, which can be determined by calling
<base URL of the OIDC server>/.well-known/openid-configuration.
tokenUri= URL under the key “token_endpoint”, which can be determined by calling <base URL
of the OIDC server>/.well-known/openid-configuration.
redirectUri= URL des Moduls M/TEXT Internal Connector, usually<Basis-URL des M/TEXT Servers>/
mtext-internal-connector
|     | clientId= | Client ID within the OIDC server.                               |
| --- | --------- | --------------------------------------------------------------- |
|     | secret=   | Secret assigned to the client ID (optional) in the OIDC server. |
accessCode= Parameter in the HTTP response of the OIDC server that contains the authorization
code for the user, which is used in further communication. When using OIDC, this
entry has the fixed value code.
usePkce= true|false: Flag that specifies whether PKCE (Proof Key for Code Exchange) should
be used.
Section [DaemonClient]
| Show document list | AllowDocumentList= | true|false |
| ------------------ | ------------------ | ---------- |
true: Via the tray icon popup menu or the Daemon Client API the document list
window UI is opened. The integration adapter API provides the required URL via the
showDocumentList method.
Serie M/ Configuration Files 6.26 23

M/TEXT INI Entries
Function Entry Values / Explanation
Terminate function of the context menu EnableTermination= true|false
Especially in the context of remote invocation (JMS) it might make sense to remove
the terminate function from the context menu, to avoid that the user accidentally
terminates the Daemon Client and documents cannot be opened any more.
Default is true which meaning that the option is available.
INFO-Dialog Daemon-Client EnvironmentInfo= <Server-Identifier>
Section [MTEXT|CS]
Fragment project (adapting separators) FragmentSeparators= <two characters>
With this entry you can overwrite the default separators [ and ].
®
This entry should only be used if explicitely recommended by kwsoft and
absolutely necessary.
Java class of the M/TEXT specific Login LoginProvider= Class of the Login Provider which should be used for the M/TEXT components. The
Provider meaning is analogous to LoginProvider in section [SerieM].
Saving Favorites UseCentralFavourites= Beginning with M/TEXT 6.4, favorites are saved directly to the M/TEXT Database
and then cached in the local Derby at runtime. If you prefer to keep using a shared
drive, as was normal up until version 6.3, set this entry to false.
• true: Favorites are saved to the database.
See entry FavouritesPropertyStorage in chapter [EditGUI].
M/TEXT Editor: Printer selection for local UseNativePrintDialog= As a default, a cross-platform Java print dialog is displayed for use selecting a
output printer for local document output. This dialog supports all print specifications
made within the document, but very few print functions (for example the SETTINGS
button is inactive). As an alternative, therefore, you can decide to use a native
system dialog to select printers for local output.
• false : The platform independent printer is used.
• true: A list of system printers is displayed for selection.
With this option, the user's output settings are set for the entire
document (e.g. only one paper source can be set), however in some
cases they may be overwritten by the document's print specifications
Serie M/ Configuration Files 6.26 24

M/TEXT INI Entries
Function Entry Values / Explanation
('printing out of the box'). In addition, the specific printer selected and
the user's settings are not saved during this procedure, and must be
selected again for the next print job.
Viewing Tonic-Documents VisibleDocumentType= The M/TEXT standard surface (MTEXT Editor, offline client, daemon client) does not
open any tonic documents by default.
Tonic documents can be filtered out via this ini entry in order to export them e.g. as
MTXZ in the file system.
ALL|CLASSIC|TONIC
Select paper size for local printer SetPrinterPaperSize= To override the printer's default paper size, this option offers the possibility to use a
paper size defined in the document.
• false : The printer's default paper size is used.
• true: The paper size configured in the document is selected and used in the
printer.
Configuration of the timeout of the ResourceActivationProgressTimeout= The time to wait before displaying a progress bar dialog during local cache update.
progress bar
Specification of the value in seconds. The value -1 deactivates the progress display
completely.
This setting is only relevant if the local cache update
mode has been set to localPackageActivation, e.g. with -
Dkwsoft.env.localCacheMode=localPackageActivation in the java.exe command
line parameters.
Section [MTEXT|CS||datamappingui]
Tip: When opening the dialog via the API, it will open significantly faster if both the metadata and preview are disabled.
M/TEXT Editor: Template selection ShowMetadata= Display of template metadata when selecting document templates in the M/TEXT
Editor is optional.
Default: true
ShowNodeNames= Display of the template folder and description when selecting document templates
in the M/TEXT Editor is optional.
Serie M/ Configuration Files 6.26 25

M/TEXT INI Entries
Function Entry Values / Explanation
As a default, both the folder name and description are displayed; if there is no
description, only the name will be displayed. If this option is set to false, only the
description will be displayed; if there is no description, the name will be displayed in
its place.
Default: true
ShowPreview= Displaying document previews when selecting document templates in the M/TEXT
Editor is optional.
Default: true
ShowFavourites= This option controls whether or not a list of preferred templates should be
displayed in the template selection dialogue.
Default: true
If this option is set to false, the menu option Add to favourites is deactivated and
the favourites folder is not displayed. The option does not delete an existing list of
favourites. It reappears as soon as the option is set to true again.
Section [MTEXT|CS|Editor]
Attachment formats proposed in the AttachmentFormats= [image],[pdf]
editor
Comma separated list of the values with the supported values pdf and image.
The listed formats are shown in the Insert Attachment dialog of the M/TEXT Editor.
It is not possible the specify the image formats, eg. tiff can not be defined.
DefaultAttachmentFormats= format
File format to preselect in the Insert attachment from file dialog of the M/TEXT Editor.
Supported Values: pdf for pdf and anything image format for image.
Automatic saving in the Editor AutosaveInterval= [h|m|s]
Interval for automatic saving in the editor. Possible identifiers are h(=hours),
m(=minutes), s(=seconds).
Default: m
Serie M/ Configuration Files 6.26 26

M/TEXT INI Entries
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
The value can also be a combination of hours, minutes and seconds, e.g. 2h5m22s.
Blanks in the value are ignored, thus you can also write e.g. 2h 5m 22s.
If it is not possible to save the document at a given time, e.g. because a
model dialog is currently being displayed, the document will be saved on
the next regular interval.
| Bookmark settings | ColorBookmark= | <color> |
| ----------------- | -------------- | ------- |
Defines the color of the way underline that is used to mark bookmarks in the
M/TEXT Editor.
The color settings are also saved in the mtext.cs.editor.properties property file.
Default: <0,0,255,3> (blue)
| Colour behind the document sheet | ColorEditorBackground= | <color> |
| -------------------------------- | ---------------------- | ------- |
Defines the color with which the document is saved in the M/TEXT User Interface.
Default: <0,0,0> (black)
| Background color in focused field | ColorFocusControl= | <color> |
| --------------------------------- | ------------------ | ------- |
(model dialog)
You can use the model dialog to set the background color of the edit field currently
in focus.
Default: <255,255,255> (white)
| Model content color | ColorHighlightText= | <color> |
| ------------------- | ------------------- | ------- |
Color with which model content is saved in the document.
Default: <255,255,225> (yellow)
| Protected text in the M/TEXT Editor | ColorProtectedText= | <color> |
| ----------------------------------- | ------------------- | ------- |
Color used to display the model text within M/TEXT.
Default: <128,128,128> (grey)
| Spellcheck settings | ColorSpellcheck= | <color> |
| ------------------- | ---------------- | ------- |
Defines the color of the wavy underline that is used to mark words that the
spellcheck of the M/TEXT Editor identifies as incorrect.
Serie M/ Configuration Files 6.26 27

M/TEXT INI Entries
Function Entry Values / Explanation
The color settings are also saved in the mtext.cs.editor.properties property file.
Default: <255,0,0,1> (red)
Color for variables and fields ColorVariables= <color>
Defines the color used to represent variables and fields in documents within the
M/TEXT user interface.
Default: <0,0,255> (blau)
Special characters in model dialogs EscapeInModelDialogs= True: Special characters ( ; _ ^) are replaced by the corresponding ASCII character
and output
False: Special characters are interpreted as M/TEXT control characters and are not
output.
Model without path in model search InsertModelWithoutBase= When models are inserted from the model search tree into the document, the
tree model reference contains the project path name, if the model is located in a project,
different from .BASE project.
• True: Use this option the models are inserted without path. At runtime only the
models of the currend project are available.
If models are located in a project subfolder, the subfolder name makes
part of the model reference in order to find the model.
• False (Default): The model is inserted with project path name.
Positioning the model dialog ModelDialogLocation= <location>
The positioning of the model dialog looks either about the DocumentWindow or
the Monitor.
For the DocumentWindow following options are available:
• ParentCenter (Default)
• ParentLeft
• ParentTopLeft
• ParentRight
Serie M/ Configuration Files 6.26 28

M/TEXT INI Entries
Function Entry Values / Explanation
• ParentTopRight
For the Monitor are following options possible:
• ScreenTopLeft
• ScreenTopRight
• ScreenBottomLeft
• Screen BottomRight
• ScreenCenter
Tip: When using multiple screens, the screen in which the center of the
editor window is positioned is used for the “Screen” options.
Insert mode with #-Key InsertModelOnHashKey= true|false
true : Pressing the <#> key opens the Insert model dialog
false: Pressing the <#> key inserts the symbol #
The key combination <Ctrl + F12> always opens the Insert Model dialog.
On some keyboards the key combination <Alt + #> can also be used.
Pasting plain / formatted text PasteOnlyMTextFormated= true|false
true: Paste from M/TEXT is formatted, paste from external applications is
unformated.
false : The content of the clipboard is inserted formatted.
Paragraph marks ShowParagraphMarks= true|false
True: This entry activates paragraph marks in the M/TEXT Editor.
Codepage valid in the editor TargetFormatCodePage= codepage|auto
• codepage: With the code page given here, you restrict the characters permitted in
the M/TEXT editor so that characters that cannot be output via the AFP renderer
cannot be entered here. Invalid characters will result in an error message in the
editor.
Serie M/ Configuration Files 6.26 29

M/TEXT INI Entries
Function Entry Values / Explanation
• auto: This value can be used to activate the font check.
The entry of characters that are not supported by the font is prevented and
displayed via a dialog. In the editor, only characters that are available in the
current font can be entered.
Defining the model dialog language UseUserLanguageInModelDialogs= true|false
This setting defines the model dialog language for all Swing based editors
(Standalone UI, Client API, Daemon Client).
false : The current document language is also used for the model dialog.
true: The model dialogs are shown in the language of current user.
Controlling the behaviour of errors in checkDocumentErrorWhenSave= true|false
the document
This parameter controls whether a validation problem in the document should
trigger a confirmation dialog if the document is saved automatically after the model
has been executed.
To avoid this, this entry must be set to false in the client.ini. Then no document will
be checked.
Fade in or hide of the ruler ShowRuler= true|false
This option controls whether the horizontal ruler should be hidden in the editor or
not.
Setting the Cursor Positioning JumpToEndOfNonEditableDocument= true|false
This option can be used to control the positioning of the cursor if no editable
position is found when opening a document from M/Workbench or from the
document list in the editor.
If the value is set to false, the cursor remains at the top, otherwise it jumps to the
end (=DEFAULT)
Setting the timeout when opening a MaxDocumentOpenTime= Time until the "The document was not opened in the predicted time" dialog is
document called.
Specification of the value in seconds.
The value -1 avoids the timeout check (and dialog) altogether.
Section [MTEXT|CS|List]
Serie M/ Configuration Files 6.26 30

M/TEXT INI Entries
Function Entry Values / Explanation
Entries for the virtual folders Postbox ShowPostBox= The user's postbox is displayed in the document list of the M/TEXT user interface.
and Group postbox in the document list
as well as for the Dokument folders • True: Postbox is shown.
• False: Postbox is not shown.
ShowGroupPostBox= The postbox of the group that the user belongs to is displayed in the document list
of the M/TEXT user interface.
• True: Group postbox is shown.
• False: Group postbox is not shown.
ShowDocumentFolders= The DOCUMENTS folder with all subordinated folders and documents is displayed
in the document list of the M/TEXT user interface.
• True: DOCUMENTS folder is shown.
• False: DOCUMENTS folder is not shown.
Display the number of documents ShowDocumentCount= True| False
within a folder in the document list
As a default, the number of documents in a folder is not displayed in the M/TEXT
Editor's document list status bar.
If there are more than 256 documents within a folder, displaying them in
the Editor will cause performance issues.
Section [MTEXT|CS|Bausteinsearchdialog]
Settings for the model search dialog ShowGroupboxOptions= With this setting you define if the MODEL SELECTION section with the options
(SELECT MODEL) in the M/TEXT user MODELS FROM REFERENCED PROJECTS and PROCEDURES is shown in the SELECT
interface MODEL dialog.
• True: The MODEL SELECTION section is shown.
• False: The MODEL SELECTION section is not shown.
With this entry being set to false all models are shown – even if the
ShowXcomModels entry is set to false.
Serie M/ Configuration Files 6.26 31

M/TEXT INI Entries
Function Entry Values / Explanation
ShowPathColumn= The PATH column is displayed in the model search dialog.
• True (default): The column is shown to e.g. identify models that have the same
name..
• False: The column is not shown.
ShowSearchFolder= • True: The model search tree is shown on the left hand side of the SELECT MODEL
dialog.
• False: The model search tree is not shown on the left hand side of the SELECT
MODEL dialog.
ShowXcomModels= Setting which models should be displayed in the SELECT MODEL dialog.
• True: The models of referenced projects are also displayed.
• False: Only the models of the current project are displayed.
Section [MTEXT|CS|LocalOmsPrinters]
Printer list for local printing with M/OMS Printer0= Printer0=<printer name>
Printer1= Printer1=<printer name>
… For the local printing via M/OMS you can define a printer selection list in the
client.ini.
Section [MTEXT|CS|VariableDialog]
Options of the Insert Variable dialog in ShowDataModels= • true: All data nodes are shown
the M/TEXT user interface
• false: The "Data models" tab is completely hidden.
It is also possible to specify a comma-separated list of node types to be displayed.
Possible specifications are:
• METADATA (Document metadata - $metadata),
• USERS (List of M/TEXT Users - $users)
• ROLES (List of M/TEXT Roles - $roles)
• CURRENTUSER (Current user - $currentuser)
Serie M/ Configuration Files 6.26 32

M/TEXT INI Entries
Function Entry Values / Explanation
• DATA (Global data node)
• LOCALDATA ("Local" data nodes, created with .WITH or .FOREACH).
The values are not case sensitive. So you can use e.g.
ShowDataModels=metadata,data to show only metadata and global data models.
Section [M/USER]
M/USER login DefaultLogin= previous: With this entry the editor remembers the last user login and you don't
have the enter the Login ID again.
windows: This entry switches the M/TEXT Client to Windows authentication.
You must also change the entries in the section [JAAS|LoginNT].
Section [JAAS|LoginNT]
Setting for SingleSignOn (SSO) in moduleClass= These entries switch the M/TEXT Client to Windows authentication.
Windows
flag= • moduleClass=com.sun.security.auth.module. NTLoginModule
• flag=required
You must also change the entry DefaultLogin in the section [M/USER].
Serie M/ Configuration Files 6.26 33

M/TEXT INI Entries
2.3 M/TEXT Offline Client
Function Entry Values / Explanation
Section [MTEXTClient]
Application server type Defaults= JBoss7|REST
The Defaults= entry is used to set the type of
communication with the application server. For the usage
of JBoss7 (WildFly) or REST adapt the entry accordingly.
Section [MTEXTClient|LocalMText]
Encoding definition Encoding= Encoding of the local M/TEXT. Is used eg. when exporting
documents to the file system.
UTF-8
Section [MTextServer|Database]
Access to M/TEXT tables DataSource= JNDI name for the access to M/TEXT tables.
DataSource|OfflineClient
Section [MTextServer|MUser|Database]
Access to M/TEXT tables DataSource= JNDI name for the access to M/TEXT tables.
DataSource|OfflineClient
Section [MTextActivationServer|Database]
Access to M/TEXT tables DataSource= JNDI name for the access to M/TEXT tables.
DataSource|OfflineClient
Section [MTextActivationServer|MUser|Database]
Access to M/TEXT tables DataSource= JNDI name for the access to M/TEXT tables.
Serie M/ Configuration Files 6.26 34

M/TEXT INI Entries
| Function | Entry | Values / Explanation |
| -------- | ----- | -------------------- |
DataSource|OfflineClient
Section [DataSource|OfflineClient]
| Offline Client database type | Database= | Derby |
| ---------------------------- | --------- | ----- |
Offline Client database driver DBDriver= org.apache.derby.jdbc.EmbeddedDriver
Offline Client database server name DBServer= jdbc:derby:mxcsDb
| Offline Client database schema | DBSchema= | MXCS |
| ------------------------------ | --------- | ---- |
Section [M/TEXT]
| Runtime files | Data= | <path> |
| ------------- | ----- | ------ |
points to the directory with the files that are changed
during runtime.
.\data
| temporary working files | Work= | <path> |
| ----------------------- | ----- | ------ |
points to a local directory with the termporary working
files.
.\work
Section [M/Spell]
| Runtime files | Data= | <path> |
| ------------- | ----- | ------ |
points to the directory with the files that are changed
during runtime.
./data/spell
Serie M/ Configuration Files 6.26 35

M/TEXT INI Entries
2.4 M/TEXT Integration Adapter
Section Entry Explanation
Section [IntegrationAdapter]
Logging on to the server requireAuthentification= false : The Ini entries technicalUser and password must contain login information
which will be used whenever a function is opened but the properties mtextLoginId and
mtextPassword are not transferred with the configuration parameters.
If both properties are transferred with the function call, the ini entries will be
overwritten.
• true: The authentication properties mtextLoginId and mtextPassword are both in
use.
technicalUser= <string>
This entry specifies the Login ID of the M/TEXT User for connection with the M/TEXT
Server.
It is used when the entry requireAuthentification is set to false and the property
mtextLoginId is not transferred.
technicalUserVisibility= server |client
Server (Default): If set to server and the login information is not passed in the function
call (meaning that the configured technical user is used), then the user and password
information is not generated into the URL.
This new default behavior has an impact on compatibility. If the old behaviour
is needed the ini entry must be set to client.
password= <string>
This entry contains the encrypted user password from the technicalUser entry.
Encryption is carried out by the program pwcrypt. You will find this program under
\AddOns\Tools\pwcrypt on your installation medium. Use the following call to open it in
the command line:
pwcrypt.cmd -E <passwort>
Serie M/ Configuration Files 6.26 36

M/TEXT INI Entries
Section Entry Explanation
Section [IntegrationAdapter]
It is used when the entry requireAuthentification is set to false and the property
mtextPassword is not transferred.
For more information about the pwcrypt encryption tool please consult the
manual "Serie M/ Tools".
URL MTextServer= The functions:
• editDocument
• explainDocument
• showDocumentPreview
• printDocument
generate URLs that are then processed further by the DaemonClient. If these
functions are opened and the configuration property clientType is not set to the value
DaemonClient, then the Ini entry [IntegrationAdapter], MTextServer is used as a basis
for creating the URL.
http://demo-linux:8080/mtextIntegrationAdapterWeb
URL Generation LegacyEditorURLFormat= true|false
Specification for the URL generation of the TONIC editor
If set to true, the “old” URL format is used, which uses backslashes instead of slashes for
fully qualified pathnames.
Base URL of the URL returned ServerBaseUrl= Base URL of the server address that the REST Integration Adapter communicates to its
to the caller. caller externally (For examples see \target\mtextIntegrationAdapterRest\doc).
This may be necessary if the server is located behind an SSL proxy, for example. In this
case, the base URL should contain the publicly visible name.
Without specifying this entry, the base URL is determined on the server itself.
Using the Offline-Client useOfflineClient= true|false
Optionally, the integration adapter can use the M/TEXT Offline Client.
Serie M/ Configuration Files 6.26 37

M/TEXT INI Entries
Section Entry Explanation
Section [IntegrationAdapter]
With true the MTextFactory from the package de.kwsoft.mtext.api.offline.server is
used instead of the one in the package de.kwsoft.mtext.api.server.
If the Offline Client is used, M/TEXT starts some non daemon threads in the client
virtual machine in a way that a client which is using the integration adapter API never
terminates. For that reason a new method close is introduced in the integration adapter
API. This method calls the appropriate MTextFactory.close method to terminate M/TEXT
threads. (call: close(true))
If close is then also to be used on the MtextFactory in use, either close () or close (true)
must be opened. Once this is done, no new M/TEXT Connections can be opened!
The close method does not exist for the WebService interface.
Using the daemon client defaultMessageDeliverySystem= JMS|SSE
Specification of the message delivery system to be used. Thus, the specification does not
have to be made for every function call of the integration adapter.
The sendToDaemonClientUsingSSE parameter is still supported for
compatibility reasons. If no value is specified, the default value from the ini is
used (JMS).
Connection settings sizeOfCache= Maximum number of connections that can be used simultaneously. If more
simultaneous connections are required, the next 'Checkout' is blocked until another
connection is available. If no connection is available within a specific time period, an
exception is thrown.
Default: 8
maxIdleTime= If the cache contains connections that are idle for more than this value, then those
connections are removed from the cache.
Default: 300
idleCheckInterval= Here you define in which intervals it is checked if the idle connections are hold longer
than indicated under maxIdleTime.
Default: 60 (seconds)
Serie M/ Configuration Files 6.26 38

M/TEXT INI Entries
Section Entry Explanation
Section [IntegrationAdapter]
maxWaitForConnectionTime= The maximum number of seconds used to wait for a connection when all connections
are currently in use. An exception is thrown if no connection becomes available within
this period.
Default: 10
minFolderRefreshInterval= The minimum number of seconds between two M/TEXT folder refresh calls
(de.kwsoft.mtext.api.MText.refresh()).
Once a connection has been checked out of the connection pool, a M/TEXT Folder
refresh will take place as soon as the number of seconds entered here has passed.
Default: 60
minMTextRefreshInterval= The minimum number of seconds between two M/TEXT refresh calls
(de.kwsoft.mtext.api.MText.refresh()).
If a connection is checked out from the connection pool, a M/TEXT refresh is executed, if
at least that amount of seconds has passed.
Default: 60
validityCheckOnCheckOut= true|false
If this entry is set to true, the connection will be validated on check out.
validityCheckOnCheckIn= true|false
If this entry is set to true, the connection being returned to the pool will be validated.
Java class of the M/TEXT LoginProvider= Class of the Login Provider which should be used for the M/TEXT Integration Adapter.
IntegrationAdapter specific The meaning is analogous to LoginProvider in section [SerieM].
Login Provider
None can also be set as the value. This way the login provider for integration adapter
can be deactivated independently of the general login provider.
Serie M/ Configuration Files 6.26 39

M/TEXT INI Entries
2.5 M/Workbench
Function Entry Values / Explanation
Section [M/TEXT]
Work= <path>
points to a local directory with the termporary working files. For
example, temporary print files are created there when the user
creates a PDF from M/Workbench. If the user does not have write
permission, an error message is displayed.
.\work
Mandator= <mandator prefix>
The Serie M/ can be operated in a multi-client capable manner. In
operational modes in which multiple clients are operating within
a single instance, it may be necessary to separately manage
client-specific templates and resources. This separation is done
using differing namespaces, realized via client-specific projects
with a unique client prefix in the project name. Here you define
the client-specific prefix that is to be used by the template
administrators of a client when creating new projects.
Section [M/Spell]
Data= <path>
points to the directory with the files that are changed during
runtime.
.\spell
Serie M/ Configuration Files 6.26 40

M/TEXT INI Entries
2.6 M/TEXT BatchAdapter
Entry Values / Explanation
Section [BatchAdapter]
General configuration settings (for all batch adapter variants)
BatchAdapterMTextUrl= Specify the server URL of the M/TEXT Integration Adapter. When using Apache Kafka, access will be
from the context of the Kafka Connector.
e.g. BatchAdapterMTextUrl=http://localhost:8080/mtext-integration-adapter
BatchAdapterMTextUser= This entry contains the name of the technical M/TEXT user that the batch adapter uses to log on to the
M/TEXT Integration Adapter.
BatchAdapterMTextPasswordEncrypted= This entry contains the password of the user.
BatchAdapterCustomPreprocessors= The BatchAdapter provides a Custom Preprocessing API that was introduced to handle situations where
input transformation to a supported data source format (CSV, XML) is needed.
The value is a comma separated list of preprocessors class names.
e.g. BatchAdapterCustomPreprocessors=de.foo.bar.PreprocessorClass1
BatchAdapterDocumentCache= Default: 100000 (Specification in number of documents)
Size of the document cache for documents with the status QUEUED and COMPLETED.
Section [BatchAdapter]
Special configuration settings for use with Apache Kafka
BatchAdapterKafkaBootstrapServers= Comma-separated list of host and port pairs that are the addresses of the Kafka brokers in a
"bootstrap" Kafka cluster that a Kafka client connects to initially to bootstrap itself. It will be accessed
from the context of the BatchAdapter server.
e.g. BatchAdapterKafkaBootstrapServers=kafka:9092
Use a comma as a separator if there are multiple bootstrap servers,
e.g. BatchAdapterKafkaBootstrapServers=kafka1:9092,kafka2:9092
BatchAdapterKafkaConnectServerUrl= Specify the URL of the Kafka Connect server. Access is from the context of the BatchAdapter server.
e.g. BatchAdapterKafkaConnectServerUrl=http://host.docker.internal:8083
Serie M/ Configuration Files 6.26 41

M/TEXT INI Entries
Entry Values / Explanation
BatchAdapterKafkaConnectBootstrapServers= Name and port of the Apache Kafka brokers in a “bootstrap” Kafka cluster that a Kafka client connects
to. Access is from the context of the Kafka Connector.
e.g. BatchAdapterKafkaConnectBootstrapServers=kafka:9092
Section [BatchAdapter|Database]
Datasource= Specification of the data source
e.g. DataSource=DataSource|MTEXT
2.7 M/TEXT ContentHub
Function Entry Value / Description
Section [MTextServer|Database]
DBSchema= Name of the database schema where ContentHub tables are located. Must be
identical to schema where M/TEXT tables are stored. This entry is required.
Database= The specific database type used to store ContentHub tables. Possible values are
db2, oracle, postgresql, or mssql.
This entry is required.
Section [Tonic|ContentHub]
Git or database mode BackendMode= Specifies the backend mode of Content Hub. Possible values are DBMODE
(database mode) and GITMODE (Git mode).
In database mode, Content Hub works on the resources that are available on the
Serie M/ server. In Git mode, Content Hub is connected to one or more Git hosting
platforms in which repositories are located and on whose resources Content Hub
works. In Git mode, it is possible for users to work on different branches.
URL of the underlying repository RepositoryURL= URL of the underlaying repository for the database mode.
E.g. http://some.repo.xyz/seriem.git
This entry is required in the database mode of Content Hub.
Serie M/ Configuration Files 6.26 42

M/TEXT INI Entries
Function Entry Value / Description
Detection of conflicts checkForUnpublishedConflicts= true |false
Controls the detection of conflicts in unpublished resources.
Deleting overlay resources deletePublishedResourceHistory= true| false
Specifies whether obsolete overlay resources are deleted when an edited
template is published (true) or are just marked as "deleted" as before (false).
Workspace directory path for Git MirrorCachePath= Directory path in which the Content Hub server clones remote repositories. The
specification is optional. If no value is specified, the storage location specified
under [M/TEXT] Work is used in which the subfolder contenthub_repo_cache is
created.
E.g. /tmp/mirror_cach_temp
Static names for cookies UseStaticAuthCookieNames= true| false
If Content Hub is running in Git mode and the user authorizes all Git repositories
in the current workspace, the authorization tokens received are stored as browser
cookies. By default, these cookies are formed with a dynamically composed name
consisting of a combination of auth token type, login ID, host ID and repository
ID. The token is then stored as the value of the corresponding cookie. This is
the most flexible solution and can theoretically accommodate an unlimited
number of authorization tokens. With restrictive proxy settings, however, it can be
problematic that the cookie names are dynamic.
This option is used to create Git authorization cookies with static names. The
cookie names are then: ch-auth-ctx and ch-auth-tokens.
Attention: As all tokens are stored together in the cookie with this option, a
maximum of 2 access tokens for Git repositories can be stored with this option
due to length restrictions of the cookie bodies.
With this setting, it is also no longer possible for users to configure their own
access tokens for Git via the interface.
Section [Tonic|ContentHub|Repository]
User specific properties custom.branch= Defines user specific properties. These properties are passed to the repository
synchronization script when resources are being published. The name of the user
custom.username= specific property has to start with custom.
Serie M/ Configuration Files 6.26 43

M/TEXT INI Entries
Function Entry Value / Description
E.g.
${custom.branch}
${custom.username}
Section [Tonic|ContentHub|ReferenceSearch]
Configuration of the reference search EngineURL= URL of the search engine instance that you want to use for the reference search in
Content Hub
EngineURL=http://elasticsearch:9200
AuthMode= Method of authentication at the search engine. Possible values: NONE, BASIC,
BEARER, ELASTIC_APIKEY, ELASTIC_OAUTH_CLIENT_CREDENTIALS.
The following list provides details of the possible values:
• NONE - No authentication
• BASIC - Login with user and password. You enter these under AuthUser and
AuthPass.
• BEARER Use of OAuth Bearer Token / Service Token
Tokens are created and renewed in the search engine. You enter the token
under AuthToken.
You can find information on creating tokens in ElasticSearch
here:https://www.elastic.co/guide/en/elasticsearch/reference/current/
security-api-get-token.html and https://www.elastic.co/guide/en/
elasticsearch/reference/current/security-api-create-service-token.html
• ELASTIC_APIKEY
This option only applies to ElasticSearch. The creation and renewal of "Api Keys"
is carried out in the search engine. You enter the "Api Key" under AuthToken.
Instructions for creating "Api Keys" in ElasticSearch can be found here:
https://www.elastic.co/guide/en/elasticsearch/reference/current/
security-api-create-api-key.html
• ELASTIC_OAUTH_CLIENT_CREDENTIALS
Serie M/ Configuration Files 6.26 44

M/TEXT INI Entries
Function Entry Value / Description
This option only applies to ElasticSearch. The creation and renewal of client
credentials for OAuth is carried out in the search engine. You enter these under
AuthUser and AuthPass.
Instructions for creating client credentials for OAuth in ElasticSearch
can be found here:https://www.elastic.co/guide/en/elasticsearch/
reference/current/security-api-get-token.html
AuthUser= Specification of the user, if BASIC or ELASTIC_OAUTH_CLIENT_CREDENTIALS is
specified as the authentication method (AuthMode).
AuthPass= Specification of the password if BASIC or ELASTIC_OAUTH_CLIENT_CREDENTIALS is
specified as the authentication method (AuthMode).
AuthToken= Specification of the Token/ApiKey if BEARER or ELASTIC_APIKEY is specified as the
authentication method (AuthMode).
IndexNamePrefix= Prefix to be used for the indices of the Content Hub instance
IndexNamePrefix=contenthub-ref-search
Serie M/ Configuration Files 6.26 45

M/OMS INI Entries
3. M/OMS INI Entries
3.1 M/OMS Server
This chapter lists the INI entries for configuring the M/OMS server.
3.1.1 Section [M/OMS]
Function Entry Explanation / Values
Defining database access DBSchema= <Name of the database schema>
If the M/OMS database tables and resources are not in a schema that carries the
name of the database user set in the data source, then the name of the schema
must be entered using this parameter.
DatasourceName= <name of the datasource>
DatasourceJndiName= This optional entry configures the name of the datasource to be used for
accessing the M/OMS tables.
Wildfly:
DatasourceJndiName=Name of the datasource; MomsDS is used without
specification.
Quarkus:
DatasourceName=Name of the datasource; if not specified, the default
datasource without a name from the application.properties is used.
MuserDatabaseType= <database type>
Possible values:
Serie M/ Configuration Files 6.26 46

M/OMS INI Entries
| Function | Entry | Explanation / Values |
| -------- | ----- | -------------------- |
Oracle, DB2, Mssql, PostgreSQL (Oracle is used if not specified)
If M/User cannot be contacted via this parameter, entries from the
[M/USER Java] section are read.
|     | MuserSchemaName= | <name of database schema> |
| --- | ---------------- | ------------------------- |
If M/USER cannot be contacted using these parameters, entries will be
read from the section [M/USER Java].
|     | MuserDatasourceJndiName= | <datasource name> |
| --- | ------------------------ | ----------------- |
Default: MUserDS
If M/USER cannot be contacted via this parameter the entries from the
[M/USER Java] section are used.
Deadlocks during txRetryAttempts= Number of reexecution attempts until success. This is necessary in deadlock
| database operations |     | situations. |
| ------------------- | --- | ----------- |
Default: 100
|     | txRetrySleeptMs= | Waiting time between the retrials (in ms). |
| --- | ---------------- | ------------------------------------------ |
Default: 50
txRetryExceptionMessageContents= Comma separated list of strings that are contained in exception messages to
identify deadlocks which triggers the transaction repetition.
Default: deadlock
The „deadlock“ term is part of the deadlock exception message in Oracle, IBM
DB2, Microsoft SQL Server and PostgreSQL. If commas are contained within an
exception message, they can be escaped using "\".
txRetryExceptionClassNames= Comma separated list of class names of exception classes that identify
deadlocks which trigger the transaction repetition.
Access to the M/OMS- MomsSBJndiName= java:global:<EAR>/momsEngine//MomsSB!de.kwsoft.moms.server.
| Server |     | MomsSB. |
| ------ | --- | ------- |
The value <EAR> is replaced with the name of the M/OMS Server's Enterprise
Archive, without the extension .ear
Serie M/ Configuration Files 6.26 47

M/OMS INI Entries
Function Entry Explanation / Values
Errorhandling continueOnlineStackAfterError= true| false
This parameter is used to determine whether online stacks continue to be
processed after a certain number of errors, or whether the procedure is
aborted.
PageOrderBugCompatibilityMode= This parameter controls the order in which rendering takes place. Either in the
order of the original document (OLD_WRONG_BEHAVIOR) or in the order of the
control job ((NEW_CORRECT_BEHAVIOR).
Possible values:
• THROW_EXCEPTION
• NEW_CORRECT_BEHAVIOR
• OLD_WRONG_BEHAVIOR
Internal server lockMonitorReleaseLocks= true|false
administration process
If a cluster node is still active, the lock monitor does not delete the lock entry.
This is done by the cluster node himself.
Processmanagement If a cluster node is no more active, the lock monitor deletes the lock entry.
(general)
The automatic delete process can be overridden by this ini entry.
lockReleaseTimeWarningThreshold= <time in seconds>
Default: 5
If releasing application locks takes more than 5 seconds a warning message is
written to the logfile now.
The threshold for the warning can be adjusted by new ini parameter.
runScheduler= true |false
Controls the scheduler's activity on the current node.
Please ensure that the scheduler is executed on at least one running
node.
Serie M/ Configuration Files 6.26 48

M/OMS INI Entries
| Function | Entry                 | Explanation / Values |
| -------- | --------------------- | -------------------- |
|          | schedulerCreateLocks= | true |false          |
If the scheduler is executed across several cluster nodes, database lock entries
are used to schedule the work of the various scheduler instances.
If the scheduler is only executed on a single node (setting runScheduler), setting
this entry to false prevents creation of unnecessary locks for synchronizing
different schedules in clusters.
|     | processMonitorAbortProcesses= | true |false |
| --- | ----------------------------- | ----------- |
false: Deactivates running processes when reliable communication can no
longer be guaranteed. Running processes whose executing nodes cannot be
reached will not be aborted.
|     | TimedItemRegistryType= | possible values: |
| --- | ---------------------- | ---------------- |
FILESYSTEM | DATABASE
|     | FilesystemTimedItemRegistryFolderName= | <path> |
| --- | -------------------------------------- | ------ |
Directory from which all cluster nodes can be accessed.
Only required for the FILESYSTEM procedure.
|     | showSplittersInRunningProcessInfos= | true| false |
| --- | ----------------------------------- | ----------- |
Split processes will be listed in the list of still-running processes of a node, which
means that active split processes will prevent node shutdown. Obsolete, as this
is not a general solution for processes that do not generate process info objects,
but whose termination during shutdown is unacceptable. Instead, the grace
period in Wildfly and Quarkus must be set high enough.
asyncProcessStartAtNodeShutdownNotificationBehavior= Determines how a node that is about to shutdown responds to asynchronous
requests.
Possible values:
• SEND: Process starts potentially also on nodes to be terminated
Serie M/ Configuration Files 6.26 49

M/OMS INI Entries
Function Entry Explanation / Values
• REDELIVER: Attempts several times to start the request, until the start can be
sent to a node that is not being shut down. The request will be sent as often
as set in processMaxStartAttempts.
syncProcessStartAtNodeShutdownNotificationBehavior= Possible values:
• EXECUTE: Starts the asynchronous request.
• THROW_EXCEPTION_IMMEDIATELY: Throws an exception.
Calls for processes to be started synchronously, such as stacks, erasers, or
PrintJobs are, depending on the setting for this ini parameter, executed or shut
down with an exception.
processMaxStartAttempts= <Count of attempts>
Default: 5
Determines how often the program attempts to
distribute the asynchronous request in the mode
asyncProcessStartAtNodeShutdownNotificationBehavior=REDELIVER.
logExceededEjbtimerIntervalPeriodSeconds= <time in seconds >=0>, -1
Default: 0
Controls output of warning messages in the log file of the logger MOMS.SERVER.
CLUSTERMANAGER, in the event that execution of the module actions Scheduler,
Lock-Monitor, or Process-Monitor takes longer than the interval of the relevant EJB
timer which is periodically activated by a module.
Delays can lead to warning messages from the application server, as well as to
a delay in starting scheduled OMS processes such as online stacks. In order to
avoid constant log output in the event that the interval is often exceeded, this
parameter can be used to control the intervals of the output.
e.g. 20: only once in 20 seconds, 0: always, -1: never
The outputs may also be carried out independent of these settings, by setting
the DEBUG level for the Logger named above, e.g. short-term via the Cockpit.
IStackRunPersisterInterval= <time in seconds >=0>
Default: 20
Serie M/ Configuration Files 6.26 50

M/OMS INI Entries
Function Entry Explanation / Values
Interval for saving the current data of the instant stacks in order not to lose
them completely in case of unexpected server stop. Only for Wildfly.
For Quarkus, the Property moms.instantstackrunpersister.every in application.
properties is used.
Format see Javadoc to io.quarkus.scheduler.Scheduled.every()
minimumTimedProcessStartTimeGranularity= <Time in seconds>0>
Default: 60
Granularity for the interval of checks for time-controlled process starts.
If start times are specified to the second (e.g. specifying the start of a stack run
via the cockpit at 08:00:30), this can lead to delays in the starts until the start
of the next minute. If starts are required to the second, the granularity can be
reduced, which leads to more frequent database accesses.
MtextResourceActivationCheckerInterval= <Time in seconds>0>
Default: 10
Interval for checking new M/TEXT activation (ResourceStoreTimestamp) for
resilience of missing activation notification JMS messages.
Internal server maxWaitTimeForRunningProcessesAtShutdown= <time in seconds>
administration process
Default: 10
This parameter can be used to delay shutting down the server if the server is still
Processmanagement executing processes such as online stacks, stacks, erasers or print jobs.
(timeout settings)
Wildfly:
maxWaitTimeForRunningProcessesAtShutdown=<Time in seconds, default 10>
Quarkus:
Application Property :
quarkus.shutdown.timeout =<Time in seconds, default 120>
Serie M/ Configuration Files 6.26 51

M/OMS INI Entries
Function Entry Explanation / Values
LockMonitorInterval= <intervall in seconds>
ProcessMonitorInterval= Default: 20
These parameters control the intervals for internal server administration
processes. They define the call intervals for process monitors and lock monitors.
Wildfly:
LockMonitorInterval=Intervall in seconds
ProcessMonitorInterval=Intervall in seconds
Quarkus:
Control via properties in application.properties:
moms.processmonitor.every
moms.lockmonitor.every
Format see Javadoc for io.quarkus.scheduler.Scheduled.every()
In addition, the lock monitor interval determines the maximum age of
locks.
The maximum time that a process may remain in STARTED status can
be set via the StartedProcessMaxTime parameter. The default is 20
seconds.
StartedProcessMaxTime= <time in seconds>
Default: 20
Maximum amount of time that a process can spend with the status STARTED
before the process monitor sets its status to "ABORTED".
lastActiveTimeUpdaterThreadIntervalSeconds= <intervall in seconds>
Default: 20
Intervall for timestamp actualization for a node entry.
Serie M/ Configuration Files 6.26 52

M/OMS INI Entries
| Function | Entry | Explanation / Values |
| -------- | ----- | -------------------- |
This is only used for the mode FILESYSTEM and DATABASE.
|     | lastActiveTimeUpdaterThreadPriority= | <Thread priority> <= 10 |
| --- | ------------------------------------ | ----------------------- |
Default: Priority of the created thread + 1 , e.g. 6
|     | maxLastActiveTimeAgeSeconds= | <time in seconds> |
| --- | ---------------------------- | ----------------- |
Default: 40
Maximum age of the time stamp of a node entry for which the node is
considered to be running.
This is only used for the mode FILESYSTEM and DATABASE.
|     | minActiveTimeAgeSecondsToDelete= | <age in seconds> |
| --- | -------------------------------- | ---------------- |
Default: 86400 (corresponds to one day)
Defines the minimum age of node entries after which the entries can be deleted.
 This cleanup ensures that entries from canceled nodes do not remain saved
indefinitely.
This is only used for the mode FILESYSTEM and DATABASE.
|     | serverShutdownNotificationReplyWaitTimeout= | <waiting time in milliseconds> |
| --- | ------------------------------------------- | ------------------------------ |
Default: 5000
Defines the amount of time that momscmd waits before providing a response
from the node to be shut down to the caller.
| Special settings for | Cluster= | true |false |
| -------------------- | -------- | ----------- |
cluster operations
Instructs the system to administer resources in cluster mode. In this mode, for
example, locks are administered by the central database instead of locally in the
application server's memory.
Serie M/ Configuration Files 6.26 53

M/OMS INI Entries
Function Entry Explanation / Values
NodeId= The system automatically assigns a unique ID to each node within a cluster to
assist with identification. This ID is valid during the node's runtime; a new ID will
be assigned automatically the next time the system is started.
This ID is computer based and intended to be read by machines, not people. For
this reason, it is possible to use the value NodeID to add a prefix that can be read
by the system operators for easy identification of nodes. This assigned value is
added to the front of the generated ID in the log and in other output mediums.
You can use a string with a length of up to 43 characters.
This value cannot be changed during a node's runtime.
In order to avoid generating the server.ini file individually for each node, we
recommend that this prefix be determined from environmental variables using a
placeholder.
SET node_name=Prod03
NodeId=${node_name}
JmsReplyQueueJndiName= Entry only for Wildfly 14 / JBoss EAP 7.2 and higher:
java:/queue/MomsReplyQueue
Specify a standard clustered JMS queue for Wildfly 14 and JBoss EAP 7.2 and
higher versions because clustered temporary queues are not supported by
them.
queryForActiveNodesInterval= <seconds>
Default: 20
Determines the query interval for recognizing nodes that have crashed or been
removed from a cluster.
postponeSchedulablesAfterStartTime= <seconds>
Default: 5
It may be the case that communication with other cluster nodes via JMS cannot
be established immediately after starting a cluster node. For this reason, the
Serie M/ Configuration Files 6.26 54

M/OMS INI Entries
Function Entry Explanation / Values
administration process is delayed by 5 seconds after the node has started. This
time period can be changed using this parameters.
ProcessMonitorTimerPersistence= true| false
LockMonitorTimerPersistence= EJB timers are no longer saved persistently as a standard for the scheduler, the
process monitor and the lock monitor.
SchedulerTimerPersistence=
However, this may be necessary if the EJB timer is to be shared within a
cluster, in order to minimize database access. Persistence can be set using this
parameter.
Optimizing database MaxSqlInParameterCount= A database-specific maximum number of parameters can be specified for SQL
statement generation statements with an IN condition. Default: 1000
Example: Oracle: 1000, Microsoft SQL server: 2100
deleteChunkSize= Number of documents to be deleted per transaction
Default: 100
Deleting documents improves system performance; a number of input
documents including their split documents and resources are deleted as part of
a database transaction.
Transfer of M/OMS AllowParameterSettingOutsideSplittarget= true| false
parameters from M/TEXT
This parameter controls whether or not explicit parameters can be set for closed
split targets (.OCL MSPLIT PARA…).
overwriteParametersForAllTargets= true |false
If the command .OCL MSPLIT PARA ALL <Name>=<Value> appears several times
for the same M/OMS parameter, then the last value is used starting with version
6.5. This parameter allows you to use properties from the previous versions
instead.
Optimizing options Compress_<Typ>= true| false
This entry defines the compression of document files for each document type
while saving.
Compress_PDF=true
Serie M/ Configuration Files 6.26 55

M/OMS INI Entries
Function Entry Explanation / Values
The following types are compressed per Default:
- MFD (M/TEXT Finalisable Document)
- MCJ (Controljob)
- PCL und PS (PostScript).
StoreDocumentFilesInDatabase= true |false
The document files (MFD, controljob and print files) can be archived in the file
system instead of being saved to the database as BLOBs. This could improve
performance and will reduce the database load.
ATTENTION: The option described here to save M/OMS resources in the file
system has been marked as deprecated and will be removed in a future release.
It does not support the storage of files in cloud storage.
DocumentFileRootFolderName= <path>
File system directory with the document files
If you wish to integrate the M/OMS files in a backup the file system has
to be saved at a moment when the database information and the files
in the file system are consistent.
Configuration table performSchemaUpdate= false
columns
If some errors occur at schema update or in general the update should not be
executed, it can be deactivated by this parameter. In this case the columns have
to be added manually.
For more information please take a look in the manual 'Configuring
and Administrating of M/OMS', Chapter "Modifying and Deleting of
indexed M/OMS Parameters"
Synchronous splitting persistInputSplitDocsInOneTx= true |false
Controls whether synchronous splitting is used to write database entries for
input and split documents in a single transaction or in separate transactions..
Stack control ParallelStackReplyStrategy= DB_PSTACK_REPLY_TABLE,<USE_ALWAYS|USE_IF_PREVIOUS_FAILED
Default: JMS,USE_ALWAYS;DB_PSTACK_REPLY_TABLE,USE_ALWAYS
Serie M/ Configuration Files 6.26 56

M/OMS INI Entries
Function Entry Explanation / Values
To send parallel stack reply data alternatively to JMS by a database
table, which has to be created by running DDL script <Database
Type>UpdateUpdate_PstackReplyTable.sql. This avoids failed stacks if sending reply
messages by JMS failes for some reason.
ParallelStackReplyWaitTimout= <watining time in seconds>
Default: 10
Maximum time that a stack waits for a parallel stack response after recognizing
the final state in the database. If the time is exceeded, the stack aborts with
error.
maxInterruptedPStackWaitTimeSeconds= <waiting time in seconds>
Default: 5
Controls how long a stack waits for a response from parallel stacks that are
to be canceled (e.g. due to errors in other parallel stacks or the stack being
interrupted by the user). However, there is a time limit on the wait to avoid a
stack never completing if parallel stacks fail to send a response.
The parallel stack starter usually changes the status of the documents
after an error or interruption. However, this may only happen after
the parallel stacks have ended, otherwise they may also set the status
of the last documents processed before an interruption request, and
the status of the documents could thus be inconsistent.
JavaScript-Engine JavaScriptEngine= RHINO|JRE_DEFAULT
Sets the desired JavaScript engine for all JavaScript extension configurations.
Java class of the M/OMS LoginProvider= Class of the Login Provider which should be used for the M/OMS components.
specific Login Provider The meaning is analogous to LoginProvider in section [SerieM].
The value none can also be set. This allows the login provider to be deactivated
independently of the general login provider.
Timeout Configuration defaultMaxWaitTime= <seconds>
for setting
Applicationserver locks Default: 5 seconds
Controls the max. time to retry to obtain application locks to sychronize tasks.
Serie M/ Configuration Files 6.26 57

M/OMS INI Entries
| Function             | Entry         | Explanation / Values |
| -------------------- | ------------- | -------------------- |
| Storing User-LoginID | showUserInfo= | false |true          |
Activates the display and storage of the M/USER login ID of users who start and
stop M/OMS processes such as stack runs or erasers in the cockpit, log files and
database.
Please note the processing of personal data.
Save Collect-Files collectRootFolder= Directory in which the collectfiles are stored.
One subdirectory is created for each stack run, whose name is made up of the
stack name and Run_Id.
| M/OMS Cockpit: option | RestAPITokenExpirationMinutes= | <minutes> |
| --------------------- | ------------------------------ | --------- |
for configuring the
| period of validity for |     | Default: 720 minutes |
| ---------------------- | --- | -------------------- |
the token used by the
If the token has expired because there were no requests in the interval, the login
RestAPI.
dialog will appear once more. Provided no other value is set using this entry, the
default is every 12 hours.
|     | splitDocumentStatusMapperCompatibility= | false |true |
| --- | --------------------------------------- | ----------- |
Creates the deprecated mapping for the M/OMS parameter KW_STATUS from
string to integer.
Separation of the ConfigurationUrl= Allows you to specify a custom path to the moms.conf.xml file. The path can also
| M/TEXT and M/OMS |     | point to an M/Workbench project. |
| ---------------- | --- | -------------------------------- |
configurations
ConfigurationUrl=\\OtherProject\moms.conf.xml
3.1.2 M/OMS Cluster Communication
Runtime information, for example regarding running stacks in the ACTIVE STACK or ERASER Cockpit is collected from all cluster nodes via JMS
messages.
Serie M/ Configuration Files 6.26 58

M/OMS INI Entries
In order to support a dynamic number of nodes in the cluster, e.g. when restarting the server or adding servers for high loads, for quick Cockpit
updates or for display of data from all nodes, the following mechanism is used when collecting information from all nodes in the cluster:
1. A server determines the number of nodes when updating, for example Cockpit ACTIVE STACKS at the beginning of a period by waiting for a long
time for answer messages. As the period continues, the system only waits for this number of answers, in order to provide information as quickly
as possible.
2. In order to ensure that information is available from all nodes, including newly started nodes that are not included in the initial count, every time
the system updates, a short time period of waiting for additional answers is included.
3. If fewer answers than expected arrive, a long wait period will be introduced for the missing answers.
For clusters with longer answer times that exceed the maximum accepted time for Cockpit updates, configuration of the relevant parameter must be
used to either prioritize quick update times or data consistency.
If quicker updating is prioritized, it may be the case that information is not available for all nodes in the case of newly started nodes. If completeness is
prioritized, then in some cases there will be a longer wait for answers, which increases update times.
The following parameters are available for a configuration:
Function Entry Explanation/Values
Option to configure NodeComPeriod= <time in milliseconds>
communication
(between 0 or >= 10000)
Default: 60000 (one minute)
Controls how frequently the system waits for longer periods for an answer, in order
to wait for all answers in the event of newly started nodes. The value 0 deactivates
periodic longer wait times, and can be selected if it is guaranteed that additional
shorter wait times are sufficient during updates in order to recognize the changed
number of nodes.
ReplyWaitTimeout= <time in milliseconds>
Default: 2000 (two seconds)
Controls the duration of the longer waiting period at the beginning of each period
or if the expected number of answers is not received.
NodeComShortReplyWaitTimeout= <time in milliseconds>
Default: 100
Serie M/ Configuration Files 6.26 59

M/OMS INI Entries
| Function | Entry | Explanation/Values |
| -------- | ----- | ------------------ |
Controls the length of time waited for additional answers during each update. The
parameter can be set to 0 to avoid additional update delays if:
• the answer time for the nodes in the cluster is too long
• the number of nodes does not change very often
• and / or incomplete information is acceptable.
| The following parameter | BigDataReplyWaitTimeout= | <time in milliseconds> |
| ----------------------- | ------------------------ | ---------------------- |
is independent of the
| mechanism named |     | Default: 20000 (20 seconds) |
| --------------- | --- | --------------------------- |
above and serves only
communication with Controls the waiting period for answers with large amounts of data, e.g. for
displaying the log files in the Cockpit.
specific individual nodes:
3.2 M/OMS Integration Adapter
Applications using the M/OMS Integration Adapter and the Webservice for authentication to M/USER need the following entries in the [M/OMS|
IntegrationAdapter] section.
If these entries are not set and username and password parameters are not passed from the client application via the antegration adapter
Java-API, single sign-on is used
3.2.1 Section [M/OMS|IntegrationAdapter]
| Function       | Entry                  | Explanation/Values          |
| -------------- | ---------------------- | --------------------------- |
| Login to M/OMS | technicaluser.loginId= | M/USER Login Id of the user |
Integration Adapter
|     | technicaluser.password= | This entry contains the encrypted user password. |
| --- | ----------------------- | ------------------------------------------------ |
Encryption is carried out by the program pwcrypt. You will find this program under
\AddOns\MTextCS\Tools\pwcrypt on your installation medium.
Serie M/ Configuration Files 6.26 60

M/OMS INI Entries
Function Entry Explanation/Values
Use the following call to open it in the command line:
pwcrypt.cmd -E <passwort>
For more information about the pwcrypt encryption tool please consult
the manual "Serie M/ Tools".
requireAuthentication= • false : The Ini entries technicalUser and password must contain login
information which will be used whenever a function is opened but the properties
momsLoginId and momsPassword are not transferred with the configuration
parameters.
If both properties are transferred with the function call, the Ini entries
will be overwritten.
• true: Both authentication properties, that is momsLoginId and momsPassword,
must be transferred during every call, or an exception will be triggered.
3.3 M/OMS API Client Applications
For applications running outside the M/OMS application server that use the integration adapter Java-API, the M/OMS API (such as momscmd), or
the M/OMS client (such as M/OMS Input X), the following entries must be configured in the [M/OMS] section:
3.3.1 Section [M/OMS]
Function Entry Explanation/Values
Communication between MomsApiServiceRestConnectionUrl= A comma separated list of separate URLs in the form of:
external M/OMS-API
client and server http://<hostname:port>/moms-api-service-rest
Serie M/ Configuration Files 6.26 61

M/OMS INI Entries
Function Entry Explanation/Values
Each call starts with the first URL. If that server is unavailabe, the second
URL is used, then the third if the second is unavailable and so on.
A server is currently considered as unavailable when
• a java.net.ConnectException is thrown on establishing the connection
• a java.net.UnknownHostException is thrown on establishing the
connection
• the request returns with status code 404 (NOT_FOUND)
• the request returns with status code 503 (SERVICE_UNAVAILABLE)
Communication between ReceiverServiceRestConnectionUrl= A comma separated list of separate URLs in the form of:
external M/OMS client
and receiver service http://<hostname:port>/moms-api-rest-service
Each call starts with the first URL. If that server is unavailabe, the second
URL is used, then the third if the second is unavailable and so on.
A server is currently considered unavailable if:
• a java.net.ConnectException is thrown on establishing the connection
• a java.net.UnknownHostException is thrown on establishing the
connection
• the request returns with status code 404 (NOT_FOUND)
• the request returns with status code 503 (SERVICE_UNAVAILABLE)
Java class of the M/OMS- LoginProvider= Class of the login provider that is to be used for the M/OMS components. Meaning
specific login provider analogous to LoginProvider in the section [SerieM].
The value none can also be set. This allows the login provider to be deactivated
independently of the general login provider.
Setting the Java JDK JDKSerialFilter= Filter options were introduced in JBoss EAP version 7.4 and later. The default
SerialFilter value of this filter prevents the deserialization of large M/OMS configurations
(moms.conf.xml) and results an error.
The entry [M/OMS] JDKSerialFilter=* allowes all sizes.
Serie M/ Configuration Files 6.26 62

M/OMS INI Entries
3.3.2 Section [M/OMS|MomsApi]
Technical user for external clients of the API M/OMS-PostProcessor that deliver documents to M/OMS:
A technical user must be configured for the automatic authentication of M/TEXT in the separate server and external clients of the API M/OMS-
PostProcessor, such as M/OMS Input X, which send documents to M/OMS and which do not use single sign-on. To do this, add the corresponding
entries to the ini file (server.ini or client.ini) that is active for the process in which the M/OMS API is used:
Function Entry Explanation/Values
Login for the API technicaluser.loginId= Technical user's login ID in the event that Single Sign-on is not in use.
(momscmd)
technicaluser.password= This entry contains the encrypted password of the user.
Password encrypted using pwcrypt
You will find this program under \AddOns\MTextCS\Tools \pwcrypt on your installation
medium. Use the following call to open it in the command line:
pwcrypt.cmd -E <passwort>
For more informationen about the Encryption Tool pwcrypt please take a
look in the manual 'Serie M/ Tools'.
Client-side Connection shareConfiguration= true|false
Pool
As of Release 6.6, the configuration reserved in all M/OMS Clients (M/OMS API and
momscmd) is shared as a standard for all connections. In previous versions, one
copy was reserved per connection. This behavior can be reactivated via the Ini
parameter.
3.3.3 Section [M/OMS|MomsServerApiRest]
Function Entry Explanation/Values
ClientRequestFilter= <path>
Serie M/ Configuration Files 6.26 63

M/OMS INI Entries
| Function | Entry | Explanation/Values |
| -------- | ----- | ------------------ |
A comma-separated list of class names of classes that implement
javax.ws.rs.client.ClientRequestFilter
3.3.4 Section [M/OMS|ReceiverRest]
| Function | Entry                | Explanation/Values |
| -------- | -------------------- | ------------------ |
|          | ClientRequestFilter= | <path>             |
A comma-separated list of class names of classes that implement
javax.ws.rs.client.ClientRequestFilter
|     | technicaluser.loginId= | <Login ID of the technical user> |
| --- | ---------------------- | -------------------------------- |
If not set, SSO is used.
|     | technicaluser.password= | <Password> |
| --- | ----------------------- | ---------- |
Required for set entry technicaluser.loginId
3.3.5 Section [M/OMS|DataStorage]
Parameter for M/OMS Cloud Storage and Wildfly
| Function | Entry | Explanation/Values |
| -------- | ----- | ------------------ |
Amazon S3 s3.region= Specifies the geographic region in which an Amazon S3 bucket is hosted.
Possible values: eu-central-2
|     | s3.endpoint= | Custom cloud storage endpoints (useful for testing) |
| --- | ------------ | --------------------------------------------------- |
(optional parameter)
s3.accessKey= alternative methods for user authentication in Amazon S3
Serie M/ Configuration Files 6.26 64

M/OMS INI Entries
Function Entry Explanation/Values
s3.secretKey= (s3.secretKey-Parameter uses pwcrypt)
(optional parameter)
s3.pathStyleAccessEnabled Enables access to S3 using path-style URIs
Proxy settings for the S3 s3.proxy.endpoint Proxy settings for the S3 client
client
s3.proxy.username
s3.proxy.password
s3.proxy.nonProxyHosts
Support for role-based s3.useRoles Specifies whether role-based authentication should be used. Default: false
authentication via AWS
s3.roleArn Amazon Resource Name (ARN) of the role to be assumed
STS
s3.roleSessionName Identifier for the session of the assumed role
s3.sts.endpoint Endpoint of AWS STS
s3.sts.region Specify the AWS STS region
Google Cloud Storage gcloud.endpoint= Custom cloud storage endpoints (useful for testing)
(optional parameter)
gcloud.projectId= This parameter specifies the unique project ID in Google Cloud, which is used for
various gcloud commands and API calls. This ID is used to identify and associate
resources within a Google Cloud project. By default, the project ID set in the active
configuration is used.
gcloud.jsonKeyPath= Alternative methods for authenticating users in Google Cloud Storage
(optional parameter)
Microsoft Azure Blob azure.endpoint= Custom cloud storage endpoints (useful for testing)
Storage
(optional parameter)
azure.accountName= The azure.accountName is required for authentication and access to storage
services. It is used to uniquely identify the storage account within Azure.
The name must be unique and between 3 and 24 characters long. Permitted
characters are: lowercase letters (a–z) and numbers 0–9.
azure.accountKey= alternative methods for authenticating the user in the Microsoft Azure Blob Storage
Serie M/ Configuration Files 6.26 65

M/OMS INI Entries
Function Entry Explanation/Values
(azure.accountKey-Parameter uses pwcrypt)
(optional parameter)
3.3.6 M/OMS Client
For the M/OMS Client you can optionally set the following entry in the [M/OMS] section.
Function Entry Explanation/Values
Transfer of M/OMS AllowParameterSettingOutsideSplittarget= true|false
parameters from M/TEXT
This parameter determines whether the command .OCL MSPLIT PARA... is used to
set M/OMS parameters in M/TEXT models in the event that they occur outside of
opened split targets.
overwriteParametersForAllTargets= true|false
If a value is set multiple times within M/TEXT models for a M/OMS parameter for
all split targets with the command .OCL MSPLIT PARA ALL <NAME>=<VALUE>, then,
prior to version 6.5, the first value was always used.
However, for values for certain split targets set with the command .OCL MSPLIT PARA
<Target-Alias> <Name>=<Value> or .OCL MSPLIT PARA OPENED <Name>=<Value>, the
last value was always used.
Starting with version 6.5 this is now true for commands for all split targets; that is,
even when the command .OCL MSPLIT PARA ALL <Name>=<Value> appears multiple
times for the same M/OMS parameter, it is now the last value that is used.
If the value is set to false this will no longer be the case.
Serie M/ Configuration Files 6.26 66

M/OMS INI Entries
3.3.7 M/OMS JoblistReader
For the M/OMS Client you can optionally set the following entries in the [M/OMS] section:
Function Entry Explanation/Values
Configuration CommitInterval= Number of the consignments to be read before the update jobs are sent to the
JobListReader M/OMS server and thus encoded in the database.
Default: 'for the last consignment'
MomsParaNameKernTimestamp= M/OMS parameter
Name of an M/OMS parameter in which the Kern timestamp should be saved.
MomsParaNameKernResultCode= M/OMS parameter
Name of an M/OMS parameter in which the Kern result code should be saved.
MomsParaNameJobId= M/OMS parameter
Name of a M/OMS parameter in which the job-Id is saved.
ReportFileHeaderLineInterval= Number of lines in the report file before a new header line for the column name is
added.
Default: '100'
StatusReprintDocsImmediately= Value for the KW_STATUS M/OMS parameter for split documents that have to be
reprinted immediately.
Default: '1' (WAIT_FOR_STACK_PROCESSING'
StatusReprintDocsLater= Value for the KW_STATUS M/OMS parameter for split documents that have to be
processed again in the next run of the original stack.
Default: '1' (WAIT_FOR_STACK_PROCESSING'
StatusKernSuccess= Value for the KW_STATUS M/OMS parameter for split documents that have been
processed successfully.
Default: '6' (PRINTED)
Serie M/ Configuration Files 6.26 67

M/OMS INI Entries
3.4 Single Sign-On (SSO)
Detailed information on single sign-on and integration with the Serie M/ products can be found in the "Single Sign On with the Serie M/"
manual.
SSO can be used for the Cockpit and for the M/OMS API, and thus for all your clients, such as the Integration Adapter, momscmd, and customer-
specific applications.
The login provider is set in the client.ini and server.ini in the M/OMS section with the LoginProvider parameter, which specifies the name of the
implementing Java class. If this parameter is not present, the parameter of the same name from the [SerieM] section is used.
The above parameters specify the login providers to be used for all M/OMS modules. If you only want certain modules to use SSO, you can also
activate the login providers separately for the following modules. This requires setting the LoginProvider parameter in the corresponding section:
Module Section
Cockpit [M/OMS|Cockpit]
M/OMS-API, Integration Adapter, momscmd [M/OMS|MomsApiService]
• If momscmd is to be used with SSO, the parameter MomsCmdUseSSO=true must be set in the [M/OMS] section of the client.ini file.
• For the integration adapter, the requireAuthentication parameter in the [M/OMS|IntegrationAdapter] section must be set to the default
value false or, if currently true, removed.
Serie M/ Configuration Files 6.26 68

M/OMS INI Entries
3.5 Disable login providers for M/OMS modules
A separate login provider can be configured for each M/OMS module. If you do not want to use a login provider for a specific module, you can enter
the value none. If none is set, the login provider is explicitly disabled for that module. In this case, no login provider is inherited from a parent module.
Beispiel:
Cockpit: loginprovider=none
M/OMS: loginprovider=abc
Serie M/: loginprovider=xyz
In this example, the Cockpit does not use a login provider, even though the login provider ­“abc” is configured
in the parent M/OMS module.
Previously, if none was not explicitly specified, the login provider of the parent module could be used
if no separate login provider had been defined for the respective module. Specifying none prevents this inheritance.
Serie M/ Configuration Files 6.26 69

M/OMS DO INI Entries
4. M/OMS DO INI Entries
4.1 M/OMS DO
This chapter lists the INI entries for M/OMS DO.
4.1.1 Section [M/OMS.DO|SERVER]
Function Entry Explanation / Value
Decimal separator DecSeparator= . (Period) | , (Comma)
The default value depends on the language in use. For German, a , (comma) is used.
Generating 'empty' split EmptyDocsForNonFittingEnc= true| false
documents
Determines whether 'empty' split documents, that do not fit in the original
shipment, should be generated for required enclosures.
This parameter is only valid for the WeightCalc module.
Allows the user to EnclosureControlMode= 0|1|2
determine the manner in
which enclosures are set. Determines how the enclosures are set:
• 0= via the enclosure column (ENC_1 to ENC_n) in the MOMS_SPLIT_DOC table
• 1= via the column MDO_ENC_CTRL in the MOMS_SPLIT_DOC table
• 2= via the column MDO_ENC_CTRL in the MOMS_SPLIT_DOC table without using
enclosure set/enclosure column.
Serie M/ Configuration Files 6.26 70

M/OMS DO INI Entries
| Function               | Entry         | Explanation / Value |
| ---------------------- | ------------- | ------------------- |
| Deletion of MDO Job(s) | JobDeleteAge= | Natural numbers     |
with all accompanying
| entries and resources |     | Default: 365 |
| --------------------- | --- | ------------ |
Minimum age (in days) of a job before it can be deleted
| Path to the M/OMS DO | MdoConfigurationURL= | Full path name |
| -------------------- | -------------------- | -------------- |
XML configuration file
e.g.\\Configuration\moms.mdo.conf.xml
Enables to read the M/OMS DO configuration from the hard disk.
| Path to the providers' | ProvidersConfigurationURL= | Full path name |
| ---------------------- | -------------------------- | -------------- |
configuration file
e.g.\\Configuration\moms.mdo.providers.conf.xml
Enables to read the Providers configuration from the hard disk.
| M/OMS DO Cockpit:        | RestAPITokenExpirationMinutes= | <minutes>            |
| ------------------------ | ------------------------------ | -------------------- |
| Configuration option for |                                | Default: 720 minutes |
the validity period for
the token used by the If the token has expired because there have been no requests in the meantime, the
login dialog appears again. If no other value has been specified using this entry, the
RestAPI.
default is every 12 hours.
4.1.2 Section [M/OMS.DO|MOMS]
| Function              | Entry        | Explanation / Value |
| --------------------- | ------------ | ------------------- |
| Document status after | DocStatusOk= | Natural numbers     |
M/OMS DO processing
Default: 4 (STACK_PROCESSING_SUCCESSFUL)
Predefined split document status
| If an enclosure is set that | CheckAllEnclosureFields= | CheckAllEnclosureFields=NO |
| --------------------------- | ------------------------ | -------------------------- |
is not defined in the set
The non-matching enclosures are redefined from 1 (=set) to 0 (=not set).
enclosure set, there are
two processing methods.
Serie M/ Configuration Files 6.26 71

M/OMS DO INI Entries
| Function | Entry | Explanation / Value |
| -------- | ----- | ------------------- |
CheckAllEnclosureFields=YES
The processing procedure fails.
4.1.3 Section [M/OMS.DO|MText]
| Function               | Entry | Explanation / Value |
| ---------------------- | ----- | ------------------- |
| Creation of accounting | User= | Alphanumeric string |
documents
M/TEXT User
|     | Password= | Expanded alphanumeric string |
| --- | --------- | ---------------------------- |
(Letters, numbers, special characters)
This entry contains the encrypted M/TEXT password. Encryption is carried out by
the program pwcrypt.
pwcrypt.cmd -E <passwort>
Further information about the encryption tool pwcrypt can be found in
the manual "Serie M/ Tools"
4.1.4 Section [M/OMS.DO]
| Function             | Entry               | Explanation / Value |
| -------------------- | ------------------- | ------------------- |
| Output directory for | jobsRootFolderName= | Full path name      |
results
This value is not required in a normal scenario, as it is controlled via
the XML configuration. If the value is to be determined based on the
Serie M/ Configuration Files 6.26 72

M/OMS DO INI Entries
Function Entry Explanation / Value
environment, but the environment does not have a properties file, the
entry jobsRootFolderName must be set in the Ini file.
Memory location for resourceDestination= Possible values:
created resources
• Database
• Filesystem (saved under /JobsDir)
• Twice
This value is not required in a normal scenario, as it is controlled via
the XML configuration. If the value is to be determined based on the
environment, but the environment does not have a properties file, the
entry resourceDestination must be set in the Ini file.
4.1.5 Section [M/OMS.DO|AmServer|Cert]
The following entries are considered deprecated and will not be included in a future release.
A new password is required for the B2B communication with the new AM-Webservice. The following entries can be used to configure the user and
password:
Username name of the user
Password With pwcrypt encrypted password362892D26AB8BA2B489126FA8BC9895F942DB013A3B1656C
4.1.6 Section [M/OMS.DO|AmServer|Prod]
The following entries are considered deprecated and will not be included in a future release.
Serie M/ Configuration Files 6.26 73

M/OMS DO INI Entries
A new password is required for the B2B communication with the new AM-Webservice. The following entries can be used to configure the user and
password:
Username name of the user
Password With pwcrypt encrypted password362892D26AB8BA2B489126FA8BC9895F942DB013A3B1656C
The distinction between Prod or Cert is defined with the entry B2BTESTCASE within the M/OMS DO configuration.
4.1.7 Section [M/OMS.DO|Client|Communication|EJB]
The entries described below are exclusively available in the “Application Server” variant.
Function Entry Values / Explanation
Define access to the MdoApiJndiName= MdoAPI JNDI name
M/OMS DO Server
java:global/seriem-6.26.0/
mdoEngine/MdoApiSB!
de.kwsoft.moms.mdo.api.server.MdoApi
MdoEjbJndiName= MdoEjb JNDI name
java:global/seriem-6.26.0/
mdoEngine/MdoEjbBean!
de.kwsoft.moms.mdo.ejb.MdoEjb
4.1.8 Section [M/OMS.DO|Client|moms]
This client handles cross-server communication between Quarkus applications via a JAX-RS-based REST interface. The entries described below are
used to configure this communication.
Serie M/ Configuration Files 6.26 74

M/OMS DO INI Entries
| Function               | Entry                       | Explanation / Value                                     |
| ---------------------- | --------------------------- | ------------------------------------------------------- |
| Configuration settings | mdo.MdoServiceUserPassword= | User password (encrypted)                               |
|                        | mdo.api.http-base-url=      | Base path for mdoServiceAPI, e.g. http://localhost:8080 |
|                        | mdo.MdoServiceUserID=       | Username                                                |
4.1.9 Section [M/OMS.DO|SERVER|Database]
| Function           | Entry       | Explanation / Value |
| ------------------ | ----------- | ------------------- |
| Access to M/OMS DO | DataSource= | Alphanumeric string |
tables
Specification of the section with the M/OMS DO table's database configuration, e.g.
DataSource|SerieM
| Deadlocks in database | txRetryAttempts= | Natural numbers |
| --------------------- | ---------------- | --------------- |
operations
Default: 100
Number of attempts to re-execute a transaction
|     | txRetrySleepMs= | Natural numbers |
| --- | --------------- | --------------- |
Default: 50
Time in milliseconds between attempts to re-execute a transaction
|     | txRetryExceptionClassNames= | Alphanumeric string |
| --- | --------------------------- | ------------------- |
Names of Java classes used to determine that an error has occurred (e.g. through
deadlock) if the error requires that a transaction be executed once again.
|     | txRetryExceptionMessage Contents= | Alphanumeric string |
| --- | --------------------------------- | ------------------- |
deadlock
Parts of error messages that display that an error has occurred (e.g. through
deadlock) if the error requires that a transaction be executed once again.
Serie M/ Configuration Files 6.26 75

M/OMS DO INI Entries
4.1.10 Section [M/OMS.DO|MOMS|Database]
| Function | Entry       | Explanation / Value |
| -------- | ----------- | ------------------- |
| Database | DataSource= | Alphanumeric string |
Specification of the section with the M/OMS table's database configuration, e.g.
DataSource|SerieM
| Maximum number of | DBUpdateChunkSize= | Natural numbers |
| ----------------- | ------------------ | --------------- |
queries
Default: 500
Sets the maximum number of queries that can be sent to the database in a bundle.
Deadlocks in database txRetryAttempts= See section [M/OMS.DO|Server|Database]
operations
txRetrySleepMs=
txRetryExceptionClassNames=
txRetryExceptionMessageContents=
4.1.11 Section [M/OMS.DO|MUser|Database]
| Function               | Entry       | Explanation / Value |
| ---------------------- | ----------- | ------------------- |
| Access to MUser tables | DataSource= | Alphanumeric string |
Specification of the section with the M/USER table's database configuration, e.g.
DataSource|MUser
Serie M/ Configuration Files 6.26 76

M/OMS DO INI Entries
4.1.12 Section [DataSource|SerieM]
| Function                | Entry     | Explanation / Value               |
| ----------------------- | --------- | --------------------------------- |
| Database type           | Database= | DB2 | Oracle | MSSQL | PostgreSQL |
| Specification of schema | DBSchema= | Schema in use (optional)          |
in use
| JNDI Name for lookup | ContainerDSName= | Example of DB2: |
| -------------------- | ---------------- | --------------- |
in the datasource
| (configured on the |     | java:SerieMDS |
| ------------------ | --- | ------------- |
application server)
4.1.13 Section [DataSource|MUser]
| Function      | Entry     | Explanation / Value |
| ------------- | --------- | ------------------- |
| Database type | Database= | Possible values:    |
DB2 | Oracle | MSSQL | PostgreSQL
| Specification of the | DBSchema= | Schema in use (optional) |
| -------------------- | --------- | ------------------------ |
schema in use
| JNDI Name for lookup | ContainerDSName= | Example of DB2: |
| -------------------- | ---------------- | --------------- |
in the datasource
| (configured on the |     | java:MuserDS |
| ------------------ | --- | ------------ |
application server)
4.1.14 Section [DataSource|MDO
| Function      | Entry     | Explanation / Value |
| ------------- | --------- | ------------------- |
| Database type | Database= | Possible values:    |
Serie M/ Configuration Files 6.26 77

M/OMS DO INI Entries
| Function | Entry | Explanation / Value |
| -------- | ----- | ------------------- |
DB2 | Oracle | MSSQL | PostgreSQL
| Specification of schema | DBSchema= | Schema in use (optional) |
| ----------------------- | --------- | ------------------------ |
in use
| JNDI Name for lookup | ContainerDSName= | Example of DB2: |
| -------------------- | ---------------- | --------------- |
in the datasource
| (configured on the |     | java:MomsDS |
| ------------------ | --- | ----------- |
application server)
Serie M/ Configuration Files 6.26 78

M/OMS INPUT X INI Entries
5. M/OMS INPUT X INI Entries
5.1 InputX
The client.ini file contains configurable parameters that can be used to control the client's behavior and adapt it to different environments; the entries
related to INPUT X are explained in more detail below.
5.1.1 Section [InputX]
Function Entry Explanation / Value
cleanup= This setting determines whether and how temporary files are cleaned up.
Possible values:
• ALWAYS
• ALWAYS_AFTER_SUCCESS and
• NEVER
workdirectory= The system's temporary directory serves as the “fallback directory.”
NOTE: The path must end with a trailing slash “/” to specify a directory.
shared_resource_directory= The /resources folder in the system's temporary directory serves as the fallback
directory.
NOTE: The path must end with a trailing slash “/” to specify a directory.
Serie M/ Configuration Files 6.26 79

M/OMS INPUT X INI Entries
5.1.2 Section [InputX|Datasource]
| Function | Entry     | Explanation / Value                |
| -------- | --------- | ---------------------------------- |
|          | db-kind=  | Database type (e.g., PostgreSQL)   |
|          | username= | User name                          |
|          | password= | Password encrypted with pwcrypt    |
|          | schema=   | Schema used                        |
|          | jdbc_url= | Address of the database to be used |
Example:
jdbc:postgresql://localhost:5432/seriem
5.1.3 Section [M/OMS]
| Function | Entry | Explanation / Value |
| -------- | ----- | ------------------- |
Communication between ReceiverServiceRestConnectionUrl= Specify a comma-separated list of individual URLs.
the external M/OMS
client and the receiver
service
5.1.4 Section [M/OMS|ReceiverRest]
| Function | Entry | Explanation / Value |
| -------- | ----- | ------------------- |
ClientRequestFilter= A comma-separated list of class names for classes that implement
javax.ws.rs.client.ClientRequestFilter.
|     | technicaluser.loginId=  | M/USER user login ID |
| --- | ----------------------- | -------------------- |
|     | technicaluser.password= | User's password      |
Serie M/ Configuration Files 6.26 80

M/OMS INPUT X INI Entries
5.1.5 Section [M/OMS|DataStorage]
Function Entry Explanation / Value
Amazon S3 s3.enabled= For detailed information, please refer to the [M/OMS|DataStorage] section.
s3.endpoint=
s3.region=
s3.accessKey=
s3.secretKey=
s3.pathStyleAccessEnabled=
s3.proxy.endpoint=
s3.proxy.username=
s3.proxy.password=
s3.proxy.nonProxyHosts=
Google Cloud Storage gcloud.enabled= For detailed information, please refer to the [M/OMS|DataStorage] section.
gcloud.endpoint=
gcloud.projectId=
gcloud.jsonKeyPath=
Microsoft Azure Blob azure.enabled= For detailed information, please refer to the [M/OMS|DataStorage] section.
Storage
azure.endpoint=
azure.accountName=
azure.accountKey=
Serie M/ Configuration Files 6.26 81

Serie M/ Logging Configuration
6. Serie M/ Logging Configuration
The Serie M/ makes internal use of the Apache Log4j library for logging.
The system also supports the use of the logstash-gelf appender to connect to the Graylog Log Management System.
Depending on their configuration, events are written to various loggers. These loggers are either assigned to standard appenders from the Log4j
®
library, or to special kwsoft classes.
The assembly process automatically creates a standard configuration for the logger for each assembled module. This configuration can be adjusted as
necessary.
If you want to fundamentally change logging behavior, it is best to do so via the profile.properties file, which allows you to transcribe the desired value
using a property (ini.xxx on the server, client-ini.xxx on the client).
For example, use the following property if you want to add another log level:
ini.Logging|Logger|MOMS.level=DEBUG
You can find more information on adjusting the profile.properties file in the manual 'Installation Guide', Chapter "Serie M/ System Modules".
In addition, the manual "Serie M/ Logging" provides an overview of the usable appenders, filters, layouts and legacy appenders.
If you wish to change the logging behavior in the short term, for example in order to get more information on an error, you can adjust the Ini file
accordingly (see Section 6.1, “Logging Settings”).
Serie M/ Configuration Files 6.26 82

Serie M/ Logging Configuration
6.1 Logging Settings
Depending on the configuration, the modules write to specific loggers. The name of the logger can be used to determine which module it is used for
(e.g. MOMSAPI). Each logger can assigned one or more Appender , which controls log entry outputs.
[Logging|Logger|MOMSAPI]
level=INFO
Appender=fileMoms
[Logging|Appender|fileMoms]
class= de.kwsoft.logging.appender.ConcurrentRollingFileAppender
6.1.1 Log-Level Configuration
The log level determines the amount of detail provided in the log information as output by the logger in question. The system assigns a log level to
every log entry. If a log level is configured for a specific logger, then the logger will output all log entries for that level and all higher levels.
Following Log-Level are available:
FATAL ERROR WARN INFO DEBUG TRACE ALL OFF
Serie M/ Configuration Files 6.26 83

Serie M/ Logging Configuration
6.1.2 Output file Configuration
A log entry's output and layout is controlled using an appender. An example:
[Logging|Appender|fileMomsApi]
class=de.kwsoft.logging.appender.ConcurrentRollingFileAppender
[Logging|Appender|fileMomsApi|options]
Append=true
Layout=fileLayout
MaxFileSize=100MB
MaxBackupIndex=10
File=${CSHome}/server/log/momsapi.log
®
• You can use the section [LOGGING|APPENDER|<appender-name>] to specify the type of appender to be used. In this example, a kwsoft
specific appender is in use. However, you can also use standard Log4j appenders.
• You can use the section [LOGGING|APPENDER|<appender-name>|options] to define relevant options for this type of appender.
The options depend on the type of appender in use.
6.1.3 Sending E-Mails When Errors Occur
When an error occurs, you can still send an e-mail via the SMTPAppender.
Specify the de.kwsoft.logging.appender.SMTPAppender Java class in the class parameter of a logger.
An e-mail will only be sent if the level of the log output is greater than or equal to ERROR.
When several errors occur, you can prevent numerous e-mails from being sent within a short time. Specify the
de.kwsoft.logging.appender.smtp.TimeEvaluator or de.kwsoft.logging.appender.smtp.TimeEqualEvaluator classes via the EvaluatorClass parameter in the
options section of the SMTPAppender.
Serie M/ Configuration Files 6.26 84

Serie M/ Logging Configuration
If the first class is set, only one e-mail per minute will be sent. If the second class is set, e-mails will only be sent if the log output is different from a log
output that has been sent within the last minute.
You can use a Java property to configure both the period and the degree of agreement of the log outputs.
TimeEvaluator
de.kwsoft.logging.appender.smtp.timeevaluator.minage Time in seconds, within which a maximum one e-mail
will be sent.
de.kwsoft.logging.appender.smtp.TimeEqualEvaluator
de.kwsoft.logging.appender.smtp.timeequalevaluator.minage Time in seconds, within which a maximum one e-mail
will be sent for a log output, which does not differ in
the degree of agreement to that of a log output that
has already been sent in an e-mail.
de.kwsoft.logging.appender.smtp.timeequalevaluator.minlikeness Degree of likeness that has to be exceeded so that two
log outputs are considered identical and no e-mail is
sent for the second output.
Default: 0.8.
The degree of likeness is ascertained by comparing the log outputs with the Levenshtein algorithm.
The degree of likeness of the output ABCD and ABCE is 0.75.
This mechanism is used to avoid separate e-mails being sent out for similar log outputs.
For example: an error message could occur in a M/OMS stack per document. The only difference in this error message is the document number. It is
therefore not desirable to send another e-mail.
The following example illustrates how you can configure the Ini-file so that e-mails are sent when errors occur in the M/OMS receiver.
[Logging|Logger|MOMS|SERVER|RECEIVER]
level=INFO
Appender=fileServerReceiver,email
[Logging|Appender|email]
class=de.kwsoft.logging.appender.SMTPAppender
Serie M/ Configuration Files 6.26 85

Serie M/ Logging Configuration
[Logging|Appender|email|options]
EvaluatorClass=de.kwsoft.logging.appender.smtp.TimeEqualEvaluator
Layout=kwLayout
SMTPHost=mailer.hq.kwsoft.de
From=admin@kwsoft.de
To=admin@kwsoft.de
Subject:Fehler im M/OMS-Receiver
6.1.4 Ini Entries for logging, in detail
Not all options are available for all appenders.
Entry Value / Explanation
Section [LOGGING]
Level= Values: FATAL|ERROR|WARN|INFO|DEBUG|TRACE|ALL
Appender= Name of the appender which should be allocated to the logger. You can also specify several appender.
Section [LOGGING|APPENDER|Appender Name]
class= Specification of the appender in use
de.kwsoft.logging.appender.ConcurrentRollingFileAppender
Section [LOGGING|APPENDER|Appender Name|options]
Append= true |false
Defines whether the logging information is to be attached to the end of the same file or not.
File= Specifies the file name to which the logging information is written. (only for File based on Appender)
The following applies to the wb appender: By default, the value File=.\log\workbench.log
is set. If you change this value, you must also update the path where JFR logs are stored in
the workbench.ini file accordingly (see manual 'M/Workbench for M/TEXT - Administration and
Configuration')
Layout= Layout is used to determine how individual lines are to be formatted.
Serie M/ Configuration Files 6.26 86

Serie M/ Logging Configuration
Entry Value / Explanation
Layout=fileLayout
MaxFileSize= Maximum file size (only for Rolling-Appender, which exceeds this size)
Default: 100 MB
MaxBackupIndex= Number of backup files (only for Rolling-Appender, which exceeds this size)
Default: 10
6.2 Serie M/ INI Entries for the Event-Logging
The Serie M/ offers an event logging function that can be activated for the respective products via subsequent entries.
The Logging records the actions of the user (e.g. create documents in the web interface, start stacks,, delete M/OMS DO jobs, etc.) and logs them in a
log file.
For detailed information on event logging, please refer to the chapter "Event Logging" in the manual "Installation Guide".
Please also note the data protection relevance of these functions.
6.2.1 M/TEXT Server
Function Entry Values/Explanation
Section [MTextServer|DocumentEventLogging]
Monitoring of Document operations LogEvents= OPEN;CLOSE;SAVE;DELETE;EXPORT;PRINT;METADATA
This entry is used to configure the standard implementation for monitoring
document operations (DocumentEventLoggingService).
Serie M/ Configuration Files 6.26 87

Serie M/ Logging Configuration
Function Entry Values/Explanation
All events listed under LogEvents= are logged. If no LogEvents are specified,
nothing is logged.
The events each reflect all changes that were made in a server task. The metadata
event therefore contains all metadata changes in the current task. For example, if
10 fields have been changed, one event is reported for all fields.
LogUserId= false |true
This parameter determines whether or not "User ID logging" is active when
recording events.
If the value does not exist or has the value false, the user ID "anonymous" is used.
Section [MTextServer|ActivationEventLogging]
Monitoring of "Activation LogEvents= OPEN;CLOSE;SAVE;DELETE;EXPORT;PRINT;METADATA
Operations"
This entry is used to configure the standard implementation for monitoring
document operations (DocumentEventLoggingService).
All events listed under LogEvents= are logged. If no LogEvents are specified, nothing
is logged.
The events each reflect all changes that were made in a server task. The metadata
event therefore contains all metadata changes in the current task. For example, if
10 fields have been changed, one event is reported for all fields.
LogUserId= false |true
This parameter determines whether or not "User ID logging" is active when
recording events.
If the value does not exist or has the value false, the user ID "anonymous" is used.
Serie M/ Configuration Files 6.26 88

Serie M/ Logging Configuration
6.2.2 M/OMS Cockpit
Function Entry Explantion/Values
Section [MOMS|MomsCockpitEventLoggingService]
Monitoring of User LogEvents= This entry is used to define events to be logged while working with the M/OMS
Actions within the Cockpit.
M/OMS Cockpit
The events to be logged must be written on one line, comma separated.
For example the following events can be logged:
• DELETE_DOCUMENTS
• START_STACK
You finde a list of the complete events in the Javadoc in the directory
\target\bin\API\momsEventAPI\javadoc (Enum EventId) or on
kwconnect.
LogUserId= false |true
This parameter determines whether or not "User ID logging" is active when
recording events.
If the value does not exist or has the value false, the user ID "anonymous" is used.
6.2.3 M/OMS DO
Function Entry Explanation/Values
Section [MOMS.DO|MdoCockpitEventLoggingService]
Monitoring of User LogEvents= This entry is used to define events to be logged while working with the M/OMS DO
Actions within the Cockpit.
M/OMS DO Cockpit
The events to be logged must be written on one line, comma separated.
For example, the following events can be logged:
Serie M/ Configuration Files 6.26 89

Serie M/ Logging Configuration
Function Entry Explanation/Values
Section [MOMS.DO|MdoCockpitEventLoggingService]
• DELETE_MDO_JOBS
• GET_ACCOUNTING_VIEW_DATA_SETS
• GET_MDO_TARIFF_TREE
You find a list of the complete events in the Javadoc in the directory
\target\bin\API\mdoEventAPI\javadoc (Enum EventId) or on
kwconnect.
LogUserId= false |true
This parameter determines whether or not "User ID logging" is active when
recording events.
If the value does not exist or has the value false, the user ID "anonymous" is used.
Serie M/ Configuration Files 6.26 90