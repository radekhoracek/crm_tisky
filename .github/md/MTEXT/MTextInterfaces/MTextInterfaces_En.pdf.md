Serie M/ 6.26
Programmer's Manual
M/TEXT Interfaces
This manual was released at 01.04.2026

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
1. Overview Serie M/ technical API documentation .................................................................... 1
1.1. The M/TEXT Java API Documentation .......................................................................... 1
1.2. The M/TEXT JavaScript API Documentations ................................................................ 2
2. COMMON.............................................................................................................................. 3
2.1. The M/TEXT Integration Adapter ................................................................................. 3
2.1.1. The Functions of the integration adapter ......................................................... 3
2.1.2. Generating a URL aith the integration adapter ................................................. 4
2.1.3. About the Configuration ................................................................................... 5
2.2. The M/TEXT Java API ................................................................................................... 9
2.2.1. Introduction to M/TEXT .................................................................................... 9
2.2.2. The Java API ................................................................................................... 13
2.2.3. Providing a document with data.................................................................... 17
2.2.4. Examples of Use ............................................................................................ 18
2.2.5. M/TEXT Exceptions ......................................................................................... 64
2.2.6. M/TEXT Editor: Callback Mechanisms ............................................................. 68
2.2.7. M/TEXT Offline Client: Callback Mechanisms .................................................. 70
2.3. Printer Specific Metadata in Output Media ............................................................... 71
2.3.1. M/TEXT Destinations ...................................................................................... 71
2.3.2. Using a PrinterInfoProvider ............................................................................ 73
2.3.3. Typical Use Cases ........................................................................................... 74
2.3.4. Individual implementation for the PrinterInfoProvider Interface ..................... 75
2.4. SAP Integration......................................................................................................... 76
2.4.1. Webservice call with data XML ....................................................................... 76
2.5. JAAS based Single Sign-On ........................................................................................ 78
2.5.1. Summary........................................................................................................ 78
2.5.2. Interfaces ....................................................................................................... 79
2.5.3. Configuration................................................................................................. 80
2.5.4. Secure Java EE Components with a Security Role ............................................ 83
2.6. The M/TEXT Daemon Client ...................................................................................... 83
2.6.1. General Information about the Daemon Client ............................................... 83
2.6.2. Local Calls Using Command Line Parameters ................................................. 84
2.6.3. Waking the Daemon Client with help from the Integration Adapter ................ 84
2.6.4. Adressing via Client ID ................................................................................... 84
2.6.5. Loading Projects during Program Start ........................................................... 85
2.6.6. Sending a JMS Message ................................................................................. 85
2.6.7. Defining Arguments ....................................................................................... 87
2.6.8. Automatic Shut Down and Restart ................................................................. 87
2.6.9. Server Info ..................................................................................................... 88
3. M/TEXT CLASSIC ................................................................................................................... 89
3.1. The M/TEXT Editor Attachment API ........................................................................... 89
3.1.1. Overview ........................................................................................................ 89
3.1.2. Inserting Attachments .................................................................................... 89
3.1.3. Editing Attachments ....................................................................................... 90
3.1.4. Validating Attachments ................................................................................... 90
3.2. The M/TEXT Offline Client ......................................................................................... 90
3.2.1. Functioning of M/TEXT Offline Clients ............................................................ 90
3.2.2. Connection buildup ........................................................................................ 91
3.2.3. Synchronization of data ................................................................................. 92
3.2.4. Offline Resource Synchronization ................................................................... 96
3.2.5. Cleaning up the database of the offline client .............................................. 100
3.3. Calling up Java Classes from M/TEXT ....................................................................... 101
3.3.1. Integration of customer specific Java code into the template selection
dialog ..................................................................................................................... 101
3.3.2. Calling Java Classes from a Model ................................................................ 102
3.3.3. Calling Java Classes form an M/TEXT Procedure ............................................ 111
M/TEXT Interfaces 6.26 iii

Table of Contents
3.3.4. Implementing Your Own KEY Handler .......................................................... 112
4. M/TEXT TONIC ................................................................................................................... 114
4.1. JavaScript API for embedding in the M/TEXT TONIC Editor ....................................... 114
4.2. Data Provisioning .................................................................................................... 115
4.3. Attachment Provisioning ......................................................................................... 115
4.4. Custom Action Execution Service ............................................................................ 115
M/TEXT Interfaces 6.26 iv

1. Overview Serie M/ technical API
documentation
®
This chapter gives you an overview of the type of API documentation kwsoft delivers and where
specifically it can be found.
After successful assembly, you will find the following distribution structure in the \target\bin
\API directory. You can also find the API documentation on kwconnect.
The screenshot shows an excerpt of API documentation as an example. The content
of this directory may vary depending on the version, as the products are continuously
improved and modified.
1.1 The M/TEXT Java API Documentation
The Java API documentation for M/TEXT can be found in the directory mtext-api\javadoc.
M/TEXT Interfaces 6.26 1

Overview Serie M/ technical API documentation
1.2 The M/TEXT JavaScript API
Documentations
In the \target\bin\API\mtextJsDoc directory you can find the documentation for the JavaScript
objects available in M/TEXT TONIC templates as well as the JavaScript API for integrating the
M/TEXT TONIC editor into an HTML/JavaScript application.
Some notes about the "mtext-JavaScript documentation" can be found in the chapter
"Computed Value of a Node" in the manual "M/TEXT TONIC - Text administration".
For further notes on the "toniceditor JavaScript documentation", please refer to
Section 4.1, “JavaScript API for embedding in the M/TEXT TONIC Editor”,
M/TEXT Interfaces 6.26 2

2. COMMON
2.1 The M/TEXT Integration Adapter
M/TEXT has several system interfaces. One of them is the Integration Adapter. It is a capsule
based on the M/TEXT Java API and happens to be simpler compared to this API and provides
ways to control M/TEXT Daemon Client and M/TEXT TONIC.
The integration adapter is available in the form of a Java API , a synchronous SOAP Web service
and a REST Web service. With reference to the applicable general conditions for the integration
into the systems of the third parties, the integration adapter represents the preferred version.
The SOAP variant of the Webservice is marked as Deprecated since version 6.11, because
the JAX-WS support in Java SE 9 is marked as "deprecated for removal". For this reason, we
recommend using the REST Webservice of the integration adapter instead.
Overview: M/TEXT Integration Adapter
2.1.1 The Functions of the integration adapter
You can read a description of individual functions and their parameters for the M/TEXT
Integration Adapter in the documentation in the assembled directory \mtextIntegrationAdapterAPI
and \mtextIntegrationAdapterRest.
The functions associated with user activity (editDocument, showDocumentPreview, etc.), do not
directly open the Editor. Instead, they deliver a URL. Depending on the configuration, this URL is
used to control the M/TEXT Daemon Clients or to call the M/TEXT TONIC.
When using the M/TEXT Daemon Client, the URL is transferred using a command line argument
from the specialty application on the Client PC (where the Daemon Client runs) to the Daemon
M/TEXT Interfaces 6.26 3

COMMON
Client. Alternatively, the Daemon Client can be addressed directly by the integration adapter
using JMS or SSE.
The following tables display the Daemon Client functions that serve to control the Daemon Client
or Web Application.
Functions of the M/TEXT Integration Adapter to control Web Application
and Daemon Client
| Function              | Web Application | Daemon Client | JMS/SSE |
| --------------------- | --------------- | ------------- | ------- |
| editDocument          | x               | x             | x       |
| explainDocument       |                 | x             | x       |
| printDocument         | x               | x             | x       |
| showDocumentList      |                 | x             | x       |
| showDocumentPreview   | x               | x             | x       |
| showTemplateSelection |                 | x             | x       |
• The Java API's mtextintegrationAdapterAPI JavaDoc description can also be used as a
technical description for the SOAP WebService.
• If desired, the integration adapter can use the Offline Client. This is done using the INI
entry useOfflineClient (see the separate reference "Serie M/ Configuration Files").
2.1.2 Generating a URL aith the integration adapter
Activation of the M/TEXT Web Application or M/TEXT Daemon client - remote or local - is carried
out via URL. This URL is generated using special Integration Adapter functions (or Integration
Adapter Webservices).
To instruct the integration adapter to generate a URL for the Daemon Client, fill the parameter
clientType in the conf-object with the value DaemonClient at function call.
M/TEXT Interfaces 6.26 4

