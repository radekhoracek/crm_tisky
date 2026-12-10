Serie M/ 6.26

Programmer's Manual

M/OMS Java API

This manual was released at 02.04.2026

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

1.  What's  new? .......................................................................................................................... 1
1.1. Deprecation and removal: Affected functions ............................................................. 1
1.1.1. Obsolete methods of the M/OMS API and M/OMS Integration Adapter ............. 1
1.1.2. Deprecated methods in ResourceAccess .......................................................... 2
1.1.3. Removing deprecated methods ....................................................................... 2
1.1.4. Remove support for additional Document Processor implementations ............. 3
1.1.5. Removal of the Integration Adapter Java API .................................................... 3
1.2. Renaming components and output folders ................................................................. 3
1.3. Additional changes ..................................................................................................... 4
1.3.1. Renaming Maven artifacts or JAR file names for public APIs ............................. 4
1.3.2. SplitDocumentStatus: Mapping from string to integer ...................................... 4
1.3.3. API extension for stack cascades in nested stacks ............................................ 5
2. Programming Interfaces (API) ................................................................................................ 6
2.1.  M/OMS  API ................................................................................................................. 6
2.1.1. M/OMS Parameter Updater ............................................................................. 7
2.2. M/OMS Integration Adapter ........................................................................................ 7
2.2.1. M/OMS Integration Adapter REST ..................................................................... 8
2.2.2. M/OMS Integration Adapter Webservice ........................................................... 8
2.3. M/OMS Post Processor ............................................................................................... 8
3.  Extensions ............................................................................................................................. 9
3.1.  Introduction ................................................................................................................ 9
3.1.1. Note on handling resources from confidential documents ............................... 9
3.1.2. Splitter Extensions .......................................................................................... 10
3.1.3. Stack Extensions ............................................................................................ 11
3.1.4. Command Extensions for Markings ................................................................ 20
3.1.5. Integrating splitter and stack extensions without a validator .......................... 21
4. Java classes for customer implementations ......................................................................... 22
4.1. Deployment and versioning of Java classes ............................................................... 22
5. Configure Custom Extensions in M/Workbench ................................................................... 23
5.1.  Introduction .............................................................................................................. 23
5.2. Creating a M/OMS Plug-in ......................................................................................... 24
5.2.1. Prerequisite Tasks: Enhancing the Target Platform ......................................... 24
5.2.2. Creating a Plug-in Project ............................................................................... 24
5.3. Creating a M/OMS Fragment ..................................................................................... 28
5.3.1. Prerequisite Tasks: Enhancing the Target Platform of Plug-in Development ..... 29
5.3.2. Creating a Fragment Project ........................................................................... 29
5.3.3. The Extension Library ..................................................................................... 30
5.3.4. Fragment Project Settings .............................................................................. 30
5.4. Creating a M/OMS Feature ........................................................................................ 30
5.4.1. Creating a Feature Project .............................................................................. 31
5.4.2. Feature Project Settings ................................................................................. 31
5.5. Creating an Update Site ............................................................................................ 31
5.5.1. Creating an Update Site Project ..................................................................... 31
5.5.2. Configuring the Update Site Map ................................................................... 32
5.5.3. Building the Update Site ................................................................................ 32

M/OMS Java API 6.26

iii

1. What's new?

Our products are continuously improved and developed. All new features, compatibility
notes, improvements as well as corrections for release 6.26 can be found in the
corresponding ReleaseNotes.

1.1 Deprecation and removal: Affected
functions

1.1.1 Obsolete methods of the M/OMS API and
M/OMS Integration Adapter

M/OMS API, Integration Adapter: Some methods are marked as deprecated. However, there are
no plans to remove the methods. The Javadoc and OpenAPI comments have been expanded to
include notes on this.

The affected methods are:

M/OMS API Java-Methoden of the class de.kwsoft.moms.api.momsclient.MomsClient:

updateAllSplitdocsOfInputdocsMatchAll(Map<String, List<String>>, Map<String, List<String>>, \
Map<String, String>, boolean)
updateAllSplitdocsOfInputdocsMatchAll(Select, Select, List<ParameterInstance>, boolean)
updateSomeSplitdocsOfInputdocsMatchAll(Map<String, List<String>>, Map<String, \
List<String>>, Map<String, String>, boolean)
updateSomeSplitdocsOfInputdocsMatchAll(Select, Select, List<ParameterInstance>, boolean)
updateSplitdocuments(Map<String, List<String>>, Map<String, String>, boolean)
updateSplitdocuments(Select, List<ParameterInstance>, boolean)
getInputdocsWithAllSplitdocs(Map<String, List<String>>)
getInputdocsWithAllSplitdocs(Select)
getInputdocsWithExclusiveSplitdocs(Map<String, List<String>>)
getInputdocsWithExclusiveSplitdocs(Select)
getParameterInstanceManager()
getSplitDocuments(Map<String, List<String>>, List<String>, List<SortParameter>)
startStack(String, Date, Map<String, List<String>>, Map<String, Serializable>, boolean, \
boolean)
startStack(String, Date, Map<String, List<String>>, Map<String, Serializable>, boolean, \
boolean, boolean)
startStack(String, Date, Select, Map<String, Serializable>, boolean, boolean, boolean)
startStack(String, Optional<Date>, Optional<Map<String, List<String>>>, Optional<Select>, \
Optional<Map<String, Serializable>>, boolean, boolean, boolean)

Integration Adapter SOAP Webservice paths:

split-doc/update-all-of-input-docs-match-all
split-doc/update-some-of-input-docs-match-all
split-doc/update
input-doc/with-all-split-docs
input-doc/with-all-split-docs2
input-doc/with-exclusive-split-docs
input-doc/with-exclusive-split-docs2

M/OMS Java API 6.26

1

What's new?

Integration Adatpter REST Webservice paths:

split-doc/update-all-of-input-docs-match-all
split-doc/update-some-of-input-docs-match-all
split-doc/update
input-doc/with-all-split-docs
input-doc/with-all-split-docs2
input-doc/with-exclusive-split-docs
input-doc/with-exclusive-split-docs2

1.1.2 Deprecated methods in ResourceAccess

The following methods of the M/OMS Extension API (class
de.kwsoft.moms.server.extension.api.ResourceAccess) are deprecated and will be removed in
version 6.27:

• getFileName(String)

• getActualProcessingPosition()

• putResource(String, Object, String, ResourceType)

• storeResource(String, Object, String, ResourceType)

• putResource(String resourceName, Object resource, String fileType, String fileName)

• storeResource(String, Object, String, String)

• storeResource(String, Object, String, String, boolean)

• storeResource(String, Object, String, String, boolean, Byte)

1.1.3 Removing deprecated methods

Extension-API:  The following deprecated method has been removed:
de.kwsoft.moms.server.extension.api.stack.StackExtensionContext#getStackStartParameters()

The following methods of the M/OMS Extension API are deprecated and will be removed in
version 6.27 from the de.kwsoft.moms.server.extension.api.ResourceAccess interface:

• getFileName(String):