COMMON
Example: Generate a URL for the Daemon Client using the
integration adapter
import java.net.URL;
import java.util.Properties;
import de.kwsoft.mtext.adapters.IntegrationAdapter;
import de.kwsoft.mtext.adapters.IntegrationAdapterException;
public class IntegrationAdapterTest
{
public static void main(String[] args) throws IntegrationAdapterException
{
final IntegrationAdapter adapter = new IntegrationAdapter("user",
"password");
final Properties conf = new Properties();
conf.put("clientType", "DaemonClient");
conf.put("sendToDaemonClientId", "3084");
conf.put("mtextLoginId", "user");
conf.put("mtextPassword", "password");
final URL url = adapter.editDocument("\\path\\to\\document", null,
conf);
System.out.println(url);
}
}
For security reasons, the configuration parameter mtext.verifyUser configuration
parameter can be set to true. If this option is selected, the DaemonClient verifies the
login information contained in the URI. Verifies in this instance means that a login dialog
is displayed with the login ID (which cannot be changed) and that the user must enter
the password once (upon the first use of that login ID). This ensures that a document is
really only edited by the user it is intended for.
(In addition see the TechnicalUserVisibility entry in the reference "Serie M/ Configuration
Files").
2.1.3 About the Configuration
The M/TEXT Integration Adapter is configured via entries in the [IntegrationAdapter|...] section of
the Serie M/ configuration files.
You will find a list and a description of the entries in the "M/TEXT Integration Adapter"
chapter of the reference "Serie M/ Configuration Files".
The Integration Adapter uses the M/TEXT connection pool implemented in
mtextConnectionPool-6.x.0.jar. Thus, the M/TEXT connection pool, maintained by
the Integration Adapter, can be configured at runtime using the appropriate mbean
(Apache commons pool version 2.2).
The internal connection pool code was removed.
2.1.3.1 Notes concerning the entries in the INI files
This chapter explains some INI entries.
M/TEXT Interfaces 6.26 5

COMMON
2.1.3.1.1 Entry for the Technical User
Use the technicalUserVisibility= entry in the [IntegrationAdapter] section to avoid the
generation of user and password in the URL. With the value server being set and no login
information being passed in the function call the configured technical user will be used.
This new default behaviour is a compatibility violation. If the old behaviour is needed the ini
entry must be set to client.
2.1.3.1.2 Entries for the Web Application Configuration
In the course of enhancing the performance of the Web application of the Integration Adapter,
the application now reads entries out of the server configuration file. These entries are set in the
[IntegrationAdapter|Web] section.
You will find a list and a description of the entries in the "M/TEXT Integration Adapter"
chapter of the reference "Serie M/ Configuration Files".
2.1.3.1.3 Logging of the document name
Functions that are called with document names as parameters now make these names available
to the logging framework under the context parameter mtext.document.name.
If you want the current document name to be included in the log file, you must adjust the layout
in the logging configuration, e.g., [%X\{mtext.document.name}]
For information on logging configuration, see: 'Serie M/ Logging'
2.1.3.2 Transferring Configuration Properties
The transfer of M/TEXT configuration properties from the Integration Adapter API to the called
M/TEXT methods is supported. For this transfer the name of the properties in the Integration
Adapter API is prefixed with mtext. and the name of the configuration object to be used..
mtext.openTextDocumentConfiguration.DocumentPassword
mtext.jobConfiguration.executionStrategy
For the first example
configurationFactory.newOpenTextDocumentConfiguration() is called, for the
second example configurationFactory.newJobConfiguration() is called.
The name/value pairs are transferred as strings in the WebService and thus an
appropriate type conversion is performed.
mtext.openTextDocumentConfiguration.transferContent
Configuration conf = configurationFactory.newOpenTextDocumentConfiguration()
if (value instanceof String)
{
value = Boolean.valueOf((String) value);
}
conf.put("transferContent", value);
M/TEXT Interfaces 6.26 6

COMMON
Some of the methods do not call M/TEXT directly (eg. showDocumentPreview). In these cases all
properties with the prefix mtext. are encoded into the URL.
Which properties are transferred for which function can be found in the Javadoc, e.g.
on kwconnect.
2.1.3.2.1 Connecting the HTML Editor
There is available an HTML based document editor, that can be called by external applications via
URL.
To embed the editor in the customer's application use the javascript library and insert it into the
used website. When calling the editor to display or to edit a document in transportable format
the site will use the script as follows:
<script type="text/javascript" language="javascript"
src="http://localhost:8080/MTextWebUI/javascript/webuieditor.js"/>
...
var we = new MTextWebUI(document.getElementById('webuieditor'));
we.url = ;
we.mtextWebUISaveCallback = function(documentId, transportableFormat)
{alert(documentId + ' mtextWebUISaveCallback - ' + transportableFormat)};
we.build();
The URL property is set to the URL that is returned by one of the Integration Adapter functions
editDocument, explainDocument or showPreview. transportableDocumentContent in this
case is empty.
<script type="text/javascript" language="javascript"
src="http://localhost:8080/MTextWebUI/javascript/webuieditor.js"/>
...
var we = new MTextWebUI(document.getElementById('webuieditor'));
we.url = ;
we.mtextWebUISaveCallback = function(documentId, transportableFormat)
{alert(documentId + ' mtextWebUISaveCallback - ' + transportableFormat)};
we.build();
2.1.3.3 Calling the DataBinding Functions
This chapter describes the DataBinding functions.
When Loglevel=TRACE is set, the data sent to the data sources are stored in files and the
names of these files are written to the log file.
2.1.3.3.1 Defining the Data Source Type
The data source name should be preceeded by a prefix xml:, json: or csv: to indicate the
data source type. If no type is given, the Integration Adapter expects an xml data source - thus it
remains compatible with earlier versions.
M/TEXT Interfaces 6.26 7

COMMON
2.1.3.3.2 Transfering Mapping Parameters
For the IntegrationAdapter functions createDocumentFromBinding,
exportTemporaryDocumentFromBinding and printTemporaryDocumentFromBinding the
mapping parameters are transfered to the document data binding.
In case of
mtext.documentDataBindingParameter.name=value
the configuration property is set as follows:
DocumentDataBinding.setParameter(name, value)
The mtext.documentDataBindingParameter.name.value configuration property which
is passed from the mapping to the databinding can also be used as a key by the M/Text-IA-
Extension of the M/OMS configuration.
For more information please consult the manual "Configuring and Administrating of M/
OMS".
2.1.3.3.3 Adding embedded objects
For all functions creating and refreshing documents via data bindings it is possible to add
embedded objects during the start process.
This applies to the following methods:
• createDocumentFromBinding
• updateDocumentData
• exportTemporaryDocumentFromBinding
• printTemporaryDocumentFromBinding
• printTemporaryDocumentFromBindingWithResult
These methods get a list of named datasources. If the datasource name does not
begin with "embeddedObject:" the data for the Document Data Binding will be used
(DocumentDataBinding.setDataSource()).
If the datasource name starts with embeddedObject: the data of the datasource
will be embedded in the document. The name of the datasource without preceeding
embeddedObject: will be used as name of the embedded object.
If the datasource name is "embeddedObjekct:images\logo.gif" the image will be
embedded in the document as "images\logo.gif".
When opening the document eg. with the M/TEXT Editor the embedded objects will be displayed,
if they are used in the document.
M/TEXT Interfaces 6.26 8

COMMON
2.2 The M/TEXT Java API
2.2.1 Introduction to M/TEXT
This chapter explains the structure and function of M/TEXT.
2.2.1.1 Internal Structure
M/TEXT is divided into documents, models and folders:
• Documents are self-contained texts which have been written by the user (or created
mechanically) and can be edited at any time, such as letters, bulletins, manuals, etc.
Documents can consist of text, models and in the case of M/TEXT Classic also of control
instructions. A text can include images and graphics.
• Models are more or less large text repositories which produce fixed or variable texts in
accordance with an internal logic. Models can contain a model dialog in which various entries
can be made by the user when editing the document. Typically, models are used for creating
the address on a standard form or the salutation in a letter. However, the contents page of a
manual, for example, can also be created through more complex models designs.
• Documents and models are collected in folders. To a certain extent, a folder represents
the criteria for the storage of documents which logically belong together. It is necessary to
distinguish between the RootFolder and the document folder.
The RootFolder exists only once. On setting up the system, it is automatically stored under the
name '\' and can be neither deleted nor renamed. The RootFolder contains only subfolders
but no models or documents.
There can be any number of folders. A folder is identified by the fact that it always has a root
folder and can contain any number of subordinate folders. Every folder has a simple name
under which it is stored (e.g. OFFER), In addition, every folder also has a fully-qualified name
which is made up of the path and its name. The path contains the names of all root folders, and
these are separated from each other by a backslash (e.g. "\Letter\Customer\Offer").
A folder has to be stored explicitly in M/TEXT before a document can be stored in this folder via
the Java API.
Models are stored in the M/TEXT GUI via projects. At the moment, the models can only be stored
at the first folder level there. A folder's models are available to all documents in the folder, the
subfolders and the referenced folders – as long as the user has the corresponding rights.
Access authorization to folders, models and documents are stored in M/USER. Please
refer to the M/USER description in the manual "M/Workbench for M/TEXT - Administration
and Configuration".
2.2.1.2 Data Storage
Folders, models and documents are saved by the server in an RDBMS.
If required, documents and models are mirrored in a persistent cache. However, document
contents are never mirrored on the client(s).
M/TEXT Interfaces 6.26 9

COMMON
During formatting, the most recent versions of the models and documents are always uploaded
onto the server.
2.2.1.3 The M/TEXT Server Functions
The M/TEXT server provides the following central functionalities:
• Authorization of the user through M/USER
• Saving of folders, models and documents
• Formatting of documents for print preview and printing
• Printing of documents (e.g. via M/OMS)
• Execution of jobs sent on to the server via M/TEXT Java API
• Activation of models
• Provision of model and image updates for the M/TEXT client caches
• Mirroring of models, documents and images in the persistent cache or in the relevant directory
2.2.1.3.1 Connecting M/TEXT Server to M/OMS
There are several M/TEXT server tasks initiated from the M/TEXT Editor or via the M/TEXT API that
are related to M/OMS: get OMS document state, cancel OMS document, local print of an OMS
document with change of its state.
The following options are available for the M/TEXT Server to M/OMS connection:
1. Usage of technical user
This option is triggered by the following ini option:
[MTextServer]
useMOMSTechnicalUser=true| false
The technical user itself is configured in M/OMS:
[M/OMS|MomsApi]
technicaluser.loginId=login id
technicaluser.password=password
The password has to be encrypted using the EncryptionTool. For more
information, refer to the manual "Serie M/ Tools".
2. Usage of M/USER user name and password
This option is used whenever the M/TEXT client has been connected via its own login dialog
or via the API method that takes user name and password as parameter. It is used i.e. if no
SSO method has been configured on the M/TEXT client.
3. Usage of a Single Sign-On
This method is used if the M/TEXT client is configured to use Single Sign-on or simple
Windows authentication. M/OMS Single Sign-on has to be configured using a LoginProvider
in:
M/TEXT Interfaces 6.26 10

COMMON
[SerieM]
LoginProvider=class name
or
[M/OMS]
LoginProvider=class name
• The M/OMS specific configuration has higher priority.
• M/OMS cannot make use of the simple Windows authentication which uses
current user from the operating system as the M/OMS client is called on server.
For more information see Section 2.5.3, “Configuration”.
2.2.1.4 The M/TEXT Client
With M/TEXT GUI, the M/TEXT Client provides a graphic interface for the editing and printing of
documents.
In addition, for administrators there is M/Workbench with an extended range of functions and
tools for managing and processing models and images.
New and/or modified models and images are synchronized with the server, which can also take
place at defined times.
An API has been introduced to enable the implementation of custom attachment insertion and
editing dialogs and to enable custom validation of attachments being inserted by the end user in
the M/TEXT Editor (see Section 3.1, “The M/TEXT Editor Attachment API”).
2.2.1.5 Client Server Interaction
When a user opens M/TEXT GUI for the first time, all folders, subfolders and models relevant to
that user, together with the model and document information from the server, are loaded onto
the persistent cache of the client.
The documents themselves always remain on the server.
This results in a special form of function processing for documents through the API.
With every subsequent M/TEXT GUI call, the data in the persistent cache is matched with the
information saved on the server. For example, if there are newer versions of models, these are
loaded on to the client.
All folders functions are carried out both on the client and the server. Functions for documents,
especially changes, opening print preview and printing, always take place on the server.
2.2.1.6 The Java API Job Concept
The Java API enables programs to execute typical application tasks with M/TEXT, such as the
creation or deletion of documents, or printing.
M/TEXT Interfaces 6.26 11

COMMON
2.2.1.6.1 What is a job?
In order to avoid unnecessary data traffic between the client and server, the job concept was
introduced.
A job collects any number of tasks waiting to be carried out in the cpu of the client. A job must be
explicitly created and labelled with its task. It does not send its list of tasks to the server until it
is explicitly executed. Thus any number of different job instances can exist simultaneously in the
client. Each of these jobs is labeled with its own status.
Functions such as open, delete, print, read and change document, etc. can only be executed
through jobs. For this every open document is assigned to exactly one job. However, it is possible
to assign an opened document from a finished job to a not yet finished job.
If an error occurs during job execution, all functions – in as far as is possible - are undone. Which
individual steps are undone depends on the job strategy in use.
2.2.1.6.2 The Job Strategy
The job strategy specifies job execution and how it should behave should one of its operations
lead to an error.
M/TEXT distinguishes between 3 job strategies:
• EXECUTE_EVERYTHING: All job operations are executed, even if some result in errors. This
option is used for mass printing so that error-free documents can be printed.
• STOP_ON_FAILURE: The job aborts at the first error. Operations executed up till that point are
not undone. (This was the default strategy in M/TEXT Classic.)
• ROLLBACK_ON_FAILURE (Default): This process has two steps. In the first, all documents
are created, changed or deleted. This occurs within a database transaction (note size), so
that should an error occur everything can be rolled back. In the second step, actions such as
formatting and printing are carried out.
This strategy is the default strategy in M/TEXT.
If a job creates a document, then prints it and printing fails, the document remains in
the database and is not rolled back.
2.2.1.6.3 When is a job necessary?
Basically, a job is necessary for all operations carried out on documents.
The reading of Document Information does not require a job.
Calls to folder functions are processed immediately by the server.
2.2.1.7 What are User-Defined Properties?
User-defined properties are properties which can be given to a document via the API.
M/TEXT Interfaces 6.26 12

COMMON
With the help of these properties, the processing logic of the document is able to react according
to the actual content of the property at the point of formatting and to create the relevant print
output, without having to change the contents of the document.
• A typical example of this kind of property is the status of a document. With this
property one could, for example, specify that the print output is given a water mark
as long as the document still has the status "draft".
• Another application possibility can be found in the control of the print output via
M/OMS. This allows, for example, via the value of a property the creation of the split
statement for different output channels in M/OMS.
The name of a property must adhere to the name allocation rules for M/TEXT name variables, as
it is used together with the prefix "MT-” to form a corresponding M/TEXT name variable.
Property-Name = "STATUS",
Property-Wert = "Entwurf"
The printout in the document can then be controlled through:
.DSC PROPERTY *MT-STATUS=Draft
.IF *MT-STATUS,EQ,Draft
.GRF graphic.jpg
.GRF MGRAF FIX A0 A0
.
.END
The user-defined properties can be analyzed by the processing logic of the document at the time
of formatting. This can occur both with formatting requirements via the API and when calling the
preview or printing from the M/TEXT GUI.
2.2.2 The Java API
This chapter describes the Job Interface, Server and Client API.
2.2.2.1 General
The Java API mtextAPI_6.x.0.jar is implemented in Java and for this can run on divers platforms.
The Job interface provides the fundamental M/TEXT functions. You will find it in
the de.kwsoft.mtext.api package. The Job interface is completed by the ClientJob
(de.kwsoft.mtext.api.client) and ServerJob (de.kwsoft.mtext.api.server) interfaces.
The connection between the three interfaces is shown in the following diagram:
M/TEXT Interfaces 6.26 13

COMMON
You will find more information about the methods within the interfaces under
Section 2.2.2.2, “The Job Interface”, Section 2.2.2.3, “The Server API” and Section 2.2.2.4,
“The Client API”.
At the moment, the Job and the ServerJob interface provide the same methods because the
ServerJob extends the Job interface but contains no additional methods. For this it does not
make a difference if you call ServerJob job = server.createJob(); or Job job =
server.createJob();.
Beside the methods inherited from the Job interface, the ClientJob provides five individual
methods.
An application using the MTEXT API from the point of view of the M/TEXT Server
always is a client application for the interface implementation is part or the
mtextClient.6.x.0.jar.
2.2.2.2 The Job Interface
The Job interface contains basic M/TEXT functionalities. It forms the basis for the ServerJob and
the ClientJob.
It is part of the de.kwsoft.mtext.api package. The methods in detail can be taken from the
according Javadoc in the assembled directory \target\bin\API\mtext-api\javadoc or on kwconnect.
• Models cannot be created through the API. They are created by an administrator via
M/Workbench and then deployed to the server using repository synchronization. For
more information, see the manuals 'M/TEXT TONIC - Text administration' resp. 'M/TEXT
Classic - Text administration'.
• Also the deletion of models is done via M/Workbench.
2.2.2.3 The Server API
The Server API is responsible solely for background processing and works without cache. Its
classes and methods are contained in the package de.kwsoft.mtext.api.server.
The connection to the M/TEXT server via the server API is made using the
en.kwsoft.mtext.api.server.MTextFactory.
It should always be used when processing is to take place in the background (e.g. within
applications running on other application servers). A typical application situation is the creation
of documents in the background without leaving the initial application.
M/TEXT Interfaces 6.26 14

COMMON
2.2.2.4 The Client API
The connection to the M/TEXT client via the client API is made using the
en.kwsoft.mtext.api.client.MTextFactory.
The Client API provides background and foreground processing (GUI). This includes client
functions like
• calling M/TEXT Editor (e.g. if you wish to edit documents online),
• the display of the folder and document list,
• model dialog calls,
• showing the print preview and
• printing on local printers (eg. editDocument, showDocumentPreview).
The ClientJob interface is contained in the de.kwsoft.mtext.api.client package and – beside the
methods inherited from the Job interface – provides the following methods:
• editDocument
• explainDocument
• printDataOnLocalPrinter
• printDocumentOnLocalPrinter
• showDocumentPreview
• showVersionComparisonPreview
Thus, the Client API supplies the link connection connection to M/TEXT Server and M/TEXT GUI. It
is always employed when foreground processing functions are to be used.
2.2.2.4.1 Cursor positioning in the API
The function for jumping to an editable position is called in the following cases:
1. When opening a document in the Workbench
2. When opening a document from the document list in the standalone user interface or in
the daemon client
3. When creating a new document from a template in the standalone user interface
When opening a document via the API or via editDocument in the daemon client,
the function is not called by default.
To call it, the parameter locatePosition=insertionPoint must be added
to the editDocument configuration parameters. (See also the JavaDoc
de.kwsoft.mtext.api.ConfigurationFactory, e.g. on kwconnect)
2.2.2.5 Using the M/TEXT API
There are several ways to use the M/TEXT API.
M/TEXT Interfaces 6.26 15

COMMON
In any case a server connection has to be build up by setting the vmarg -
Dkwsoft.env.globalcontext and the mtextClientAll-6.4.0.jar and jbossall-client.jar
libraries have to be added.
Alternative 1
• Enter the following command line:
java ­–cp <classpath> -Dkwsoft.env.globalcontext <path to INI> <class>
In the configuration file you refer to the following two entries are needed for the client server
communication:
(extract of the client.ini)
[MTextClient]
Defaults=REST
[MTextClient|MText|Communication|REST]
ProviderUrl=http://localhost:8080
Alternative 2
You can use a start script to start the program:
@echo off
setlocal
set clp=W:\Client\mtextClientAll-6.x.0.jar
set clp=.;w:\Client\lib\jbossall-client.jar;%clp%
set vmargs=-Dkwsoft.env.globalcontext=w:\Client\ini\mtextclient.ini
java %vmargs% -cp %clp% CSTest01 %*
Alternative 3
Use the ARGUMENTS view of the Eclipse developers environment to define the vmargs.
Furthermore, include the two libraries as follows:
M/TEXT Interfaces 6.26 16

COMMON
2.2.3 Providing a document with data
2.2.3.1 Use and activation
The package de.kwsoft.mtext.api.databinding defines classes and interfaces, which are
required for the automatic generation of the documents.
Data binding involves a resource, which is created and activated within the M/Workbench.
It contains information on
• Initial content of a document (the document template),
• Necessary data sources and
• Data mappings to be used.
With the help of the data mappings, the necessary data is read from the data source (e.g. an
XML data stream) and converted into a format which can be accessed from the documents and
models.
For creating a document and filling it with the content based on the external data, the following
prerequisites must be met:
1. Using Job.createPersistentTextDocument(), create a persistent new document or create a
temporary new document with Job.createTemporaryTextDocument().
2. With MText.createDocumentDataBinding(), create a new instance of the executed data
binding.
3. Optionally, you can request for the data sources required for the data binding using
DocumentDataBinding.getDataSourceNames(). At present, the data sources exist in the
following implementation forms: CSVDataSource and XMLDataSource. You can also develop
your own implementation form of the data sources.
M/TEXT Interfaces 6.26 17

COMMON
4. Using DocumentDataBinding.setDataSource(), assign the data sources to your data binding.
5. A few parameters required for the data mapping (e.g. an ID of the customer, which must be
selected from a long list in the context of the data source of the customer). For this, you can
use DataMapping.setParameter().
6. The last step involves the execution of the data binding in your document using
executeDocumentDataBinding(). In this step, all data mappings are executed on the data
sources and the results are saved in the document.
When calling executeDocumentDataBinding with the parameter replaceContent=true
the metadatum InitialDataBinding will be set in the opened document instance.
It contains the fully qualified name of the databinding which was used to create
the document.
A practical example can be found under Section 2.2.4.19, “How do I create a document
via DataBinding?”.
2.2.4 Examples of Use
In the following, some typical examples of use are described. In the assembled directory \target
\bin\mtext-examples you can find the sources for this and also further examples.
• Examples of Use that directly refer to the use of the Offline Client are given under
Section 3.2, “The M/TEXT Offline Client”.
• You will find more information about the exceptions under Section 2.2.5.1, “Possible
Exceptions during Job Execution”, Section 2.2.5.2, “Possible Exceptions during
Document Printing” and Section 2.2.5.3, “Folder-Exceptions”.
2.2.4.1 How do I create a Folder?
..
..
final String folderPath = '\\SAP';
final String folderName = 'Rechnungen';
..
MTextClient client = null;
AbstractFolder folder = null;
try {
client = MTextFactory.connect(name, pwd, null); (1)
if(folderPath.equals("\\")) {
folder = client.getRootFolder(); (2)
}
else {
folder = client.getRootFolder().getFolderByName(folderPath);(2)
}
folder.createSubFolder(folderName); (3)
}
catch (MTextException me) {
System.out.println("Can't create the folder '" +
folderName + "'!");
me.printStackTrace();
}
catch (Exception e) {
e.printStackTrace();
}
finally {
if (client != null) {
client.close(); (4)
M/TEXT Interfaces 6.26 18

COMMON
}
}
..
..
For this function no job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) marking the folder to which you wish to add a subfolder
(3) creating a new folder
(4) logging out
2.2.4.2 How do I delete a Folder?
...
final String folderName = 'Rechnungen';
...
MTextClient client = null;
AbstractFolder folder = null;
try {
client = MTextFactory.connect(name, pwd, null); (1)
folder = client.getRootFolder().getFolderByName(folderName); (2)
if(folder instanceof Folder) {
((Folder)folder).delete(); (3)
}
else {
System.out.println("Root-Folder cannot be deleted");
}
}
catch (FolderNotEmptyException fnee) { (4)
System.out.println("Can't delete the folder '" +
folderName + "' Folder not empty!");
throw fnee
finally {
if (client != null) {
client.close(); (5)
}
}
..
For this function no job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
M/TEXT Interfaces 6.26 19

COMMON
3. parameter = optional properties
(2) marking the folder you wish to delete
(3) deleting the folder
It is only possible to delete empty folders. The RootFolder can not be deleted.
(4) This exception is created if you try to delete a folder that still contains models or documents.
(5) logging out
2.2.4.3 How do I create a Document?
The createPersistentTextDocument and createTemporaryTextDocument functions are used to
create new persistent or temporary text documents.
If no path is specified when creating a new document, the document is automatically saved in
the current folder. The document can be edited.
The parameters name, projectName and configuration must be passed with the new creation.
Under projectName you specify the project on whose resources the document is to be based.
It is specified as a .BASE statement in the document. The string must not be empty, but it can
take the value zero if, for example, the application has already written a .BASE statement to the
document during document import.
The configuration settings for the function are passed by calling the
ConfigurationFactory.newCreateTextDocumentConfiguration() method.
2.2.4.4 How do I read out the Content of a Document?
..
..
MTextClient client = null;
Job job = null;
DocumentLineIterator lineIter = null;
PersistentTextDocument persDoc = null;
DocumentContent docContent = null;
ModelLine modelLine = null;
DocumentLine docLine = null;
try {
client = MTextFactory.connect(name, pwd, null); (1)
job = client.createJob(); (2)
job.begin(); (3)
persDoc = job.openTextDocument( (4)
fullQualifiedDocumentName,
DocumentAccessMode.SHARED_READ_ONLY, null);
docContent = persDoc.getDocumentContent(); (5)
job.execute(); (6)
}
catch (JobExecutionException e) {
Iterator it = e.getReasons();
while (it.hasNext()) {
Exception reason = (Exception) it.next();
if (reason instanceof DocumentOpenException) {
System.out.println("Error opening document " +
documentName);
System.out.println(reason.toString());
reason.printStackTrace();
}
M/TEXT Interfaces 6.26 20

COMMON
else {
reason.printStackTrace();
}
}
e.printStackTrace();
}
catch (MTextException e) {
System.out.println("Unexpected exception");
e.printStackTrace();
}
catch (Exception e) {
System.out.println("Unexpected exception");
e.printStackTrace();
}
try {
job = client.createJob(); (7)
job.begin(); (8)
job.assignDocument(persDoc); (9)
lineIter = docContent.getDocumentLineIterator(); (10)
while (lineIter.hasNext()) { (11)
docLine = (DocumentLine) lineIter.next(); (12)
if (docLine instanceof TextLine) { (13)
System.out.println("TextLine: " +
( (TextLine) docLine).getText()); (14)
}
else {
modelLine = (ModelLine) docLine; (15)
modelParams = modelLine.getArguments(); (16)
System.out.println("ModelLine: " +
modelLine.getModelName()); (17)
for (int i = 0; i < modelParams.length; i++) {
System.out.println("Parameter" + (i + 1) +
": " + modelParams[i]);
}
}
}
persDoc.close(); (18)
job.execute(); (19)
}
catch (MTextException me) {
System.out.println(
"Can't read the document content from document '" +
documentName + "'!");
me.printStackTrace();
}
catch (Exception e) {
System.out.println("Unexpected exception");
e.printStackTrace();
}
finally {
if (client != null) {
client.close(); (20)
}
}
..
..
For this function two jobs are needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
M/TEXT Interfaces 6.26 21

COMMON
(2) creating job 1
(3) defining the job's tasks
(4) opening a persistent text document:
1. parameter = document name and path,
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(5) providing the readable document content
(6) executing job 1
(7) creating job 2
(8) defining the job's tasks
(9) assigning the document from job 1 to job 2
(10) providing repeating label to the document lines
(11) looping over the document lines
(12) providing the document line
(13) check whether it is a text line or a model line
(14) casting the document line on a text line and providing the content
(15) casting the document line on a model line
(16) providing the model variables
(17) providing the model name
(18) closing the document
(19) executing job 2
(20) logging out
2.2.4.5 How do I check whether a document exists already?
With the method isDocumentExisting from the class de.kwsoft.mtext.api.Folder, it is verified
whether a document with the given name already exists in the folder.
The method checks the existence of the document with the help of the server database.
Locally saved data is not taken into account.
package test;
import de.kwsoft.mtext.api.Folder;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
public class IsDocumentExisting
{
public static void main(final String[] args) throws
MTextException
{
final String user = "User";
final String password = "Password";
M/TEXT Interfaces 6.26 22

COMMON
final String folderName = "\\TEST1\\TEST2\\TEST3";
final String documentName = "DEMO";
final String fullyQualifiedDocumentName =
folderName + "\\" + documentName;
MTextClient client = null;
try
{
// Mit M/TEXT verbinden
client = MTextFactory.connect(user, password, null);
// Den Folder öffnen
final Folder folder =
(Folder) client.getRootFolder().getFolderByName
(folderName);
System.out.print("Dokument ");
System.out.print(fullyQualifiedDocumentName);
if (folder.isDocumentExisting(documentName))
{
System.out.println(" existiert.");
}
else
{
System.out.println(" existiert nicht.");
}
}
finally
{
if (client != null)
{
client.close();
}
}
}
}
No job is needed.
2.2.4.6 How do I print a Document on a local Printer
You can use printDocumentOnLocalPrinter to print a document on a local printer.
To do this, enter the following parameters:
• document: the document you want to print
• localPrinterName: Name of the local printer. If no value is specified, the Windows default
printer is used.
• Configuration: Settings created with newPrintDocumentOnLocalPrinterConfiguration and
then populated (optional).
...
MTextClient
ClientJob
PersistentTextDocument
client = MTextFactory.connect(name, pwd, null); (1)
job = client.createJob(); (2)
job.begin(); (3)
persDocument = job.openTextDocument( (4)
fullQualifiedDocumentName,
DocumentAccessMode.SHARED_READ_ONLY, null);
job.printDocumentOnLocalPrinter(persDocument, printerName, null);(5)
persDocument.close(); (6)
job.execute(); (7)
...
M/TEXT Interfaces 6.26 23

COMMON
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating the job
(3) defining the job's tasks
(4) opening a persistent text document:
1. parameter = document name and path,
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(5) printing the document:
1. parameter = document,
2. parameter = printer name,
3. parameter = a configuration object (optional)
(6) closing the document
(7) executing the job
2.2.4.7 How do I display a formatted Document in the Preview?
...
MTextClient
ClientJob
PersistentTextDocument
client = MTextFactory.connect(name, pwd, null); (1)
job = client.createJob(); (2)
job.begin(); (3)
persDocument = job.openTextDocument( (4)
fullQualifiedDocumentName,
DocumentAccessMode.SHARED_READ_ONLY, null);
job.showDocumentPreview(persDocument, null); (5)
persDocument.close(); (6)
job.execute(); (7)
...
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
M/TEXT Interfaces 6.26 24

COMMON
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating the job
(3) defining the job's tasks
(4) opening a persistent text document:
1. parameter = document name and path,
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(5) displaying the formatted text document in the Preview:
1. parameter = text document
2. parameter = a configuration object (optional)
(6) closing the document
(7) executing the job
2.2.4.8 How do I edit a Document with M/TEXT GUI?
...
MTextClient
ClientJob
PersistentTextDocument
client = MTextFactory.connect(name, pwd, null); (1)
job = client.createJob(); (2)
job.begin(); (3)
persDocument = job.openTextDocument( (4)
fullQualifiedDocumentName,
DocumentAccessMode.READ_WRITE, null);
job.editDocument(persDocument, null); (5)
persDocument.save(); (6)
persDocument.close(); (7)
job.execute(); (8)
...
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating the job
(3) defining the job's tasks
(4) opening a persistent text document:
M/TEXT Interfaces 6.26 25

COMMON
1. parameter = document name and path,
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(5) displaying the text document in the editor:
1. parameter = text document
2. parameter = a configuration object (optional)
(6) writing the document into the database
(7) closing the document
(8) executing the job
2.2.4.9 How do I set the adequate Job Strategy?
Per default the job strategy is set on ROLLBACK_ON_FAILURE. Thus, it is only necessary to set
the job strategy if you want to define another strategy.
...
...
MTextServer
mtserver = MTextFactory.connect(name, pwd, null); (1)
ConfigurationFactory allCfg = mtserver.getConfigurationFactory(); (2)
Job job = mtserver.createJob(); (3)
Configuration jobConfig = allCfg.newJobConfiguration(); (4)
jobConfig.put(ConfigurationFactory.JOB_EXECUTION_STRATEGY, (5)
JobExecutionStrategy.STOP_ON_FAILURE);
job.setConfiguration(jobConfig); (6)
job.begin(); (7)
...
...
job.execute(); (8)
...
...
...
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) providing a general configuration object
(3) creating a job
(4) providing a job configuration object
(4) opening a text document:
1. parameter = document name and path,
M/TEXT Interfaces 6.26 26

COMMON
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(5) definine a configuration property:
1. parameter = property name
2. parameter = property value
(6) setting the job configuration
(7) defining the job's tasks
(8) executing the job
2.2.4.10 How do I open a password protected Document?
...
...
MTextClient
mtclient = MTextFactory.connect(name, pwd, null); (1)
Job job = mtclient.createJob(); (2)
job.begin(); (3)
ConfigurationFactory allCfg = mtclient.getConfigurationFactory(); (4)
Configuration docConfig = allCfg.newOpenTextDocumentConfiguration();(5)
docConfig.put("DocumentPassword", "TESTPWD"); (6)
PersitentTextDocument
persDoc = job.openTextDocument(fullQualifiedDocumentName, (7)
DocumentAccessMode.READ_WRITE, docConfig);
...
job.execute(); (8)
...
...
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating a job
(3) defining the job's tasks
(4) providing a general configuration object
(5) providing a document configuration object
(6) setting a configuration property:
1. parameter = property name
2. parameter = property value
(7) opening a persistent text document:
M/TEXT Interfaces 6.26 27

COMMON
1. parameter = document name and path,
2. parameter = mode in which the document should be opened,
3. parameter = a configuration object (optional)
(8) executing the job
2.2.4.11 How do I get Information about a model variable?
...
...
MTextServer mtserver = null;
AbstractFolder folder = null;
ReadOnlyListIterator modIter = null;
ModelDocument modDoc = null;
ModelDocumentInformation modInfo = null;
ModelParameterInformation modParInfo = null;
boolean isFound = false;
int ParamCount = 0;
mtserver = MTextFactory.connect(name, pwd, null); (1)
folder = mtserver.getRootFolder().getFolderByName("\\SAP"); (2)
if (folder instanceof Folder) {
modIter = ((Folder)folder).getModelDocumentInformation(); (3)
while (modIter.hasNext()) { (4)
modInfo = (ModelDocumentInformation)modIter.next(); (5)
String modName = modInfo.getDocumentName(); (6)
System.out.println(modName);
if (modInfo.getDocumentName().equals("#RG-KOPF")); {
ParamCount = modInfo.getNumberOfParameters(); (7)
System.out.println("Anzahl Parameter " + ParamCount);
isFound = true;
int j = 1;
for (int i=0; i<ParamCount; i++) {
modParInfo = modInfo.getModelParameterInformation(i);(8)
j = i + 1;
System.out.println("*" + j + ";" + modParInfo.getName() +
(9)
";" + modParInfo.getType().getName() +
";" + modParInfo.getMaxStringLength()
+
";" + modParInfo.getComment() +
";" + modParInfo.isMandatory() +
";" + modParInfo.isAllValuesAllowed());
}
break;
}
}
//can't find the document
if (!isFound) {
throw new Exception("Can't find the model");
} else {
}
}
...
...
For this function no job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
M/TEXT Interfaces 6.26 28

COMMON
2. parameter = password,
3. parameter = optional properties
(2) marking the desired folder
(3) providing a repeating label on the model informations in the folder
(4) looping over the model informations
(5) providing the model informations for a model
(6) providing the model name out of the model informations
(7) providing number of parameters out of the model informations
(8) providing parameter informations out of the model informations
(9) providing parameters out of the parameter informations
Depending on the existence of an according .CHK instruction, the methods
isMandatory() and isAllValuesAllowed(), which are returning a boolean value, are set
for the respective model variable. This happens also if the .CHK instruction is situated in
between a .IF query (conditional .CHK).
.CHK *01,M
.IF *01,EQ,definite value
.CHK *02,M
.END
In this case for both, variable *01 and *02, the value true for isMandatory() is returned. Under
which condition *02 has to be a mandatory field is application knowledge and, thus, eventually
has to be provided to the application using the API.
2.2.4.12 How do I export a Document as PDF, as AFP or as PCL
File?
This chapter describes how to export documents.
2.2.4.12.1 Description of the Method
With the exportDocument method it is possible to export a document from M/TEXT in a specific
(file) format.
To do so it is necessary to configure an M/TEXT printer on the M/TEXT server according to the
desired format.
For more information see the guide Installation Guide.
2.2.4.12.2 Syntax and Explanations
The following example refers to the export of an pdf file. The proceeding can directly be
transferred to AFP or PCL export.
M/TEXT Interfaces 6.26 29

COMMON
MTextServer mText = null;
try {
mText = MTextFactory.connect(user, password, null);
Job job = mText.createJob();
job.begin();
final PersistentDocument mtextDocument = job.openTextDocument(
documentName, DocumentAccessMode.SHARED_READ_ONLY, null);
job.execute();
job = mText.createJob();
job.begin();
job.assignDocument(mtextDocument);
try ( OutputStream out = new FileOutputStream("Exported.pdf"); ­) {
job.exportDocument(mtextDocument, "application/pdf", out, null, null);
job.execute();
}
}
finally {
if (mText != null) {
mText.close();
}
}
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating a job
(3) starting the job
(4) opening the document
1. parameter = fully qualified document name
2. parameter = access mode of the open document
3. parameter = configuration object (optional)
(5) executing the job
(6) creating a new job
(7) starting the job
(8) assigning the document to the job
(9) creating a ByteArrayStream object that will absorb the pdf document
(10) creating a configuration object for the export
(11) inserting the export operation in the job
1. parameter = document to be exported
2. parameter = format of the exported document
MIME types
M/TEXT Interfaces 6.26 30

COMMON
application/pdf
application/afp
application/pcl
3. parameter = an OutputStream object in which the exported document is written
4. parameter = a configuration object
(12) executing the job
(13) specifying a file
(14) creating an OutputStream for the file
(15) writing ByteArrayStream in the file
(16) assuring that the stream has completely been written into the file
(17) closing the connection to the M/TEXT server
(18) closing the ByteArrayStream
(19) closing the FileOutputStream
2.2.4.13 How do I resolve a Model?
This chapter explains how to resolve models.
2.2.4.13.1 Description of the Method
The resolveDocumentModels method is meant to remove model lines from the document and to
replace them by equivalent information. To do so M/TEXT interpretes the model and the model
line is substituted by the concrete values (text and variables) in the document. The method
corresponds to the according operation in the M/TEXT editor (menu item edit/Resolve model).
Possible use cases in reality:
• You work in a web application where the performance of the editor is restricted by
configuration.
• You want to individually adapt the text output of a model.
Via the configuration object transferred when starting the method it is possible to control in
detail how the conversion of the model lines in the document will be efectuated. Thus, it is
possible to use the recursive property to resolve nested models (models that contain further
models that ought to be resolved).
Furthermore, it is possible to configure that a list of all the model lines that should be resolved
is added to the document. Thus, it is possible to define a list of models to be resolved whereas
others remain unaffected.
Once the resolveDocumentModels method has been called in a job the content of the
document cannot be edited any more. If you try to do so anyway you get an exception
(DocumentResolveRequestedException).
After the job with the calling of the method having been executed the new content of the
document is at your disposal and can be processed in a succeeding job.
M/TEXT Interfaces 6.26 31

COMMON
The operation for resolving model lines is a One-way-operation, that is there is no
possibility to reverse it.
2.2.4.13.2 Syntax and Explanations
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.Document;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.Job;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.TextDocument;
import de.kwsoft.mtext.api.server.MTextFactory;
import de.kwsoft.mtext.api.server.MTextServer;
import de.kwsoft.mtext.api.server.ServerJob;
...
final String documentName = "\\XCOM\\DEMO\\Document";
...
MText mText = null;
..
try {
// Opening the M/TEXT document and resolving the models
mText = MTextFactory.connect(user, password, null); (1)
ServerJob job = ((MTextServer) mText).createJob(); (2)
job.begin(); (3)
Document document = job.openTextDocument(fullDocumentName,
DocumentAccessMode.READ_WRITE, null); (4)
Configuration resolveConfiguration = mtext.getConfiguration-
Factory().newResolveConfiguration(); (5)
resolveConfiguration.put("recursive", Boolean.TRUE); (6)
job.resolveDocumentModels((TextDocument) document,
resolveConfiguration); (7)
job.execute(); (8)
// processing the document
job = ((MTextServer) mText).createJob(); (9)
job.begin(); (10)
job.assignDocument(document); (11)
...
}
catch(Exception e) {
System.out.println("An error occured:");
e.printStackTrace();
}
finally {
if (mText != null) {
if (!mText.closed()) {}
mText.close(); (12)
}
}
}
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating a job
(3) starting the job
(4) opening the document
M/TEXT Interfaces 6.26 32

COMMON
1. parameter = fully qualified document name
2. parameter = access mode of the open document
3. parameter = configuration object (optional)
(5) creating a configuration object that contains the parameters for resolving the models.
(6) inserting the configuration parameters in the configuration object
(7) inserting the resolve function in the job
1. parameter = the text document whose models will be resolved
2. parameter = a configuration object with the resolving parameters
(8) executing the job
(9) creating a new job
(10) starting the job
(11) assigning the document (now with the resolved models)
(12) closing the connection to the M/TEXT server
2.2.4.14 How do I convert an HTML Document to an M/TEXT
Document?
The HTML import via the HTML2MTXT Converter is supported by the
Job.importDocument(InputStream, Configuration) function.
The configuration class for the import of documents contains two corresponding attributs:
fieldValues and fieldMapping. In both cases they are objects of the java.util.Properties class.
They work the same way as valuesFile and mappingFile when you use the command line call.
For more information see the product description "HTML2MTXT Converter".
During the conversion with the M/TEXT API, the fields, which are not assigned a unique
value, are automatically prefixed with *MT-. In this way, the variables can be assigned
values from User Defined Properties.
2.2.4.14.1 Syntax
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.Document;
import de.kwsoft.mtext.api.Job;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentDocument;
import de.kwsoft.mtext.api.server.MTextFactory;
import de.kwsoft.mtext.api.server.MTextServer;
import de.kwsoft.mtext.api.server.ServerJob;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.Properties;
public class Import
M/TEXT Interfaces 6.26 33

COMMON
{
public static void main(final String[] args) throws MTextException, IOException
{
final String user = "demo";
final String password = "demo";
final String htmlFile = "Document.html";
MText mText = null;
try
{
// Importieren eines Dokuments
mText = MTextFactory.connect(user, password, null);
final ServerJob job = ((MTextServer) mText).createJob();
job.begin();
final Configuration configuration =
job.getConfigurationFactory().newImportDocument
Configuration();
final Properties fieldValues = new Properties();
// fieldValues.put(...) (1)
configuration.put("fieldValues", fieldValues);
final Properties fieldMapping = new Properties();
// fieldMapping.put(...) (1)
configuration.put("fieldMapping", fieldMapping);
InputStream input = null;
try
{
input = new FileInputStream(htmlFile);
Document document = job.importDocument(input,
configuration);
((PersistentDocument) document).save();
document.close();
job.execute();
}
finally
{
if (input != null)
{
input.close();
}
}
}
finally
{
if (mText != null)
{
mText.close();
}
}
}
}
Alternatively, properties can also be loaded from a file:
InputStream in =new FileInputStream("Dateiname");
fieldValues.load(in);
in.close();
or:
InputStream in =new FileInputStream("Dateiname");
fieldMapping.load(in);
in.close();
2.2.4.15 How do I position bookmarks on a document?
Using the method newEditDocumentConfiguration(), you get a configuration object which
can be filled with key/ value pairs. The keys for searching a bookmark are locatePosition,
bookmarkName and bookmarkIndex.
M/TEXT Interfaces 6.26 34

COMMON
With the method locatePosition, you can specify the value bookmark among others. As a
result, the cursor automatically jumps to the first bookmark while opening the user interface.
The bookmark is distingusished by the attributes <I> and <L>.
To be able to directly jump to a specific bookmark, you can also specify the name of the
bookmark using the method bookmarkName,. If this bookmark is not found, you are
accordingly informed.
The method locatePosition has the value bookmark.
Using the method bookmarkIndex (e.g.. 3 for finding the third bookmark in the document)
you can jump to a specific bookmark in the document. If this bookmark is not found, you are
accordingly informed.
Prerequisites
The method locatePosition has the value bookmark and no bookmarkName method
is set.
2.2.4.15.1 Syntax and explanations
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.ConfigurationFactory;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.ClientJob;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
public class Test
{
public static void main(final String[] args) throws
MTextException
{
final String name = args[0]; (1)
final String pwd = args[1];
final String documentName = args[2];
final MTextClient client = MTextFactory.connect(name, pwd,
null); (2)
final ClientJob clientJob = client.createJob(); (3)
clientJob.begin();
final PersistentTextDocument document = (4)
clientJob.openTextDocument(documentName,
DocumentAccessMode.READ_WRITE, null);
final ClientConfigurationFactory factory = (5)
(ClientConfigurationFactory) client.getConfiguration-
Factory();
final Configuration configuration = factory.newEditDocument-
Configuration();
configuration.put("locatePosition", "bookmark");
configuration.put(“bookmarkName”, ­“Anrede”);
// configuration.put("bookmarkIndex", new Integer(3)); (6)
clientJob.editDocument(document, configuration); (7)
document.save();
document.close(); (8)
clientJob.execute();
}
}
Explanations
M/TEXT Interfaces 6.26 35

COMMON
(1) User, Password and document name must be transferred as parameters.
(2) Connection with M/TEXT is opened.
(3) Client job is generated.
(4) Existing document is opened.
(5) Configuration is created.
The positioning should take place through the bookmark.
Positioning at the third bookmark.
(6) Alternative to the bookmarkName.
(7) Open editor with configuration from (5).
(8) Save, close, execute.
2.2.4.16 How do I position on a model in the document?
In the method newEditDocumentConfiguration(), you can search for models in the document
using the configurations keys locatePosition, locateModelName, locateModelIndex and
locateModelSelection.
With the key locatePosition (ConfigurationFactory.EDITOR_LOCATE_MODEL), you can specify a
value model among others. As a result, the cursor automatically jumps to the first model while
opening the user interface.
The key locatePosition must have the value model in order to ensure that the
following methods are not ignored.
Using the method locateModelName (ConfigurationFactory.EDITOR_LOCATE_MODEL_NAME),
With locateModelName (ConfigurationFactory.EDITOR_LOCATE_MODEL_NAME) you can specify
the named of the searched model. If you specify the value Null, the first model is searched in the
document.
With the method modelIndex (ConfigurationFactory.EDITOR_LOCATE_MODEL_INDEX) (e.g. 3 for
finding the third model in the document), you can jump to a specific model in the document.
The value must be higher than 0. If the value is Null, the first model in the document is found. If
locateModelName is also set and the value of modelIndex is for example set to 2, the cursor
jumps to the second model with the specified name.
With locateModelSelection (ConfigurationFactory.EDITOR_LOCATE_MODEL_SELECTION), you
can define the selection of the found model. There are three possible parameters:
• After: The cursor is positioned after the model.
• Before: The cursor is positioned before the model (default).
• Select: The entire model is selected.
2.2.4.16.1 Syntax
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) client.getConfigurationFactory();
final Configuration configuration = factory.newEditDocumentConfiguration();
configuration.put(ConfigurationFactory.EDITOR_LOCATE_POSITION,
M/TEXT Interfaces 6.26 36

COMMON
ConfigurationFactory.EDITOR_LOCATE_MODEL);
// no limits over the name.
configuration.put(ConfigurationFactory.EDITOR_LOCATE_MODEL_NAME, null);
// finding the second model
configuration.put(ConfigurationFactory.EDITOR_LOCATE_MODEL_INDEX,
Integer.valueOf(2));
// ... and selecting the whole model.
configuration.put(ConfigurationFactory.EDITOR_LOCATE_MODEL_SELECTION,
ConfigurationFactory.EDITOR_LOCATE_MODEL_SELECT);
2.2.4.17 How do I select a start folder in the model search tree?
With the key modelSearchTreeRoot, you can define the root folder of the model search tree in
the method EditDocumentConfiguration.
(alternative: ConfigurationFactory.EDITOR_MODEL_SEARCH_TREE_ROOT).
In the method newEditDocumentConfiguration, using the configuration key
modelSearchTreeSelection you can define, which folder should be opened on opening the
model search tree for the first time. The path is specified relative to the root folder, which you
have specified using the key modelSearchTreeRoot.
The value can be null. In this case, the original root folder is used. If the path cannot be found,
the last superordinate node in the path, which the system is able to find, is used as the root
folder.
|
|__1
| |__ 2
| |__ 3
|
|__4
|__ 5
|__ 6
With the key modelSearchTreeSelection (ConfigurationFactory.EDITOR_MODEL_SEARCH_
TREE_SELECTION), the first selected node can be specified as the relative path to the root folder
in a EditDocumentConfiguration. If 4 is used as the root in the above example, then { "5" } can
be used to select the node 4.5.
The value can also be set through the CUA-Label BSTSELECTION c_‘Folder1\folder2‘.
2.2.4.17.1 Syntax and explanations
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) client.getConfigurationFactory();
final Configuration configuration = factory.newEditDocumentConfiguration();
configuration.put(ConfigurationFactory.EDITOR_MODEL_SEARCH_TREE_ROOT,
new String[] { "1" });
configuration.put(ConfigurationFactory.EDITOR_MODEL_SEARCH_TREE_SELECTION,
new String[] { "1.1" });
M/TEXT Interfaces 6.26 37

COMMON
2.2.4.18 How do I determine available projects and their
components for a folder?
With the function getAvailableProjects(), the list of available projects and their resources in the
folder of the user interface are delivered.
In each case, the project name and the project description as well as the document templates
with the associated icons and previews are transferred.
2.2.4.18.1 Syntax
import de.kwsoft.mtext.api.DocumentTemplateRoot;
import de.kwsoft.mtext.api.DocumentTemplate;
import de.kwsoft.mtext.api.Folder;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.ProjectInformation;
import de.kwsoft.mtext.api.RootFolder;
import de.kwsoft.mtext.api.client.MTextFactory;
import java.util.Iterator;
/**
*
*/
public class ProjectTest
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
final String user = args[0];
final String password = args[1];
final String folderName = args[2];
MText mTextInstance = null;
try
{
mTextInstance = MTextFactory.connect(user, password, null);
final RootFolder rootFolder = mTextInstance.getRootFolder();
final Folder folder = (Folder) rootFolder.getFolderByName(folderName);
final Iterator it = folder.getAvailableProjects();
while (it.hasNext())
{
final ProjectInformation projectInfo =
(ProjectInformation) it.next();
System.out.println(projectInfo.getName() + ": "
+ projectInfo.getDescription());
final DocumentTemplateRoot docTemplateRoot =
projectInfo.getTemplates();
final Iterator<DocumentTemplate> templateIt =
docTemplateRoot.getTemplates();
while (templateIt.hasNext())
{
final DocumentTemplate docTemplate = templateIt.next();
System.out.println('\t' + docTemplate.getName() + ": "
+ docTemplate.getDescription());
}
}
}
finally
{
if (mTextInstance != null)
{
mTextInstance.close();
}
}
}
M/TEXT Interfaces 6.26 38

COMMON
}
2.2.4.19 How do I create a document via DataBinding?
import de.kwsoft.mtext.api.Job;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
import de.kwsoft.mtext.api.TemporaryTextDocument;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.databinding.DocumentDataBinding;
import de.kwsoft.mtext.api.databinding.XMLDataSource;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
public class ProcessXmlFiles
{
private static final String MTEXT_USER = "<name>"; (1)
private static final String MTEXT_PASSWORD = "<password>";
private static final String MTEXT_DATA_BINDING_TEMPLATE =
"Adressaufkleber.dataBinding";
private static final String DATA_BINDING_NAME = "Adressliste";
private static final String DOCUMENT_NAME = "\\Vertrieb\\MappingTest*";
private static final String MTEXT_PROJECT = "Adressaufkleber";
private static final String OMS_PRINTER_NAME = "OMS";
public static void main(final String[] args) throws MTextException,
IOException
{
if (args.length == 0)
{
System.err.println("Usage: java " + ProcessXmlFiles.class.getName()
+ " xmlDir [/justCreate]");
System.exit(1);
}
final boolean justCreate = args.length >= 2;
final MTextClient mTextClient =
MTextFactory.connect(MTEXT_USER, MTEXT_PASSWORD, null); (2)
final DocumentDataBinding ddb = mTextClient.createDocumentDataBinding(
MTEXT_PROJECT, MTEXT_DATA_BINDING_TEMPLATE); (3)
final File directory = new File(args[0]);
final File[] files = directory.listFiles();
if (files != null)
{
for (File file : files)
{
if (file.isFile() && file.getName().toLowerCase().endsWith(".xml"))
{
processXmlFile(mTextClient, file, ddb, justCreate); (4)
}
}
}
mTextClient.close();
}
private static void processXmlFile(final MTextClient mTextClient,
final File xmlFile, final DocumentDataBinding documentDataBinding,
final boolean justCreate) throws MTextException, IOException
{
String name = xmlFile.getName();
name = name.substring(0, name.length() - 4);
System.out.println(name);
InputStream xmlIn = null;
try
{
xmlIn = new FileInputStream(xmlFile);
final XMLDataSource xmlDs = new XMLDataSource(xmlIn);
documentDataBinding.setDataSource(DATA_BINDING_NAME, xmlDs); (5)
final Job job = mTextClient.createJob(); (6)
M/TEXT Interfaces 6.26 39

COMMON
job.begin(); (7)
if (justCreate)
{
final PersistentTextDocument document =
job.createPersistentTextDocument
(DOCUMENT_NAME, MTEXT_PROJECT, null); (8)
document.executeDocumentDataBinding(documentDataBinding); (9)
document.save(); (10)
}
else
{
final TemporaryTextDocument document =
job.createTemporaryTextDocument(
DOCUMENT_NAME, MTEXT_PROJECT, null); (11)
document.executeDocumentDataBinding(documentDataBinding); (12)
job.printDocument(document, OMS_PRINTER_NAME, null); (13)
document.close(); (14)
}
job.execute(); (15)
}
finally
{
if (xmlIn != null)
{
xmlIn.close();
}
}
}
}
Explanations
(1) Set the parameter values:
MTEXT_USER, MTEXT_PASSWORD:Login information
MTEXT_DATA_BINDING_TEMPLATE:Name of the data binding resource to be used
DATA_BINDING_NAME: Name of the data source from the data binding resource
DOCUMENT_NAME: Name of the document to be created
MTEXT_PROJECT:Name of the project, to which the resources belong
OMS_PRINTER_NAME: Printer name for the print request
(2) Login with valid user name and password
(3) Creation of the data binding object
(4) Processing of all XML files in the specified folder
(5) Allocation of the current data record to the data source (via XMLDataSource, JSONDataSource
or CSVDataSource)
(6) Create job
(7) Fill job with tasks
(8) Create persistent text document
1. Parameter = Document name including folder path
2. Parameter = Project name
3. Parameter = A configuration object (optional)
(9) Execution of data binding object
M/TEXT Interfaces 6.26 40

COMMON
(10) Write document in the database
(11) Create temporary text document
1. Parameter = Document name including folder path
2. Parameter = Project name
3. Parameter = A configuration object (optional)
(12) Execution of data binding object
(13) Print document
(15) Execute job
2.2.4.20 How do I allow the use of user-specific extensions in
the editor?
Here, you will find a simple test implementation of a EditorExtensionListener, which outputs all
the events on the console.
For the registration, you must create the text file
de.kwsoft.mtext.api.editor.EditorExtensionServiceProvider in the folder META-INF
\services. This file contains the fully qualified name of the implementation, e.g.
de.kwsoft.mtext.ui.EditorExtensionProviderTest.
package de.kwsoft.mtext.ui;
import de.kwsoft.mtext.api.ModelLine;
import de.kwsoft.mtext.api.databinding.DataProvider;
import de.kwsoft.mtext.api.editor.EditorContext;
import de.kwsoft.mtext.api.editor.EditorExtensionListener;
import de.kwsoft.mtext.api.editor.EditorExtensionServiceProvider;
import de.kwsoft.mtext.api.editor.KeyValuePair;
import de.kwsoft.mtext.api.editor.OperationFailedException;
import java.util.Iterator;
public class EditorExtensionProviderTest implements EditorExtensionServiceProvider
(1)
{
public EditorExtensionListener newEditorExtensionListener()
{
return new ExtensionImpl();
}
private static class ExtensionImpl implements EditorExtensionListener (2)
{
public void afterDocumentOpened(final EditorContext context)
{
System.out.println("Document opened " + context.getDocumentName());
listValues(context); (3)
}
public void beforeDocumentClosed(final EditorContext context)
throws OperationFailedException
{
System.out.println("Document closed " + context.getDocumentName());
listValues(context); (4)
}
public void beforeDocumentSaved(final EditorContext context)
throws OperationFailedException
{
System.out.println("Document saved " + context.getDocumentName());
listValues(context); (5)
}
public void register(final EditorContext context)
{
System.out.println("Registered."); (6)
M/TEXT Interfaces 6.26 41

COMMON
}
public void unregister(final EditorContext context)
{
System.out.println("Unregistered."); (7)
}
private static void listValues(final EditorContext context)
{
System.out.println("==== Keys ====");
final Iterator<KeyValuePair> keys = context.getKeys();
while(keys.hasNext())
{
final KeyValuePair key = keys.next();
System.out.println(key.getKey() + "=" + key.getValue());
}
System.out.println("==== Providers ====");
final Iterator<String> providers = context.getDataProviderNames();
while(providers.hasNext())
{
System.out.println(providers.next());
}
final DataProvider provider = context.getDataProvider("currentuser");
System.out.println(provider.getSubProvider("firstName"));
System.out.println(provider.getSubProvider("lastName"));
System.out.println(provider.getSubProvider("LoginId"));
System.out.println("==== Models ====");
final Iterator<ModelLine> models = context.getModelLines();
while(models.hasNext())
{
final ModelLine next = models.next();
System.out.println(next);
}
}
}
}
Explanations
(1) Returns the implementation of a EditorExtensionListener.
(2) The class is called up after a document is opened in the editor.
(3) The call is made directly before closing a document.
The closing operation can be interrupted, the message OperationFailedException is outputted.
(4) The call is made directly before saving a document.
The saving operation can be interrupted, the message OperationFailedException is outputted.
(5) The call is made as soon as an instance is created for an implementation and assigned to an
editor.
(6) The call is made before the editor is closed and the extension is taken from the registration.
(7) Sends context information to the console.
2.2.4.21 How do I create a single Output File from multiple
Print Requests?
It is possible to create just one single output file from multible print requests.
The following example creates a file named tempdoc1_0.pdf in the directory /opt/m/
Dokumente/pdf.
M/TEXT Interfaces 6.26 42

COMMON
MTextClient client = null;
Job job = null;
TemporaryTextDocument tempDoc1 = null;
ChangeableDocumentContent docCont1 = null;
TemporaryTextDocument tempDoc2 = null;
ChangeableDocumentContent docCont2 = null;
try
{
final String user = "user";
final String password = "password";
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
client = MTextFactory.connect(user, password, null);
System.out.println("Create Configuration");
final ClientConfigurationFactory confFactory =
(ClientConfigurationFactory)
client.getConfigurationFactory();
final Configuration configuration = confFactory.newPrintConfiguration();
configuration.put(confFactory.PRINT_JOB_PART, Boolean.TRUE); (*)
System.out.println("Create Job");
job = client.createJob();
job.begin();
System.out.println("Create 1. document");
tempDoc1 = job.createTemporaryTextDocument("\\argr\\IA\\tempdoc","Error",null);
docCont1 = (ChangeableDocumentContent)tempDoc1.getDocumentContent();
docCont1.addTextLine("This is the new document with the name tempdoc1");
System.out.println("Print 1. document");
job.printDocument(tempDoc1, "pdf", configuration);
tempDoc1.close();
System.out.println("Create 2. document");
tempDoc2 = job.createTemporaryTextDocument("\\argr\\IA\\tempdoc","Error",null);
docCont2 = (ChangeableDocumentContent)tempDoc2.getDocumentContent();
docCont2.addTextLine("This is the new document with the name tempdoc2");
System.out.println("Print 2. document");
job.printDocument(tempDoc2, "pdf", configuration);
tempDoc2.close();
.
. document n
.
job.execute();
}
finally
{
System.out.println("Close the connection");
if (client != null)
{
client.close();
}
}
(*) With this configuration entry all PRINT requests in the following job will be given to one file.
The definition of the output file is:
/opt/serie-m/Documents/pdf/${documentName}_${counter}.${ext}
- ${documentName}
will be replaced by the first document in the PRINT job (in this example tempdoc1)
- ${counter}
is the current number of the PRINT job (The counting restarts with 0 at every server start.)
- ${ext}
the file extension (in this example "pdf")
In the configuration file mtext.conf.xml you select the following output file:
M/TEXT Interfaces 6.26 43

COMMON
2.2.4.22 How do I Get the Postbox of the Logged-In User
The de.kwsoft.mtext.api.MText.getPostbox() function delivers the postbox of the user who is
currently logged in.
The postbox is a virtual folder (de.kwsoft.mtext.api.Folder), containing all the documents that
have been assigned directly (not via a role) to the user. That is to say that, all the documents, for
which the metadata field „Metadata.Assignee“ of the document contains the GUID of the current
user, will be delivered.
:import de.kwsoft.mtext.api.Folder;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.ReadOnlyListIterator;
import de.kwsoft.mtext.api.TextDocumentInformation;
import de.kwsoft.mtext.api.client.MTextFactory;
/**
*
*/
public final class GetPostbox
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MText mTextInstance = null;
try
{
final String user = args[0];
final String password = args[1];
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mTextInstance = MTextFactory.connect(user, password, null);
final Folder folder = mTextInstance.getPostbox();
final ReadOnlyListIterator it = folder.getTextDocumentInformation();
while (it.hasNext())
{
final TextDocumentInformation docInfo =
(TextDocumentInformation) it.next();
System.out.println(docInfo.getQualifiedDocumentName());
}
}
finally
{
System.out.println("Close the connection");
M/TEXT Interfaces 6.26 44

COMMON
if (mTextInstance != null)
{
mTextInstance.close();
}
}
}
}
2.2.4.23 How do I Get the Group Postbox of the Logged-In User?
The de.kwsoft.mtext.api.MText.getGroupPostbox() function delivers the group postbox of the
user who is currently logged in.
The group postbox is a virtual folder (de.kwsoft.mtext.api.Folder), containing all the documents
that have been assigned indirectly (via a role) to the user. That is to say that, all the documents,
for which the metadata field „Metadata.GroupAssignee“ of the document contains a role that has
been assigned to the current user, will be delivered.
You will find more information in manual M/Workbench for M/TEXT - Administration and
Configuration.
:
import de.kwsoft.mtext.api.Folder;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.ReadOnlyListIterator;
import de.kwsoft.mtext.api.TextDocumentInformation;
import de.kwsoft.mtext.api.client.MTextFactory;
/**
*
*/
public final class GetGroupPostbox
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MText mTextInstance = null;
try
{
final String user = args[0];
final String password = args[1];
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mTextInstance = MTextFactory.connect(user, password, null);
final Folder folder = mTextInstance.getGroupPostbox();
final ReadOnlyListIterator it = folder.getTextDocumentInformation();
while (it.hasNext())
{
final TextDocumentInformation docInfo =
(TextDocumentInformation) it.next();
System.out.println(docInfo.getQualifiedDocumentName());
}
}
finally
{
System.out.println("Close the connection");
if (mTextInstance != null)
{
mTextInstance.close();
}
}
}
}
M/TEXT Interfaces 6.26 45