• getActualProcessingPosition(): (Please use the alternative method instead

ExtensionContext#getActualProcessingPosition())

• putResource(String, Object, String, ResourceType), storeResource(String, Object, String,

ResourceType)

• putResource(String resourceName, Object resource, String fileType, String fileName),

storeResource(String, Object, String, String), storeResource(String, Object, String, String,
boolean), storeResource(String, Object, String, String, boolean, Byte):

M/OMS Java API 6.26

2

What's new?

1.1.4 Remove support for additional Document
Processor implementations

Support for arbitrary implementations of the DocumentProcessor interface for rendering,
merging, and analyzing documents in M/OMS has been removed. Only the implementation
for M/Text documents in the MFD file format is still available. The corresponding configuration
elements for configuring additional DocumentProcessor implementations for other formats have
been removed from the M/Workbench M/OMS configuration editor.

Analogously, the following changes have been made to the Extension and M/OMS APIs:

The method public DocumentProcessorFactoryManager
de.kwsoft.moms.server.extension.api.ExtensionContext.getDocumentProcessorFactoryManager(),
which has been marked as deprecated since M/OMS 6.16, has been removed.

Following methods have been removed from the
de.kwsoft.moms.configuration.modelConfiguration class:

• public List<DocumentProcessorConfiguration> getDocumentProcessorConfigurations()

• public void setDocumentProcessorConfigurations(List<DocumentProcessorConfiguration>

documentProcessorConfigurations)

The class de.kwsoft.moms.configuration.model.DocumentProcessorConfiguration has been removed.

1.1.5 Removal of the Integration Adapter Java API

The Java API of the Integration Adapter, which has been marked as deprecated, has been
removed. The Java class de.kwsoft.moms.adapters.IntegrationAdapter and other classes in the
package are therefore no longer available. Please use the M/OMS API.

1.2 Renaming components and output
folders

The moms-api-client component of the M/OMS Post Processor has been renamed to moms-mtext-
postprocessor-client, and the output folder bin/API/momsClientAPI has been renamed to bin/API/
momsMtextPostprocessorAPI. This is intended to prevent confusion with the MomsClient class from
momsAPI.

M/OMS Java API 6.26

3

What's new?

1.3 Additional changes

1.3.1 Renaming Maven artifacts or JAR file names for
public APIs

The public M/OMS Java APIs have been renamed to new Maven artifacts:

• momsAPI -> momsApiPublic

• momsExtensionAPI -> momsExtensionApiPublic

• momsEventApi -> momsEventApiPublic

• momsMtextPostProcessor -> momsMtextPostProcessorApiPublic

Artifacts that contain public APIs referenced by these projects have also been renamed.

1.3.2 SplitDocumentStatus: Mapping from string to
integer

M/OMS API, Extension API: Some APIs methods supported to obtain string representations of
split document status values for M/OMS parameter KW_STATUS. This status strings need to be
mapped to number (integer) values to be persisted to the appropriate database table column as
well as for being used in SQL statements.

The mapping supports to map from string representations of pre-defined status as well as of
user defined status configured in the M/OMS configuration.

This mapping is used to map status strings used in:

• Document selection: Instances of de.kwsoft.moms.configuration.model.select.Condition in

de.kwsoft.moms.configuration.model.select.Select passed to some methods of the M/OMS API
and appropriate Integration Adapter XML resp. JSON data.

• Methods of de.kwsoft.moms.dataprovider.runtime.model.status.SplitDocumentStatus create

instances, e.g. to pass them to methods of de.kwsoft.moms.parameter.ParameterValueRWAccess
and parameter updateParameters of some update*Splitdoc*() methods of
de.kwsoft.moms.api.momsclient.MomsClient.

• M/OMS Cockpit

With regard to the mapping of user-defined statuses, Java processes previously supported the
retention of mappings for statuses that had been changed or deleted in new configuration
versions, in case API clients that still use outdated status strings, even though the new
configuration has already been activated, still function for these outdated strings. However, this
solution was unreliable because it only worked within a process and was also dependent on the
start of the process. Clients that used outdated status strings could already cause errors in the
past. This incomplete functionality has therefore been removed. Now, only mappings for status
strings that are known in the currently used M/OMS configuration are supported.

It is recommended to only pass integer values for user-defined statuses, or to always change
the status configuration in a backward-compatible manner, i.e. not to change existing status

M/OMS Java API 6.26

4

What's new?

configurations, or to always deploy API clients that use status strings at the same time as
activating changed status configurations.

The de.kwsoft.moms.dataprovider.runtime.model.status.SplitDocumentStatus methods
which support the unreliable mapping to create instances were marked as
deprecated and will be removed in a future version. The mapping can now be done by
de.kwsoft.moms.dataprovider.runtime.model.status.SplitDocumentStatusMapper, which can be
obtained as follows:

• M/OMS-API: de.kwsoft.moms.api.momsclient.MomsClient.getSplitDocumentStatusMapper()

• Extension-Configuration-API:

de.kwsoft.moms.configuration.extension.api.ExtensionConfigurationValidator.
setSplitDocumentStatusMapper(SplitDocumentStatusMapper)

• Extension-API:

de.kwsoft.moms.server.extension.api.ExtensionContext.getSplitDocumentStatusMapper()

The servers' database access object, which needs to map the status strings passed by the
document selections' de.kwsoft.moms.configuration.model.select.Condition instances, was changed
to not support the unreliable solution any more by default.

The method de.kwsoft.moms.dataprovider.runtime.model.SplitDocument.setKwStatus(int) was
marked as deprecated. Use method setKwStatus(SplitDocumentStatus) instead, because the
SplitDocumentStatus instance returned by a call of getKwStatus() afterwards will not provide a
proper string representation from SplitDocumentStatus.toString().

For a fallback to the old behavior the ini parameter splitDocumentStatusMapperCompatibility=true
in the section [M/OMS] of the server.ini can be set.

This fallback as well as the deprecated methods of
de.kwsoft.moms.dataprovider.runtime.model.status.SplitDocumentStatus will be removed in a future
version.

1.3.3 API extension for stack cascades in nested
stacks

M/OMS API, Extension API: The M/OMS API has been extended. There is now a new method that
allows a stack to be started from an already running stack. The information regarding the stack
cascade is stored in the database so that it can be displayed later in the Cockpit.

M/OMS Java API 6.26

5

2. Programming Interfaces (API)

This documentation gives you an overview of the application possibilities of the M/OMS Java API.

The documentation is not a technically strict list of interfaces, classes and methods etc. Details of
these can be found in the relevant javadoc files, e.g. on kwconnect

Instead, the focus is more on application. Here, we want to show how the application
programmer can solve typical and specific problems with the help of the API.

Only the classes, interfaces, and similar elements documented in the official Javadoc are
considered public Java APIs. After successful assembly, this Javadoc can be found in the target/
bin/API directory.

In addition, these APIs must be located in JAR files that include “Public” in their names, for
example momsApiPublic-6.26.0.jar.

All other resources must not be used. They may change in new versions without announcement
and are therefore not stable.

2.1 M/OMS API

The M/OMS API can be addressed from your own Java programmes and offers amongst others
the following functionalities:

• Querying attributes and und M/OMS parameters of input and split documents.

• Setting M/OMS parameters of split documents.

• Starting and stopping stacks and erasers.

• Deleting of documents and stack runs.

• Access to information and operations for M/OMS Server instances running on nodes in the

application server cluster

Only a user defined in M/USER can log in to execute the relevant methods. You can also
configure a technical user for this in the SERVER.INI file. Alternatively the user can also be
provided via Single Sign-On (SSO).

To use the M/OMS API, add the JAR files from the API/momsAPI/jar directory to the classpath
of your Java project. The documentation is available as Javadoc in the API/momsAPI/javadoc
directory or at kwconnect.

M/OMS is accessed via an instance of the class de.kwsoft.moms.api.momsclient.MomsClient or
de.kwsoft.moms.api.momsclient.clustermanagerclient.ClusterManagerClient.

Instances of both classes must be used synchronously when used from different threads.

During runtime outside the application server, the Java VM parameter -
Dkwsoft.env.globalcontext=<path to client.ini> must be set:

An example of how to use the de.kwsoft.moms.api.momsclient.MomsClient class can be found in
the directory API/momsAPI/examples.

Only after activating a new version, the M/OMS configuration file is transferred to the client
again. By default, the configuration is shared by all connections.

M/OMS Java API 6.26

6

Programming Interfaces (API)

Before Version 6.6, there was one copy for each connection, and you can use the following Ini
parameter to activate this option:

[M/OMS|MomsApi]
shareConfiguration=false

Please note that the value “false” is deprecated and will be removed in a future version.
As a result, the configuration between connections is always shared. We would like to
point out that performance from M/OMS version 6.16 can be slower with the value
“false”.

2.1.1 M/OMS Parameter Updater

You can also use the de.kwsoft.moms.paramupdater.starter.MomsParameterUpdaterStarter class to
set M/OMS parameters of a greater number of split documents. The class is started

• via its main method as an independent Java programme, or

• from within another Java programme by calling the run() method of the

de.kwsoft.moms.api.paramupdater.MomsParameterUpdater class.

The parameter updater updates the M/OMS parameters of split documents. An instance of a
(customer-specific) Java-Interface de.kwsoft.moms.api.paramupdater.MomsParameterValueProvider
delivers the selection criteria on the basis of which split documents are selected and on the
M/OMS parameter values to be set Other actions (e.g. starting stacks) are possible depending
on the availability of an instance of the above-mentioned MomsClient. After the status values of
certain incorrectly processed split documents have been updated, reprint stacks can therefore
be started.

You will find a description of the methods of the interface to be implemented in the Javadoc
under API/momsAPI/javadoc e.g. on kwconnect.

To call the de.kwsoft.moms.paramupdater.starter.MomsParameterUpdaterStarter class, you have
the start scripts momsparameterupdater.sh for UNIX and momsparameterupdater.bat for
Windows at your disposal. The start scripts expect the first argument to be the name of the class
to be that the above-mentioned interface implements. Other arguments are transferred directly
to the instance of this class.

In the class
de.kwsoft.moms.api.paramupdater.example.MomsParameterValueProviderExample.java
in the API/momsAPI/examples directory, you will find an example of implementing
de.kwsoft.moms.api.paramupdater.MomsParameterValueProvider and of the use of the
de.kwsoft.moms.api.paramupdater.MomsParameterUpdater class.

2.2 M/OMS Integration Adapter

The M/OMS Integration Adapter is available as a Web service and, up to M/OMS version 6.16, as
a Java API, and is a simplified form of the M/OMS API. (For more information please take a look
into the Javadoc).

Please note that these two forms of the integration adapter will no longer be supported
in future releases. We therefore recommend not using them any longer,but instead use
the M/OMS Integration Adapter REST.

M/OMS Java API 6.26

7

Programming Interfaces (API)

2.2.1 M/OMS Integration Adapter REST

The integration adapter is available in the form of a REST web service. After assembly, the
documentation is available as a Javadoc in the \target\bin\API\momsIntegrationAdapterRest/doc
directory or on kwconnect.

The base URL is:

http(s)://<hostname>:<port>/moms-integration-adapter

The version info can be retrieved as follows

http://demo-x64:8080/moms-integration-adapter/version-info

2.2.2 M/OMS Integration Adapter Webservice

To use the Web service interface of the M/OMS Integration Adapter, you have to install this
component on the application server and then generate a Web service client from the WSDL
(WebService Description Language) for the relevant language. With Java, you can generate the
Web service client with the wsimport tool, e.g.

wsimport http://hostname:8080/momsIntegrationAdapterWS/MomsIntegrationAdapter?wsdl

You can then access the provided methods via the port object using the following instructions:

import de.kwsoft.moms.adapters.ws.IntegrationAdapter;
...
final IntegrationAdapterService service = new IntegrationAdapterService();
final IntegrationAdapter port = service.getIntegrationAdapterPort();

The URL under Quarkus is http://hostname:8080/soap/moms-integration-adapter?
wsdl.

The documentation is available as a Javadoc in the IntegrationAdapter/
javadoc directory. You will find an example for a Web service client under API/
IntegrationAdapterAPI/examples/clientWebService or on kwconnect.

2.3 M/OMS Post Processor

The API of the M/OMS Post Processor can be used to send documents and control jobs to the
server.

During runtime, the Java VM parameter kwsoft.env.globalcontext=<Path to client.ini> has to be
set. The path to the client library of the application server-client must be set, in addition to
the JAR files from the API/momsMtextPostprocessorAPI/Jar directory, in the class path. (The
documentation is available as a Javadoc in the API/momsMtextPostprocessorAPI/javadoc
directory).

You will find an example of a Java class called de.kwsoft.moms.client.MomsClientExample.java,
which demonstrates the various ways of generating a control job, in the API/
momsMtextPostprocessorAPI/examples directory.

M/OMS Java API 6.26

8

3. Extensions

3.1 Introduction

To implement your own extensions, integrate the JAR files from the API/momsExtensionAPI/jar
directory into the class path of your Java project. (The documentation is available as a Javadoc in
the API/momsExtensionAPI/javadoc directory or on kwconnect.)

Extensions are registered and configured with their class names in the M/OMS configuration file.
When the application server is running, the extension class must be loaded in the class path. To
add the JAR files to the seriem.ear use the assemly tool component installer-custom-classes (see
manual 'Installation Guide' (SerieM_Installation_En.pdf ))

Implementing the extensions is subject to restrictions in accordance with the J2EE
specification (see e.g. EJB-3.1-spezification, chapter 21.2.2 'Programming Restrictions').

3.1.1 Note on handling resources from confidential
documents

M/TEXT Documents that are marked as confidential cannot be displayed in the M/OMS
administration interface (M/OMS Cockpit), and are not available for download.

When saving resources, therefore, you must check to see if they come from such a document,
and flag them if necessary. If you do not flag the document, any existing access protection may
be lost.

In order to check whether or not any given resource comes from a confidential document, and
is therefore also considered confidential, you can use the function below which is found in the
ResourceAccess class:

java.lang.Byte getConfidentialityLevel(java.lang.String resourceName)

If the return value is <1 or zero, the resource is not classified as confidential.

To save confidential resources, please use the following function from the ResourceAccess class.
You must set a value > 0 for the confidentialityLevel parameter:

storeResource( java.lang.String resourceName,
java.lang.Object resource,
java.lang.String fileType,
java.lang.String fileName,
boolean couldExist,
java.lang.Byte confidentialityLevel)

Typical use cases include, for example, saving an updated version of the resource under the
same name, or saving an (edited) copy under a new name.

M/OMS Java API 6.26

9

Extensions

3.1.2 Splitter Extensions

You can create your own splitter extensions by implementing the
de.kwsoft.moms.server.extension.api.splitter.SplitterExtension Java interface or by expanding the
class de.kwsoft.moms.server.extension.api.splitter.SplitterExtension.

You can add a splitter extension to M/ Workbench using its class name (as the value for the
className attribute of the XML element SplitterExtension).

In M/Workbench, extension-specific settings can only be configured in the XML editor.

In order to find configuration errors at the time of configuration, and thus prevent errors
from arising later when activating the configuration file or during the splitting process, you
can create a so-called configuration validator for each splitter extension by implementing the
de.kwsoft.moms.configuration.validator.splitter.SplitterValidator Java interface or by expanding the
de.kwsoft.moms.configuration.extension.api.AbstractSplitterExtension-ConfigurationValidator class.

Similarly, you can define a configuration validator in the splitter extension configuration using
its class name (as the value for the validatorClassName attribute of the XML SplitterExtension
element). As the class name of the validator, you can also select the name of the extension with
the suffix 'validator', e.g. de.cust.CustomerExtensionValidator for the de.cust.CustomerExtension
extension.

An extension example (de.kwsoft.moms.server.splitter.extension.ExampleExtension.java), and a
configuration validator example
(de.kwsoft.moms.server.splitter.extension.ExampleExtensionValidator.java) are located in the API/
momsExtensionAPI/examples directory.

3.1.2.1 Events

Splitter extensions are called for each input document for certain events:

• START: the splitter extension is called before splitting of the next input document begins.

• START_DOCUMENT: the splitter extension is called for every split target. The target control job
is already available for this event. However, the M/OMS parameters have not yet been set in
accordance with the values of the control job and text substitutions have not yet been carried
out in the control job.

• END_DOCUMENT: the splitter extension is called for every split target. M/OMS parameters

have already been set according to the values of the control job and text substitutions have
been carried out in the control job. During this event, extensions can overwrite the values of
M/OMS parameters.

• END: the splitter extension is called once splitting of the current input document has been

completed.

3.1.2.2 Accessing Resources

The splitter provides the extensions with an instance of the SplitterExtensionContext class. This
offers access to a number of resources.

Extensions have read- write access to the resources described below:

M/OMS Java API 6.26

10

Extensions

3.1.2.2.1 M/OMS parameters

M/OMS parameters of a split target processed in one of the document events can be accessed
via an instance of the ParameterValueROAccess class (read-only), or ParameterValueRWAccess class
(read-write). Both objects are procured by the StackExtensionContext.

3.1.2.2.2 User data

The SplitterExtensionContext offers access to an instance of java.util.Map, in which key-value
pairs can be saved and read. These can be used to swap information between extensions.

3.1.2.2.3 Access to resources

The SplitterExtensionContext offers access to an instance of the ResourceAccess class. This class
uses resource names to procure documents (e.g. MFDs) and control jobs.

Default keys are defined in the following class:
de.kwsoft.moms.configuration.extension.api.ResourceNames.

3.1.2.3 Operations in the Configure Method

The SplitterExtension#configure() method is called in the
MessageDrivenBean#setMessageDrivenContext() method or in the
SessionBean#setSessionContext() method within an undefined transaction context. The M/OMS
client, database connections or JMS sources should not be accessed.

The SplitterExtension#callEvent() method should be accessed instead.

3.1.3 Stack Extensions

You can create your own stack extensions by implementing the
de.kwsoft.moms.server.extension.api.stack.StackExtension Java interface or by expanding the
de.kwsoft.moms.server.extension.api.stack.AbstractStackExtension class.

You can add a stack extension to a stack in M/Workbench using its class name (as the value for
the className attribute of the XML StackExtension element).

In M/Workbench, extension-specific settings can only be configured in the XML editor.

In order to find configuration errors at the time of configuration, and thus
prevent errors from arising later when the configuration file is activated or
during the stack run, you can create a configuration validator for each stack
extension by implementing the de.kwsoft.moms.configuration.extension.api.stack.-
StackExtensionConfigurationValidator Java interface or by expanding the de.kwsoft.moms.-
configuration.extension.api.stack.AbstractStackExtensionConfigurationValidator class.

Similarly, you can define a configuration validator in the stack extension configuration using
its class name (as the value for the validatorClassName attribute of the XML StackExtension
element). As the class name of the validator, you can also select the name of the extension with

M/OMS Java API 6.26

11

Extensions

the suffix 'validator', e.g. de.cust.CustomerExtensionValidator for the de.cust.CustomerExtension
extension.

An extension example (de.kwsoft.moms.server.stack.extension.extensions.ExampleExtension.java)
and a configuration validator example
(de.kwsoft.moms.server.stack.extension.extensions.ExampleExtensionValidator.java) are located in the
API\momsExtensionAPI\examples directory.

Stack extensions are loaded at the beginning of the stack run and have access to the settings
made for them in the stack configuration. The stack requests the following information from
each extension:

• Will parallel processing be supported?

• Should a new pass be started for the extension?

• Will the extension generate additional sheets?

• Should the extension be called for documents during the processing of which errors arose?

• For what events should the extension be called to execute actions?

• At which document can a new document collection begin?

• At which document can a new parallel stack begin?

3.1.3.1 Events

Extensions can be called for the following events:

• BEFORE_DOCUMENT_SELECT: Extensions are called once in the parallel stack starter before

the documents to be processed are selected. Extensions can use this opportunity to set values
for M/OMS parameters to influence the order of the subsequent document selection.

• START: Extensions are called once or with parallel processing, once for each parallel stack.

• DOCUMENTCOLLECTION_START: Extensions are called for this event before they are called

for the first document of a new document collection for the GROUP_START or the DOCUMENT
event.

• GROUP_START: Extensions are called with this event before event DOCUMENT at the first
document of a document group. Depending on the stack configuration, the extension is
either opened once only and used for every group being started, or opened separately for
each group when this event is called. (see Section 3.1.3.2, “Opening the extension with group
events”)

• DOCUMENT: Extensions are called for each document. At this point in time, extensions can

modify documents and set M/OMS parameters.

• GROUP_END: Extensions are called with this event after event DOCUMENT at the last

document of a document group. Depending on the stack configuration, the extension is
either opened once only and used for every group being started, or opened separately for
each group when this event is called. (see Section 3.1.3.2, “Opening the extension with group
events”)

• DOCUMENTCOLLECTION_END: Extensions are called for this event after they have been called

for the last document of a document collection for the DOCUMENT or GROUP_END event.

• END: Extensions are called once or with parallel processing, once for each parallel stack at the

end of processing.

M/OMS Java API 6.26

12

Extensions

• FINAL_END: Extensions are called once at the end of processing; in the case of parallelization,
once all parallel stacks are finished. Extensions will not be called to this event if the stack has
not processed any documents.

The stack therefore 'runs' once or several times (depending on the number of passes),
sometimes parallel, from the first to the last document and calls the extensions for the different
events.

Example 1

The following example shows the order in which events are called in two passes for two
document collections each with one document – without parallel processing:

                     Dokument-Collection 1 Durchgang 1:
START
DOCUMENTCOLLECTION_START
DOCUMENT
DOCUMENTCOLLECTION_END
Dokument-Collection 1 Durchgang 2:
START
DOCUMENTCOLLECTION_START
DOCUMENT
DOCUMENTCOLLECTION_END
Dokument-Collection 2 Durchgang 1:
DOCUMENTCOLLECTION_START
DOCUMENT
DOCUMENTCOLLECTION_END
END
Dokument-Collection 2 Durchgang 2:
DOCUMENTCOLLECTION_START
DOCUMENT
DOCUMENTCOLLECTION_END
END

Example 2

The following example shows the order in which events are called in two passes (one
capable of parallel processing, the other not) for a document collection with two
documents, run parallel in three stacks (one for pass 1 with document 1, one for pass 1
with document 2, and one for pass 2 with documents 1 and 2):

                     ParallelStack 1:
Dokument-Collection 1 Durchgang 1:
START
DOCUMENTCOLLECTION_START
DOCUMENT
END
ParallelStack 2:
Dokument-Collection 1 Durchgang 1:
START
DOCUMENT
DOCUMENTCOLLECTION_END
END
ParallelStack 3:
Dokument-Collection 1 Durchgang 2:
START
DOCUMENTCOLLECTION_START
DOCUMENT
DOCUMENT
DOCUMENTCOLLECTION_END
END

All the extensions of a pass are called in succession according to their defined order for an event.

M/OMS Java API 6.26

13

Extensions

3.1.3.2 Opening the extension with group events

If an extension is to be called for several groups defined in the stack with, for example, the
GROUP_START event, it is potentially called several times for a document if several new groups
start for this document, separately for each group.

The sequence for two extensions for all events in a pass with two groups is as follows: (from left
to right along the yellow line, the green dots mark the event calls for the relevant extension for
the relevant event).

S = Start, DCS = Document-Collection-Start, G1S = Group-1-Start, G2S = Group-2-Start, D = Document,
G2E = Group-2-End, G1E = Group-1-End, DCE = Document-Collection-End, E = End.

This is the standard procedure for new stacks starting with Version 6.6. For stacks created in
earlier versions, the extension is opened once only for all groups:

Stacks that existed before Version 6.6 are validated and opened using the old procedure. Stacks
newly added to the configuration starting with Version 6.6 are validated and opened using the
newer procedure.

The new mode can be activated via the following checkbox in the batch configuration:

ATTENTION: The checkbox is hidden after it has been activated. If you want to reactivate
the old mode, remove the attribute callExtensionGroupEventsSeparately="true" in the XML
view.

The standard procedure was changed to achieve a unified chronological sequence and improved
representation of extension calls for group events and non-group events while taking into
account group hierarchy in accordance with the stack's sorting criteria.

In the previous versions, the first extension was opened for all groups, then the second for all
groups and so on, instead of opening the first for Group 1, the second for Group 2, then the first
for Group 2 and the second for Group 2.

This creates differences in resource availability. A created resource is represented with a green *,
an available resource in green and an unavailable resource in red.

Standard-Modus::

Modus bis Version 6.5:

M/OMS Java API 6.26

14

Extensions

3.1.3.3 Extension Event to Calculate Additional Sheets

Before processing in the above-mentioned events, all the extensions which produce additional
sheets (e.g. cover sheets for document groups and print files, address sheets), will be called for
each document for a special event. In this event, the extensions announce the number of sheets
that they will generate. This is necessary for the following reasons:

• The maximum number of sheets within a document collection can be restricted. This might be
necessary if the print file produced for a document collection has to be printed on the sheets
of a paper roll, whereby the number of sheets of the print file must not exceed that of the
paper roll under any circumstances. So, before the documents are distributed to the document
collections (with limited maximum number of sheets), the number of additional sheets each
document will contain has to be known.

• At a certain point in time, extensions may require information about the number of sheets
though this information is only available later. For example, in a DOCUMENT event, an
extension is supposed to add to the first document of the document collection a stack cover
sheet with information about the number of sheets of all the documents of the document
collection, including address sheets. This information, however, is generated by another
extension in the DOCUMENT events of the subsequent sheets. Or, at the beginning of a
document group, a cover sheet, with information about the number of sheets of the entire
group, is supposed to be added to the first document of the group. Were the number of
additional sheets generated by all the extensions not already known, the extensions in these
cases would have to be redeployed in another pass. This would diminish performance because
document-specific resources would have to be reloaded and, in the case of parallel processing,
other parallel stacks would have to be started.

Extension 1 generates additional sheets for document 2. After it, extension 2 for
document 1 has to be informed about these additional sheets. Since document 2 is
processed after document 1, extension 2 would have to be redeployed to another
pass so that document 2 has already been processed by extension 1 when document
1 is processed by extension 2. If resources have to be loaded for each document, this
now has to be done twice for each document.

• If the documents to be processed are distributed over several parallel stacks, which call

extensions only for some of the documents, these parallel stacks have to be given initialisation
values. For example, in the second parallel stack of a document collection an extension has to
know how many additional sheets will be generated by extensions in the first parallel stack of
the document collection.

If the number of sheets is limited for each document collection, extensions may be called
repeatedly for a document in this event. This is due to the process of determining the limits of
document collections:

If, at a certain document, the sheet limit of the document collection is exceeded (original plus
additional sheets), one of the preceding documents will mark the new end of the document
collection. Due to this change in the content of the document collection, it is possible that
extensions will now generate a different number of additional sheets. The extensions will
therefore be called again to calculate the number of additional sheets for all the documents
up to the new end of the document collection. This is repeated until the end of a document
collection no longer exceeds the set sheet limit.

The number of additional sheets of an extension should be calculated as fast as possible. If the
calculation takes too long, the result should be buffered so that it is immediately available to a
document when the extension is called up again. The result could then also be transferred as an
initialisation parameter to extensions in the parallel stacks, so that the calculation does not have
to be repeated when a document is actually processed in the DOCUMENT event.

After a limit has been exceeded, runtime parameters and resources that were created or
modified during the collection will be reset to the values they had before the first document of

M/OMS Java API 6.26

15

Extensions

the collection. This resetting of the values takes place at the beginning of a document collection
when the extension for calculating additional sheets is called again.

Persistently saved resources, which were saved in the previous pass with one of the documents
of the collection before the limit was reached, are now available as of this pass since they are not
deleted when their values are reset.

When an extension is called to calculate the number of additional sheets, it can only access
indexed M/OMS parameters. Access to other document-specific resources (e.g. the control job
file), is not possible. This means that all the information required to calculate the number of
additional sheets has to be stored in M/OMS parameters.

An extension can add a maximum of 127 sheets to a document.

3.1.3.4 Extensions in Parallel Stacks

If parts of a document collection are processed in parallel stacks, an instance of each extension
will be generated in the separate parallel stacks.

Each extension instance of the parallel stack starter can transfer so-called parallel stack
initialisation parameters to the corresponding instance in the parallel stack. This is necessary,
for example, when the instance in the parallel stack has to calculate data, for which it requires
information about those documents which occur before the first document of the parallel stack.

An extension which assigns documents to groups requires the group numbers. The
number of the first group, with which the parallel stack starts, therefore has to be
transferred in the parallel stack initialisation parameter to the instance in the parallel
stack. Calculating the parallel stack initialisation parameters in the instance of the
parallel stack starter should be as fast as possible because in the starter this is done
successively for all extensions.

3.1.3.5 Accessing Resources

The stack provides the extensions with an instance of the StackExtensionContext class. This
offers access to all kinds of resources.

Extensions have read-write access to the resources described below:

3.1.3.5.1 M/OMS parameters

M/OMS parameters are accessed via an instance of the ParameterValueROAccess class (read-
only for all indexed documents of the parallel stack starter, or those of the parallel stack) or the
ParameterValueRWAccess class (read-write for all M/OMS parameters. Both objects are procured
by the StackExtensionContext.

A stack has to be told beforehand which M/OMS parameters an extension wishes to have read
access to because

• with indexed M/OMS parameters, the select command for the database has to be expanded

accordingly, and

• with non-indexed M/OMS parameters, the control job has to be loaded.

M/OMS Java API 6.26

16

Extensions

If many indexed M/OMS parameters are accessed by extensions, then stacks with many
documents will have increased memory requirements. This is because the M/OMS parameter
values for all documents in the parallel stack starter, as well as for documents in the parallel
stacks, are saved in the memory.

M/OMS parameters cannot be set or read during the BEFORE_DOCUMENT_SELECT event. During
the DOCUMENT_CALCULATE_ADDITIONAL_SHEETS event, they can be set in order to be available
for additional extensions called by the same event. However, they are not saved persistently in
the database.

With Event FINAL_END, the M/OMS parameters of the last document are available.

To access values of M/OMS parameters, the stack must select the values from the database or
load the control job before executing the extensions. Therefore, self-developed stack extensions
must call the method de.kwsoft.moms.server.extension.api.stack.StackExtension.callEvent(int)
while calling the method de.kwsoft.moms.server.extension.api.stack.StackExtensionContext.
addDocumentParameterNameToSelect(String) for each M/OMS parameter required by the
extension later, so that the instances of de.kwsoft.moms.parameter.ParameterValueRWAccess
and de.kwsoft.moms.parameter.ParameterValueROAccess, which can supply values via the
corresponding methods of the StackExtensionContext. If this does not happen, warning
messages are written to the log file when accessing an unannounced parameter. However, as of
version 6.14, an exception is thrown so that the stack potentially terminates, depending on the
JavaScript stack extension configuration or the extensions implementation.

3.1.3.5.2 Runtime information

During the stack run, extensions can set parameters which are then available to subsequent
extensions. The Extension Runtime Parameters table in the appendix of the manual
'Configuring and Administrating of M/OMS' (MOMS_Administration_En.pdf ) shows which runtime
information is set by which extension.

For general information on resources, runtime parameters and user data, see chapter
"Availability of resources, runtime parameters and user data" in the manual 'Configuring
and Administrating of M/OMS' (MOMS_Administration_En.pdf ).

3.1.3.5.3 User data

The StackExtensionContext offers access to an instance of java.util.Map, in which key-value pairs
can be stored and read. This instance can be used to swap information among extensions, if
these are executed in the same parallel stack. For this information is transmitted from parallel
stack starter to parallel stack and back, it would be better to use the runtime information
described below.

3.1.3.5.4 Runtime parameters

The StackExtensionContext offers access to a list of parameters which is sent from the parallel
stack starter to the parallel stack and returned. The extensions should use these parameters
to swap data when parallel processing cannot be ruled out. A list of values can exist for each
parameter, when, for example, extensions in the various parallel stacks set values under the
same parameter names.

M/OMS Java API 6.26

17

Extensions

In every parallel stack, the renderer extension generates a parallel stack collect file
which contains only the rendered documents of the particular parallel stack. The
instances of the renderer extension in the parallel stacks set the name of the file as a
parameter under a certain key. In the ensuing pass, the collect extension receives, for
this key, a list of all the names of the files created in the parallel stacks which it then
assembles.

There are some runtime parameters, which are always availabe and which are set by the stack
run, e.g. the Run-Id of the stack or the number of the currently processed document collection.

3.1.3.5.5 Resources

The StackExtensionContext offers access to an instance of the ResourceAccess class. This
provides documents (e.g. MFDs), control jobs and print files (except collect print files) using the
names of resources.

The default keys are defined in the following class:
de.kwsoft.moms.configuration.extension.api.ResourceNames. There are names of resources for
which the ResourceAccess supplies alternative resources.

The control job file is supposed to receive more information (e.g. add a sheet). In
the process, changes made in the control job by previous extensions are not to
be lost. There might not be any stored extensions. Therefore, the resource name
ResourceNames.RES_CURR_STACK_OR_SPLITTER_MCJ can be used to query either the
original control job that was created by the splitter, or the control job that was already
modified in the stack run by stored extensions.

If extensions create or modify resources, they can store these resources temporarily or
persistently. A persistently-stored resource is also available to extensions in subsequent passes
in parallel processing.

For performance reasons, the resource ResourceNames.RES_CURR_STACK_OR_SPLITTER_MCJ
must not be persisted by the extensions themselves. This will be done for each document by the
stack at the end of the document event, if the stack has been configured to do so (i.e. to persist
the control job).

3.1.3.6 Logging

The StackExtensionContext provides an instance of the
de.kwsoft.moms.server.extension.api.stack.StackLogger class that can be used to create log output
statements via the appender of the MOMS|SERVER|STACK logger. For identification purposes
these log output statements are assigned the name of the stack and the run-ID.

More information about the configuration of the loggings can be found in the
Installation Guide (SerieM_Installation_En.pdf).

3.1.3.7 Accessing the control job

The extensions write changes, such as, for example, information on additional sheets, markings
and so on to the controljob. Thus, the controljob lists all changes within the document.

M/OMS Java API 6.26

18

Extensions

They receive the controljob via ResourceAccess#getResource() with the resource name STACK_MCJ.
This either delivers the original controljob for the relevant split document, or a controljob saved
by the extension or a previous extension in the stack under the resource name listed above,
using ResourceAccess#putResource().

To save changes after altering the controljob, use ResourceAccess#putResource(), not
ResourceAccess#storeResource(). This is important as whether or not the controljob is saved
persistently as a resource STACK_MCJ depends on the stack configuration. If it is to be saved
persistently, the stack will save the controljob at the end of the pass.

For performance reasons, ResourceAccess#getResource() delivers a reference, not
a copy of the controljob. This means that changes to a controljob are visible for
subsequent extensions and can be saved persistently even if you do not open
ResourceAccess#putResource().

3.1.3.7.1 Adding sheets to a controljob

If you want to add sheets to a controljob, you must announce the number of sheets by opening
the method StackExtensionContext#increaseDocumentsAdditionalSheetCount(int sheetCount). This
must be done either within the event for calculating additional sheets or within the event in
which the sheets are to be added.

In addition, the extension must return a value of true when opening the method
StackExtension#createAdditionalSheetsInDocuments().

The number of additional sheets created for all extensions using this method is saved in the
M/OMS parameter KW_STACK_SHEETS, so it is available for reprint stacks or next stack within a
cascade.

3.1.3.7.2 Support for error-tolerant stack runs

For each extension, you can configure whether the stack run terminates or continues after
an exception is thrown. When resuming, the processing of the document in which the error
occurred, or other documents to be processed together, can be skipped by programmatically
deactivating the extensions to be called for this via JavaScript or Java extensions. For this
procedure, please note the following:

1.

2.

3.

The method
de.kwsoft.moms.server.extension.api.stack.StackExtension.deactivate(Map<String,
Object>) should be implemented to support deactivation of your extension.

The method
de.kwsoft.moms.server.extension.api.stack.StackExtension.callForErrorDocuments()
should always return true if the extension to the DOCUMENT event should also be able
to be called for erroneous documents, i.e. for documents whose M/OMS parameter
KW_STATUS has received the ERROR_IN_STACK_PROCESSING due to the previous
occurrence of an error.

The exception
de.kwsoft.moms.server.extension.api.stack.StackExtensionDocumentException
should no longer be thrown when calling the method
de.kwsoft.moms.server.extension.api.stack.StackExtension.callEvent(int), because the decision
about whether to continue a stack run should no longer be made via the exception type,
but via programmatic analysis of the error message.

M/OMS Java API 6.26

19

Extensions

4.

Regarding the determination of the number of sheets of documents, see chapter "Problems
with the number of sheets created in a stack run and the total number of sheets for
documents and document lots" in the manual 'Configuring and Administrating of M/OMS'.

For more information on error-tolerant stack runs, see also chapter 'Support for error-
tolerant stack runs' in the 'Configuring and Administrating of M/OMS' manual.

3.1.4 Command Extensions for Markings

You can create your own marking command extensions by implementing the following
Java interface: de.kwsoft.moms.server.extension.api.stack.marking.CommandExtension. It
is easier, however, to expand the, de.kwsoft.moms.server.extension.api.stack.marking.-
AbstractCommandExtension class, that implements this interface because a number of methods
have already been implemented here and useful methods (e.g. to code the command values) are
provided. Furthermore, your implementation thus remains compatible with newer versions of
the interface, should this be expanded in a new release. New methods of the interface do not
therefore have to be implemented again.

You can set a command extension in a command in M/Workbench using its class name (as the
value for the className attribute of the XML Command element).

In M/Workbench, extension-specific settings can only be configured in the XML editor.

In order to find configuration errors at the time of configuration, and thus prevent errors from
arising later when the configuration file is activated or during the stack run, you can create
a configuration validator for each command extension by implementing the following Java
interface:de.kwsoft.moms.configuration.validator.stack.marking.CommandExtensionValidator.

It is easier however to expand the:

de.kwsoft.moms.configuration.validator.stack.marking.commands.AbstractCommand-
ExtensionValidator class

because a number of methods have already been implemented here and useful methods (e.g. to
read out inherited configuration attributes) are provided.

You can also set a configuration validator in a command using its class name (as the value
for the validatorClassName attribute of the XML Command element). As the class name of
the validator, you can also select the name of the extension with the suffix 'validator', e.g.
de.cust.CustomerExtensionValidator for the de.cust.CustomerExtension extension.

An example of a command extension (de.kwsoft.moms.server.stack.extension.
extensions.marking.commands.ExampleCommand-Extension.java), and of a configuration validator
(de.kwsoft.moms.server.stack.extension.extensions.marking.commands.ExampleCommandExtension
Validator.java) are located in the API\momsEngineAPI\examples directory. Use the following
XML code to insert both classes in the configuration of one of your stacks under the command
element of the marking element within the marking extension:

<StackExtension:Command name="Example Command" encoding="STR_DECIMAL" length="8"
position="1"
className="de.kwsoft.moms.server.stack.extension.extensions.marking.commands.
ExampleCommandExtension"
<StackExtension:ExtensionConfiguration documentParameterName="KW_SPLIT_ID"/>
</StackExtension:Command>

M/OMS Java API 6.26

20

Extensions

3.1.5 Integrating splitter and stack extensions
without a validator

If, as in the following chapter, M/Workbench is not expanded by a plug-in, which contains an
implementation of a validator for configuring a self-developed splitter or stack extension, the
following problem will arise when the M/OMS configuration is being validated:

Since no validator has been loaded, the events for which the extension should be called will not
be known, and neither will the runtime parameters or resources it makes available or needs.
Consequently, there will be configuration errors when other extensions inform the M/OMS
configuration validator that they need these parameters or resources..

Furthermore, no information for these extensions will be shown in the list of passes and
extensions of the stack in the M/Workbench error view.

To avoid these problems, you can select a stack and splitter extension of the 'user extension' type
in the M/OMS configuration editor. You can then determine which „real“ extension (i.e. the one
for which there is no validator) this stack and splitter extension should load so that all calls are
directed to it. You can then determine the events for which the user extension should be called,
and the parameters and resources it should make available.

If the extension to be called requires XML elements or attributes for its configuration, these can
be inserted in the ExtensionConfiguration element of the user extension.

This ExtensionConfiguration element, along with the elements and attributes required by the
user extension itself, is passed on to the extension to be called. The extension therefore has to
ignore these elements and attributes, which are unknown to it, and possibly have access to the
configuration attributes of the user extension (e. g. for parallelisation), which are announced to
the M/OMS configuration validator by the user extension validator.

This thus ensures that the extension behaves during runtime exactly as defined at the time of
configuration.

During runtime, therefore, settings from the user extension configuration will be used in the
stack. The relevant methods of the extension to be called will not be called. The following
attributes, elements and methods are involved:

User-Extension Configuration Attribut

not called method in extension

<ExtensionConfiguration canRunParallel=““>

StackExtension#canRunParallel()

<ExtensionConfiguration
executeInNewPass=““>

<ExtensionConfiguration
executeNextExtensionInNewPass=““>

StackExtension#executeInNewPass

StackExtension#executeNextExtensionInNewPass

<ExtensionConfiguration> <Events><Event>

StackExtension#getEventsToCall()

<ExtensionConfiguration>
<Events><Event><GroupName>

StackExtension#getGroupNames()

Naturally, the extension to be called has to make available during runtime all the parameters and
resources configured in the user extension.

M/OMS Java API 6.26

21

4. Java classes for customer
implementations

4.1 Deployment and versioning of Java
classes

Java classes for customer implementations of various interfaces of the APIs are provided in
the Java class path of the M/OMS server by storing the containing jar files in the M/Workbench
project MOMS_Customer_Classes and providing them to the server via the repository
synchronization. In this case, the versioning and validity of a class version at a specific time, e.g.
batch start time, is taken into account within the server, just as it is for other resources.

The supported interfaces and classes include:

• de.kwsoft.moms.configuration.extension.api.SplitterExtensionConfigurationValidator

• de.kwsoft.moms.configuration.extension.api.stack.StackExtensionConfigurationValidator

• de.kwsoft.moms.configuration.validator.stack.marking.CommandExtensionValidator

• de.kwsoft.moms.server.extension.api.splitter.SplitterExtension

• de.kwsoft.moms.server.extension.api.stack.StackExtension

• de.kwsoft.moms.server.extension.api.stack.marking.CommandExtension

• Classes with static formatting methods for format templates for the general file extension.

• Classes used by JavaScripts for JavaScript splitter or stack extension.

The following interface implementations cannot be provided via the repository synchronization:

• de.kwsoft.muser.sso.LoginProvider

• de.kwsoft.moms.api.paramupdater.MomsParameterValueProvider

M/OMS Java API 6.26

22

5. Configure Custom Extensions in
M/Workbench

5.1 Introduction

To make a custom extension configurable in M/Workbench, and to validate the configuration, a
'Plug-In' for M/Workbench has to be created. The M/Workbench is an Eclipse-Application, and the
plug-in to create is an Eclipse-plug-in. The information in the following chapters refer to Eclipse
version 3.6 (Helios).

There are two points of an extension that have to be regarded in M/Workbench:

• The first point is the configuration the new extension depends on. As the settings are specific
to the particular extension this aspect can be seen as independent from other extensions.
Therefore the configuration is made available via an independent plug-in, where a plug-in
generally adds new features and capabilities to M/Workbench.

• The second point concerns the validation of the whole M/OMS configuration. Here the new

extension should be made a part of an existing plug-in, which ensures correct settings for all
extensions. This is realized with a fragment, which is a mechanism used to replace or extend
the functionality of an existing plug-in.

After these objects have been created we need to establish another two objects to enable the
installation of the new extension:

The plug-in and the fragment have to be integrated in a feature. Features are used to package a
group of plug-ins together into a single installable and update-able unit.

And finally this feature will be published by an update site, that is used to organize and export
features so they can be installed into Eclipse applications like M/Workbench.

This documentation focuses on the tasks necessary to make such an extension available to the
M/OMS configuration in M/Workbench. It assumes that you are working in the eclipse Java IDE
to create the mentioned projects. It refers to them in a kind of "How to" or "walk trough" and will
guide you step by step through all specific projects you need.

M/OMS Java API 6.26

23

Configure Custom Extensions in M/Workbench

5.2 Creating a M/OMS Plug-in

A plug-in adds new features and capabilities to M/Workbench.

The configuration of a customer specific extension that has been created for M/OMS, has to be
made available in M/Workbench by creating a corresponding plug-in.

5.2.1 Prerequisite Tasks: Enhancing the Target
Platform

The new plug-in you are going to create will depend on other plug-ins. These plug-ins are either
standard plug-ins of the eclipse environment or have to be made available by enhancing the
Eclipse preferences configuration by adding external plug-in sources.

Such a basic plug-in is the de.kwsoft.tools.xml.config.ui_<version>.jar.

The file can be found in directory plug-ins of installed M/Workbench or in the directory
created by the assembly tool .\target\bin\Workbench\updateSite\plugins.

To add this plug-in to eclipse execute the following steps:

1.

2.

3.

4.

5.

6.

7.

8.

9.

Open Eclipse menu ‘Windows/Preferences’.

In 'Preferences' dialog expand node 'Plug-in Development' and mark 'Target Platform'.

On the right side select 'Running Platform (Active)' and press button 'Edit...'.

In dialog 'Edit Target Definition' select panel 'Locations' and press button 'Add...'.

In dialog 'Add Content' mark entry 'Directory' and press button 'Next'.

Edit location directly or press button 'Browse...' and navigate to directory you have stored
the jar file to use.

Press button 'Finish...' until dialog 'Preferences' reappears with 'Target Platform' selected.

Press button 'Reload...' to publish the changed preferences.

Leave dialog by pressing button 'OK'.

5.2.2 Creating a Plug-in Project

To create a new plug-in project in eclipse:

• Open 'file/new/project, select 'Plug-in Project' and press 'Next'.

• Set project name (referring to the extension name) in 'Plug-in Project' dialog, leave rest as is

and press 'Next'.

• Set provider name (e.g. name of your company) in content dialog, deactivate option 'Generate

an activator…' and press 'Next'.

M/OMS Java API 6.26

24

Configure Custom Extensions in M/Workbench

• Deselect check box 'Create a plug-in using one of the templates' in the 'Template' dialog and

press 'Finish'.

• If dialog 'Open Associated Perspective?' appears, confirm with 'YES'.

5.2.2.1 Adding directories and files

Some folders and files have to be added to the newly created plug-in project:

Folder/File

Content

src

This folder has been created automatically.

Later you will create a package with file MOMSEditorResources.java extending
de.kwsoft.plugin.res.PluginResources in this folder.

import java.util.ResourceBundle;
import de.kwsoft.plugin.res.PluginResources;

public class MOMSEditorResources extends PluginResources {
public static final String PLUGIN_ID =
"de.customer.tools.xml.config.moms";
public MOMSEditorResources() {
super();
}
@Overrideprotected String _getPluginID(){
returnPLUGIN_ID;
}
@Override
public synchronized ResourceBundle getResourceBundle
(String baseName)
 {ResourceBundle bundle = ResourceBundle.getBundle("res."+baseName);
return bundle;
}
}

xmlSchemas

• Create folder xmlSchemas.

• Create a dummy file in folder xmlSchemas: file/new/other/xml/XMLSchema

(extension.xsd)

This file will provide the schema definition of the xml-configuration of your extension. The
content of this file will depend on the needs of your extension.

<?xmlversion="1.0"encoding="UTF-8"?>

<schema
xmlns="http://www.w3.org/2001/XMLSchema"
xmlns:xs="http://www.w3.org/2001/XMLSchema"
targetNamespace="http://www.example.org/DemoExtension"
Xmlns:tns="http://www.example.org/DemoExtension"
xmlns:gui="http://www.kwsoft.de/xml/editor/gui"
elementFormDefault="qualified">

    <xs:elementname="ExtensionConfiguration">
        <xs:annotation>
            <xs:appinfo>
              <gui:gui-info
label="${res:ExtensionConfiguration} Customer Stack Extension"
showInTree="false"showAsParent="true"root-extension-element=
"true"/>
            </xs:appinfo>
         </xs:annotation>

<xs:complexType>

M/OMS Java API 6.26

25

Configure Custom Extensions in M/Workbench

Folder/File

Content

<xs:attributename="anAttribute"type="xs:string"use="required">
<xs:annotation>
<xs:appinfo>
<gui:gui-infolabel="${res:anAttribute}">
<gui:tooltip>${res:anAttribute.hint}</gui:tooltip>
</gui:gui-info>
</xs:appinfo>
</xs:annotation>
</xs:attribute>
</xs:complexType>
</xs:element>

</schema>

res

• Create folder res.

Content: All labels and hints referenced in <project>/xmlSchema/extension.xsd are shown
in the M/Workbench editor at configuration time. The following resource properties files are
necessary: labels.properties, labels_de.properties.

• In res folder select ‘file/new/other/ResourceBundle' and press 'Next'.

• In dialog 'ResourceBundle' verify folder is set to 'res'. Set Base name to 'labels' and add

empty locale as default. Add as many other locales as needed and press 'Finish'.

Select 'Open With' 'ResourceBundle Editor' to edit the property.

icons

• Create folder icons.

Content: All icons referenced in <project>/xmlSchema/extension.xsd file at element nodes
that will be shown in the M/Workbench editor at configuration time.

Formats: *.gif, *.png,*.jpg, (*.ico, *.bmp).

5.2.2.2 Project Settings

In the opened plug-in project go to the tabs mentioned below and ensure the settings:

M/OMS Java API 6.26

26

Configure Custom Extensions in M/Workbench

Tab

1. Overview

Settings

deselect check box Activate this plug-in when one of its classes is loaded

2. Dependencies

Required Plug-ins (list on the left side)

enable check box This plug-in is a singleton

• add org.eclipse.ui

• add org.eclipse.core.runtime

• add org.eclipse.wst.xml.core

• add de.kwsoft.tools.xml.config.ui

Press properties button to remove version dependencies.

• Leave other options untouched.

• Save the project.

3.

After adding the Plugins on Dependencies tab you can create a package with
class file MOMSEditorResources.java in the src folder.

• Create package of your choise.

• Create class file MOMSEditorResources.java in that package.

• Implement Class MOMSEditorResources.java by copying sample

implementation (see below) to your file and change the definition of the
public static final String PLUGIN_ID = "xxx" according to your needs.

4. Runtime

• Save your project.

Classpath dialog:

• add "."

Exported Packages dialog:

• add package(s) that have been previously created in "src"-directory.

• Save your project.

Extensions

• Add the following extensions under ‘All extensions‘ (button ‘Add‘):

de.kwsoft.tools.xml.config.ui.pluginResources

de.kwsoft.tools.xml.config.ui.iconsDirectories

org.eclipse.wst.xml.core.catalogContributions

de.kwsoft.tools.xml.config.ui.extensionConfigurators

• Configure the extensions on 'Extension Element Details':

de.kwsoft.tools.xml.config.ui.pluginResources

-->sub node (pluginResource) is automatically established.

- Mark the automatically created sub node pluginResources and set the
following properties:

id: Set value to targetNamespace (equivalent xmlns:tns) defined in the xsd file
of your extension.

class: Set to <packagename>.MOMSEditorResources.

de.kwsoft.tools.xml.config.ui.iconsDirectories

M/OMS Java API 6.26

27

Configure Custom Extensions in M/Workbench

Tab

Settings
If you have any icons in for your project place them into a directory named
"icons" on the project root and set property path to "/". Set property Id to give
any unique value.

org.eclipse.wst.xml.core.catalogContributions

• Do a right click on "org.eclipse.wst.xml.core.catalogContributions" and add

new "catalogContribution".

• Do a right click on established sub node "(catalogContribution)" and add a

new uri to catalogContribution (Context menu -> new -> uri).

uri: URI of schema.xsd previously defined for this extension plug-in
(xmlSchema/*.xsd).

name: namespace defined in schema.xsd of this extension plug-in.

de.kwsoft.tools.xml.config.ui.extensionConfigurators

• Set property "id" to the name of the extension (<package name>.<extension

name>) this plug-in is build for.

• Set property "elementName" to "StackExtension" (referencing tag

<StackExtension> in moms.conf.xml)

• Set property "idAttributeName" to "className" (referencing <StackExtension
className="">). So the configuration will set the propper class name of the
extension.

• Set property "xmlNamespace" to the namespace defined in schema.xsd of

this extension plug-in.

• Set optional property "displayName" to a value of your choice.

• Set optional property "icon" to an icon defined in "icons"-directory (if existing)

Extension Points

Nothing to do here.

Build

Ensure that in 'Runtime Information': Library '.' is defined.

'Binary Build': Folders and files are checked: META-INF, bin, icons, plugin-xml,
res, xmlSchemas.

Other tabs can be used for a quick overview or for direct access of settings (recommended for
advanced users only).

5.3 Creating a M/OMS Fragment

A fragment is used to replace or extend the functionality of an existing plug-in.

To enhance the validation of the MOMS configuration in M/Workbench with the validator
of a customer extension it has to be added to M/Workbench as a fragment of the moms-
configuration plug-in (File: de.kwsoft.moms.configuration_6.x.0.xxx.jar).

M/OMS Java API 6.26

28

Configure Custom Extensions in M/Workbench

5.3.1 Prerequisite Tasks: Enhancing the Target
Platform of Plug-in Development

To enable the selection of the host plug-in this fragment will depend on the Eclipse preferences
configuration has to be enhanced by adding an external plug-in.

The file in question is 'de.kwsoft.moms.configuration_<version>.jar'. It can be found in plugins
directory of installed M/Workbench or in the target directory of the assembly in \target\bin
\Workbench\MTextWorkbench-win32.win32.x86_64.zip:

workbench\plugins\de.kwsoft.moms.configuration_<version>.jar\

To add the plug-in to eclipse execute the following steps:

1.

2.

3.

4.

5.

6.

7.

8.

9.

Open Eclipse menu Windows/Preferences

In dialog 'Preferences' expand node 'Plug-in Development' and mark 'Target Platform'

On the right side select 'Running Platform (Active)' and press button 'Edit...'

In dialog 'Edit Target Definition' select panel 'Locations' and press button 'Add...'

In dialog 'Add Content' mark entry 'Directory' and press button 'Next'

Edit location directly or press button 'Browse...' and navigate to the directory you have
stored the jar file to use.

Press button 'Finish...' until dialog 'Preferences' reappears with 'Target Platform' selected.

Press button 'Reload...' to publish the changed preferences.

Leave dialog by pressing button 'OK'.

5.3.2 Creating a Fragment Project

To create a new fragment project in eclipse:

1.

2.

3.

4.

Select ‘file/new/project/Plug-in-Development/Fragment project' and press 'Next'.

Set project name in Fragment Project, leave rest as is and press 'Next'.

In the Fragment Content: Properties: Set properties as desired.

In the Fragment Content: Host Plug-in: Plug-in ID: set to
"de.kwsoft.moms.configuration" (use browse button). Set minimal and/or maximal version
or remove version numbers completely, if no version dependencies exist and press 'Finish'

M/OMS Java API 6.26

29

Configure Custom Extensions in M/Workbench

5.3.3 The Extension Library

The extension you have created in a separate project lately or at least its validator has to be
made part of the M/OMS configuration in the M/Workbench.

To include the extensions/validators code into the fragment proceed as follows:

1.

2.

Create a 'lib' directory in the fragment project root and copy your extensions jar-file into it.

Right-click on the jar-file, context menu 'Build Path' / 'Add to Build Path'. Alternatively you
can also open project properties / build path / add jar.

5.3.4 Fragment Project Settings

In the open fragment project go to all the tabs mentioned below and ensure the settings.

Tab

Overview

Runtime

Settings

check general information and execution environment are OK

Classpath:

- new "."

- add "lib/<extension>.jar

Exported Packages:

- add extension package name from jar file.

(If subpackages, e.g. RES, are not shown go back to Overview /Exporting and
press "Organize Manifests Wizard". Accept all defaults.)

Build

Binary Build (settings on the left side)

- Selected check boxes: META-INF, lib/<extension>.jar

Source Build (settings on the right side)

- nothing is selected or deselect all.

5.4 Creating a M/OMS Feature

A feature is used to package a group of plug-ins together into a single installable and updatable
unit.

Features have a manifest that provides basic information about the feature and its content.
Content may include plug-ins, fragments and any other files that are important for the feature.
A feature can also include other features. The delivery format for a feature is a JAR, but each
included plug-in will be provided as a separate JAR.

M/OMS Java API 6.26

30

Configure Custom Extensions in M/Workbench

5.4.1 Creating a Feature Project

To create a new feature project in eclipse go to menu:

1.

2.

3.

Select ‘File/new/project/Plug-in-Development/Feature Project’ and press’Next’ button

Set Feature Properties: project name and other properties and press ‘Next’ button

Set Referenced Plug-ins and Fragments: Select the extensions plug-in and fragment projects
(from workspace) and press ‘Finish’ button.

5.4.2 Feature Project Settings

In the feature project go to all tabs mentioned:

Tab

Overview

Information

Content

Check if general information and supported environments are OK

Provide settings for "Feature Description", Copyright Notice", "License
Agreement" and "Sites to Visit" as desired

Plug-ins

Check if all previously selected plug-ins and fragments are in the list

Included Features

Dependencies

Installation Details

nothing to do

nothing to do

nothing to do

Build

1. Binary Build (settings on the left side)

- Selected check boxes: feature.xml

2. Source Build (settings on the right side)

further tabs

- nothing is selected

just control settings

5.5 Creating an Update Site

Update sites are used to organize and export features so they can be installed into Eclipse
applications.

5.5.1 Creating an Update Site Project

To create a new update site project in eclipse go to menu:

1.

Select ‘File/new/project/Plug-in-Development/Update Site Project’ and press the ‘Next’
button.

2.

Set the project name and press the ‘Finish’ button.

M/OMS Java API 6.26

31

Configure Custom Extensions in M/Workbench

5.5.2 Configuring the Update Site Map

• Add the feature project of the new extension you have created previously.

If desired create a new category and add the feature into this category. Define an id and name
and if desired give a description of the installed feature.

5.5.3 Building the Update Site

• On ’Site Map’ tab press ’build’ or ’build all’ button to build the Update Site project.

This has to be done every time an included plug-in, fragment or feature has changed.

The Update Site project folder will then contain the files and directories needed for the
installation of your software.

• site.xml

• features/<feature_filename>.jarplugins/<plugin_filename>.jar, <fragment_filename>.jar

• Copy this directores and files to a central folder that is accessible for all workstations.

Other files, which can also be found in the project folder are not needed to establish a local
repository for the installation of the new software and may be omitted.

To create a new repository for installation and updates in M/Workbench :

1.

2.

3.

4.

Click ‘Install New Software‘ option in ‘Help‘menu.

On dialog ‘Available Software Sites‘ click ‘Add‘ button.

On dialog ‘Add Repository‘ type a name into the Name text box.

Click ‘Local... ‘ to specify the directory location of the site in your local file system.

Your features project will now be selectable in the dialogs list of available software and is ready
to be installed.

When you have modified any of the fragments, plug-ins or feature project settings you have to
rebuild the Update Site project and copy it again to the same location in the file system.

Then just click ‘Check for Updates’ option in the M/Workbench ‘Help’ menu and follow the
indicated steps to complete the installation of the update.

M/OMS Java API 6.26

32