COMMON
2.2.4.24 How do I Display the Template Selection Dialog?
The de.kwsoft.mtext.api.client.MTextClient.showTemplateSelectionDialog() function
displays a template selection dialog that can be integrated in the customer’s own Java Swing
applications.
Internally, the dialog uses the
de.kwsoft.mtext.api.client.MTextClient.newTemplateSelectionPanel() function. This new
function generates a template selection panel, which can be integrated in the customer’s own
Java Swing applications.
The panel contains
• the template selection tree structure for projects,
• a section, in which the details of the selected templates are shown,
• and an input section for filters for the template tree.
If you call the template selection dialog via the M/TEXT Java API, a checkbox can be
displayed in the dialog that allows you to switch a filter on and off. The checkbox is made
visible via the templateSelectionShowUseFilter parameter (default: invisible). The
templateSelectionUseFilterCaption parameter can be used to specify a string that overrides
the checkbox default ("Filter templates using application data") (e.g. "Show only car insurance
templates").
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.client.TemplateSelectionPanel;
import de.kwsoft.mtext.api.DataBindingTemplate;
import de.kwsoft.mtext.api.MTextException;
/**
*
*/
public final class ShowTemplateSelectionDialog
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = "3084";
final String password = "demo";
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) mText.getConfigurationFactory();
final DataBindingTemplate template = mText.showTemplateSelectionDialog(
factory.newTemplateSelectionDialogConfiguration());
if (template == null)
{
System.out.println("Auswahl wurde abgebrochen");
}
else
{
System.out.println("Auswahl: " + template.getFullName());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
M/TEXT Interfaces 6.26 46

COMMON
}
}
System.exit(0);
}
}
:
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.client.TemplateSelectionPanel;
import de.kwsoft.mtext.api.DataBindingTemplate;
import de.kwsoft.mtext.api.MTextException;
import javax.swing.JComponent;
import javax.swing.JDialog;
import javax.swing.JOptionPane;
/**
*
*/
public final class ShowTemplateSelectionPanel
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = args[0];
final String password = args[1];
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final DataBindingTemplate template = getTemplate
("Anwendung auswählen",
mText.newTemplateSelectionPanel(null));
if (template == null)
{
System.out.println("Auswahl wurde abgebrochen");
}
else
M/TEXT Interfaces 6.26 47

COMMON
{
System.out.println("Auswahl: " + template.getFullName());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
/**
*
*/
public static DataBindingTemplate getTemplate(final String title,
final TemplateSelectionPanel templateSelectionPanel)
{
final JComponent component = (JComponent)
templateSelectionPanel.getControl();
final JOptionPane jop = new JOptionPane(component,
JOptionPane.QUESTION_MESSAGE,JOptionPane.OK_CANCEL_OPTION);
final JDialog dialog = jop.createDialog(title);
dialog.setVisible(true);
final Integer result = (Integer) jop.getValue();
dialog.dispose();
if (result != null && result.intValue() == JOptionPane.OK_OPTION)
{
return templateSelectionPanel.getSelection();
}
return null;
}
}
2.2.4.25 How do I Read the Project Template Search Tree?
The de.kwsoft.mtext.api.MText.getTemplateTree() function reads out the project template
search tree.
It delivers the root folder of the template search tree (de.kwsoft.mtext.api.SearchTreeRoot), via
which the sub-folders (de.kwsoft.mtext.api.SearchTreeFolder) and their contents (databindings)
can be accessed.
:
/*
* Class: TemplateSearchTreeSample
*
* File: TemplateSearchTreeSample.java
*
* Copyright (c) 2010 kühn & weyh Software GmbH
* Freiburg, Germany
* All rights reserved.
*
* This software is the confidential and proprietary information
* of kühn & weyh Software GmbH ("Confidential Information"). You
* shall not disclose such Confidential Information and shall use
* it only in accordance with the terms of the license agreement
* you entered into with kühn & weyh.
*
*
* Initial version: 19.10.2011
*/
package de.kwsoft.mtext.server;
import java.util.ListIterator;
import de.kwsoft.mtext.api.AndFilter;
M/TEXT Interfaces 6.26 48

COMMON
import de.kwsoft.mtext.api.Filter;
import de.kwsoft.mtext.api.FilterComparison;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.MTextRuntimeException;
import de.kwsoft.mtext.api.PropertySimpleFilter;
import de.kwsoft.mtext.api.ResourceInformation;
import de.kwsoft.mtext.api.SearchTreeFolder;
import de.kwsoft.mtext.api.SearchTreeRoot;
import de.kwsoft.mtext.api.server.MTextFactory;
/**
* Sample program which reads template search tree via M/TEXT Api
* and prints its contents on console. The program also shows how
* to use the search tree filtering.
*
* @author Petr Slaby
**/
public class TemplateSearchTreeSample {
/**
* Constructs a new instance of TemplateSerachTreeSample.
**/
public TemplateSearchTreeSample() {
super();
}
/**
* List a content of a search tree folder. Shows how to iterate through
* subfolders and resource lists
* .
* @param prefix Prefix to print on console in front of each line
* @param folder Folder to list
**/
private void list(String prefix, SearchTreeFolder folder) {
System.out.println(prefix + "-->" + folder.getName());
ListIterator<SearchTreeFolder> subfolders = folder.getSubFolders();
while(subfolders.hasNext()) {
list(prefix + " ", subfolders.next());
}
ListIterator<ResourceInformation> resources = folder.getResources();
while(resources.hasNext()) {
ResourceInformation resource = resources.next();
// ResourceInformation can be used to read and execute the data binding
// using mtext.createDocumentDataBinding(resource.getProjectName(),
resource.getFullName());
System.out.println(prefix + resource.getFullName());
}
}
/**
* List the full template search tree
**/
public void listTemplateSearchTree(MText mtext) {
listTemplateSearchTree(mtext, null);
}
/**
* List the template search tree. The tree contents is reduced
* by applying a filter on it.
*
* @param mtext A connected M/TEXT instance
* @param filter Filter to use
**/
public void listTemplateSearchTree(MText mtext, Filter filter) {
SearchTreeRoot tree = mtext.getTemplateTree();
tree.setFilter(filter); // Set the desired filter. A null value makes
sure that the search tree is not filtered.
System.out.println("Root");
ListIterator<SearchTreeFolder> subfolders = tree.getSubFolders();
while(subfolders.hasNext()) {
list(" ", subfolders.next());
}
}
/**
M/TEXT Interfaces 6.26 49

COMMON
* Program main entry point
* @param args User name and password
**/
public static void main(String[] args) {
if(args.length != 2) {
System.out.println("Usage: TemplateSearchTreeSample <user>
<password>");
System.exit(-1);
}
TemplateSearchTreeSample sample = new TemplateSearchTreeSample();
MText mtext;
try {
mtext = MTextFactory.connect(args[0], args[1], null);
System.out.println("Unfiltered Template Search Tree:");
sample.listTemplateSearchTree(mtext);
// Construct a filter which reduces the templates to those that have
// Metadata.Branch=Life and Metadata.DocumentType=Letter
// Note that the filter does not affect templates that were
// inserted into the tree as a manually configured list in the
workbench.
Filter filter = new AndFilter(new Filter[]{
new PropertySimpleFilter("Metadata.Branch",
FilterComparison.EQUAL, "Life"),
new PropertySimpleFilter("Metadata.DocumentType",
FilterComparison.EQUAL, "Letter"),
});
System.out.println();
System.out.println("Template Search Tree containing Letter templates
for Life:");
sample.listTemplateSearchTree(mtext, filter);
mtext.close();
}
catch (MTextException e) {
e.printStackTrace();
System.exit(-2);
}
catch (MTextRuntimeException e) {
e.printStackTrace();
System.exit(-2);
}
}
}
2.2.4.26 How do I Get the Metadata of a Document?
The de.kwsoft.mtext.api.DocumentInformation.getMetadata() function retrieves the
metadata fields of a document.
These are metadata fields ...
• that the document has received from the template (the databinding), upon which it is based,
i.e. the metadata fields that have been defined in the template as „accept in document“ and
„searchable“,
• that the document has received from a data model, i.e. the metadata fields that have been
defined in a data model as „searchable“,
• that were inserted in the document by the
de.kwsoft.mtext.api.Document.setUserDefinedProperties() function via the API.
You will find more information in the manual M/Workbench for M/TEXT - Administration
and Configuration.
M/TEXT Interfaces 6.26 50

COMMON
:
import de.kwsoft.mtext.api.Folder;
import de.kwsoft.mtext.api.MText;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.ReadOnlyListIterator;
import de.kwsoft.mtext.api.ResourceMetadata;
import de.kwsoft.mtext.api.TextDocumentInformation;
import de.kwsoft.mtext.api.client.MTextFactory;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
/**
*
*/
public final class GetMetadata
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MText mText = null;
try
{
final String user = "3084";
final String password = "demo";
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mText = MTextFactory.connect(user, password, null);
final Folder folder = mText.getDefaultFolder();
final ReadOnlyListIterator it = folder.getTextDocumentInformation();
while (it.hasNext())
{
final TextDocumentInformation info = (TextDocumentInformation)
it.next();
System.out.println(info.getQualifiedDocumentName());
final ResourceMetadata md = info.getMetadata();
final Iterator<String> keyIt = md.getKeyNames();
while (keyIt.hasNext())
{
final String key = keyIt.next();
System.out.print(" " + key + " = ");
final int n = md.getValueCount(key);
if (n == 1)
{
System.out.println(md.getSingleValue(key));
}
else
{
System.out.println(getValuesList(n, md.getValues(key)));
}
}
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
/**
*
*/
private static List<String> getValuesList(final int n, final
Iterator<String> it)
{
final List<String> result = new ArrayList<String>(n);
while (it.hasNext())
M/TEXT Interfaces 6.26 51

COMMON
{
result.add(it.next());
}
return result;
}
}
2.2.4.27 How do I Define an Additional Container for the
Results of M/TEXT Jobs?
The new de.kwsoft.mtext.api.OperationResult object is a container that accepts additional
results of executed tasks (edit, preview, print) in M/TEXT jobs.
Objects of this type are generated by the new factory functions
• de.kwsoft.mtext.api.client.ClientConfigurationFactory.newPreviewResult(),
• de.kwsoft.mtext.api.client.ClientConfigurationFactory.newEditDocumentResult,
• de.kwsoft.mtext.api.client.ClientConfigurationFactory..newPrintResult()
They are retrieved as the result in the new (transferred) functions
• de.kwsoft.mtext.api.client.ClientJob.explainDocument
• de.kwsoft.mtext.api.client.ClientJob.editDocument
• de.kwsoft.mtext.api.client.ClientJob.showDocumentPreview
:
import de.kwsoft.mtext.api.ChangeableDocumentContent;
import de.kwsoft.mtext.api.Job;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PrintResult;
import de.kwsoft.mtext.api.TemporaryTextDocument;
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import java.util.Iterator;
import java.util.Map;
/**
*
*/
public final class OperationResult
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = "3084";
final String password = "demo";
final String documentName = "Test";
final String projectName = "Brief";
System.out.println("Connect to MText ("
+ MTextFactory.class.getPackage().getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) mText.getConfigurationFactory();
Job job = mText.createJob();
job.begin();
final TemporaryTextDocument document = job.createTemporaryTextDocument(
M/TEXT Interfaces 6.26 52

COMMON
documentName, projectName, null);
final ChangeableDocumentContent docContent =
(ChangeableDocumentContent) document.getDocumentContent();
docContent.addTextLine(".OCL MSPLIT PRINT ORIG 01 SD0001 ON");
docContent.addTextLine("Firstline");
docContent.addTextLine("Second line");
final PrintResult printResult = factory.newPrintResult();
job.printDocument(document, "OMS", null, printResult);
document.close();
job.execute();
System.out.println("Print result size: " + printResult.size());
final Iterator<Map.Entry<String, Object>> it =
printResult.getEntries();
while (it.hasNext())
{
final Map.Entry<String, Object> entry = it.next();
System.out.println(entry.getKey() + " = " + entry.getValue());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
}
2.2.4.28 How do I set Document Metadata?
Document metadata are available within models and via the API.
Searchable metadata are offered for the document search via the function Folder.setFilter().
For a closed document (DocumentInformation information), they can be read via the
DocumentInformation.getMetadata() function.
For the already loaded document (Document interface), all document meta data (even the non
searchable ones) can be read via the Document.getMetadata() function and be changed in the
document via the Document.setMetadata() function.
The medatata are available via the API by the full path (up to the root of the next referenced
datamodel in uppercase letters. The name of the datamodel instance has to be used – not the
name of the datamodel.
With this, the former function setUserDefinedProperties to set User Defined
Properties is deprecated. In contrast to the former function all used metadata have
to be defined als template metadata (transferred to the document instance) or as
searchable data model nodes. With the new functions it is possible to process several
metadata at the same time.
..
..
MTextClient mtclient = null;
PersistentTextDocument persDoc = null;
ChangeableDocumentContent docCont = null;
mtclient = MTextFactory.connect(name, pwd, null); (1)
Job job = mtclient.createJob(); (2)
job.begin(); (3)
persDoc = job.createPersistentTextDocument("\\SAP\\RE\\TEST", null); (4)
docCont = (ChangeableDocumentContent)persDoc.getDocumentContent(); (5)
docCont.addLine.metaData(".DSC Test"); (6)
docCont.addLine("Das Dokument ist im Status **.MT_STATUS"); (6)
DocumentInformation docInfo = persDoc.getDocumentInformation(); (7)
M/TEXT Interfaces 6.26 53

COMMON
ResourceMetadata rmd = docInfo.getMetadata(); (8)
rmd.setValue("STATUS", "Entwurf"); (9)
persDoc.setMetadata(rmd); (10)
persDoc.save(); (11)
persDoc.close(); (12)
job.execute(); (13)
..
..
For this function one job is needed.
Explanations
(1) logging in with a valid user name and password
1. parameter = user name,
2. parameter = password,
3. parameter = optional properties
(2) creating the job
(3) defining the job's tasks
(4) creating a persistent text document:
1. parameter = document name and path,
2. parameter = a configuration object (optional)
(5) providing the modifiable document content
(6) adding a text line
(7) providing document information
(8) providing metadata out of the document information
(9) setting a new metadate:
1. parameter = name of the new metadate,
2. parameter = value/content of the new metadate
(10) setting metadata
(11) writing the text document into the database
(12) closing the text document
(13) executing the job
2.2.4.29 How do I import an mtxz Document?
With the de.kwsoft.mtext.api.Job.ImportDocument() you can import documents of different
formats. Use the sourceFormat parameter to define that a previously exported mtxz document
is imported.
:
M/TEXT Interfaces 6.26 54

COMMON
package de.kwsoft.test;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStream;
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.ConfigurationFactory;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
import de.kwsoft.mtext.api.server.MTextFactory;
import de.kwsoft.mtext.api.server.MTextServer;
import de.kwsoft.mtext.api.server.ServerJob;
public class ImportDocumentExample {
public static final String MTEXT_USER = "user";
public static final String MTEXT_PWD = "pwd";
public static final String SOURCE_DOCUMENT = "d:\\document1.mtxz";
public static final String DOCUMENT_NAME = "ImportDocumentName";
public static void main(String[] args) throws IOException {
MTextServer server = null;
InputStream stream = null;
try {
server = MTextFactory.connect(MTEXT_USER, MTEXT_PWD, null);
ServerJob job = server.createJob();
job.begin();
stream = new FileInputStream(SOURCE_DOCUMENT);
ConfigurationFactory configFactory = server.getConfigurationFactory();
Configuration config = configFactory.newImportDocumentConfiguration();
config.put(ConfigurationFactory.IMPORT_DOCUMENT_NAME, DOCUMENT_NAME);
PersistentTextDocument textDocument = job.importDocument(stream,
ConfigurationFactory.IMPORT_MIME_MTEXT_MTXZ, config);
textDocument.save();
textDocument.close();
job.execute();
} catch (MTextException ex) {
ex.printStackTrace();
} catch (FileNotFoundException e) {
e.printStackTrace();
} finally {
if(server != null && !server.isClosed()) {
server.close();
}
if(stream != null) {
stream.close();
}
}
}
}
2.2.4.30 How do I save key-value pairs from procedures in
editor and preview and retrieve them via API?
Via the set api key 'value' command in the model key-value pairs are saved. After being
edited in the editor or called in the preview these values can be retrieved via the API.
This command sets a key-value pair that can be retrieved via api when the execution of an editing
or preview job finishes.
For this purpose, a new parameter was introduced for the ClientJob#editDocument(),
ClientJob#explainDocument() and ClientJob#showDocumentPreview() methods. These
objects must be created via corresponding call to ClientConfiguration#newXXXResult().
After job execution, the result object contains the values set via the aformentioned procedure
command.
Example (EditResult.java)
M/TEXT Interfaces 6.26 55

COMMON
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.ClientJob;
import de.kwsoft.mtext.api.client.EditDocumentResult;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
import java.util.Iterator;
import java.util.Map;
/**
*
*/
public final class EditResult
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = "3084";
final String password = "demo";
final String documentName = "Dokument1";
System.out.println("Connect to MText ("+ MTextFactory.class.getPackage().
getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) mText.getConfigurationFactory();
ClientJob job = mText.createJob();
job.begin();
final PersistentTextDocument document = job.openTextDocument(documentName,
DocumentAccessMode.READ_WRITE, null);
final EditDocumentResult editResult = factory.newEditDocumentResult();
job.editDocument(document, null, editResult);
document.save();
document.close();
job.execute();
System.out.println("Edit result size: " + editResult.size());
final Iterator<Map.Entry<String, Object>> it = editResult.getEntries();
while (it.hasNext())
{
final Map.Entry<String, Object> entry = it.next();
System.out.println(entry.getKey() + " = " + entry.getValue());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
}
Example (ExplainResult.java)
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.ClientJob;
import de.kwsoft.mtext.api.client.EditDocumentResult;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
M/TEXT Interfaces 6.26 56

COMMON
import java.util.Iterator;
import java.util.Map;
/**
*
*/
public final class ExplainResult
{
/**
*
*/
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = "3084";
final String password = "demo";
final String documentName = "Dokument1";
System.out.println("Connect to MText ("+ MTextFactory.class.getPackage()
.getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final ClientConfigurationFactory factory = (ClientConfigurationFactory)
mText.getConfigurationFactory();
ClientJob job = mText.createJob();
job.begin();
final PersistentTextDocument document = job.openTextDocument
(documentName, DocumentAccessMode.READ_WRITE, null);
final EditDocumentResult editResult = factory.newEditDocumentResult();
job.explainDocument(document, null, editResult);
document.save();
document.close();
job.execute();
System.out.println("Edit result size: " + editResult.size());
final Iterator<Map.Entry<String, Object>> it = editResult.getEntries();
while (it.hasNext())
{
final Map.Entry<String, Object> entry = it.next();
System.out.println(entry.getKey() + " = " + entry.getValue());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
}
Example (PreviewResult)
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.ClientJob;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentTextDocument;
import java.util.Iterator;
import java.util.Map;
/**
*
*/
public final class PreviewResult
{
/**
*
*/
M/TEXT Interfaces 6.26 57

COMMON
public static void main(final String[] args) throws MTextException
{
MTextClient mText = null;
try
{
final String user = "3084";
final String password = "demo";
final String documentName = "Dokument1";
System.out.println("Connect to MText ("+ MTextFactory.class.getPackage()
.getImplementationVersion() + ')');
mText = (MTextClient) MTextFactory.connect(user, password, null);
final ClientConfigurationFactory factory =
(ClientConfigurationFactory) mText.getConfigurationFactory();
ClientJob job = mText.createJob();
job.begin();
final PersistentTextDocument document = job.openTextDocument(documentName,
DocumentAccessMode.SHARED_READ_ONLY, null);
final de.kwsoft.mtext.api.client.PreviewResult previewResult =
factory.newPreviewResult();
job.showDocumentPreview(document, null, previewResult);
document.close();
job.execute();
System.out.println("Preview result size: " + previewResult.size());
final Iterator<Map.Entry<String, Object>> it = previewResult.getEntries();
while (it.hasNext())
{
final Map.Entry<String, Object> entry = it.next();
System.out.println(entry.getKey() + " = " + entry.getValue());
}
}
finally
{
System.out.println("Close the connection");
if (mText != null)
{
mText.close();
}
}
}
}
2.2.4.31 What are the possibilities to deal with Document
Versioning via the API?
Via the API it is possible to get a list of existing document versions including username,
timestamp and description.
Initially, the document versioning is defined by the Versioning metadatum. Via the API the
versioning can be enabled/disabled for selected documents. Furthermore, selected document
versions can be rendered and printed on the base of the resources valid at the time of the
document version and they can be deleted.
For the document versioning feature via API the new methods isVersioning and setVersioning
on a PersistentDocument as well as isVersioning and getDocumentVersions on
DocumentInformation and new configuration options for printing in the ConfigurationFactory
have been introduced.
import de.kwsoft.mtext.api.ChangeableDocumentContent;
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.ConfigurationFactory;
import de.kwsoft.mtext.api.Document;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.DocumentContent;
import de.kwsoft.mtext.api.DocumentInformation;
import de.kwsoft.mtext.api.DocumentLine;
import de.kwsoft.mtext.api.DocumentLineIterator;
M/TEXT Interfaces 6.26 58

COMMON
import de.kwsoft.mtext.api.DocumentVersion;
import de.kwsoft.mtext.api.Job;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.PersistentDocument;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
/**
*
*/
public class Example
{
/**
*
*/
public static void main(final String[] args)
throws MTextException, InterruptedException
{
MTextClient mTextClient = null;
try
{
final String user = "3084";
final String password = "demo";
final String documentName = "Example";
final String project = "Brief";
mTextClient = MTextFactory.connect(user, password, null);
System.out.println("Creating document " + documentName);
Job job = mTextClient.createJob();
job.begin();
PersistentDocument document =
job.createPersistentTextDocument(documentName, project, null);
document.setVersioning(true);
document.setDocumentDescription("Initial version of document");
ChangeableDocumentContent docContent =
(ChangeableDocumentContent) document.getDocumentContent();
docContent.addTextLine("First line");
docContent.addTextLine("Second line");
document.save();
document.close();
job.execute();
Thread.sleep(1000);
System.out.println("Storing new version of document " + documentName
+ " (one second later)");
job = mTextClient.createJob();
job.begin();
document = job.openTextDocument(
documentName, DocumentAccessMode.READ_WRITE, null);
job.execute();
job = mTextClient.createJob();
job.begin();
job.assignDocument(document);
document.setDocumentDescription("Changed version of document");
docContent = (ChangeableDocumentContent) document.getDocumentContent();
docContent.addTextLine("Third line");
document.save();
System.out.println("Is versioned: " + document.isVersioning());
document.close();
job.execute();
System.out.println("Retrieving document versions");
final List<DocumentVersion> versions =
new ArrayList<DocumentVersion>();
job = mTextClient.createJob();
job.begin();
document = job.openTextDocument(
documentName, DocumentAccessMode.SHARED_READ_ONLY, null);
job.execute();
job = mTextClient.createJob();
job.begin();
job.assignDocument(document);
final DocumentInformation docInfo = document.getDocumentInformation();
M/TEXT Interfaces 6.26 59

COMMON
job.execute();
System.out.println("Is versioned: " + docInfo.isVersioning());
final Iterator<DocumentVersion> it = docInfo.getDocumentVersions();
while (it.hasNext())
{
final DocumentVersion documentVersion = it.next();
versions.add(documentVersion);
System.out.println(documentVersion.getVersionId() + ": "
+ documentVersion.getCreationTimestamp());
}
System.out.println("Showing document content for all versions");
for (DocumentVersion documentVersion : versions)
{
showDocumentContent(mTextClient, documentName, documentVersion);
}
// System.out.println("Deleting document " + documentName);
// job = mTextClient.createJob();
// job.begin();
// job.deletePersistentTextDocument(documentName, null);
// job.execute();
}
finally
{
if (mTextClient != null)
{
mTextClient.close();
}
}
}
/**
*
*/
private static void showDocumentContent(final MTextClient mTextClient,
final String documentName, final DocumentVersion version)
throws MTextException
{
Job job = mTextClient.createJob();
job.begin();
final Configuration conf =
job.getConfigurationFactory().newOpenTextDocumentConfiguration();
conf.put(ConfigurationFactory.DOCUMENT_VERSION, version);
final Document document = job.openTextDocument(
documentName, DocumentAccessMode.SHARED_READ_ONLY, conf);
job.execute();
job = mTextClient.createJob();
job.begin();
job.assignDocument(document);
final DocumentContent documentContent = document.getDocumentContent();
final DocumentLineIterator documentLineIterator =
documentContent.getDocumentLineIterator();
System.out.println("Document version " + version.getVersionId());
while (documentLineIterator.hasNext())
{
final DocumentLine documentLine = (DocumentLine)
documentLineIterator.next();
System.out.println(" " + documentLine.toString());
}
System.out.println();
document.close();
job.execute();
}
}
2.2.4.32 How do I Assign a Role to a Task in the Document?
Direct access to M/USER data is possible via the M/TEXT Java API.
M/TEXT Interfaces 6.26 60

COMMON
You may want to do this, say, when you wish to make a document dynamic via metadata and
#done modules. You can then assign different roles to the document in accordance with its
status. The transition from one status to the next is via #done modules, in which the relevant
roles are located.
You will find more information in the „#Done modules“ chapter of the Mmanual 'M/TEXT
Classic - Text administration'.
The M/TEXT Java API provides different methods to facilitate the necessary access to the M/USER
data. Initial access to the user data is provided via the MText interface. The MTextClient and
MTextServer interfaces extend the MText interface and thus inherit the methods.
The MTextUser interface provides various getter methods to access the user information, e.g.
LastName, FirstName or Email.
The M/User roles and attributes of the user can also be accessed.
The methods are read only – thus it is not possible to manipulate the M/USER data via
the M/TEXT Java API.
ReadOnlyListIterator<MTextUser> mtextUsers = server.getMTextUsers();
while(mtextUsers.hasNext()) {
MTextUser user = mtextUsers.next();
if(user.getLastName() != null && !user.getLastName().isEmpty()) {
if(user.getLastName().equalsIgnoreCase("SMITH")) {
String guid = user.getGuid();^
}
}
}
2.2.4.33 How do I split one xml data file in several xml files?
Via the splitDataSource method on a client of server instance of the Mtext interface
it is possible to generate several xml files out of one on the basis of certain rules. The
parameters are the not yet splitted data stream, the reference to the data splitting object and a
DataSourceAction callback.
This DataSourceAction callback is an interface which is created by the customer according to
his needs. He can use the runWithDataSource method which is called for each splitted element
and gets a splitted XML file as parameter..
2.2.4.34 How do I find the M/OMS Document belonging to a
M/TEXT Document?
When a document is transferred from M/TEXT to the M/OMS system via an OMS destination, a
new input document data record will be created for said document in M/OMS. This is the case
whether the document was printed using the M/TEXT Editor or opened within the program using
the print function (via the M/TEXT Java API).
The input document will then be split in M/OMS into one or more split documents.
The input document and the split document(s) are connected in M/OMS. Each has its own ID,
which can be used to find the data records in the M/OMS Java API and access said data records.
Details on the data model or access options in M/OMS can be found in the manual
'Configuring and Administrating of M/OMS'.
M/TEXT Interfaces 6.26 61

COMMON
The M/TEXT Java API allows the user to read the input document IDs in M/OMS that were created
when the M/TEXT document was transferred to an OMS destination.
A typical use case for this function is deletion of a document in M/OMS using the
M/OMS API.
The function de.kwsoft.mtext.api.TextDocumentInformation.getPrintoutInformation()
delivers a descriptive structure which allows the user to access the M/TEXT document's metadata
for all expressions.
PersistentTextDocument doc = ...;
TextDocumentInformation tdi = (TextDocumentInformation)
doc.getDocumentInformation();
int num = 0;
System.out.println("Last printed: " + tdi.getLastPrintedTimestamp());
System.out.println("Printout information:");
for (ReadOnlyListIterator<PrintoutInformation> i =
tdi.getPrintoutInformation(); i.hasNext();){
System.out.println("Printout " + (num++) + ":");
PrintoutInformation pi = i.next();
for (String propName: pi.getPropertyNames()) {
System.out.println(" " + propName + ": " +
pi.getProperty(propName));
}
}
The example above would have an output similar to:
Last printed: 2014-01-21 15:08:22.867
Printout information:
Printout 0:
InputId: 3
Printout 1:
InputId: 4
As you can see, the meta-information on printing was accessed as a number of key value pairs.
This API allows additional/other post processor implementations, separate from the M/OMS Post
Processor, to archive additional or other metadata for document tracking within the M/TEXT
document.
The printout information will also be displayed in the document's PROPERTIES dialog in
M/TEXT Editor.
2.2.4.35 How do I Print an MFD via M/OMS locally?
The M/TEXT API allows the retrieval of a formatted document (MFD) from M/OMS
(Job.openMomsMfdDocument) and to print it on a local printer (ClientJob.printDataOnLocalPrinter).
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.DocumentAccessMode;
import de.kwsoft.mtext.api.MTextException;
import de.kwsoft.mtext.api.MomsMfdDocument;
import de.kwsoft.mtext.api.PersistentTextDocument;
import de.kwsoft.mtext.api.client.ClientConfigurationFactory;
import de.kwsoft.mtext.api.client.ClientJob;
import de.kwsoft.mtext.api.client.MTextClient;
import de.kwsoft.mtext.api.client.MTextFactory;
public class PrintDocument
{
M/TEXT Interfaces 6.26 62

COMMON
/**
* print a document on the standard mtext printer
* @param args Command line arguments<br>
* args[0] = name<br>
* args[1] = password<br>
* args[2] = splitId<br>
**/
public static void main(String[] args)
{
//initializations
MTextClient client = null;
ClientJob job = null;
PersistentTextDocument textDocument = null;
final String name = args[0];
final String pwd = args[1];
final long splitId = Integer.parseInt(args[2]);
try
{
//connect to server
client = MTextFactory.connect(name, pwd, null);
//create job
job = client.createJob();
//begin job
job.begin();
ClientConfigurationFactory factory = (ClientConfigurationFactory)
client.getConfigurationFactory();
Configuration conf = factory.newPrintLocalMomsMfdDocumentConfiguration();
conf.put("localMfdPrintSuccessState", "145");
conf.put("localMfdPrintErrorState", "146");
MomsMfdDocument mfd = job.openMomsMfdDocument(splitId, null);
//print document
job.printDataOnLocalPrinter(mfd, "Xerox Phaser 3500 PCL 6", conf);
//execute job
job.execute();
//M/Text exception occured
}catch(MTextException mte)
{
System.out.println("Can´t print the document!");
mte.printStackTrace();
}
//close the client
finally
{
if(client != null)
client.close();
}
}
}
The openMomsMfdDocument function can be used to retrieve an MFD stored in M/OMS,
which is addressed by a moms:<split_id> document name parameter. As a result you get a
MomsMfdDocument, containing the splitId and the MFD content.
The printDataOnLocalPrinter function of the M/TEXT Client Job retrieves an MomsMfdDocument
as an input parameter.
Optional configuration settings can be enabled in the object retrieved via
ClientConfigurationFactory.newPrintLocalMomsMfdDocumentConfiguration().
There it is also possible to set a printSuccessState and printErrorState configuration option that can
be used to set the state of the split document in M/OMS in case of success or error.
M/TEXT Interfaces 6.26 63

COMMON
2.2.4.36 How do I Sort a Document List?
The Folder interface represents an M/TEXT folder which can contain sub folders, text
documents and model documents.
Use the sort method to sort the list by a selected field:
sort(SortingOrderField sortBy, boolean ascending)
The default collation order depends on the configuration of the database resp. the
application server.
2.2.4.37 How to enable of a consistent Resource State in Job
Exection?
A timestamp has been introduced on job and connection level.
• The configuration parameter resourceTimestamp ensures that a version of all resources
activated prior to the specified point in time is used.
This parameter is only valid for server jobs.
• On M/TEXT connection level the setResourceTimestamp method is used as job level timestamp
for all jobs created in the connection (see section "Parameters in the config.properties file for
calling the M/TEXT Batch Processor" in the manual 'Serie M/ Tools').
For more information see the M/TEXT Server java doc.
2.2.5 M/TEXT Exceptions
In the following tables you will find a list of the most important Java Exceptions that might appear
while working with M/TEXT. The explanations also mention the possible error causes.
The complete documentation of M/TEXT Exceptions can be found in the JavaDoc in the
assembled directory \target\bin\API\mtext-api\javadoc\api or on kwconnect.
2.2.5.1 Possible Exceptions during Job Execution
If the execution of a job fails in the method job.execute() , the JobExecutionException
will be thrown. You can obtain the reason or reasons of the failure through the method
JobExecutionException.getReasons().
Exceptions refering to problems with managing documents (like open, create or save documents)
inherit from the class DocumentException. For each of these exceptions you can obtain the
detailed reason of failure by calling its method getReasons().
M/TEXT Interfaces 6.26 64

COMMON
JobExecutionException()
Exception Explanation
DocumentAlreadyExistsException The exception will be reported, when a document that should be
created in create, save, copy or rename tasks, already exists and so the
required operation cannot be done.
DocumentChangedException A document is opened in Transportable format, although the
document content stored in the database has been changed in the
meantime.
DocumentCloseException A document cannot be closed.
This exception is reported if an application tries to close a document,
but does not hold the document lock. In reality, this can happen only if
an administrator unlocks or deletes a document in ControlCenter while
it is open by an application and the application tries to close it later on.
DocumentCopyException A document cannot be copied.
The exact reason of the failure can be obtained through the method
DocumentCopyException.getReasons(). Possible reasons are
InvalidDocumentPasswordException (source document is password
protected), DocumentAlreadyExistsException (target document
already exists), InsufficientRightsException (insufficient rights
to open the source document or to write the target document),
DocumentNotFoundException (source document does not exist) and
FolderNotFoundException (source or target folder does not exist).
DocumentCreateException A document cannot be created.
The exact reason of the failure can be obtained through the method
DocumentCreateException.getReasons(). Possible reasons are
DocumentAlreadyExistsException, InsufficientRightsException and
FolderNotFoundException).
DocumentDeleteException A document cannot be deleted.
The exact reason of the failure can be obtained through the method
DocumentDeleteException.getReasons(). Possible reasons are
InvalidDocumentPasswordException, InsufficientRightsException,
DocumentNotFoundException and FolderNotFoundException).
DocumentLockedException A document is locked and cannot be opened, deleted, renamed, etc.
DocumentNotFoundException A document is not found and so cannot be opened, deleted, renamed,
etc.
DocumentOpenException A Document cannot be opened.
The exact reason of the failure can be obtained through the method
DocumentOpenException.getReasons(). Possible reasons are
InvalidDocumentPasswordException, InsufficientRightsException,
DocumentLockedException (the document is locked and cannot be
opened in read/write mode), DocumentNotFoundException and
FolderNotFoundException).
DocumentPrintException A document cannot be printed, eg. for formatting problems appear or
variables are missing.
The reason of the failure can be obtained through the method
getReasons(). There are two categories of the failure reason –
formatting problems are reported through exceptions inheriting from
FormattingFailedException, problems with the physical printing (e.g. if
OMS cannot be reached) are reported through exceptions inheriting
from PrintingFailedException.
For more information see under Section 2.2.5.2, “Possible
Exceptions during Document Printing”.
M/TEXT Interfaces 6.26 65

COMMON
JobExecutionException()
Exception Explanation
DocumentRenameException A document cannot be renamed.
The exact reason of the failure can be obtained through the method
DocumentRenameException.getReasons(). Possible reasons are
InvalidDocumentPasswordException (source document is password
protected), DocumentAlreadyExistsException (target document
already exists), InsufficientRightsException (insufficient rights
to open the source document or to write the target document),
DocumentLockedException (source document is currently opened in
read/write mode), DocumentNotFoundException (source document
does not exist) and FolderNotFoundException (source or target folder
does not exist).
DocumentSaveException A document cannot be saved.
This exception is reported if an application tries to save a document,
but does not hold the document lock. In reality, this can happen only if
an administrator unlocks or deletes a document in ControlCenter while
it is open by an application and the application tries to save it later on.
DocumentTransportedException This exception is thrown in many places in the API. It is thrown
when you edit a document that has already been converted to a
Transportable format and is thus protected.
DocumentUnlockException Unlocking on the server was not successful.
InsufficientRightsException This is an exception that will be reported after the execution of a job.
It is a reason inside various exceptions like DocumentOpenException,
DocumentPrintException,... The exception will be reported, when not
enough rights for the operation.
InvalidDocumentPasswordExceptionThe password supplied for opening a document is incorrect.
MTextClientDocumentException This exception is the base class for all client exceptions. It is reported
as reason of the client execution failure if none of the following
specialized exceptions apply.
MTextClientExplainException A problem occurs when opening the explain view of a document.
(subclass of MtextClientDocumentException)
MTextClientLocalPrintException A problem occurs when printing a document to a local printer.
(subclass of MtextClientDocumentException)
MTextClientPreviewException A problem occurs when opening the preview of a document.
(subclass of MtextClientDocumentException)
As mentioned in the previous table, the detailed description of the problem of the exceptions
related to document manipulation can be obtained through their method getReasons(). The
detailed exception reasons are described in the following table.
Exceptions reported as reasons of document related failures
Exception Explanation
DocumentAlreadyExistsException The exception will be reported, when a document that should be
created in create, save, copy or rename tasks, already exists and so the
required operation cannot be done.
DocumentLockedException A document is locked and cannot be opened, deleted, renamed, etc.
DocumentNotFoundException A document is not found and so cannot be opened, deleted, renamed,
etc.
InsufficientRightsException This is an exception that will be reported after the execution of a job. It
is a reason inside various exceptions like DocumentOpenException,
M/TEXT Interfaces 6.26 66

COMMON
Exceptions reported as reasons of document related failures
Exception Explanation
DocumentPrintException,... The exception will be reported, when not
enough rights for the operation.
InvalidDocumentPasswordExceptionThe password supplied for opening a document is incorrect.
2.2.5.2 Possible Exceptions during Document Printing
While executing a job printing problems might appear. In this case the reason contained in
JobExecutionException is a DocumentPrintException.
The DocumentPrintException contains the detailed description of the problem. There
are two problem categories. Exceptions caused by an error during formatting inherit from
FormattingFailedException, exceptions caused by an error when the formatted document was
physically printed or sent to OMS inherit from PrintingFailedException.
The following list of exceptions also contains the possible error causes.
DocumentPrintException()
Exception Explanation
CommandParameterOutOfRangeException A document could not be formatted because an
invalid command was encountered in the document
or one of its models. The command was invalid
because one of its parameters was out of the range
allowed by M/TEXT.
ForcedEndOfJobException A document could not be formatted because
of a forced end of job (M/TEXT command .EOJ
ERRPRINT).
IncludedDocumentInvalidPasswordException A document could not be formatted because the
password to open a document is invalid.
IncludedDocumentNotFoundException A document could not be formatted because a
document specified in include command could not
be found.
InternalErrorException A document could not be formatted because an
internal formatter error occured.
InternalLibraryNotFoundException A document could not be formatted because the
formater was unable to load the internal library.
InternalLimitReachedException A document could not be formatted because one
of the M/TEXT internal limits has been reached. The
corresponding exception will indicate which limits
are concerned exactly.
InvalidCommandException A document could not be formatted because of an
invalid command encountered in the document or
one of its models.
InvalidDocumentLevelCommandException A document could not be formatted as it contained
a command which may be used only in models.
InvalidModelParameterException A document could not be formatted because a
model parameter contained an unexpected value.
The exception is generated by a .CHK or .MSG
command in the model.
InvalidVariableNameException A document could not be formatted because a
command or text line contained an invalid M/TEXT
variable name.
M/TEXT Interfaces 6.26 67

COMMON
DocumentPrintException()
Exception Explanation
ModelNotFoundException A document could not be formatted because of a
missing model.
PrintingFailedException A document was formatted correctly, but there was
an error when it was physically printed or being sent
to M/OMS.
ProgramExecutionException A document could not be formatted because a call
of an external program failed.
VariableValueNotEuropeanDateException A document could not be formatted because a check
that a variable contains a valid date in format yyyy-
mm-dd failed.
2.2.5.3 Folder-Exceptions
The following list of folder exceptions is independent of the job execution. These exceptions are
declared and directly thrown from the folder administration methods where they might appear
(e.g. AbstractFolder.createSubfolder()).
FolderException()
Exception Explanation
FolderCreationException A folder cannot be created.
FolderDeletionException (This exception is the base class of all exceptions, which can occur
during deleting a folder.)
FolderAlreadyDeletedException A folder that should be deleted does not exist any more.
FolderNotEmptyException A non empty folder is asked to be deleted.
FolderNotFoundException A folder does not exist. This exception can be also contained in reasons
of exceptions like DocumentOpenException.
2.2.6 M/TEXT Editor: Callback Mechanisms
This chapter describes Java callbacks.
2.2.6.1 General
This option is available for integrating the user-specific code while using the M/TEXT Editor:
• Java callbacks
A Java class (Editor Extension) can be called up via a callback mechanism before and after actions
in the editor methods.
M/TEXT Interfaces 6.26 68

COMMON
2.2.6.2 Editor extensions
The Java editor of M/TEXT supports various callbacks, via which user-specific classes can be
integrated into the editor. These editor extensions are made known to the runtime system via
a Java service provider. To be able to include a user-specific class as an editor extension in the
editor, the following requirements must be met:
2.2.6.2.1 Extension implementation class
The class must implement the interface de.kwsoft.mtext.api.editor.EditorExtensionListener.
The individual methods of this class are then called up additionally as extensions of the functions
already existing in the editor, at a precisely specified time. During the call, the methods are
assigned an instance of the class de.kwsoft.mtext.api.editor.EditorContext, using which the class
can then access the document and its content.
Methods Time when the call is made
afterDocumentOpened After opening a document in the editor
beforeDocumentSaved Directly before saving a document
beforeDocumentClosed Directly before closing the document
register After creating an instance of an object of this class
unregister Before the final closure of the editor window
In both methods beforeDocumentClosed and beforeDocumentSaved an
OperationFailedException may be thrown in the callback. When this exception is thrown,
the icon to be displayed in the MessageBox can be selected:
NONE, INFORMATION, QUESTION, WARNING, ERROR
2.2.6.2.2 Implementation of the service provider
To be able to create an instance of the described class, a class, which implements the interface
de.kwsoft.mtext.api.editor.EditorExtensionServiceProvider and owns a default constructor (without
parameters), must be present. The method newEditorExtensionListener() is called up by the editor
in order to create a new instance of the extension class when needed.
2.2.6.2.3 Register the service provider
In the Jar file, which contains the class file of the class, which in turn
implements the interface EditorExtensionServiceProvider, a file named
de.kwsoft.mtext.api.editor.EditorExtensionServiceProvider, which contains the complete name of this
class, must be present in the folder META-INF/services.
If more than one editor extension service provider is to be used, more than one class can be
named in this file; one per line.
Example for the file META-INF/services/
de.kwsoft.mtext.api.editor.EditorExtensionServiceProvider
de.example.mtext.editor.callbacks.MyEditorExtensionProvider
M/TEXT Interfaces 6.26 69

COMMON
2.2.7 M/TEXT Offline Client: Callback Mechanisms
This chapter describes the additional callback mechanisms of the Offline Client.
2.2.7.1 General
When using the M/TEXT Offline Client, you can implement two additional callback interfaces
alongside the M/TEXT Editor callback mechanism. These clients will be called when synchronizing
the offline client with the M/TEXT Server.
2.2.7.2 Synchronization callbacks
In order for the M/TEXT Offline Client to work offline, resources are synchronized between the
offline client and the M/TEXT Server in both directions during a connection:
• resources that have been changed on the M/TEXT Server are copied to the client so that they
will be available offline.
• documents created or modified on the offline client are synchronized on the Server.
It is possible to add customer specific callbacks to this second synchronization step. The
following functions are available:
• for each document, the callback method can be used before synchronization to determine
whether or not the document should be synchronized (SynchronizationCallback)
• actions can be carried out via a callback method for each successfully synchronized document
(SynchronizationResultCallback)
Both of these functions are implemented in their own separate callback class, and announced to
the runtime system via a Java Service Provider. In order to embed user specific callbacks into the
synchronization process, the following prerequisites must be met:
2.2.7.2.1 Implementation class SynchronizationCallback
If this callback is to be implemented, the callback class must implement the interface
de.kwsoft.mtext.api.offline.briefcase.SynchronizationCallback.
Method Task
beforeSynchronizeDocument Decide whether or not the document is to be synchronized and
return the answer as a return value
2.2.7.2.2 Implementation class SynchronizationResultCallback
If this callback is to be implemented, the callback class must implement the interface
de.kwsoft.mtext.api.offline.briefcase.SynchronizationResultCallback.
M/TEXT Interfaces 6.26 70

COMMON
Method Task
afterSynchronizeDocument Carry out customer specific tasks
2.2.7.2.3 Service provider implementation
It is possible to implement both of these callback classes or only one of them. In order to
generate callback implementation instances, a service provider class must exist to implement
the interface de.kwsoft.mtext.api.offline.briefcase.BriefcaseCallbackServiceProvider. The class must
have a default constructor (without parameters). The methods newSynchronizationCallback() and
newSynchronizationResultCallback() are called using the briefcase synchronization mechanism in
order to create new instances of the callback classes as needed.
2.2.7.2.4 Service provider registration
The Jar file containing the class file of the service provider to be connected must contain a file
named de.kwsoft.mtext.api.offline.briefcase.BriefcaseCallbackServiceProvider in the META-INF/services
directory. This file contains the fully qualified name of the service provider class. If you wish to
make use of more than one service provider for briefcase synchronization callbacks, you can
name more than one class in this file - one class per line.
File exampleMETA-INF/services/
de.kwsoft.mtext.api.offline.briefcase.BriefcaseCallbackServiceProvider
de.example.mtext.editor.callbacks.MyBriefcaseCallbackServiceProvider
2.3 Printer Specific Metadata in Output
Media
2.3.1 M/TEXT Destinations
Some print formats transport printer specific information for the target printer, for example the
desired paper tray or the type of paper to be used. This information is configured in the M/TEXT
Destination.
The destination contains all information and processing methods the System requires to format
a document and prepare it for a target printer or target system. In particular, this includes the
renderer's configuration, which determines the format for the output file and applies format
specific settings:
M/TEXT Interfaces 6.26 71

COMMON
Figure 2.1. Simplified model of the destination, renderer, and PrinterInfoProvider
Some file formats support transport of printer specific information, such as the announcement
of the type of paper/input paper tray and output paper tray. This information must be available
to the M/TEXT Renderer components in order to be adopted by the output medium.
This information can be transferred to the M/TEXT Renderer in M/Workbench directly, by using
the renderer settings for the destination in question. Once this printer specific information is
entered, the renderer (and through it the destination) is linked to the printer. The following
configuration is possible and indeed useful for central printing, as it is usually the case that only a
small number of output targets are in use; a destination can thus be configured for each output
target:
Figure 2.2. Configuration of printer specific information within the renderer
For other use cases, such as decentralized printing, the printing process must be prepared for a
large number of printers. For this use case, a destination can be kept independent of the printer
by providing the destination with a PrinterInfoProvider. A PrinterInfoProvider is a Java class
that is able to provide printer specific information on a specific printer. The information for the
named printer is pulled, for example, from a centrally maintained database.
M/TEXT Interfaces 6.26 72

COMMON
Figure 2.3. Configuring printer specific information using a PrinterInfoProvider
This allows one destination to provide printer specific information for a large variety of printers.
2.3.2 Using a PrinterInfoProvider
This chapter describes the standard or custom implementation of a printer info provider.
2.3.2.1 Individual implementation for the PrinterInfoProvider
Interface
If a company has a central printer database that is to be used to provide printer specific
information, and if this database can be accessed using a Java class, then an individual
implementation of the PrinterInfoProvider Interface can be created and added to the Serie M/
Deployment as a customer specific component.
You will find more information about adding client specific Java classes in the chapter
"Embedding Customer Specific JAR Files in the EAR Server" in the 'Installation Guide'.
The Java class in question is then executed in the Serie M/ System's application
server at the time of rendering. It must be able to implement the interface
de.kwsoft.mtext.format.ext.PrinterInfoProvider, and be able to deliver printer specific
information on the printer name provided at runtime. The class has full access to all resources
provided to the Serie M/ Server's JEE runtime system, including configured JDBC data sources,
allowing it, for example, to stop a JDBC database query.
2.3.2.2 Standard Implementation of the PrinterInfoProvider
There is a simple standard implementation of the PrinterInfoProvider available in the Serie M/
System. It can be used when there is no available access to a central printer database, and the
printer information is to be maintained centrally within a XML file. This XML file is saved in the
Serie M/ Resource Store.
To make use of the default PrinterInfoProvider, follow the instructions below:
1. In the M/TEXT Configuration, mtext.conf.xml, add the relevant destination for the
PrinterInfoProvider (right click on Destination/Add PrinterInfoProvider).
M/TEXT Interfaces 6.26 73

COMMON
2. Add the XML file containing the printer information to the workspace, for example in the
Configuration project. You can create an example file using the wizard (Right click on the
configuration project New/Other…/Printerinfo Configuration).
3. Propagate/activate the changed configuration and the file with printer information to the
Serie M/ Server.
2.3.3 Typical Use Cases
Figure 2.4. Typical printing methods in M/TEXT
The image above is a schematic look at three typical processing methods for printing output via
the decentralized M/TEXT Editors.
For centralized printing, documents are handed over from M/TEXT Editor (or integrated
applications via API), and are directed to central output channels such as central printers or
centrally controlled e-mail, fax, portal or other task options.
If the documents are not to be printed in a centralized process, there are two variations available,
depending on the circumstances.
• Variation 1: Printing is prepared from the M/TEXT Editor via M/OMS and then carried out on
the desired (decentralized) printer via a spooling system. In this option, the actual print data
stream (e.g. PCL) is created by M/OMS (and/or the M/TEXT PCL Renderer).
• Variation 2: Printing is carried out directly from the M/TEXT Editor using the Windows printer
driver. Printing takes place using the locally installed printer. In this option, the actual print
data stream (e.g. PCL) is created by the Windows printer driver.
2.3.3.1 Centralized Printing
Centralized printing is usually prepared using a M/OMS stack, that is the printing information is
prepared by the M/OMS stack and then, if applicable, sent to the central printer.
M/TEXT Interfaces 6.26 74

COMMON
Usually, a destination is used to create the print file(s). Tray mapping is configured in this
destination.
2.3.3.2 Decentralized Printing (local or M/OMS)
In order to output a document to a decentralized printer, generally a printer selection dialog
is displayed in the M/TEXT Editor. This dialog provides information as to which printer is to
print the document. The M/TEXT Editor then writes this printer name to the M/TEXT System
variable MT-PRINTER-NAME, belonging to the document to be printed, and it is thus available for
additional processing.
After this, the two variations of decentralized printing go their separate ways.
• Variation 1: Indirect, decentralized printing via a central M/OMS
When using decentralized printing via M/OMS, the documents to be printed are transferred
from the M/TEXT Editor to M/OMS via an OMS Destination. An online stack, configured for
decentralized printing, receives the documents in M/OMS.
A destination with a configured PrinterInfoProvider is used at this point, in order to prepare
the decentralized printing process centrally in M/OMS in such a way that printer specific
information can flow into the output medium. This destination provides the printer specific
information to the renderer for the target printer name transferred to the system.
• Variation 2: Direct decentralized printing via the printer driver: Local printing in M/TEXT is
always controlled via the destination named preview. This destination is configured centrally via
the file mtext.conf.xml , and used for all M/TEXT Editor instances. For this reason, there are no
direct printer specific configurations undertaken in this destination.
Instead, for local printing, there is the option of defining tray mappings for local printers
yourself, by using the Editor configuration.
Alternatively, a PrinterInfoProvider can be configured in the preview destination to make printer
metadata available programmatically. The PrinterInfoProvider (Destination preview) is also
executed on the M/TEXT Server for local printing.
2.3.4 Individual implementation for the
PrinterInfoProvider Interface
PrinterInfoProvider Interface implementations are called using a printer name and must be able
to map the names of logical input and output trays onto physical, printer specific identifiers.
There are two methods that must be implemented.
• One method transforms the logical name of a type of paper for a certain printer into a
physical, printer specific identifier.
• The other method transforms the logical name of an output tray for a certain printer into a
physical, printer specific identifier.
You will find a description of the PrinterInfoProvider Interface in the Javadoc API
Documentation "FormatterExtensions".
M/TEXT Interfaces 6.26 75

COMMON
2.4 SAP Integration
There are a variety of techniques and procedures available for connecting the Serie M/ to SAP
systems. The variation to be used in a particular use case must be determined together with the
customer during a detailed concept phase. The variations available are described in detail below.
®
kwsoft 's preferred method is the webservice call with data XML.
2.4.1 Webservice call with data XML
Communication from SAP to the Serie M/ takes place via webservice call from the ABAP code.
Data is transferred in an XML data stream. The procedure calls the Serie M/ integration adapter
webservice.
The functions provided by the ABAP framework make it simple to call the webservice function
and to transform SAP data into XML within the ABAP applications: Webservice WSDL is imported
one time via the SE80 transaction. 'create object' can be used to create Service Consumer Proxy
instances, whose methods are called via 'call method proxy->…' The 'transformation' function
transforms the SAP data to XML.
Webservice call with data XYML from ABAB code
®
Many kwsoft customers use and appreciate this connection method:
For document creation from SAP, data acquisition (data supply for the M/TEXT document) is
relatively easy to implement. SAP transfers the data required by the document in the form of an
M/TEXT Interfaces 6.26 76

COMMON
XML data stream to the creation function. This transfer is done as a push data supply (transfer
of required data at creation). Data provision as with push data supply is possible provided the
template has already been specified in SAP and the application can access the information
regarding which data is required for which template. If this information is not available in
the application, or if the template is to be specified by the editor (through integration with
M/TEXT template selection), it is possible to outsource the information on the required data
to the textservice in the form of template metadata. By querying and evaluating the template
metadata, the application is once again able to collect the required data before document
creation, and to provide it as with the push data supply process.
As an alternative, or in addition to the push data supply, you can also make use of pull data
supply scenarios (looking up required data during creation/editing). This is done by calling
relevant SAP-BAPI functions for data acquisition. The functions can be called from Java using
encapsulation via the SAP Java Connector, and can thus be integrated into the M/TEXT models
(see Section 3.3, “Calling up Java Classes from M/TEXT”). If the process requires key arguments
to be manually entered for data acquisition during document editing, then model dialogs can be
used that are upstream from the data access.
Interactive editing scenarios, such as template selection display and use of the Editor for
document editing, are realized through integration of M/TEXT Daemon Clients in SAP. From
a technical standpoint, the integration is simple and only loosely linked: for calling the client,
only one M/TEXT Integration Adapter Webservice interface function is required from SAP (e.g.
EditDocument). The items transferred are the document ID of the desired document and the
client's symbolic identifier on which the Editor is to be opened. The activation of the Editor on the
addressed client takes place automatically via the webservice, which sends a JMS message (see
Section 2.6, “The M/TEXT Daemon Client”).
The Serie M/ interfaces and document workflow are designed to allow for optimal integration
into the SAP system's leading workflow. In aid of this, the interface functions deliver unique
document IDs, which are saved in the SAP application within the context of the relevant business
process as a 'document handle', and can be used to call additional document operations from
the SAP system.
Examples
• the creation of an entry in a company inbox, after the status transition rule in M/TEXT
has marked the document after editing as 'requires checking' and assigned the
document to a user
• opening an intermediate document (editing interrupted, saved as a draft) for
continued editing
• updating of data or metadata for an intermediate document after changing the
relevant data in SAP
• transfer of 'stockpiled' documents created during the business process to M/OMS
for finalization, once the business process has reached a status that allows for
finalization
• canceling a document after controlled cancellation of the associated business
process, and more
For realizing batch scenarios with very high volume, the M/TEXT batch processor can be used as
an alternative to a webservice call for every document. The batch is split into two parts:
1. SAP specialist application for providing/exporting the required document data
2. M/TEXT batch processor for processing the exported data (see section "The M/TEXT Batch
Processor" in the manual 'Serie M/ Tools').
M/TEXT Interfaces 6.26 77

COMMON
2.4.1.1 SAPGOF/OTF: M/OMS Input X
The M/OMS Input X module is used to import pre-formatted documents in a variety of formats
not created by M/TEXT (AFP, PCL, PDF, and more), to M/OMS, where they can be processed (along
with M/TEXT Documents if required). This means that SAPGOF/OTF format documents can also
be processed.
M/OMS Input X is not part of the product package. The description of processing
options for SAPGOF/OTF is provided in the interest of completeness.
OTF documents are already formatted. The document already has a complete layout and
description, e.g. including the number of columns/rows and positions of individual elements.
There is no need to process the document using M/TEXT. These files are imported into M/OMS
using the M/OMS Input X module and optimized/processed there. This data can be used to
generate the formats AFP, PCL, PDF, and more.
2.5 JAAS based Single Sign-On
2.5.1 Summary
If the system or one of its components requires a login, then normally a dialog is displayed to
query the user name and password. In the case of components with no UI (e.g. the M/TEXT
IntegrationAdapter Webservice), the login information is transferred as a parameter of the
relevant function. The user name and password are then checked by the Serie M/ System against
M/USER.
The Serie M/ System supports an addition that makes it possible, during each login request, to
execute a company specific code in order to influence the login process. This code is known as
the LoginProvider. LoginProvider is an interface that is defined in the Serie M/ System and that
can be implemented on a company-specific basis. Generally, a LoginProvider has two tasks:
• Its login() method is always called on the client side if a user login is required. This function is
tasked with allowing a user to login and be authenticated
The user in question is then transported using a JAAS subject. Enterprise Bean calls between
Serie M/ product components are then carried out in the context of the JAAS subject (RunAs).
The Java EE Server reviews the called Enterprise Bean's security settings (deployment
descriptor) in order to ensure that the user has the correct authorization.
When implementing the Bean methods on the server, the system queries the current context's
JAAS subject (or the connection) and transfers it to the (server side) LoginProvider.
• The method getMUserName() is executed on the server side in order to return the Login ID of
the relevant M/USER entry to the JAAS subject.
The Serie M/ Products treat the JAAS subject as a 'black box.' It is returned by the client side
LoginProvider and transferred from the Serie M/ System to the server side LoginProvider using
application server specific transport mechanisms, where it receives the M/USER login ID. The
login ID retrieved in this manner is then used to load the user's authorization information from
the M/USER database.
During implementation it is important to realize that the client and server side LoginProviders, in
principle, have different functions to fulfill.
M/TEXT Interfaces 6.26 78

COMMON
If the system is run using a LoginProvider, it does not check the user's password against
the M/USER database. This type of authentication is usually used in combination with
a synchronization process which transfers user data from a company user database to
the M/USER database (e.g. using the LDAP synchronization tool or a company specific
synchronization process via the M/USER Java API). This means that in this case the
M/USER users are saved to the M/USER database without a password (or using a
standard password). The actual authentication process takes place in the LoginProvider
implementation. In order to prevent users using this system without a password check,
M/USER must be configured in such a way that is does not allow for 'normal' login using
a user name and password. To do this, you can set the Ini parameter M/User|Engine|
DefaultLogin to the value WINDOWS.
2.5.2 Interfaces
This chapter describes the LoginProvider and the MuserResolvingLoginProvider.
2.5.2.1 LoginProvider
interface LoginProvider {
LoginResult login() throws LoginException;
}
• Represents the LoginProvider mechanism's client functionality
• Contains the login() method to allow a user to login and be authenticated.
• The returned object, the LoginResult, contains the authenticated JAAS subject. The JAAS subject
is then used later to receive the M/USER login ID via the MUserResolvingLoginProvider method
getMUserName() (see below).
• If the LoginProvider is to be run on an external client (outside the application server), then it is
normal to use JAAS mechanisms to receive the authenticated JAAS subject.
• If the LoginProvider is to be run on the application server (e.g. in a web application), then an
authenticated JAAS subject should already be available within the application context. It can
then simply be returned with the result.
2.5.2.2 MUserResolvingLoginProvider
interface MUserResolvingLoginProvider extends LoginProvider {
String getMUserName(LoginResult loginResult);
}
• Represents the LoginProvider mechanism's server functionality
• MUserResolvingLoginProvider extends the LoginProvider Interface and adds the method
getMUserName().
• This method is responsible for determining and returning the relevant M/USER login ID for the
JAAS subject.
There are example implementations available for the server side and client side LoginProviders,
which can be found in the delivery with the examples for each supported application server
(JBoss, IBM WebSphere, Oracle WebLogic).
M/TEXT Interfaces 6.26 79

COMMON
2.5.3 Configuration
The implementation classes for the Single Sign-On LoginProviders can be defined both in the
server side and the client side Ini configuration files.
The client side configuration file(s) (serie_m_client.ini) reference a LoginProvider Java class that
implements the LoginProvider Interface; that is this class only needs to contain the login()
method. This class is used in scenarios in which an M/TEXT or M/OMS Client runs outside
the application server (e.g. the M/TEXT UI, the M/TEXT Daemon Client, ...). The job of this
LoginProvider method is to deliver an authenticated JAAS subject.
The server side configuration file(s) (serie_m_server.ini) reference a LoginProvider class that
implements the interface MUserResolvingLoginProvider, which means that this class must
contain the methods login() and getMUserName(). The login() method is used in scenarios
in which a M/TEXT or M/OMS Client runs within the Serie M/ Enterprise application on the
application server (e.g. a web application). The job of this LoginProvider method is to deliver an
authenticated JAAS subject. The method getMUserName() is called by the server modules so that
they can receive the M/USER login ID belonging to the received subject.
The server side LoginProvider can be defined in the common Ini section [SerieM] that is used for
the product servers M/TEXT and M/OMS.
[SerieM]
LoginProvider=de.kwsoft.loginprovider.ServerWebLogicLoginProvider
The LoginProvider can also be overwritten for a specific product:
[MTEXT|CS]
LoginProvider=de.kwsoft.loginprovider.ServerWebLogicLoginProvider
or
[M/OMS]
LoginProvider=de.kwsoft.loginprovider.ServerWebLogicLoginProvider
In the example above, we used the example implementation for the Oracle WebLogic application
server. There are also example implementations available for the other application servers.
It is also important to note that in each case, the individual LoginProvider configurations
announce their own class names. The Java class in question must be available in the classpath of
the relevant application, or it must be made available.
For more information about the connection between M/TEXT Server and M/OMS see
Section 2.2.1.3.1, “Connecting M/TEXT Server to M/OMS”.
2.5.3.1 M/TEXT Server
The server side LoginProvider for the M/TEXT Server is defined as follows:
[MTEXT|CS]
LoginProvider=de.kwsoft.loginprovider.ServerWebLogicLoginProvider
2.5.3.2 M/TEXT API
The M/TEXT Java API contains two different methods that can be used to create a connection
with the M/TEXT Server:
M/TEXT Interfaces 6.26 80

COMMON
MTextFactory.connect(final Properties configuration)
MTextFactory.connect(final String name, final String password, final Properties
configuration)
In both cases, the application searches for a LoginProvider entry in the configuration properties
(method parameters). If there is no entry available, it searches for the entry in the client side
configuration Ini file.
[MTEXT|CS]
LoginProvider=de.kwsoft.loginprovider.SampleWebLogicLoginProvider
If the first method is used (connect method with no user name or password), then the JAAS
subject is used for authentication on the server, that is the M/USER login ID is read on the server
from MUserResolvingLoginProvider.getMUserName(...).
If the second method is used, the JAAS subject is indeed transferred to the server, but the
transferred user name and password are used to authenticate the user in comparison with
M/USER. This allows for the login of a different technical user even though the LoginProvider is
configured.
2.5.3.3 M/TEXT IntegrationAdapter Webservice
The M/TEXT IntegrationAdapter Webservice is an application on the server side. Because of this,
it uses the LoginProvider from the server side configuration file. The login() method is executed
on this object on the server. The configuration entry is as follows:
[MTEXT|CS]
LoginProvider=de.kwsoft.loginprovider.ServerWebLogicLoginProvider
If a LoginProvider is entered, it is not possible for a technical user to login. Instead the
LoginResult, which is received by the JAAS subject from the login() method, will be used.
2.5.3.4 M/TEXT UI
The M/TEXT UI uses the LoginProvider defined in the client side configuration Ini file. If a
LoginProvider has been set here, it is no longer possible to use a technical user login, and the
JAAS subject returned by the LoginProvider will always be used.
2.5.3.5 M/TEXT Daemon Client
The use case scenario for the M/TEXT Daemon Client is the same as that of the Section 2.5.3.4,
“M/TEXT UI”. In this case, the LoginProvider configuration is identical.
2.5.3.6 M/Workbench
M/Workbench makes use of server descriptors (<server name>.serverconfig resources) to define
a connection configuration for the individual servers. If the LoginProvider mechanism is to be
used in M/Workbench, the LoginProvider is entered into the relevant server descriptor on the
server.
M/TEXT Interfaces 6.26 81

COMMON
If this type of LoginProvider is entered in the server descriptor, no login dialog will be displayed
via the simple 'connect' action during connection creation. Instead, the LoginResult returned by
the LoginProvider will be used to create the communication channel and for authentication in
M/USER.
Even if a LoginProvider is entered into the server descriptor, there is still an option to override
the concrete authentication parameters using 'connect as...' This displays the login dialog and the
user is logged in using the login information entered. The JAAS subject from the LoginProvider's
login() method is also used in this case for creating a communication channel between the client
and the server, but the login information entered is used to login to M/USER. This is similar to
the connect method in the M/TEXT Java API, which transfers user name and password. Please
note that in this case, both the user name and the password must be entered; the fields cannot
remain empty.
2.5.3.7 M/TEXT Offline Client
You can use a special implementation of the LoginProvider for the M/TEXT Offline Client. The
class to be implemented can be configured on the client side as follows:
[MTEXT|CS|Offline]
LoginProvider=de.kwsoft.mtext.example.loginprovider.
WindowsAuthenticationLoginProviderExample
2.5.3.8 M/TEXT Offline Client, Briefcase
The M/TEXT Offline Client (Briefcase) synchronization engine is a client both for the online and
offline server (see also the Offline Client configuration described above). As this is the case, there
are two different LoginProvider configurations on the client side.
To connect to the online server:
[MTEXT|CS]
LoginProvider=de.kwsoft.loginprovider.SampleWebLogicLoginProvider
To connect to the offline server:
[MTEXT|CS|Offline]
LoginProvider=de.kwsoft.mtext.example.loginprovider.
WindowsAuthenticationLoginProviderExample
2.5.3.9 JAAS Configuration
An additional JAAS configuration can be entered in a special configuration file (referenced via the
system property java.security.auth.login.config). You can also define a JAAS configuration on the
client side Serie M/ configuration file in the section [JAAS|*].
A template for a JAAS configuration in the file serie_m_client.ini:
[JAAS|name1]
moduleClass=<module_class_name>
flag=<flag>
moduleOptions=<module_option1>=<module_value1>;<module_option2>=<module_value2>
M/TEXT Interfaces 6.26 82

COMMON
[JAAS|name2|1]
moduleClass=<module_class_name>
flag=<flag>
moduleOptions=<module_option1>=<module_value1>;<module_option2>=<module_value2>
[JAAS|name2|2]
moduleClass=<module_class_name>
flag=<flag>
moduleOptions=<module_option1>=<module_value1>;<module_option2>=<module_value2>
module_options are optional. If no options are set for a module class, the entry
module_options should not appear in the configuration.
2.5.4 Secure Java EE Components with a Security
Role
Generally, authentication and authorization take place within the program in the Serie M/
products with the component M/USER. Some companies, however, have strict guidelines
®
requiring that the Java EE components themselves be secured. For this purpose, kwsoft
provides example deployment descriptors for setting up Java EE Security using the standard
security mechanism for the relevant Java EE Application Server. These example deployment
descriptors are automatically embedded in our application artifacts, which are created by the
Serie M/ Assembly Tool.
2.6 The M/TEXT Daemon Client
2.6.1 General Information about the Daemon Client
The M/TEXT Daemon Client is an M/TEXT Client, that can be started automatically via a
background process on the client. Currently the Daemon Client is available for Windows
(mtextDaemonClient.exe).
It allows a document to be edited via the M/TEXT editor as well as the template selection dialog,
the document list and the print preview to be displayed.
The daemon client is called by transmitting a URL, which is generated by the according functions
of the M/TEXT integration adapter. The call/transmission can be done "remotely" (by sending a
JMS or a SSE message) or locally (via a process call with command line parameters).
The Daemon Client remains active after the editor window has been called and closed for the
first time and is also visible as a tray icon. In this situation, the Daemon client keeps a JVM and an
initialised M/TEXT client open in the background. The next time a document is called; these will
be used again thus avoiding further time-consuming initialisation processes.
Although the Daemon client is a Windows executable, internally it is a "normal" M/TEXT java
client. mtextDaemonClient.exe is therefore a starter application for mtextDaemonClient.jar.
The installation prerequisites for the Daemon Client are thus the same as for the
M/TEXT java client. The jar files needed by the Daemon client have to be available on
the client server and lodged in the class path of the JVM.
M/TEXT Interfaces 6.26 83

COMMON
2.6.2 Local Calls Using Command Line Parameters
The Daemon Client supports diverse command line parameters which you can call using the
parameter /?:
mtextDaemonClient64.exe /?
If you work with a variety of environments on several servers, you can use the
command line parameter -env to stipulate which environment you wish to work with
when opening the program. The work environments are defined in the common
configuration file, in the section [MTextClient] under the entry env_name. You will find
more information in the reference "Serie M/ Configuration Files".
The URL that must be transferred to the Daemon Client is created using the M/TEXT Integration
Adapter.
2.6.3 Waking the Daemon Client with help from the
Integration Adapter
The M/TEXT Daemon Client on a Client-PC can be 'woken' remotely using the server side M/TEXT
IntegrationAdapter. That is, it can be displayed in tandem with an opened document. To do
this, the parameter sendToDaemonClientId is entered into the call configuration for the
IntegrationAdapter's methods. You can find an example of this type of IntegrationAdapter call in
Section 2.1.2, “Generating a URL aith the integration adapter”.
The Assembly Tool automatically adopts the correct configuration for the client side JMS and SSE
connection parameter within the client.ini file.
2.6.4 Adressing via Client ID
If the Daemon client is to be activated via a JMS or SSE message, the desired client has to be
addressed via an ID. This ID can be any character string but it must be unique for each client (e.g.
login ID).
When the JMS message is generated, the client, whose ID is contained in the message is
addressed.
The Daemon Client is informed of the ID to be used at startup via a command line parameter. It
is also distinguished whether JMS or SSE should be used for communication between the M/TEXT
server and the daemon client.
The arguments -subscribe:<clientId> or -jms-subscribe:<clientId> cause JMS to be used as the
call protocol. The daemon client uses the ID when registering for the JMS topic, where the ID is
used as the JMS Message Selector.
cd SerieM\mtext-client
mtextDaemonClient.exe -jms-subscribe:4711
The argument -sse-subscribe:<clientId> causes SSE to be used as the call protocol.
cd SerieM\mtext-client
mtextDaemonClient.exe -sse -subscribe:4711
M/TEXT Interfaces 6.26 84

COMMON
2.6.5 Loading Projects during Program Start
You can use the optional parameter preload to already load projects during the program start.
This results in a reduced loading time when opening a document for the first time.
Call example:
mtextDaemonClient.exe -subscribe:clientId -preload:project1,project2
-user:user1 -passwordPlain:user1password
• -preload:project1,project2 (The preload parameter is followed by a double point and a comma
separated project list of at least one project.)
• -preload:project1 (If only one project is loaded referenced projects are not automatically
loaded.)
• -preload (Only the configuration project is loaded.)
The preload function requires a M/TEXT connection via the user and password
or passwordPlain parameters. (An encrypted or a plain password can be
set. The encrypted value of the password parameter is generated via the
de.kwsoft.mtext.util.misc.PasswordEncryptor class (mtextTools-x.x.x.jar).)
2.6.6 Sending a JMS Message
The IntegrationAdapter sends the JMS message automatically (if there is an instruction like
conf.put(“sendToDaemonClientId”,”3084”);).
Alternatively, you can send a JMS message easily by using the suitable API in
mtextDaemonClient.jar.
It is also possible to send the message "locally".
Example using the API in mtextDaemonClient.jar:
import de.kwsoft.mtext.daemon.jms.JMSClient;
...
public class JMSTestSenderWithDC {
public static void main(String[] args) {
JMSClient jmsClient = new JMSClient();
// the url as received by the integration adapter function
jmsClient.send("clientId", "mtxdc://EditDocument?user=
name&password=password&documentName=documentID");
System.exit(0);
}
}
Example (native JMS):
import java.util.Hashtable;
import javax.jms.JMSException;
import javax.jms.Session;
import javax.jms.TextMessage;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicConnectionFactory;
import javax.jms.TopicPublisher;
import javax.jms.TopicSession;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;
import javax.rmi.PortableRemoteObject;
M/TEXT Interfaces 6.26 85

COMMON
public class JMSTestSender {
private static final String MESSAGE_RECEIVER_ID = "receiverId";
private static final String SERVER_PARTITION_PROPERTY =
"jboss.partition.name";
private static final String JNP_PARTITIONNAME = "jnp.partitionName";
private TopicPublisher mPublisher;
private TopicSession mSession;
private TopicConnection mConnection;
public static void main(String[] args) {
String receiver = "clientId";
// the url as received by the integration adapter funciton
String message = "mtxdc://EditDocument?user=doe&password=
41F6DC5E082D5A47&documentName=%5Ctest%5Ctest%5Ctest";
new JMSTestSender().send(receiver, message);
}
private void send(String receiver, String messageData) {
initialize();
try {
TextMessage message = mSession.createTextMessage(messageData);
// property 'receiverId' is used by message selector to deliver
// message only to client with specific id
message.setStringProperty(MESSAGE_RECEIVER_ID, receiver);
mPublisher.publish(message);
} catch(JMSException e) {
System.err.println(e.getMessage());
}
}
private Context getInitialContext() throws NamingException {
Hashtable environment = new Hashtable();
environment.put(Context.INITIAL_CONTEXT_FACTORY,
"org.jnp.interfaces.NamingContextFactory");
environment.put(Context.URL_PKG_PREFIXES,
"org.jboss.naming:org.jnp.interfaces");
String providerUrl = "jnp://localhost:1099";
if (providerUrl != null) {
environment.put(Context.PROVIDER_URL, providerUrl);
}
setupPartition(environment);
return new InitialContext(environment);
}
private void setupPartition(Hashtable environment) {
// JBoss specific properties to setup cluster
String partition = null;
try {
partition = System.getProperty(SERVER_PARTITION_PROPERTY);
} catch (Exception e) {
// Ignore security exception
}
if (partition != null) {
environment.put(JNP_PARTITIONNAME, partition);
}
}
public void initialize() {
try {
Context jndiContext = getInitialContext();
Object tmp =
jndiContext.lookup("kwsoft/MTextDCTopicConnectionFactory");
TopicConnectionFactory topicFactory = (TopicConnectionFactory)
PortableRemoteObject.narrow(tmp,
TopicConnectionFactory.class);
tmp = jndiContext.lookup("kwsoft/MTextDCTopic");
Topic topic = (Topic) PortableRemoteObject.narrow(tmp,
Topic.class);
mConnection = topicFactory.createTopicConnection();
mSession = mConnection.createTopicSession(false,
Session.AUTO_ACKNOWLEDGE);
mPublisher = mSession.createPublisher(topic);
M/TEXT Interfaces 6.26 86

COMMON
} catch (Exception e) {
System.err.println(e.getMessage());
}
}
}
2.6.7 Defining Arguments
You have to define arguments for the Java Virtual Machine started by the Daemon client in the
mtextDaemonClient.vmoptions file. This file has to be lodged in the same directory as the
mtextDaemonClient.exe executable programme.
You can use the following option to incorporate other .vmoptions files:
-include-options <path to other .vmoptions file>
In addition to the classpath, you should define other JVM arguments in the
mtextDaemonClient.vmoptions file, e.g. kwsoft.env.globalcontext. The classpath must
include at least mtextDaemonClient-6.x.0.jar and mtextClientAll-6.x.0.jar (the file names
depend on the M/TEXT version in use).
To use the Daemon client, you have to expand the classpath to include the client jar files of the
employed application server, and if necessary, to include customer-specific jar files for editor call
backs or .pgm java.
• You must not place path details in inverted commas in
mtextDaemonClient.vmoptions – not even if they contain blanks.
• The .vmoptions file can contain place holders on environment variables, which are
referenced via ${environmentvariablename}.
2.6.8 Automatic Shut Down and Restart
Daemon Client instances currently running can be stopped automatically both locally and
remotely, and restarted if desired. A URI is used to accomplish this:
URI mtxdc://Terminate?forced=true|false restart=true|false
The program supports two different ways of ending the process:
• immediate termination (kill), forced=true: immediate application shut down, regardless of
whether or not there are open or unsaved documents
• save termination, forced=false: the application will shut down once the last document has
closed.
Both variations can include a restart if desired.
Particularly when using a JMS based Daemon Client call, the application must
be restarted automatically immediately after shut down using the original start
parameters.
M/TEXT Interfaces 6.26 87

COMMON
2.6.9 Server Info
The Daemon Client's INFO dialog now displays the environment identifier, server name and
server description in addition to the Client version.
This is particularly important ...
when users are working simultaneously with several Daemon Clients that access
different M/TEXT Server instances. This may include, for example, developers working
on the product level that require a Daemon Client to access the test environment.
The dialog is opened via HELP/INFO:
You can also open a dialog using the info area of the Windows task bar.
Please note that this information is only available after the user has connected to the
server for the first time (URL), that is once the first document has been opened or the
first template has been selected. In order to show an environment identifier before this
has taken place, the entry EnvironmentInfo must be set in the [DaemonClient] section
of the Ini file (see the reference "Serie M/ Configuration Files").
M/TEXT Interfaces 6.26 88

3. M/TEXT CLASSIC
3.1 The M/TEXT Editor Attachment API
3.1.1 Overview
The integration has been expanded to enable attachment insertion and editing as well as custom
validation of attachments being inserted by the end user in the editor.
Examples of use:
• perform a validation before the attachment, selected by the user, is added to the
document
• provide a custom attachment selection dialog (e.g. select attachments from an
archive or a database)
• provide a custom attachment editing dialog
The de.kwsoft.mtext.api.editor.attachment package comprises the following interfaces:
• AttachmentServiceProvider: attachment service provider implementations take care about
insertion, editing and validation of attachments in the end user editor
• AttachmentContentProvider: this interface is used to provide the attachment content stream
when inserting or editing it in an attachment service implementation.
• AttachmentContext: information about the context at the position in the document where an
attachment is being inserted or edited via an attachment service implementation
• AttachmentInsertionService: implementations of AttachmentInsertionService are
responsible for retrieving document attachment based on user selection or document data
and handing it over to the editor (see Section 3.1.2, “Inserting Attachments”)
• AttachmentEditingService: a service that provides attachment editing facility in the
document editor (see Section 3.1.3, “Editing Attachments”)
• AttachmentValidationService: attachment validation service implementations can validate
the insertion and modification of attachments done by the users in the end user editor (see
Section 3.1.4, “Validating Attachments”)
• AttachmentProperties: input and output properties and content of an attachment opened in
the attachment service
The details of the attachment interfaces can be found in the javadoc in the directory
\Assembly\target\bin\API\mtext-api\javadoc\api or on kwconnect.
3.1.2 Inserting Attachments
For each implementation of the interface, the AttachmentInsertionService interface displays a
dynamic menu item in the Insert/Attachment ... menu of the M/TEXT Editor.
M/TEXT Interfaces 6.26 89

M/TEXT CLASSIC
Use this menu item to call the insert function and the returned attachment data stream will be
added as an embedded attachment to the document. A corresponding .SECTION command is
appended to the document.
3.1.3 Editing Attachments
There can be multiple implementations of the AttachmentEditingService, they correspond to
the number of insertion implementations.
If the context menu Attachment... is selected, the M/TEXT Editor always uses the best suited
implementation to edit the attachment.
3.1.4 Validating Attachments
The AttachmentValidationService interface can be implemented to validate attachment
insertion and/or modification.
If implemented, the service is called to validate all insertions or modifications, also those which
are performed by a different service or by the M/TEXT Editor itself (e.g. Insert attachment from
file).
There are validation functions that are called before the attachment selection or modification
service ore dialog (before) and validation functions that are called after the user has made his
decisions, but still before doing the actual modification of the document (after) .
In both cases, the validation service can stop the proceedings by throwing an exception.
• In the before functions the validation service would check the document metadata e.g.
to check if the document is in a state where attachment manipulation is not allowed
any more.
• In the after functions the service would validate the decisions made by the user, e.g.
check the attachment size.
3.2 The M/TEXT Offline Client
3.2.1 Functioning of M/TEXT Offline Clients
M/TEXT has an offline client, using which an employee working outside office can also use the
system offline, that is, without any direct connection with the central server.
Using the centrally administered resources (templates, text models, graphics etc.) documents can
be created and edited offline and also printed locally or centrally. Synchronization takes place as
soon as the link with the central server is established. In this process, the offline client is updated
with the modified resources from the central system and the documents edited offline and print
jobs are transferred to the central system.
In addition to the M/TEXT user interface, the M/TEXT API is also available in the offline client. It
offers the same functional scope as the online version and allows the integration of M/TEXT in
M/TEXT Interfaces 6.26 90

M/TEXT CLASSIC
the applications that are run in an offline mode. Besides the normal functional scope, the offline
version of the M/TEXT API offers interfaces for integrating and/ or calling up the synchronization
function (briefcase engine) and also an interface for the selective synchronization of the
databases on M/TEXT Server and M/TEXT Offline Client.
Please note that the offline client cannot process TONIC documents, but only Classic
documents – as before. In a later version of the Serie M/ the support of TONIC
documents in the Offline Client is planned.
For Offline Clients that do not have access to a server connection, there is a special clean-up tool
available which can create clean databases and share these with the Clients. You can find more
information under Section 3.2.5, “Cleaning up the database of the offline client”.
Some M/TEXT Offline Client settings can be configured using the configuration file. You
can find detailed information in chapter "M/TEXT Offline Client" of the reference "Serie
M/ Configuration Files".
3.2.2 Connection buildup
The offline version of the M/TEXT-API is used in an identical fashion as the online version.
The only difference exists in terms of initial connection buildup. In the present case, the
class MTEXTFactory from the package de.kwsoft.mtext.api.offline.server and/ or
de.kwsoft.mtext.api.offline.client should be used.
Example:
import de.kwsoft.mtext.api.offline.Server.MTextFactory;
import de.kwsoft.mtext.api.Server.MTextServer;
import de.kwsoft.mtext.api.MTextException;
public void login(String userName, String userPassword, Properties params)
throws MTextException {
try {
// use the offline version of the MTextFactory to
establish a connection
M/TEXT Interfaces 6.26 91

M/TEXT CLASSIC
MTextServer mMTextServer = MTextFactory.connect(userName,
userPassword, params);
}
catch (MTextException except) {
throw new MTextException("Offline connect to M/Text server failed.",except);
}
}
3.2.3 Synchronization of data
This chapter describes the Briefcase engine, interface, and synchronization.
3.2.3.1 Briefcase Engine
The synchronization function of the offline client is meant for the exchange of data between the
offline client and the central system. The following data is exchanged in the process:
• For the user logged in the offline client, the M/USER user profile is transferred from the central
system to the offline client.
• Optionally, the mutual synchronization also includes the favourites structure of the current
user, in case that it is stored in the database. This behaviour can be configured via the
synchronizeFavorites property of the synchronize() method.
• For the projects, which are specified while calling up the synchronization function, new and/
or modified resources (templates, text models, graphics, etc.) are transferred from the central
system to the offline client. In this case, the resources with a future activation date are also
considered. As a result, these are also activated offline at a defined time in the future.
• Documents created offline and documents, which were previously downloaded for editing via
the synchronization interface and then modified offline, are transferred from the offline client
to the central system.
• Print jobs assigned offline to a central printer or the central Output Management System are
transferred to the central system (release 6.1 and above).
A programming interface is available for the integration of the synchronization function. It
is available in the package de.kwsoft.mtext.api.offline.briefcase and mainly offers three
functions:
• Activation and deactivation of the link to the central system for a specific user.
• Preparation of a list of all projects existing in the central system.
• Calling up of synchronization function, which helps transfer a list of projects, which should be
considered during the synchronization of the resources.
By calling up the factory method BriefcaseFactory.connect, an instance of the briefcase engine
is created and a link to the central system is established for the transferred user.
The method Briefcase.getConfigurationFactory provides a factory for the creation of the
configuration objects for the briefcase engine. These objects are meant to be used subsequently
and are not required at present.
The method Briefcase.getRemoteProjects provides a list of all projects available in the central
system. Elements from this list serve as the input parameters for the synchronization function.
M/TEXT Interfaces 6.26 92

M/TEXT CLASSIC
The method Briefcase.synchronize starts the synchronization. A list of projects, which should
be considered for the synchronization of the resources, are transferred as parameters. In
addition to the selected resources, the M/USER user profile of the logged-in user, the offline
created and edited documents as well as the assigned central print jobs (release 6.1 and above),
are synchronized.
The method Briefcase.close is used to break the link to the server and the briefcase engine.
Kindly note
After calling up Briefcase.close, you cannot continue to work with the offline
client, because it shuts down the internal offline server. The same is true for
MTextFactory.close (server and client). Calling up of MTextServer.Close and
MTextClient.Close is however possible, because they do not close the offline server.
Example:
package de.kwsoft.mtext.offline.briefcase;
import java.util.ArrayList;
import java.util.Iterator;
import de.kwsoft.mtext.api.Configuration;
import de.kwsoft.mtext.api.ProjectInformation;
import de.kwsoft.mtext.api.offline.briefcase.Briefcase;
import de.kwsoft.mtext.api.offline.briefcase.BriefcaseConfigurationFactory;
import de.kwsoft.mtext.api.offline.briefcase.BriefcaseException;
import de.kwsoft.mtext.api.offline.briefcase.BriefcaseFactory;
public class BriefcaseApiTest {
/**
* Report exceptions thrown by the briefcase engine.
**/
private static void reportBriefcaseException(BriefcaseException ex) {
System.out.println("Synchronization error: " + ex.getMessage());
Iterator it = ex.getReasons();
if (it.hasNext()) {
System.out.println("Reasons: ");
}
while (it.hasNext()) {
Throwable t = (Throwable) it.next();
System.out.println("" + t.getMessage());
}
}
/**
* List all projects, which are available on the remote server.
**/
private static void testListProjects(Briefcase briefcase) {
try {
Iterator<ProjectInformation> it =
briefcase.getRemoteProjects();
while (it.hasNext()) {
ProjectInformation project = it.next();
ProjectDescriptor descriptor = (ProjectDescriptor)
project;
System.out.println("Project: " + descriptor.getName());
System.out.println("Description: " +
descriptor.getDescription());
}
}
catch (BriefcaseException e) {
reportBriefcaseException(e);
}
}
/**
* From the list of available projects select the one named "Test"
* to be considered in the synchronization.
**/
private static Iterator<ProjectInformation> selectProjects(Briefcase
briefcase) {
M/TEXT Interfaces 6.26 93

M/TEXT CLASSIC
Iterator<ProjectInformation> allProjects = null;
ArrayList<ProjectInformation> projectList = new
ArrayList<ProjectInformation>();
try {
allProjects = briefcase.getRemoteProjects();
}
catch (BriefcaseException e) {
reportBriefcaseException(e);
}
if (allProjects != null) {
while (allProjects.hasNext()) {
ProjectInformation project = allProjects.next();
if ("Test".equals(project.getName())) {
projectList.add(project);
}
}
}
return projectList.iterator();
}
/**
* Run the synchronization.
* New resources for the specified projects will be downloaded from the
* server and all offline created documents and print jobs will be uploaded
* to the server.
**/
private static void testSynchronize(Briefcase briefcase,
Iterator<ProjectInformation> projects) {try {
BriefcaseConfigurationFactory factory =
briefcase.getConfigurationFactory();
Configuration config = factory.newSynchronizeConfiguration();
briefcase.synchronize(projects, config);
}
catch (BriefcaseException e) {
reportBriefcaseException(e);
}
}
/**
* Main line.
**/
public static void main(String[] args) throws BriefcaseException {
String user = args[0];
String password = args[1];
// connect to the briefcase engine with the specified user
Briefcase briefcase = BriefcaseFactory.connect(user, password, null);
// list the projects available on the remote server
testListProjects(briefcase);
// select one project (named Test) and trigger the synchronization
Iterator<ProjectInformation> selection = selectProjects(briefcase);
testSynchronize(briefcase, selection);
// close the briefcase engine
briefcase.close();
}
}
3.2.3.2 Briefcase interface
Per default all users have the necessary rights to start the briefcase user interface
and the API and to synchronize projects. These rights are assigned via the
Attribute.Rights.MText.UseServerApi and Attribute.Rights.MText.UseClientAPI attributes
that you can set for a specific user in the M/USER perspective of M/Workbench.
The synchronization via the GUI transfers the data (including favourites) of the current user and
takes place subsequently in three steps:
M/TEXT Interfaces 6.26 94

M/TEXT CLASSIC
• The selected resources are downloaded from the M/TEXT Server to the offline client.
• The edited or freshly created documents are uploaded from the offline client to the M/TEXT
Server and/ or downloaded from the M/TEXT Server to the offline client.
• The central print jobs assigned from the offline client are transferred to the database of the
M/OMS Server.
You call up the Briefcase Synchronization GUI from the file run_briefcase.cmd:
@echo off
net use w: \\Demo-linux\m
set JAVA_HOME=w:\Tools\jdk1.6.0_19
set JAR_HOME=w:\OfflineClient\
call w:\OfflineClient\setclp-offlineClient.bat
set clp=w:\OfflineClient\jbossall-client.jar;%clp%
set vmargs=-Dkwsoft.env.globalcontext=w:\OfflineClient\ini\briefcase.ini
%java_home%\jre\bin\java %vmargs% -cp %clp% de.kwsoft.mtext.offline.Briefcase %*
set vmargs=
set clp=
The interface is opened after the login:
Server projects: All projects on the M/TEXT Server are listed.
Local projects: The projects, which are already synchronized, are listed.
The display in gray in both the lists indicates that the project has already been
synchronized with the offline client.
Functions Description
Add Project Download marked project/ projects from the server on to the offline
client.
Add All Projects Download all projects from the server on to the offline client.
Remove Project Remove marked project/ projects from the offline client. This function
only refers to the projects that are not synchronized as yet.
Remove All Projects Remove all projects, which are not synchronized as yet, from the offline
client.
An optimistic locking is assumed for the version 6.x. The project, which you download
to the offline client, is not locked automatically on the server. During the subsequent
synchronization, you can decide, which version you prefer.
With Next you open the following dialog with the projects and documents on the offline client.
M/TEXT Interfaces 6.26 95

M/TEXT CLASSIC
The colors used for the document display have the following significance:
Color Description
black The document is available locally and also on the server. It has already been
synchronized.
green The document is available locally, but not on the server. It was created on the offline
client and has still not been uploaded on to the server.
blue The document is available on the server, but not on the offline client. The document
has still not been transferred to the offline client.
Here, you can decide for each document separately, how do you wish to proceed.
Functions Description
The marked project is not synchronized with the server.
The marked project is synchronized with the server.
The marked project is downloaded from the server on to the offline
client and thus overwrites the version on the offline client.
The marked project is uploaded from the offline client on to the server
and thus overwrites the version on the server.
The marked project is deleted on the offline client.
With the arranged synchronization is carried out. At the same time, you also get an
overview of the activities performed:
3.2.4 Offline Resource Synchronization
A specially developed features allows resources to be shared among the offline clients while
offline. To do this, M/TEXT resources are put into a compressed file with the help of a command
M/TEXT Interfaces 6.26 96

M/TEXT CLASSIC
line program that is automatically given a name. Only the target directory must be set using
a parameter. Then, the compressed synchronization file is used to import resources into the
offline client's database. This means that offline clients can receive new resources even without a
connection to the M/TEXT server.
There is also the option of distributing M/USER login data in this manner, so that a new offline
client database can be initialized without a server connection.
The command line program de.kwsoft.mtext.offline.BriefcaseRepositorySynchronization is
part of the mtextOfflineClient.jar.
Ini settings and classpath are the same as those for the briefcase synchronization
interface; with the exception of the function exportUser, only local connections are
required. You can find more information in the reference "Serie M/ Configuration Files".
3.2.4.1 Resource security
For security reasons, the resources must be signed before the import is carried out.
This is done using the private key file repositorySynchronisationPrivate.key. As a default,
the program will search for it in the current directory. However, this can be changed via the -pk
parameter in the command line tool.
The signatures are created as RSA encrypted SHA1 checksums for each exported resource and
are verified during synchronization with a public key in the mtextOfflineClient.jar.
It is imperative that this key file be kept securely by the administrators; users should not
have access to it. Which is why it is not installed together with the offline client using the
assembly tool, but instead must be copied separately from the installation medium. The
algorithm in use does not guarantee that the resource cannot be changed on the client -
however, it does make changes by unauthorized parties much more difficult.
3.2.4.2 Prepare and carry out resource synchronization
1. From version control, check out the repository you use to manage workspaces.
You can also set up a special workspace solely for offline client synchronization,
that, for example, only contains a specific selection of projects.
2. An M/USER-Login must be included in the repository, as this is required to import it into
an empty offline client database. Generally, a technical user login is used for this purpose.
Alternatively, selected users can either be exported manually from M/Workbench, or you
can use the synchronization tool's exportUser function.
As an alternative to creating M/USER data during synchronization, the data may already
be available on the offline client. For this to be the case, the offline client user must have
connected to the server once using the Briefcase interface.
The interface can be closed immediately after the login, there is no import
required from the server.
3. The final creation of the repository to be transfered can
• either take place without compression (but with signatures) via the sign command in the
tool
M/TEXT Interfaces 6.26 97

M/TEXT CLASSIC
• or it can be compressed into a Zip file using compress, which automatically creates the
signatures.
4. Then, run the tool's Sync function in order to feed the repository into the offline client
database.
• If there is no database available at this point, this action will create a new database.
• Run the Sync function with the -cleanup parameter. This cleans the offline client database
after synchronization; old resources and packets that have already been activated are
deleted, and the database is compressed. (The effect is identical to that achieved using
the de.kwsoft.mtext.offline.BriefcaseCleanup tool, see Section 3.2.5, “Cleaning up the
database of the offline client”.)
5. Turn off the local Derby cache (-Dkwsoft.env.localcachemode=MemoryUpdateNever).
To ensure that packets from the server and offline packets are not mixed, the Briefcase
interface does not display or synchronize projects during an offline repository
synchronization. This means the offline repository synchronization can be used to
transfer resources to the offline client, and the Briefcase interface serves to synchronize
documents or to output the documents on the server. Within the Briefcase API, the
calling application is responsible for whether a project synchronization is carried out
and for which projects it is carried out. There is a new method for checking whether
repository synchronization has already been carried out on the client database.
A typical process might look as follows:
1. Export the login information to a directory.
BriefcaseRepositorySynchronization [-roles <role list>]
[-users <user list>] exportUser <target> <user>
<password>
2. Check out the project from the version control in the same directory and compress it.
BriefcaseRepositorySynchronization [-schedule <date> <time>]
compress <source> <target>
3. Synchronize the offline client from the directory with the Zip file/s:
BriefcaseRepositorySynchronization [-cleanup] sync <source>
Steps 1 and 2 can be switched if the version control system cannot check out in an
existing directory. The exportUser action supports export to a previously created
synchronization Zip file.
3.2.4.3 Scheduled synchronization
In order to generate a file for scheduled synchronization, start the action compress using the
parameter -schedule <date> <time>. Date takes the format "dd.MM.yyyy", Time has the format
"HH:mm:ss".
de.kwsoft.mtext.offline.BriefcaseRepositorySynchronization
-schedule 1.9.2014 16:00:00 compress C:/tmp/offlineSync
c:/tmp/offlineSync.compressed
The file will only be synchronized if the synchronization is initiated after the date and time given.
The action sync pre-sorts the files to be synchronized and they are then processed in this
order: at the beginning are the files for which no date or time has been defined, sequenced
M/TEXT Interfaces 6.26 98

M/TEXT CLASSIC
based on their creation date. These are followed by files with synchronization dates and times;
first sorted based on the date, and, if the synchronization date is the same, sequenced based
on their creation date. At the same time, files whose synchronization date has not yet been
reached will be skipped during synchronization. The files that were successfully synchronized are
automatically moved to the "completed" subfolder.
The new action syncRepo simply accepts a file or an uncompressed, signed repository and
synchronizes it. This action also takes date and time into account, but does not rename the input
file after synchronization.
3.2.4.4 Command line tool details
The following explanation on calling the program can be derived from the central functions of
the command line tool.
The properties are called BriefcaseRepositorySynchronization.Usage.NN, in which
NN is a two-digit number in sequence, beginning with 01 and counting upwards with no
gaps. Additional properties can be defined - they are automatically found up to 99. If
you wish to skip a line, simply add a decimal point ("."). This means the line will not be
output in the usage text.
Usage:
BriefcaseRepositorySynchronization [options] <action> [parameters]
Available actions:
sync <directory>
Synchronize offline client database using repositories found in a directory
<directory> is the source directory containing one or more files prepared
using "compress"
If a synchronization date has been scheduled for a file then it will be
synchronized only if the given date has already passed
(see the -schedule option)
Files that have been synchronized successfully are moved into the "completed"
subdirectory
syncRepo <repository>
Synchronize offline client database with a content of a single signed
repository.
<repository> can either be a directory containing the signed workspace
prepared
using "sign" or a zip file containing compressed repository prepared using
"compress"
sign <repository>
Sign an uncompressed repository. The action creates
a SHA1 signature for each file found in the given directory structure.
<repository> is the workspace directory containing projects to be used
in the offline client
compress <repository> <target>
Sign and compress a repository. The action creates a zip file containing
the directory structure and content of <repository> and creates an SHA1
signature for each file in it.
<repository> is the workspace directory containing projects to be used
in the offline client
<target> is the target directory. File name is generated automatically.
exportUser <repository> [<user> <password>]
Export the given user from server into a repository. The action
connects to the server using the given credentials and exports the user
data as a xml file into the given repository. Such repository then can
be imported into an empty offline database and the given user will be
able to log into it.
<repository> can be either a compressed repository prepared using -compress
or a directory to export the xml data into.
<user> is the name of the user to export, <pasword> is his password.
Options:
-pk <private key file>
Specify private key file to be used when producing SHA1 signatures.
By default, repositorySynchronisationPrivate.key in current directory is used.
M/TEXT Interfaces 6.26 99

M/TEXT CLASSIC
-users <user list>
A comma delimited list of login IDs of users to be exported in exportUser.
By default, just the user given in login credentials is exported.
-roles <role list>
A comma delimited list of fully qualified role names of users to be exported
in exportUser.
By default, just the user given in login credentials is exported.
-cleanup
Cleanup the Offline Client database after synchronization.
Removes old version of resources and activation packages from the database.
The Offline Client must be run without the persistent local cache when using
this option.
-schedule <date> <time>
Scheduled date (dd.MM.yyyy) and time (HH:mm:ss) to set in "compress".
Files produced with this options will be ignored in "sync" and "syncRepo"
until the given date arrives.
3.2.5 Cleaning up the database of the offline client
Scenarios exist in which synchronising resources with the offline client cannot take place via the
usual synchronisation process because the offline client is never connected to the server system.
This is the case, when, for example, you as a company want to provide the offline clients with
all the templates of e.g. your external agents, without these clients connecting your computer
with the server. For just such a case there is now the possibility to prepare the offline database
centrally and then to copy it manually on the clients, e.g. via CD or FTP.
The clean-up tool was developed to clean and compress the offline client database. Primarily, old
resource versions and activation packets are cleaned.
• The offline database is always assigned to one single user. All users who use the
offline client with a prepared database, have the same user name and password.
• While The existing offline database is overwritten and existing documents on the
offline client deleted.
3.2.5.1 Preparing Clean-up
The clean-up tool is started via the de.kwsoft.mtext.offline.BriefcaseCleanup class and is a
component of the mtextOfflineClient.jar packet.
To start the clean-up tool …
• copy the run_briefcase.bat file and rename it as, for instance, run_briefcase_cleanup.bat.
• Change the de.kwsoft.mtext.offline.Briefcase entry in the file into
de.kwsoft.mtext.offline.BriefcaseCleanup.
• Execute run_briefcase_cleanup.bat.
3.2.5.2 Executing Clean-up
• A login dialogue will be displayed when you start the tool.
• Log on with the name and password of the user used to execute the central preparation of the
offline database (synchronisation).
M/TEXT Interfaces 6.26 100

M/TEXT CLASSIC
You can also transfer the user name and password of the
de.kwsoft.mtext.offline.BriefcaseCleanup class as a programme parameter to the
run_briefcase_cleanup.bat file.
The clean-up process consists of the following steps:
• Deleting all activation packets with the activated status from the database. (Only activation
packets with the error or waiting for activation status will be retained.)
• Deleting the old versions of all resources (modules, images …). (Only the current resources will
be retained.)
• Starting the derby-reorg processes to reduce the database file.
Best practice is to run the offline client with the localCacheMode memoryUpdateNever
or memoryUpdateAlways. After deleting the activation packages the offline client will
only run in this mode. Please make this entry in the run_offline_editor.bat file. (You
will find an exact description of the localCacheMode in the API documentation under
de.kwsoft.mtext.api.client.MtextFactory.)
set vmargs=-Dkwsoft.env.globalcontext=.\ini\offline_client.ini
set vmargs=%vmargs% -Dkwsoft.env.localCacheMode=memoryUpdateNever
If you forget to set the localCacheMode to memoryUpdateNever or
memoryUpdateAlways, you will get in the error message „Error when reading the
document template xy“ on the offline client when you select a template..
The de.kwsoft.mtext.offline.BriefcaseCleanup tool is a component of the
mtextOfflineClient.jar file and is automatically installed as such with the offline client.
The configuration of class path and Ini correspond to that of the offline client. You
will find the entries in the „M/TEXT Offline Client“ chapter of the reference "Serie M/
Configuration Files".
3.3 Calling up Java Classes from M/TEXT
3.3.1 Integration of customer specific Java code into
the template selection dialog
If the template selection dialog is in use, it may be necessary, depending on the template
selected, to load a variety of files from a customer application before an M/TEXT Document
can be created using the template. To do this, it is possible to install one or more
TemplateDataSourceServiceProviders. Independent from the template selected, these classes
• offer an additional Wizard within the template selection dialog if necessary
• reload data in the form of DataProviders
• provide reloaded data in the DataBinding created
To integrate the class, you must provide a TemplateDataSourceServiceProvider via the Java API
Interface in the runtime system.
M/TEXT Interfaces 6.26 101

M/TEXT CLASSIC
3.3.1.1 Implementation
Implement the interface TemplateDataSourceServiceProvider as described in the Java API
documentation. The interface is available in the de.kwsoft.mtext.api.editor packet.
• In order to provide the class to the runtime system, create a JAR file
containing your implementation of the TemplateDataSourceServiceProviders.
In addition, in the directory META-INF/services, you must save a text file
namedde.kwsoft.mtext.api.editor.TemplateDataSourceServiceProvider which lists all provided
implementations of the interface. Each line must contain the fully qualified class name of an
implementation.
Example: SPI registration file
META-INF/services/de.kwsoft.mtext.api.editor.TemplateDataSourceServiceProvider:
de.example.datasource.ExampleDatasourceServiceProvider
3.3.2 Calling Java Classes from a Model
M/TEXT 6.x is written entirely in Java. That is why, there is an option for calling up the external
Java classes from a model via a special interface (external script languages can also be called
up from here). Conversely, via this interface the external class also has access to the data in
the model and the document, that is, to all document variables and all parts of the document
(document model).
The Java class is called up through the statement .PGM Java <classname> [<arguments>] in the
model. There is no restriction on the number of arguments that can be given with this statement.
These arguments are separated from each other by a space.
If the arguments include spaces or commas, they are to be listed in simple quotes.
.PGM Java supports both the functions executeExplain and executeFormatting.
3.3.2.1 Implementation
The called up Java class must implement the interface IDocumentScript. It is available
in the package de.kwsoft.mtext.api.scripting.
There is a separate ClassLoader to be used to load .PGM java classes. It makes sure that the Java
class (class file) is looked for in the M/TEXT projects at first and only afterwards in the Classpath.
For this, the M/TEXT project directories (from the database) preceed the Classpath. For this, it is
required that the jar file with the .PGM java class is available and activated in the root folder of
the (referenced) M/TEXT project.
All further classes used by the class can be stored either in the project as well or in the 'normal'
classpath.
3.3.2.2 executeExplain Function
The function IDocumentScript.executeExplain is executed when the statement .PGM Java is
executed during the Explain of a model dialog. With IdocumentExplainContext, the function has
M/TEXT Interfaces 6.26 102

M/TEXT CLASSIC
access to all global variables of the document and all local variables in the model. It can read
variables and assign them values. As is normally the case in M/TEXT, the modified values of the
local variables are saved in the model row, the values of the global variables on the other hand
are valid only till the termination of the explain.
ExecutionResult executeExplain(IDocumentExplainContext context,
DocumentUserInformation documentUser, String[] arguments)
throws MTextFormatException;
3.3.2.2.1 Example: executeExplain
In the following simple example, it is only verified that whether the user entered a value for the
local variable *01.
public ExecutionResult executeExplain(IDocumentExplainContext context,
IDocumentUser documentUser, String[] arguments) throws
ScriptExecutionException
{
String value = context.getVariableValue(1);
if(value.length() == 0)
{
// Complain if a variable does not contain the expected value.
return new ExecutionResult("*01"), "Please enter a value for field 1.";
} return new ExecutionResult();
}
3.3.2.3 executeFormatting Function
The function IDocumentScript.executeFormatting is called up during the formatting process.
Through IDocumentFormattingContext the function can access the global and local variables.
The modified local variables are not saved here, instead, they are only valid till the formatting
process of the current model is complete.
ExecutionResult executeFormatting(IDocumentFormattingContext context,
IDocumentUser documentUser, String[] arguments)
throws ScriptExecutionException;
Documents are formatted several times while editing. Accordingly, the function
executeFormatting is also called up several times:
• to produce initial output of the model for the WYSIWYG Editor while setting a model in a
document,
• to generate the output changed by the user inputs in the WYSIWYG Editor after a model dialog
is closed,
• while preparing for printing
• during refresh.
Besides being able to access the variables through executeFormatting, you can also insert the
text passages and sections at the position, where the statement .PGM Java exists in the model.
Outputs, which are generated from the models, are not saved in the document, but only
contained in the model code. Since the function .PGM Java is executed in the context of a model,
the text passages and sections, which are generated through executeFormatting, are also
accordingly not saved in the document, but are only temporarily available for editing or display.
M/TEXT Interfaces 6.26 103

M/TEXT CLASSIC
3.3.2.3.1 Example: executeFormatting
In the following example, a few text passages and sections with different formatting are inserted.
public ExecutionResult executeFormatting(
IDocumentFormattingContext context,
DocumentUser documentUser, String[] arguments)
throws ScriptExecutionException
{
System.out.println("executeFormatting called.");
// insert a new paragraph
context.insertParagraph();
// insert simple text using current font and formatting
context.insertText("Hello from " + documentUser.getPresentationName());
// insert a new paragraph
context.insertParagraph();
// insert a value of an M/TEXT system variable
context.insertText("Document name: " + context.getVariableValue
("*MT-DOCUMENT") + ".");
// set value of the variable *bar
context.setVariableValue("*bar", "Greetings from variable bar.");
// print the variable *bar
context.insertText("Value of bar: ");
context.insertVariable("*bar");
// append text containing M/TEXT attributes
context.insertAttributedText("<F>This text is in bold.<N>");
// insert a paragraph with tab stops
Tab[] tabs = new Tab[]
{
new Tab(TabAlignment.LEFT,15.0),
new Tab(TabAlignment.LEFT,45.0),
new Tab(TabAlignment.LEFT,75.0),
};
context.insertParagraph(Alignment.LEFT, tabs);
context.insertAttributedText(";a;b;c");
return new ExecutionResult();
}
}
3.3.2.4 Test function – integration into a plugin fragment
For the execution in the runtime environment, it must be possible to access the classes
via the class path.
You can also test your program in M/Workbench when you provide your classes to the
Workbench via a plugin.
To do so proceed as follows:
1. Copy the plugin de.kwsoft.mtext.workbench.core_{version number}.jar from the
Workbench Plugin directory to the Eclipse Plugin directory.
2. Open the project wizard in the eclipse and
3. Select the project Fragment Project under PLUG-IN DEVELOPMENT.
M/TEXT Interfaces 6.26 104

M/TEXT CLASSIC
4. In the following dialog, enter a name for the project and
5. select the option an OSGi framework with the value standard under Target Platform.
M/TEXT Interfaces 6.26 105

M/TEXT CLASSIC
6. In the following dialog, enter the plugin de.kwsoft.mtext.workbench.core under Host Plug-in.
M/TEXT Interfaces 6.26 106

M/TEXT CLASSIC
According to the plugin, the appropriate M/TEXT version will automatically be adopted.
7. Click on FINISH to complete the creation of the project.
8. Afterwards, import your Jar file (and all used Jar files of third parties) into this project and
9. write it/them in the overview file (MANIFEST.MF) (register Runtime in the classpath).
M/TEXT Interfaces 6.26 107

M/TEXT CLASSIC
10. Create the Plug-in via Export function / PLUG-IN DEVELOPMENT / DEPLOYABLE PLUG-INS
AND FRAGMENTS.
3.3.2.4.1 The p2 Eclipse Plug-in Mechanism for Plug-in Integration
With the version 6.2 M/Workbench switched to the p2 Eclipse Plugin Mechanism. This
mechanism allows the installation of any Plug-in in M/Workbench (eg. version control plug-ins,
Mylyn, ...).
M/TEXT Interfaces 6.26 108

M/TEXT CLASSIC
With this change the plugins may not just be copied to the plug-in directory but a socalled
Update Site has to be created for the plug-in, a sort of installation program.
To create an Update Site in Eclipse proceed as follows:
1. Create a Feature Project via FILE/NEW/OTHER/FEATURE PROJECT and
2. insert the fragment in the feature.xml file on the PLUGINS register:
3. Then, you create an Update Site Project via FILE/NEW/OTHER/UPDATE SITE PROJECT and
4. add the feature to the site.xml.
Open M/Workbench to install the plug-in:
1. Open the Update Site via HELP/INSTALL NEW SOFTWARE...,
M/TEXT Interfaces 6.26 109

M/TEXT CLASSIC
2. press ADD and then LOCAL.
3. Insert the directory of the just created Update Site Project.
After that, the plug-in to be installed is displayed in the list.
If the plug-in is not displayed remove the hook of the option GROUP ITEMS BY
CATEGORY.
4. Select the plug-in.
5. Press NEXT and FINISH to finish the installation.
6. Finally, restart M/Workbench.
3.3.2.5 Sample program
package de.kwsoft.mtext.test;
import de.kwsoft.mtext.api.scripting.Alignment;
import de.kwsoft.mtext.api.scripting.ExecutionResult;
import de.kwsoft.mtext.api.scripting.IDocumentExplainContext;
import de.kwsoft.mtext.api.scripting.IDocumentFormattingContext;
import de.kwsoft.mtext.api.scripting.IDocumentScript;
import de.kwsoft.mtext.api.scripting.IDocumentUser;
import de.kwsoft.mtext.api.scripting.ScriptExecutionException;
import de.kwsoft.mtext.api.scripting.Tab;
import de.kwsoft.mtext.api.scripting.TabAlignment;
public class TestMTEXTPgmJava implements IDocumentScript {
public ExecutionResult executeExplain(IDocumentExplainContext context,
IDocumentUser documentUser, String[] arguments)
throws ScriptExecutionException {
System.out.println("executeExplain called.");
M/TEXT Interfaces 6.26 110

M/TEXT CLASSIC
// get value of variable *01
String val = context.getVariableValue(1);
// set the variable *foo with the value of *01
context.setVariableValue("*foo", val);
// get back the changed variable *foo
val = context.getVariableValue("*foo");
System.out.println("Value of *foo: " + val);
return new ExecutionResult();
}
public ExecutionResult executeFormatting(
IDocumentFormattingContext context,
IDocumentUserInformation documentUser, String[] arguments)
throws ScriptExecutionException {
System.out.println("executeFormatting called.");
// insert a new paragraph
context.insertParagraph();
// insert simple text using current font and formatting
context.insertText("Hello from " + documentUser.getPresentationName());
// insert a new paragraph
context.insertParagraph();
// insert a value of an M/TEXT system variable
context.insertText("Document name: " + context.getVariableValue
("*MT-DOCUMENT") + ".");
// set value of the variable *bar
context.setVariableValue("*bar", "Greetings from variable bar.");
// print the variable *bar
context.insertText("Value of bar: ");
context.insertVariable("*bar");
// append text containing M/TEXT attributes
context.insertAttributedText("<F>This text is in bold.<N>");
// insert a paragraph with tab stops
Tab[] tabs = new Tab[]
{
new Tab(TabAlignment.LEFT,15.0),
new Tab(TabAlignment.LEFT,45.0),
new Tab(TabAlignment.LEFT,75.0),
};
context.insertParagraph(Alignment.LEFT, tabs);
context.insertAttributedText(";a;b;c");
return new ExecutionResult();
}
}
3.3.3 Calling Java Classes form an M/TEXT Procedure
It is also possible to call customer specific Java Classes from M/TEXT procedures. Like this, it is
possible to insert individual Java code at any place where it is possible to configure procedures.
M/TEXT procedures are described in the manuals 'M/TEXT Classic - Text administration'
and 'M/TEXT Classic Commands'.
To call the Java class use the following procedure command:
PGM JAVA <class_name> <parameter>
The called Java class has to implement the de.kwsoft.mtext.api.scripting.IProcedureScript interface
and has to be accessible with all directly or indirectly used classes in the classpath of the M/TEXT
Editor.
The interface description can be found in the M/TEXT Java API documentation.
PGM JAVA de.example.mtext.callbacks.editor.procedure.Script1 parameter1
parameter2
M/TEXT Interfaces 6.26 111

M/TEXT CLASSIC
The called Java class could look as follows:
package de.example.mtext.callbacks.editor.procedure;
import de.kwsoft.mtext.api.editor.OperationFailedException;
import de.kwsoft.mtext.api.scripting.IDocumentUser;
import de.kwsoft.mtext.api.scripting.IProcedureContext;
import de.kwsoft.mtext.api.scripting.IProcedureScript;
import de.kwsoft.util.StringUtils;
public class Script1 implements IProcedureScript {
@Override
public void execute(IProcedureContext context, IDocumentUser currentUser,
String currentFolder, String[] args) throws OperationFailedException {
System.out.println("Script1.execute wurde aufgerufen, User='" +
currentUser.getLoginName()+"', Folder=" + currentFolder +
", Parameter1=" + args[0] + ", Parameter2=" + args[1]);
}
}
Please note that the java versions of client and application server have to be the same.
3.3.4 Implementing Your Own KEY Handler
This chapter describes how to use your own KEY handler.
3.3.4.1 Implement KEY-Handler
In order to prepare the KEY Handler, implement the KeyHandler interface from the
de.kwsoft.mtext.format.ext packet, which provides you with the transfered name/value pair
using the method handleKey.
As an alternative, you can implement the ScopeAwareKeyHandler from the
de.kwsoft.mtext.format.ext packet, which provides additional methods. For example,
the method documentStarted can be used to open a database connection, while the
method documentEnded can be used to close it again.
Figure 3.1. Interface hierarchy Key handler
3.3.4.2 Creating a KEY handler library
Generate a jar-file (e.g. keyhandler.jar) from the implemented Java class and save it in the
configuration project's project directory.
M/TEXT Interfaces 6.26 112

M/TEXT CLASSIC
The fully qualified name of the class class implemented by the Interface KeyHandler or the
ScopeAwareKeyHandler is saved to the relevant Destination in the M/TEXT Configuration Editor,
under Destinations, as a key handling routine.
M/TEXT Interfaces 6.26 113

4. M/TEXT TONIC
4.1 JavaScript API for embedding in the
M/TEXT TONIC Editor
The M/TEXT TONIC Editor can be integrated into an HTML page belonging to a web application in
order to edit or preview a document. To begin, a rectangular area must be defined on the page
within which the Editor will be displayed. A div-Tag is one example of how to do this. The size and
other attributes which will then be assigned to the Editor can be configured using CSS attributes
for the HTML element.
<div id="tonicEditorDiv"></div>
Finally, a JavaScript entry in the head area of the HTML page is used to embed the JavaScript
library for creating the M/TEXT TONIC Editor within the page. The JavaScript file that contains the
library is part of the M/TEXT TONIC web application and can be loaded from there:
<head>
...
<script lang="text/javascript"
src="https://<M/TEXT Tonic Server>/mtext/js/tonicEditor.js">
</script>
</head>
By embedding the JavaScript library, it is now possible to use a JavaScript Tag in the body of
the HTML page to create a JavaScript object for the Editor to be embedded. To do this, call the
JavaScript class constructor TonicEditor. The constructor contains a DOM object belonging to an
HTML Tag as an argument, within which the Editor is to be displayed:
const myTonicEditorFrame = document.getElementById('tonicEditorDiv');
var myTonicEditor = new TonicEditor(myTonicEditorFrame);
Before the Editor can be integrated into the HTML page, some JavaScript object attributes can/
must be set for the M/TEXT TONIC Editor. The url attribute must be set. This is done by calling
the edit method, an implementation of the M/TEXT Integration Adapter, to generate a URL for the
relevant document:
// Call edit method of mtext integration adapter rest api
const documentName = 'Brief01';
const user = 'mtext';
const password = 'mtext';
const query = '?user=' + user + '&passwordplain=' + password;
const url = 'https://<M/TEXT IA Server>/mtext-integration-adapter/document/' +
documentName + '/edit' + query;
const response = await fetch(url, {mode:"no-cors"});
The result of the IntegrationAdapter call is then assigned to the M/TEXT TONIC Editor’s JavaScript
object url attribute:
myTonicEditor.url = response;
It is possible to react within the web application to specific events in the M/TEXT TONIC Editor.
There is also the option of defining JavaScript functions and then using them as callback
functions in the M/TEXT TONIC Editor. The program can react to the following three events:
1. Saving the document
M/TEXT Interfaces 6.26 114

M/TEXT TONIC
2. Closing the Editor
3. Opening the Editor
The ID of the document being processed in the Editor is sent as a parameter to the callback
functions:
myTonicEditor.saveCallback = (documentId) => {
console.log('Document ' + documentId + ' saved.');
} myTonicEditor.closeCallback = (documentId) => {
console.log('Document ' + documentId + ' closed.');
} myTonicEditor.loadedCallback = (documentId) => {
console.log('Document ' + documentId + ' loaded.');
}
In addition to callback functions, you can also set attributes that influence the appearance and/
or size of the Editor:
myTonicEditor.height = '95vh';
myTonicEditor.width = '95vw';
myTonicEditor.border = 'solid';
Once all JavaScript object attributes are set for the M/TEXT TONIC Editor, the Editor can be
inserted into the HTML page by calling the build method:
myTonicEditor.build();
A description of all attributes and methods can be found in the directory /target/bin /API/
mtextJsDoc after successful assembly or on kwconnect.
4.2 Data Provisioning
For PULL data retrieval scenarios, M/TEXT TONIC provides a Data Provisioning Service. Customer-
specific plug-ins for the actual data access are integrated into this server-side service. Data
Provisioning is activated by corresponding declarations in templates or modules.
For details, refer to the "Data Provisioning" chapter in the manual 'M/TEXT TONIC - Text
administration'.
4.3 Attachment Provisioning
In order to insert attachments from other attachment sources such as an archive, M/TEXT TONIC
has an Attachment Provisioning Service. Customer-specific plug-ins for accessing the attachment
source are integrated into this server-side service.
For details, refer to the "Attachment Provisioning" chapter in the manual 'M/TEXT TONIC -
Text administration'.
4.4 Custom Action Execution Service
The Custom Action Execution Service can be used to call up a function on the Serie M/ server via
an action link.
M/TEXT Interfaces 6.26 115

M/TEXT TONIC
For more information, please refer to the chapter "Custom Action Execution Service" in
the manual 'M/TEXT TONIC - Text administration'.
M/TEXT Interfaces 6.26 116