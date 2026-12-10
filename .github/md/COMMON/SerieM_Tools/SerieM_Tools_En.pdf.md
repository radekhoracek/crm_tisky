Serie M/ 6.26

User Manual

Serie M/ Tools

This manual was released at 16.04.2026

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

1.  The  AFP  Tool ......................................................................................................................... 1
2.  The  PCL-Tool .......................................................................................................................... 4
3. The M/TEXT Batch Processor ................................................................................................. 5
3.1. Tasks and Operations ................................................................................................. 5
3.2. Configuration Options ................................................................................................. 6
3.2.1. config.properties Configuration File ................................................................. 6
3.2.2. Performance Settings ....................................................................................... 7
3.2.3. Splitting XML Input Files and Special Input formats .......................................... 7
3.2.4. Calling the M/TEXT Batch Processors via Integration Adapter REST ................... 8
3.2.5. Callbacks for error correction ........................................................................... 8
3.2.6. Parameters in the config.properties File when calling the M/TEXT Batch
Processor ................................................................................................................... 9
3.3. M/TEXT Batch Processor as a Standalone Program ................................................... 12
3.4. Calling the M/TEXT Batch Processors from a Java Program ........................................ 12
4. The M/TEXT Batch Adapter .................................................................................................. 14
4.1. Task and operation ................................................................................................... 15
4.1.1. Application scenario and example of use ....................................................... 17
4.1.2. Access via the REST API .................................................................................. 18
4.1.3.  Logging .......................................................................................................... 18
4.2. Batch Adapter variant "Apache Kafka" ...................................................................... 18
4.3. Batch Adapter variant "Tepine" ................................................................................. 19
4.4. Installation and configuration ................................................................................... 19
4.4.1. Limitation of access to the REST Web Service ................................................. 19
5. Document Delete Tool and Document Unlock Tool .............................................................. 20
5.1. Deleting Documents ................................................................................................. 20
5.1.1. The Direct Delete Tool .................................................................................... 20
5.1.2. The Batch Delete Tool .................................................................................... 22
5.2. The Document Unlock Tool ....................................................................................... 25
5.2.1.  Prerequisites .................................................................................................. 26
5.2.2. Starting the Program ...................................................................................... 26
5.2.3. Function Types ............................................................................................... 26
5.2.4. The Search Criteria ......................................................................................... 27
6.  MFD  Viewer ......................................................................................................................... 29
7. The Regression Test Tool ..................................................................................................... 30
7.1. Calling the Regression Test Tool ................................................................................ 30
7.1.1. Regression Test Tool with REST ...................................................................... 33
7.2. Regression Test Tool Logging .................................................................................... 33
7.3. Integrating the tool with Jenkins ............................................................................... 33
7.4.  Important  Notes ....................................................................................................... 33
7.4.1. Limitations: dialogs and PGM Java in the document ....................................... 33
7.4.2. Avoid large comparison PDFs ......................................................................... 34
8. The Repository Synchronization Tool ................................................................................... 35
8.1. Administration Functions for the Synchronization Script ........................................... 35
8.2. Repository Synchronization Activation ...................................................................... 35
8.2.1. Starting the repository synchronization tool ................................................... 36
8.2.2. Command line parameters for calls ............................................................... 37
8.2.3. Return error codes ......................................................................................... 38
9. The PWCRYPT Encryption Tool ............................................................................................. 39
10. The MUser Hash tool ......................................................................................................... 40
11. M/TEXT Counting Service ................................................................................................... 41
11.1. What exactly is counted? ......................................................................................... 41
11.2.  Configuration .......................................................................................................... 41
11.3. Result of M/TEXT Counting Service - Web Service .................................................... 42
11.4. Result of M/TEXT Counting Service - Data-Visualization-App .................................... 42

Serie M/ Tools 6.26

iii

1. The AFP Tool

The AFP tool provides a variety of functions for manipulating, analyzing, and checking AFP files.

The assembled directory /target/bin/mtext-tools/jar contains JAR files for editing AFP files. These
"AFPBox JAR files" contain the implementation for reading, interpreting, manipulating and writing
the AFP format.

The "AFPTools JAR file" contains the class de.kwsoft.mtext.afpbox.tools.AFPTools, which
provides via command line a set of tools for handling AFP files (e.g. Dump, EtractImages, Split,
Validate, ...). It can be invoked via command line.

The directory target\bin\mtext-tools contains batch file (or a shell script) for creating the classpath
required to develop the call.

An example of a batch file for calling via Windows could look as follows:

@echo off
setlocal
set clp=
set jar_home=jar

call setclp-tools.bat

java -cp %clp% de.kwsoft.mtext.afpbox.tools.AFPTools %*

Via the parameter -? you get a detailed listing with description of the available functions.

The possible options for the call are listed in the table at the very beginning.

Usage:

class de.kwsoft.mtext.afpbox.tools.AFPTools <tool> [options]

[options]

-?, --help

-f,

Description

Displays the help

Specifies the output format of the transformation. May be 'overlay' or 'page-
segment'. (Default is 'overlay').

--outputFormat <format>

-i,--input <file>

Specifies the input file.

-o,--output <file>

Specifies the output file

<tool>

concatenate

Description

Concatenates multiple input files into a single output file. The duplicate
resources are written only once and the name collisions among resources in
different files are solved. The exception is handling of medium maps where the
duplicates are not detected for simplicity

dump

Dumps an <input> *.afp file into <output> *.txt file

extractMetadata

extractText

Extract the metadata from the <input> file to the <output> file. Metadata
should be stored in structured fields TLE (Tag Logical Element) and NOP (No
Operation). To get some context of the metadata, the Named Page Groups and
Pages are also recorded to the output. Other structured fields are ignored.

Extracts text lines from the <input> file into the specified <output> file. The text
is extracted from the specified rectangle [<left>, <top>, <width>, <height>] and
only the text with the specified <inlineRotation> is extracted. In addition an
optional parameter <baselineRotation> may be used to explicitely define the
order of lines (for non-standard writing directions). All coordinates are in points
relative to the logical page.

extractImages

Extracts images from <input> file into the series of images in the <outputDir>
directory. The names of the output files are in the format '<prefix><page

Serie M/ Tools 6.26

1

The AFP Tool

Usage:

class de.kwsoft.mtext.afpbox.tools.AFPTools <tool> [options]

extractContainers

extractFonts

optimizeResources

split

summary

validate

paintPages

makeResourceConfi

wrapObject

transform

replaceColors

number>-<i>.<format>'. Images are rendered in sRGB color space. Resource
images that are not included are ignored.

Extracts object containers (embedded objects) from <input> file into the series
of files in the <outputDir> directory.

Extracts fonts from <input> file into the series of files in the <outputDir>
directory

Removes resources that can be found in <resourceDir> from a given <input>
*.afp file. The argument <output> specifies output file. The resources
unavailable in the resource directory will be embedded back into the output
file..

Splits the <input> file into several output files. The argument <outputDir>
specifies output directory, <controlFile> specifies the split control file or use
<constantNumPages> for the constant number of pages per document.
The resource directory may be specified with <resourceDir>. The resources
unavailable in the resource directory will be embedded into the individual
output files.

Generates a summary from a given <input> *.afp file into <output> *.xml file.

Searches for possible errors in AFP file. This tool cannot find every possible bug
but may be useful in solving some printing issues.

Paints the <input> file into the series of images in the <outputDir>
directory. The names of the output files are in the format
'<pageIndex>_<groupName>_<pageIndexInGroup>_<pageName>'. Some parts
of the filename will be omitted if not present or if the tool is run with the flag
<noNames>. The resource directory may be specified via <resourceDir> option.

Creates the <afp-resource> part of the M/Text configuration file
(mtext.conf.xml). The argument <resourceDir> specifies the directory with
resources, the argument <baseURI> specifies the base-uri parameter in the
configuration elements.

Wraps a given AFP part/object (resource, image, page, overlay, segment...) in an
AFP document. Valid AFP documents are left as they are.

Transforms the <input> AFP file to <output> overlay or page-segment. The
input file should contain no resources except Form Map which will be ignored. If
the input file cannot be transformed, it causes an error

Replaces the colours in the <input>*.afp file and writes the result to the
<output> file. Currently only the colours in PTOCA are replaced.
Example control file:

<replaceColors>
  <replace tolerance="0">
     <input colorSpace="STANDARD_OCA" hex="0005"/>
     <output colorSpace="CMYK" bitsInComponents="[8, 8, 8, 8]" \
hex="ff000000"/>
  </replace>
</replaceColors>

• There can be several replace elements, each with an input and an output

colour

• The tolerance attribute is optional. There is a default tolerance if it is missing.

The comparison is carried out in the sRGB colour space.

• The colour values can be specified as hexadecimal values (e.g. hex="123456")

or as component values (components="[12, 54, 255]").

• Supported colour spaces are RGB, YCrCb, CMYK, HIGHLIGHT, CIELAB, YCbCr,

STANDARD_OCA. (See MODCA reference for details).

• The output colour is written exactly in the form in which it is specified:

Serie M/ Tools 6.26

2

The AFP Tool

Usage:

class de.kwsoft.mtext.afpbox.tools.AFPTools <tool> [options]

For STANDARD_OCA colours, the control sequence generated is Set Text
Color.

For other colour spaces, the control sequence generated is Set Extended Text
Color.

(See PTOCA reference for more details)

rearrange

Reorganises the structure of the print file (documents, page groups) according
to the control file specified by the user.

Example of the structure of a control file
(AFPBoxRearrangeNestedPageGroups)

Restructuring can also be carried out via the API. The classes required for this
are called AFPRearrangeControlFile and AFPRearrangeWorker. (Details
can be found in the API documentation, which can be found in the assembled
directory \target\bin\API\mtext-api\javadoc or under kwconnect.

Serie M/ Tools 6.26

3

2. The PCL-Tool

The assembled directory /target/bin/mtext-tools/jar contains JAR files for editing PCL files.

The "PCLBox Jar file" contains the implementation for reading, interpreting, manipulating and
writing the PCL format.

The "PCLTools Jar file" contains the class de.kwsoft.mtext.pclbox.tools.PCLTools, which
provides a set of tools for handling PCL files via command line (e.g. Dump, EtractImages, Split,
Validate, ...).

In the directory target\bin\mtext-tools a batch file (or a shell script) is located to build the class
path necessary to call it.

Usage:

class de.kwsoft.mtext.pclbox.tools.PCLTools <tool> [options]

[options]

Description

-?

<tool>

dump

summary

paintPages

extractImages

filter

listFonts

split

Get a detailed help for a specific tool.

Description

Dumps an <input> *.pcl file into <output> *.txt file.

Generates a summary from a given <input> *.pcl file and writes it to <output>
*.txt file or to the standard output.

Paints the <input> file into the series of images in the <outputDir>
directory. The names of the output files are in the format
'<prefix><pageIndex>.<format>'.

Extracts images from <input> file into the series of images in the <outputDir>
directory. The names of the output files are in the format '<prefix><page
number>-<i>.<format>'. Images are rendered in sRGB color space.

Copy an <input> *.pcl file into an <output> *.pcl file without specified
commands.

Lists the fonts used in <input> file into <output> *.txt file.

Splits the <input> file into several output files. The argument <outputDir>
specifies output directory, <controlFile> specifies the split control file or use
<constantNumPages> for the constant number of pages per document.

Serie M/ Tools 6.26

4

3. The M/TEXT Batch Processor

M/TEXT Batch Processor is a tool to create documents from given mass data in file form in a
batch. The main application of the M/TEXT Batch Processor is a complete processing of given
mass data triggered by a business application or scheduler system in an on-premise installation.

The M/TEXT Batch Processor is a Java standalone application that can be used as an M/TEXT
client on any computer, so it does not have to run on the M/TEXT Server. If required, the M/TEXT
Batch Processor can also be used programmatically from within a Java program by including it as
a library.

Unlike the M/TEXT Batch Processor, the M/TEXT Batch Adapter provides a server-side
REST interface and management module for document jobs serving distributed/cloud
scenarios. The M/TEXT Batch Adapter is described in the chapter Chapter 4, The M/TEXT
Batch Adapter. Batch Processor and Batch Adapter are two completely independent
components of the Serie M/. Commissioned documents and jobs are not shared
between the two components.

The M/TEXT Batch Processor offers extensive configuration options and can be used "out-of-the-
box". The tool can be configured to use the Integration Adapter REST for communication with
the server. Details can be found in the Section 3.2.4, “Calling the M/TEXT Batch Processors via
Integration Adapter REST”.

3.1 Tasks and Operations

The M/TEXT Batch Processor is started by a calling application per batch job. The Batch Processor
then takes control of the processing of all documents and terminates after the batch run has
been completed. Feedback about correctly or incorrectly processed documents can be handled
via callbacks. Batch jobs via the M/TEXT Batch Processor are managed in-memory in the Java
process of the Batch Processor and are not persistently stored in a database.

If documents are to be created in batch via M/TEXT, this requires the delivery of document data
for each individual document. This data is usually available in the form of XML or CSV files -
either in individual files per document or bundled in collection files. The input data is read in by
the Batch Processor and split into data objects for individual documents.

For more information, see Section 3.2.3, “Splitting XML Input Files and Special Input
formats”.

The Batch Processor is designed as a client component of the M/TEXT system, i.e. it runs as an
independent program on any computer and communicates with the server via the Serie M/
Java API. It allows easy integration with a controlling specialized system. To ensure correct
data transfer from the specialist system to the Batch Processor, it can be called, for example,
by a scheduler at a time after data generation in the specialist system in order to create the
documents in the M/TEXT system:

Serie M/ Tools 6.26

5

The M/TEXT Batch Processor

The M/TEXT Batch Processor can be largely set to the given needs by configuration and in
many cases can be called from the command line as a standalone program. If the given setting
options are not sufficient, the component can also be integrated directly into a Java program
as a library and called from there, where callbacks for data delivery/data splitting and error
handling can be implemented. The input data can be provided as XML or CSV file or determined
programmatically.

3.2 Configuration Options

The M/TEXT Batch Processor can be adjusted to the given needs in the form as it is delivered with
the Serie M/ product.

It is installed in the course of the general assembly (\\target\bin\mtext-examples
\BatchProcessor).

3.2.1 config.properties Configuration File

The configuration file has the following minimal structure:

Serie M/ Tools 6.26

6

The M/TEXT Batch Processor

mtext.user=miller
mtext.password=123
mtext.project.name=Sales
mtext.databinding.name=PublicityOct
mtext.datasource.name=DATA

The Batch Processor searches for the configuration file in the current directory and in the input
data directory.

Further settings can be made in the configuration file (see Section 3.2.6, “Parameters in
the config.properties File when calling the M/TEXT Batch Processor”). In it you will also
find a description of the default settings that the Batch Processor applies if settings in
the configuration file are not explicitly set.

Individual configuration attributes are also described in the Java API documentation
mtextTools under the Java Interface methods InputSourceProcessingConfiguration and
DocumentProcessingConfiguration. You find the documentation in your assembly folder
or on kwconnect.

3.2.2 Performance Settings

Two important configuration settings for controlling the parallelization of the Batch run are:

• The number of processing threads that are started on the client to read the document data

and transfer tasks to the server (processors.number)

• The number of documents that are processed in each M/TEXT Job (mtext.print.bunch.size)

Optimal settings for these parameters vary depending on the system and framework conditions.

• The number of Client Threads also determines the maximum number of server workers

(resource adapters) occupied by client threads, and therefore has a direct influence on the load
required to process batches on the server.

Keep an eye on the size of the resource adapter pool on the M/TEXT Server.

• The Job size effects the number of server roundtrips required and thus the main store load on
the M/TEXT Server. Each job is processed by one Client Thread only. If there are a large number
of documents for each job, then fewer jobs need to be sent to the server, which saves server
roundtrips. However, larger jobs require more primary storage and processing resources on
the server. For ideal performance, we recommend somewhat smaller job sizes (between 1 and
10 documents per job).

3.2.3 Splitting XML Input Files and Special Input
formats

Usually, batch input files are formatted as either XML or CSV files. This input format can be
configured. The M/TEXT Batch Processor can either process a full directory with individual files
for each document, or XML batch files containing data for several documents. If the input files
are contained within an XML batch file, this can then be split up by the M/TEXT Batch Processor.
To do this, enter the name of a data splitting resource.

Serie M/ Tools 6.26

7

The M/TEXT Batch Processor

The data splitting described in the manual "M/TEXT TONIC - Text administration".

If the individual documents are to be reworked within the program after initial
processing, or if the desired result is not achieved by data splitting, then you can also
enter an individual class for processing the input file(s) via the configuration file.

If the files to be processed are not in XML or CSV format, or if the input data is to be created
within a program (for example from Java code using database access), then the M/TEXT Batch
Processor can be executed programmatically by creating Java Objects from the class InputSource
and transferring the methods BatchProcessor#execute(InputSource[], BatchProcessorConfigurator).

3.2.4 Calling the M/TEXT Batch Processors via
Integration Adapter REST

Instead of the Java API, the batch processor can alternatively use the Integration Adapter REST to
access M/TEXT. This option can be enabled via the following setting in the config.properties file:

mtext.useintegrationadapter=true

This new option has also been added to the Batch Processor API.

Connection URL and classes required for Single Sign-On must be configured in the
[MTextClient|MText|Communication|REST] section of client.ini.

Because the Integration Adapter does not support the concept of jobs, the following
config.properties entries are ignored:

mtext.print.bunch.size=nn
mtext.print.job_part.enabled=true

When using the integration adapter connection option, dumping the document
content has a negative impact on performance. The config.properties option
debug.dump.result=true should therefore be used with caution. This is because the
document is created in the integration adapter and is not directly available to the Batch
Processor Tool. To dump its contents, a separate call must be made to the integration
adapter:

• either to download a persisted document, or

• if the documents are not persisted, to re-run the data binding and download the

result. (The persistence of the documents is controlled by the config.properties option
mtext.store.enabled=false|true).

3.2.5 Callbacks for error correction

Special error correction routines can be expanded within the program by implementing the
interface BatchProcessorConfigurator within a Java class.

This allows you to implement correction routines for the following types of error:

• Configuration error: values in a configuration file are erroneous

• Errors that occur during input data reading (e.g. wrong format)

• Errors that occur when executing databinding or processing documents on the Server

Serie M/ Tools 6.26

8

The M/TEXT Batch Processor

Individual implementation instances of the BatchProcessorConfigurator can be equipped with one
of the following methods: BatchProcessor#execute(InputSource[],BatchProcessorConfigurator)or
BatchProcessor#execute(File, BatchProcessorConfigurator). To simplify the process, the class
BatchProcessorConfiguratorAdapter is available with an empty implementation of the interface
BatchProcessorConfigurator. This can simply be overwritten with the desired function.

Successful Processing

Within the BatchProcessorConfigurator there is also a method for successfully processed
documents. The handleDocumentProcessed method informs about documents that have
successfully been printed and/or saved in M/TEXT.

For more information see the javadoc documentation (e.g. on kwconnect).

3.2.6 Parameters in the config.properties File when
calling the M/TEXT Batch Processor

These configuration settings are used to process the input source, to process the documents and
to connect to the M/TEXT Server.

Parameter

mtext.user=

Explanation

Login Id for the user, used to login to M/TEXT.

mtext.password=

M/TEXT login password.

mtext.password.encrypted=

Encrypted M/TEXT login password.

mtext.provider.urls=

M/TEXT Server URLs. This entry overwrites the M/TEXT Server
configuration in theserie_m.ini; the value in the Ini file is only used if no
URL is entered here.

In this config.properties entry, the URLs must be separated by a
semicolon.

Default: empty array

mtext.project.name=

Name of the M/TEXT Basic project to which the document to be created
is to be assigned, and which is used to find the executing databinding.

mtext.folder.path=

Name of the M/TEXT folder that the document will be saved to.

The value may be 'zero' if an absolute databinding has been selected.

If the value is set to 'zero', the document will be created in the home
folder of the user that opened the Batch Processor.

The path may be an absolute or a relative path, the separator for the
directories is \ .

mtext.folder.path=\\BatchDocuments

mtext.databinding.name=

Name of the main data source to be used when configuring the
databinding.

additional.sources=

Additional data sources that are to be used if the databinding is
executed with this document.

Default: null

Data sources are separated from one another by commas.

Serie M/ Tools 6.26

9

The M/TEXT Batch Processor

Parameter

Explanation
Default: empty array

mapping.parameters=

Data mapping parameters used if the databinding is executed with this
document.

mtext.datasource.name=

Name of the main data source representing source file(s) of the
databinding configuration.

Default: empty array

mtext.datasplitting.name=

Name of the data splitting resource to be used with the input source
before the source is used to create M/TEXT documents.

Default: data

If this parameter is set, data splitting is executed for the input source
and the resulting data source is processed.

The split itself is carried out only once; the parameter is ignored when
data sources created by data splitting are processed.

Default: null

mtext.print.bunch.size=

Number of documents to be processed in an M/TEXT Job.
Default: 1

mtext.print.job_part.enabled=

Flag that indicates whether or not the M/TEXT Option
ConfigurationFactory.PRINT_JOB_PART is to be set in every document
output request.

For true, the print jobs are configured in such a way that all documents
within a renderer instance are rendered, and the result is written to the
same output stream.
Default: falst

mtext.print.printer.names=

Name of the print destination that the document is to be sent to.

mtext.print.enabled=

Flag that indicates whether or not the document is to be printed.

Default: empty array

mtext.store.enabled=

Flag that indicates whether or not the document is to be saved.

Default: true

Default: false

mtext.ia_ws.enabled=

Enables connecting through Integration Adapter WS. The url(s) have to
be set in mtext.provider.urls.

Default: false

processors.number=

Number of threads configured for processing documents in M/TEXT.
Default: 1

queue.init.state.paused=

Flag that indicates whether the queue that processes the data sources
in M/TEXT starts with the status 'paused'.

For true, documents in M/TEXT are not created and printed until the
input data has been processed completely. The flag is offered as an
option mainly for performance reasons. If the queue is paused at
the start, the Batch Processor can calculate the exact time it will take
to process the input data and the data in M/TEXT. This can be done
without having two operations running in parallel.
Default: false

Maximum length of the queue that processes the data source in
M/TEXT. Creation of additional data sources will be interrupted if the
length of the queue reaches the configured limit, and will not start again
until some of the data sources have been processed.

queue.length.max=

Serie M/ Tools 6.26

10

The M/TEXT Batch Processor

Parameter

Explanation

The value is only used if queue.init.state.paused=false.

handler.name=

Name of the class configured for processing the input source and
splitting it into data sources.

Default: -1 (unlimited)

The class must contain the XMLSourceHandler Interface (for XML
input) or the TextSourceHandler Interface (for CSV input). It must also
contain ano-arguments public constructor.

The program searches for the configured class and initializes it using
java.lang.Class.forName(getSourceHandlerClassName()).createInstance().

The default implementation is XMLSourceHandler, which transfers the
input source unchanged.

Default: de.kwsoft.mtext.tools.batchprocessor.impl.BasicXMLHandler

An encoding of source file(s) (if necessary)
Default: utf-8

An encoding of text based source file(s) (if necessary)
Default: null

An encoding of XML based source file(s) (if necessary)
Default: null

File extension searched for if the Batch Processor is started via
BatchProcessor.main(String[]), and if the InputSource parameter is a
directory.
Default: xml

source.encoding=

source.encoding.text=

source.encoding.xml=

source.file.extension=

source.file.usage.count=

Allows processing of source file(s) as many times as indicated.
Default: 1

source.file.format=

Input source file format.

source.csv.delimiter=

Separator for CSV values.

Possible values are xml or csv.
Default: xml

This value is only needed for CSV input files.

debug.dump.source=

debug.dump.result=

Default: ,

Flag that indicates whether the data source for each document is to be
saved in a file before being processed.
Default: false

Flag that indicates whether or not M/TEXT documents are to be saved in
a file.
Default: false

mtext.dump.count=

Amount of dummy documents produced by each thread when
DummyTest is performed.

mtext.execute.models.enabled= Controls whether models used in the document are executed or not in

Default: null

explain mode (Job.executeDocumentModels).

Possible values: false|true

The method can be used to fill out metadata calculated in the
models via the command .SET * MT-Metadata.name, xxx,

Serie M/ Tools 6.26

11

The M/TEXT Batch Processor

Parameter

Explanation

and to ensure that the data in the document and the model
parameters fulfill conditions required by the model.

3.3 M/TEXT Batch Processor as a
Standalone Program

To execute the Batch Processor as a stand alone program, you will need:

• an installed Java Runtime Environment, Java 6 or higher, 32 or 64 bit

• the Jar files from the M/TEXT Client directory

• a configuration file config.properties

• A data input file or several data input files in the same folder

• a Serie M/ Server ready for use, including prepared data mapping for batch

documents

Start the Batch Process using the command line:

java ­–cp [path-to-mtextTools-6.x.x.jar];[path-to-mtextClientAll-6.x.x.jar]
   de.kwsoft.mtext.tools.BatchProcessor [path-to-inputfile-or-inputdirectory]

What happens in error cases?

• no -noexit is set: the return code -1 announces a configuration error, the return code

-2 an error in document processing.

• -noexit is set: The System.exit method is not called in case of an error.

This has to be considered if the main() method is called from another java
program which must not be terminated.

3.4 Calling the M/TEXT Batch Processors
from a Java Program

The M/TEXT Batch Processor can be called from an individual Java program.

As in the case of standalone calling, the Jar files mtextTools-6.x.x.jar and
mtextClientAll-6.x.x.jar must be added to the Java classpath in the relevant M/TEXT Version.

The Javadoc comments are contained within the mtextTools-6.x.x-javadoc.jar library. In order
to, for example, make the Javadoc comments available in the Eclipse development environment,
the mtextTools-6.x.x.jar library can be embedded into the Java project as a library, and the
Javadoc library can then be entered into the settings under Javadoc Location.

If the M/TEXT Batch Processor is to be executed directly from a Java program using a given
configuration file but without any adjustments, then it is enough to use the following call:

Serie M/ Tools 6.26

12

The M/TEXT Batch Processor

File inputFile = ...;
BatchProcessor.execute(inputFile, null);

In this case, as when executing the Processor as a standalone program, the search for the
configuration file takes place in the relevant directory.

In order to programmatically manage the M/TEXT Batch Processor configuration, or in order to
implement your own error correction routines, the interface BatchProcessorConfigurator can be
implemented and transferred to the BatchProcessorImpl in the constructor.

Implementation and configuration are also described in the Javadoc API documentation
mtextTools under the class BatchProcessor (see kwconnect).

Serie M/ Tools 6.26

13

4. The M/TEXT Batch Adapter

The M/TEXT Batch Adapter is a server-side module with Web UI and REST interface that allows to
create documents by automatic or batch processing in a distributed and scalable architecture in
batch runs. Main application of M/TEXT Batch Adapter is to be used in a distributed, scaled and
high performance cloud scenario using Apache Kafka as messaging system in the backend.

In contrast to the M/TEXT Batch Adapter, the Serie M/ offers the M/TEXT Batch
Processor, a tool that can process smaller batch jobs as a standalone Java application.
The M/TEXT Batch Processor is described in the chapter Chapter 3, The M/TEXT Batch
Processor. Batch Processor and Batch Adapter are two completely independent
components of the Serie M/. Commissioned documents and jobs are not shared
between the two components.

The M/TEXT Batch Adapter is optimized to use Apache Kafka as a highly scalable and
transactional/persistent dispatching backend, but can also be used in an in-memory variant
without an additional dispatching backend. The M/TEXT Batch Adapter offers extensive
configuration options.

Serie M/ Tools 6.26

14

The M/TEXT Batch Adapter

4.1 Task and operation

The M/TEXT Batch Adapter has the task of accepting and managing batch jobs and maintaining
document statistics. The individual functions can be accessed either via the REST API or the Web
UI.

The M/TEXT Batch Adapter is a standalone web application that precedes the M/TEXT Integration
Adapter.

Serie M/ Tools 6.26

15

The M/TEXT Batch Adapter

Batch runs via the M/TEXT Batch Adapter are basically organized into Jobs, each job representing
one batch run. A job carries the management information about scheduled, processed and failed
documents. Each output document to be generated is stored as a Document in the batch job,
for which processing status information is gathered.

Stack runs can be created synchronously or asynchronously. For synchronous stack runs, the
system creates a Job immediately after the batch documents are received. For asynchronous
stack runs, the documents are stored in a Task object and transferred asynchronously to a Job in
the background.

Each job is associated with a Queue that is connected to the underlying dispatcher (Apache
Kafka Topic or in-memory threadpool executor). Each job is also associated with a Config that
encapsulates the print and split configuration for the job. Config objects are reusable and thus
can be used in multiple jobs.

Serie M/ Tools 6.26

16

The M/TEXT Batch Adapter

The M/TEXT Batch Adapter uses several tables in the Serie M/ database to persist the job
management data. The actual document management is provided by the dispatching backend,
where the work data for the documents is kept. In order to maintain the data integrity of the
document data in the event of an error or when the container is shut down in the meantime,
Apache Kafka can assume the role of a persistent message queue until the delivered data can
be processed by M/TEXT. Unlike the Apache Kafka backend, the in-memory variant of the Batch
Adapter keeps all document data delivered for processing in memory until it has been processed
by M/TEXT. Therefore, in the event of an error, the data integrity of the supplied document data
cannot be guaranteed in this variant.

4.1.1 Application scenario and example of use

In the common application scenario, a domain-oriented system serves the M/TEXT Batch Adapter
via the REST API and performs the following steps:

• For each functional batch run, a job object is created in the Batch Adapter.

• Documents are added to the job for processing in one or more calls

• The job is then started and monitored

• Erroneous documents can be handled

• When the job run is completed, it is deleted again.

All functions can be executed programmatically via the REST API or manually via the provided
Web UI.

The envisioned application scenarios are roughly defined and configured in advance, in
particular the Apache Kafka backend is tuned to the application scenarios in terms of
performance and data consistency requirements in large batch runs.

Serie M/ Tools 6.26

17

The M/TEXT Batch Adapter

4.1.2 Access via the REST API

The REST service of the M/TEXT Batch Adapter usually runs on the same application server
instance as the M/TEXT Server itself. It is accessed via the base URL https://[server-name:port]/
batch-adapter. The HTML UI of the Batch Adapter can also be found at the same URL.

The individual functions and their descriptions can be found in the form of an OpenAPI
specification after successful assembly in the target/bin/API/mtextBatchAdapterRest/doc
directory. The API specification is contained in the file batch-adapter-api.yaml. For easy viewing,
the index.html file shows you a Swagger UI.

You can also view a Swagger view of the API in the running system at the URL https://[server-
name:port]/batch-adapter/api.

4.1.3 Logging

Unlike other M/TEXT modules, the M/TEXT Batch Adapter uses SLF4J as its logging library. Apache
Kafka and Apache Kafka Connect also use SLF4J.

If the Batch Adapter is deployed under Quarkus, the logging can be configured according to the
Quarkus standard, see https://quarkus.io/guides/logging#loggingConfigurationReference.

If the Batch Adapter is created as a web application (WAR) for an application server, the assembly
tool automatically includes a corresponding SLF4J proxy class so that the log messages are
output via the kwsoft® logging system.

Some application servers bring their own SLF4J implementation. In some cases, you
may need to intervene here or use the application server's specific log setting.

It is often helpful to set the logger de.kwsoft.mtext.batch to the log level DEBUG
and the logger org.apache.kafka to the log level WARN.

4.2 Batch Adapter variant "Apache Kafka"

This variant of the M/TEXT Batch Adapter uses Apache Kafka for reliable, asynchronous delivery
of document data to the M/TEXT Integration Adapter. This setup allows fault-tolerant execution
of even very large batch runs, using Apache Kafka Queues for ingest and delivery of document
data from the M/TEXT Batch Adapter. With this setup, the execution of the batch runs can be
fine-tuned to the respective conditions in terms of data persistence/integrity, performance and
network traffic via Apache Kafka. We recommend this variant for productive use.

Serie M/ Tools 6.26

18

The M/TEXT Batch Adapter

4.3 Batch Adapter variant "Tepine"

This lightweight variant of the Batch Adapter is quickly and relatively uncomplicated to set
up. It uses an in-memory thread pool for job dispatching (TEPINE = Thread Pool In-memory).
Here, all delivered document data is kept in main memory until it is delivered to the M/TEXT
integration adapter and processed using a set of configurable Java threads. The amount of
documents that can be processed is limited by the main memory. Documents in FAILED, QUEUED
and COMPLETED status are available via the API. These documents are stored in the cache
temporarily (see also "Serie M/ Configuration Files"). This variant allows a quick setup of the
M/TEXT Batch Adapter without having to set up an Apache Kafka system, but cannot provide any
security guarantees for the delivery of documents in case of a server restart or an error in the
system. We recommend this variant for test operation or for performing small batch runs.

4.4 Installation and configuration

The "Technical Documentation - M/TEXT Batch Adapter" provides you with detailed information,
e.g. an overview of the main artifacts, the architecture of the Batch Adapter, installation,
configuration, setup under Kafka, logging. Of course, our consulting team will be happy to assist
you with the installation and setup of the Batch Adapter.

4.4.1 Limitation of access to the REST Web Service

The following two steps are necessary to limit access to the REST Web Service:

1.

Configure an authentication method in Wildfly e.g. using keycloak

EXAMPLE EXTRACT to this for the Wildfly configuration:
..
<subsystem xmlns="urn:wildfly:elytron-oidc-client:1.0">
<secure-deployment name="BatchAdapterForKafkaJersey.war">
<auth-server-url>http://host.docker.internal:8090/</auth-server-url>
<ssl-required>EXTERNAL</ssl-required>
<realm>seriem</realm>
<resource>batch</resource>
<public-client>false</public-client>
<credential name="secret" secret="WfIp0QNGQPGOZBDS3jnMLMnmNL0EDQtG"/>
</secure-deployment>
</subsystem>
..

2.

Define in the web.xml file which URLs are protected with which Auth method. (Via
corresponding properties in the Assembly Tool. All URLs of the Batch Adapter are protected
with the selected method).

A login dialog is displayed when accessing the UI. REST calls without correct authentication
(depending on the authentication method - BASIC/OIDC/...) are rejected.

Serie M/ Tools 6.26

19

5. Document Delete Tool and
Document Unlock Tool

5.1 Deleting Documents

There are several ways to delete documents: the M/Text Eraser-Service, the Direct Delete Tool and
the Batch Delete Tool. Both tools can be found in the mtextTools-6.x.x.jar-file.

The M/Text Eraser-Service has replaced the Batch Delete Tool, which is still supported.
Information about the M/Text Eraser-Service can be found in the section "Defining an
Eraser" in the manual 'M/Workbench for M/TEXT - Administration and Configuration'.

• With Direct Delete, the documents are deleted directly from the database. As direct delete

accesses the database directly, you will require a database Client and configuration entries in
the INI file for the database (Section 5.1.1, “The Direct Delete Tool”).

• With Batch Delete, documents are deleted when the internal API accesses the M/TEXT System
(Section 5.1.2, “The Batch Delete Tool”). This tool is deprecated, we recommend using the M/
Text Eraser-Service instead.

5.1.1 The Direct Delete Tool

The Direct Delete Tool deletes documents directly from the database. As direct delete accesses
the database directly, you will require a database client and configuration entries in the INI
file for the database. This was developed specifically to delete unwanted documents from the
M/TEXT System.

The function does not apply to models.

5.1.1.1 Prerequisites

The delete tool requires the JAR files for the M/TEXT client (save for MtextClient.jar):

• mtextTools-6.x.0.jar

• mtextAPI-6.x.0.jar

• mtextUtil-6.x.0.jar

• mtextClient-6.x.0.jar

• jdbc-connection-pool-jdbc3-1.0.1.jar

• kwsoft-context-2.0.0.jar

• mtextDocStore-6.x.0.jar

Serie M/ Tools 6.26

20

Document Delete Tool and Document Unlock Tool

• kwutil-1.0.0.jar

• kwsoft-logging-1.0.0.jar

• log4j-1.2.14.jar

• ojdbc14.jar

5.1.1.2 Starting the program

Run the tool via run_DirectDelete.cmd:

@echo off
setlocal
set JAR_HOME=w:\Client\
set clp=
call w:\Client\setclp-client.bat
set clp=%JAR_HOME%mtextTools-6.x.0.jar;%clp%
set clp=W:\Server\lib\ojdbc14.jar;%clp%
set vmargs=-Dkwsoft.env.globalcontext=server.ini
java %vmargs% -cp %clp% de.kwsoft.mtext.tools.DirectDelete %*

5.1.1.3 Entries in the server.ini

We recommend to use the server.ini for this tool for here you will find all necessary database
entries.

[MTextServer|Database]
;DBSchema=
DBUser=mtextcs
DBPassword=945CC0DFF1BED437
DBDriver=oracle.jdbc.driver.OracleDriver
DBServer=jdbc:oracle:thin:@demo-linux:1521:XE
DBConnPool=false

How to encrypt the password (DBPassword ) is described in Chapter 9, The PWCRYPT
Encryption Tool.

5.1.1.4 The function types of the Direct Delete Tool

Parameter

Meaning

arguments <dateiname>

delete

loadlist <dateiname>

Loading additional command line parameters from the indicated
file.

Definitely deleting the documents.

Load all the documents, which should be deleted, from the stated
file.

savelist <dateiname>

Save the list of found documents in the stated file.

The command line parameters are listed when you start the program without
parameters.

Serie M/ Tools 6.26

21

Document Delete Tool and Document Unlock Tool

5.1.1.5 The Search Criteria of the Direct Delete Tool

You have to state at least one optional search criterion.

Parameter

folder <foldername>

Meaning

The work session will take place in the stated folder. The folder
name has to be given with the path.

document <name>

Look for documents to be deleted with the stated names.

Wildcards (* or ?) can be used at the beginning and end
of a name.

doc*

searches for all documents whose names begin with

doc

Look for all documents whose descriptions contain the stated
string.

Look for the documents to be deleted with the aid of the creation
date.

• before: the search finds all the documents that were created

before 00:00 hrs on the stated date.

• after: the search finds all the documents that were created

after 23.59.59 hrs on the stated date.

• (neither nor): the search finds all the documents that were

created between 00:00 and 23:59:59 hrs on the stated date.

Look for the documents to be deleted with the aid of the last
modification date.

c.f. explanation under before and after.

description <description>

created before|after <date>

modified before|after <date>

printed before|after <date>

Look for the documents to be deleted with the aid of the last print
date.

c.f. explanation under before and after.

locked before|after <date>

Look for the documents to be deleted with the aid of the last lock
date.

c.f. explanation under before and after.

5.1.2 The Batch Delete Tool

The document delete tool is a standalone Java program that was developed to delete undesirable
documents from the M/TEXT system.

The function does not apply to models.

Serie M/ Tools 6.26

22

Document Delete Tool and Document Unlock Tool

5.1.2.1 Prerequisites

The delete tool requires the JAR files for the M/TEXT client (save for MtextClient.jar):

• mtextTools-6.x.0.jar

• context (seriem.ini) reader (kwsoft-context-2.0.0.jar)

• kw utilities (kwutil-1.0.0.jar)

• kw logging (kwsoft-logging-1.0.0.jar und log4j-1.2.14.jar)

• JAR files of the Middleware (e.g.  jbossall-client.jar)

• If you use JBoss7: jboss-ejb-client.properties

5.1.2.2 Start program

To start the program enter the following command line:

java.exe ­–cp <classpath> -Dkwsoft.env.globalcontext <path to INI>
   de.kwsoft.mtext.tools.BatchDelete

<classpath> has to contain all the JAR files listed under Section 5.1.2.1, “Prerequisites”.

If you change the classpath environment variable so that you fulfil the prerequisites
listed under Section 5.1.2.1, “Prerequisites”, enter:

                     java.exe de.kwsoft.mtext.tools.BatchDelete

You can use parameters to determine the kinds of functions when you start the program. (You
will find more about the parameters under Section 5.1.2.3, “Types of Functions”.)

java.exe ­–cp <classpath> -Dkwsoft.env.globalcontext <path to INI>
de.kwsoft.mtext.tools.BatchDelete /recursive

The program uses settings of the client.ini.

5.1.2.3 Types of Functions

The program has the following kinds of functions:

• Deletes all the documents located in the stated folder.

delete folder <folderName> [<searchcriteria>]

• Deletes all the documents of an input file.

delete loadlist <filename>

• A list of all the documents that are stored in the stated folder and should be deleted is created.

Serie M/ Tools 6.26

23

Document Delete Tool and Document Unlock Tool

savelist <filename> folder <folderName> [<searchcriteria>]

Parameter

Meaning

arguments <filename>

Load additional command line parameter from the stated file.

delete

Delete documents.

Without this parameter, the program will only generate a list of all the
documents that correspond to the criteria.

loadlist <filename>

Load all the documents, which should be deleted, from the stated file.

recursive

Delete all the documents in the stated folder and in the subordinate folders.

savelist <filename>

Save the list of found documents in the stated file.

unlock

With 'true', locked documents in the selected folder will be released before they
are deleted.

Default setting is 'false'.

The command line parameters are listed when you start the program without
parameters.

5.1.2.4 The Search Criteria

You have to state at least one optional search criterion.

Search Criterion

Necessary Entries

user <username>

Meaning

User who logs onto the M/TEXT server.

password <password>

Password of the user who logs onto the M/TEXT server.

folder <foldername>

Optional Entries

document <name>

The work session will take place in the stated folder. The folder name
has to be given with the path.

Look for documents to be deleted with the stated names.

Wildcards (* or ?) can be used at the beginning and end of a
name.

doc*

searches for all documents whose names begin with

doc

description <description>

Look for all documents whose descriptions contain the stated string.

created [before|after] date

Look for the documents to be deleted with the aid of the creation date.

• before: the search finds all the documents that were created before

00:00 hrs on the stated date.

• after: the search finds all the documents that were created after

23.59.59 hrs on the stated date.

• (neither nor): the search finds all the documents that were created

between 00:00 and 23:59:59 hrs on the stated date.

Serie M/ Tools 6.26

24

Document Delete Tool and Document Unlock Tool

Search Criterion

Meaning

Folgende Datumsformate werden unterstützt: "dd.MM.yyyy"
und "dd.MM.yyyy HH:mm:ss"

modified [before|after] date

Look for the documents to be deleted with the aid of the last
modification date.

c.f. explanation under before and after.

printed [before|after] date

Look for the documents to be deleted with the aid of the last print
date.

c.f. explanation under before and after.

5.1.2.5 Sample call of the Batch Delete Tool

@echo off

setlocal

set jar_home=\\demo-linux-67bs\m\Assembly\target\bin\mtext-tools\jar
set clp=
call \\demo-linux-67bs\m\Assembly\target\bin\mtext-tools\jar\setclp-tools.bat

set clp=%clp%;"\\demo-linux-67bs\jboss\bin\client\jboss-client.jar"
set clp=%clp%;"\\demo-linux-67bs\jboss\.jar"
set clp=%clp%;"\\demo-linux-67bs\jboss\modules\org\postgresql\main\
                                      postgresql-9.1-903.jdbc4.jar"
set vmargs=-Dkwsoft.env.globalcontext=
        "\\demo-linux-67bs\m\Assembly\target\bin\mtext-client\ini\client.ini"
set vmargs=%vmargs% -Djboss.ejb.client.properties.file.path=
        \\demo-linux-67bs\m\Assembly\target\bin\mtext-client\ini\
                                      jboss-ejb-client.properties

rem set vmargs=-Dkwsoft.env.globalcontext="u:\Tools\Tools_6.7\tools.ini"

java %vmargs%
    -classpath %clp% de.kwsoft.mtext.tools.BatchDelete user docu password
                                      docu savelist DeleteFiles.txt
    folder "\root" created before 30.09.2015 recursive

5.2 The Document Unlock Tool

The document unlock tool is a standalone Java program that was developed to remove
undesirable locks from the M/TEXT database. The tool works directly in the database.

The user who starts the program will not be asked for any logon identification. This means
that for security reasons, the program may only be installed in the account of the user who is
authorised to use the tool.

Documents can also be unlocked via the API. The method required is called
unlockPersistentTextDocument and needs the name of the document as a
parameter. (You can find the complete API documentation in the assembled directory...
\target\bin\API\mtext-api\javadoc or on kwconnect).

Serie M/ Tools 6.26

25

Document Delete Tool and Document Unlock Tool

5.2.1 Prerequisites

The program requires the following JAR files:

• mtextTools-6.x.0.jar

• database driver (e.g. db2java.zip)

• context (seriem.ini) reader (kwsoft-context-2.0.0.jar)

• jdbc connection pool (jdbc-connection-pool-jdbc3-1.0.1.jar)

• kw utilities (kwutil-1.0.0.jar)

• kw logging (kwsoft-logging-1.0.0.jar)

MTextServer.jar should not be included in the class path when you use the document
unlock tool.

5.2.2 Starting the Program

To start the program enter the following command line:

java.exe ­–cp <classpath> -Dkwsoft.env.globalcontext <path to INI>
   de.kwsoft.mtext.Control Center.DocumentUnlockTool

<classpath> has to contain all the JAR files listed under Section 5.2.1, “Prerequisites”.

If you change the classpath environment variable so that you fulfil the prerequisites
listed under Section 5.2.1, “Prerequisites”, enter:

java.exe de.kwsoft.mtext.tools.DirectUnlock

The following program parameters can also be transported:

arguments <dateiname>
savelist <dateiname>
folder <ordnername>
loadlist <dateiname>
unlock
recursive
chunksize <number>

The program uses settings from the [MTextServer|Database] section of the server.ini
file.

5.2.3 Function Types

The program has three kinds of functions:

• Creates a list of locked documents in a predefined folder

savelist <filename> folder <folderName> [<searchcriteria>]

• Unlocks documents in a specified folder

Serie M/ Tools 6.26

26

Document Delete Tool and Document Unlock Tool

unlock folder <folderName> [<searchcriteria>]

• Unlocks all the documents in an input file

unlock loadlist <filename>

Parameter

savelist <filename>

loadlist <filename>

Meaning

The document list, which was found on the basis of the search criteria,
is saved in the stated file.

All the documents, which should be unlocked, will be loaded from the
stated file.

arguments <filename>

Load additional command line parameter from the stated file.

unlock

Unlocks the documents. Without this parameter, the program only
generates a list of all the documents that correspond to the criteria.

Without these parameters, the documents are only listed (document names are written
to the console and to the optional output file). The parameters must be specified in
order to actually unlock the documents.

5.2.4 The Search Criteria

You can define the following search criteria:

Criterion

Necessary Entry

user <username>

Meaning

specify the user to log in to the MText Server

password<password>

specify the password to log in to the MText Server

folder <foldername>

Optional Entries

document <name>

specify the document folder to work in (must be fully qualified e.g.
\XCOM\DEMO)

Look for locked documents with the stated name.

Wildcards (* or ?) can be used at the beginning and end of a
name.

description <description>

Look for all documents whose descriptions contain the stated string.

created [before|after] date

Look for locked documents with the help of the creation date.

before: the search finds all the documents that were created before
00:00 hrs on the stated date.

after: the search finds all the documents that were created after
23.59.59 hrs on the stated date.

(neither nor): the search finds all the documents that were created
between 00:00 and 23:59:59 hrs on the stated date.

The following date formats are supported: "dd.MM.yyyy" and
"dd.MM.yyyy HH:mm:ss".

modified [before|after] date

Look for locked documents with the help of the last modification date.

c.f. explanation under before and after.

Serie M/ Tools 6.26

27

Document Delete Tool and Document Unlock Tool

Criterion

Meaning

printed [before|after] date

Look for locked documents with the help of the last print date.

c.f. explanation under before and after.

locked [before|after] date

Look for locked documents with the help of the lock date.

c.f. explanation under before and after.

Serie M/ Tools 6.26

28

6. MFD Viewer

There is an MFD viewer available to analyse MFD files. You will find it in the bin\mtext-mfd-viewer
folder of your assembly target.

To run the tool open the folder and then enter the following in the command line:

mtext-mfd-viewer\run-client <mfd-file.mfd>
     [<optional_path_to_workspace_directory_with_resources>]

Resources like fonts or images from the workspace directory can optionally be specified
as second command line parameter.

The MFD file will be opened.

Two tabs are at your disposal:

• The Preview tab displays the document. Amongst others, a number of display and search

options are offered.

• The Source tab shows the corresponding XML. You will find detailed search and replace

options.

Hints on the practical application:

• When you double-click on a text or image in the Preview, the focus switches to the

corresponding XML source line in the Source tab.

•

Use the Show attachments option
with all available MFD attachments. The attachments can be opened and exported via
this dialog.

, which is offered in both tabs, to open a dialog

• The XML is allowed to be edited, whereby potential errors are indicated. The changes

are displayed in the Preview and can be saved.

Serie M/ Tools 6.26

29

7. The Regression Test Tool

The Regression Test Tool is a batch application for automatic execution of template test cases.
The tool is executed as a Java batch application and compares current templates based on
test cases with reference documents using the Serie M/ Compare Server. The tool is used
for repeated execution of test cases to detect regressions, i.e. new errors in already tested
documents.

This provides the template developer with a tool to easily build a comprehensive test
environment.

The preparation and generation of reference documents in M/Workbench is described
in the manual 'M/TEXT TONIC - Text administration' in the chapter "Testing templates and
other resources".

Key data for the tool:

• The regression test tool is called via the command line.

• The test cases, test data and reference output to be considered during testing are located in

the Serie M/ Workspace and are checked in to the version control system.

• In the template editor of M/Workbench, the test cases that will be executed during the

regression test on the M/TEXT server are marked.

The configuration of test cases, the creation of reference documents, and the
configuration of central settings for the regression test framework are described in
the manual 'M/TEXT TONIC - Text administration'.

• The comparison of the current output with the reference output is done via the M/TEXT

Compare Server. Logs and deltas are output.

For more information, see the separate manual 'M/TEXT Compare Server'.

• Comparison of AFP and PDF formats is supported out of the box.

• Output can be in JUnit XML format to integrate the tool with Jenkins/Hudson.

7.1 Calling the Regression Test Tool

The regression test tool is an mtext-tools application. It can be found after a successful
assembly process under Assembly\target\bin\mtext-tools.

Serie M/ Tools 6.26

30

The Regression Test Tool

The regression test tool is called as a batch application, i.e. without a graphical user interface,
and is controlled via command line parameters. The directory of the local workspace must
be specified in the -workspaceDir parameter. This local workspace serves as a template for
resolving the DataBindings (M/TEXT Classic) and templates (MTEXT TONIC). In addition, the local
workspace contains the test files as XML or CSV file, which are used to create the documents. The
documents are created using the workspace data synchronized on the server, not with the status
of the local workspace.

The regression test tool generates the documents temporarily on the server and saves them in
the format specified as destination in an output directory to be specified.

Destination configuration

When calling the regression test tool, one or more destinations can be specified. If
no destinations are specified in the command line parameters, the tool uses the
destinations entered in the "Regression tests" section in mtext.conf.xml.

Since productive destinations often have other tasks besides pure rendering into an
output format, it usually makes sense to define separate destinations for regression
testing, also to keep the creation of reference and test documents stable and
independent of the settings of the productive destinations.

Example:

export-application/afp_regression_color
Renderer: AFP -> Images -> Color mode: Color

export-application/afp_regression_bw
Renderer: AFP -> Images -> Color mode: Black and white

The following call provides you with a list of the call parameters:

java %vmargs% -classpath %clp% de.kwsoft.mtext.tools.RegressionTest

The regression tool parameter -resultUrlPrefix includes the specification of a URL for the
path of the Jenkins workspace. If the parameter is defined, it replaces the file system path to
reference, result, and export folders to make the files they contain accessible via the Jenkins test
results.

All parameters can also be defined via a properties.ini file. The path to the file can be specified
via the --properties parameter, otherwise this file is automatically searched for by the tool in the
current directory. The "default" values in this file are overwritten by the passed command line
parameters when the tool is called.

• The RegressionTestTool processes the documents in both the reference and export
folders. If the reference folder is empty, the generated documents must be copied
from the export folder to the reference folder when the tool is started for the
first time. These are then the reference documents and serve as references for
comparison with the generated documents in the export folder when the regression
test tool is started again. If the resources change in the workspace, the tool then finds
the changes and writes them to the results folder.

• In M/TEXT version 6.14, the information generated in the JUnit results XML file has

been improved for better use in Jenkins.

CAUTION: This change affects compatibility. Processes that rely on the old format of
the JUnit results XML file must be adapted.

The call parameters can also be found in the mtext-tools javadoc under de/kwsoft/
mtext/tools/RegressionTest.html or on kwconnect.

Serie M/ Tools 6.26

31

The Regression Test Tool

Batch call regression test tool

For the example to run, please adjust the environment variable 'vmargs' and 'clp'
beforehand.

java %vmargs% -classpath %clp%
de.kwsoft.mtext.tools.RegressionTest
-compareServerURL http://demo-x64.local:8080/compareWeb
-workspaceDir w:\workspace
-exportDir w:\RegressionTestTool\export
-resultsDir w:\RegressionTestTool\results
-referencesDir w:\RegressionTestTool\references
-destinations export-application/pdf_regression,
              export-application/afp_regression
-fixedDate 2017-12-24T11:15:15
-username 3084
-passwordPlain demo

Windows batch call

Example:

@echo off
setlocal

set vmargs=-Dkwsoft.env.globalcontext=W:\Client\ini\client.ini
set vmargs=%vmargs% -Xmx1024M

set clp=jar\*
set clp=%clp%;jar\lib\*

java.exe %vmargs%
    -classpath %clp% de.kwsoft.mtext.tools.RegressionTest
    --compareServerURL http://demo-x64.local:8080/compareWeb
    --workspaceDir w:\workspace
    -exportDir w:\RegressionTestTool\export
    --resultsDir w:\RegressionTestTool\results
    --referencesDir w:\RegressionTestTool\references
    --destinations export-application/pdf_regression,
              export-application/afp_regression,
              export-application/html_regression
    --fixedDate 2017-12-24T11:15:15
    --username 3084
    --passwordPlain demo

Example: Linux batch call

#!/bin/sh

VMARGS=-Dkwsoft.env.globalcontext=/opt/serie-m/Assembly/target/ini/client_unix.ini
VMARGS="$VMARGS -Xmx1024M"

CLP='jar/*:jar/lib/*'

java $VMARGS -classpath $CLP de.kwsoft.mtext.tools.RegressionTest
    --compareServerURL http://demo-x64.local:8080/compareWeb
    --workspaceDir /opt/serie-m/workspace
    --exportDir /opt/serie-m/RegressionTestTool/export
    --resultsDir /opt/serie-m/RegressionTestTool/results
    --destinations export-application/pdf_regression,
              export-application/afp_regression,
              export-application/html_regression
    --fixedDate 2017-12-24T11:15:15
    --username 3084
    --passwordPlain demo

Serie M/ Tools 6.26

32

The Regression Test Tool

7.1.1 Regression Test Tool with REST

The RegressionTestTool can also be started with REST. For this, the following entry must be
present in the client.ini file, which the tool refers to:

[MTextClient]
Defaults=REST

[MTEXTClient|MText|Communication|REST]
url=<host>:<port>

7.2 Regression Test Tool Logging

To activate logging for the regression test tool, you have to add a few entries to the client.ini
used by the regression test tool:

; ----------------------------------------------------------------------------
; Logger: RegressionTestLogger
; ----------------------------------------------------------------------------
[Logging|Logger|de|kwsoft|mtext|tools|regressiontest]
Level=TRACE
Appender=RegressionTestLogger
Additivity=false

[Logging|Appender|RegressionTestLogger]
class=de.kwsoft.logging.appender.FileAppender

[Logging|Appender|RegressionTestLogger|options]
File=log\RegressionTestLogger.log
Layout=fileLayout

Details on the entries can be found in the logging section of the reference "Serie M/
Configuration Files".

7.3 Integrating the tool with Jenkins

To display the test report of the tool in Jenkins, install the JUnit plugin (https://wiki.jenkins.io/
display/JENKINS/JUnit+Plugin). Add a build step "Execute shell" in the job configuration and run
the regression test tool in it: java -jar ToolName.jar <parameters>.

Add a post-build action "Publish JUnit test result report" and use the tool's output XML file in the
Jenkins workspace as the path.

7.4 Important Notes

7.4.1 Limitations: dialogs and PGM Java in the
document

The regression test tool creates the document on the server automatically and temporarily.

Serie M/ Tools 6.26

33

The Regression Test Tool

This means that documents that require client-side input of parameters via a dialog, or execute a
PGM Java call which requires input parameters when running a model during document creation,
will result in an error. Therefore, test cases with a dialog or PGM Java should not run through the
regression test tool, and should not be activated via the checkbox.

These types of problems during document generation cannot be covered by either regression
test tool logging nor client-side logging. However, they are logged in the mtextserver.log.

7.4.2 Avoid large comparison PDFs

Generating an output PDF file with differences between the refererence file and the candidate file
can have a drastic effect on program performance. In order to optimize performance, you have
the option of setting the following entry in the compare server's compareWeb.properties file:

diff_conflate_ident_pages=true

This property means only different pages are displayed, and joint pages without differences are
summarized. This option is particularly useful if the files to be compared have many pages and
you only expect to find a few differences.

Serie M/ Tools 6.26

34

8. The Repository Synchronization
Tool

The Repository Synchronization Tool is a Java program that serves to call functions using the
command line in the repository synchronization.

As far as the Serie M/ Server is concerned, the Tool is a Client that can run on another computer
on the network.

The tool offers two functions:

• Administration of the server-side repository synchronization script

• Synchronization activation

The repository synchronization tool is contained in the mtext-tools subdirectory
in the mtextTools-6.x.x.jar file after successful assembly. The main class is
de.kwsoft.mtext.tools.RepositorySynchronizationTool.

For the tool to run, additional M/TEXT libraries must be added to the Java classpath. To do this,
you can use the help script setclp-tools.bat, which enters the libraries into the environmental
variable clp. This variable can be transferred with the parameter -cp during Java runtime start.

For details on the purpose of repository synchronization and how to use it, see the
manual Ressource management in Serie M/, chapter Repository synchronization.

8.1 Administration Functions for the
Synchronization Script

The repository synchronization tool offers functions for installation and reading of the server
side repository synchronization script.

M/Workbench can also be used to display, edit and save the script.

8.2 Repository Synchronization Activation

Repository synchronization is activated either via M/Workbench, the repository synchronization
tool or directly via the Java Activation API:

Serie M/ Tools 6.26

35

The Repository Synchronization Tool

Figure 8.1. Repository synchronization (technical process)

The actual repository synchronization, that is the checking out of resources from the VCS to the
synchronization workspace, is carried out by the synchronization service on the Serie M/ Server.

8.2.1 Starting the repository synchronization tool

The repository synchronization tool is called from the command line.

Please proceed as follows:

• Copy the /mtext-tools directory to your target machine and use the /jar directory it contains. You
will also need the assembled client.ini to run the tool (see also "Sample excerpt of client.ini to
trigger repository synchronization").

• If the script is called without parameters, the possible commands and options are output.

Sample batch script to trigger repository synchronization

@echo off
setlocal

set JAR_HOME=jar
set INI=ini\client.ini
set CP=%JAR_HOME%\*;%JAR_HOME%\lib\*
set command=java -cp %CP% -Dkwsoft.env.globalcontext=%INI%
            de.kwsoft.mtext.tools.RepositorySynchronisationTool %*

%command%

set res=%errorlevel%
echo.
echo.
echo.

Serie M/ Tools 6.26

36

The Repository Synchronization Tool

if %res% == 0 goto ok

:error
echo Failed to execute: %command%
echo ErrorCode: %res%
exit /B %res%

:ok
echo Successfully startet RepositorySyncronisationTool

Sample shell script to trigger repository synchronization

#!/bin/sh

JAR_HOME=jar
INI=ini/client.ini
CP=$JAR_HOME/*:$JAR_HOME/lib/*

COMMAND="java -cp $CP -Dkwsoft.env.globalcontext=$INI
         de.kwsoft.mtext.tools.RepositorySynchronisationTool $*"
$COMMAND

STATUS=$?

if [[ $STATUS -ne 0 ­]] ; then
    echo "Failed to execute $COMMAND"
    echo "ErrorCode: $STATUS"
    exit $STATUS
else
    echo "Successfully startet RepositorySyncronisationTool"
fi

8.2.2 Command line parameters for calls

Parameter

user <username>

Explanation

Name of the M/USER user whose authorization the repository
synchronization tool is to run under. This user must be present in the
M/USER database, but does not require any special rights.

password <password>

Password for the M/USER user in question.

synchroniseRepository
[URL] [-test] [-results] [-
completePackageMode] [-
mirrorProjectDeletions] [ -
autoCleanup]

Starts the Repository Synchronization via the Repository
Synchronizations script.

• URL: Repository/Branch to be synchronized. If no URL is entered,
then the repository synchronization tool will use the URL that was
last used to activate repository synchronization. The value of this
parameter is located in the repository synchronization script in the
variable ${repositoryUrl} on the Serie M/ Server.

Default: last synchronized URL

• -test: Suppresses activation in the resource storage. This parameter
can be used together with -results to display the changes of the
repository against the resource storage.

• -results: lists the changes of the repository compared to the Serie M/
resource cache on the console. New resources are indicated by +,
changed resources by * and deleted resources by -.

• -completePackageMode: the Repository Synchronization Service

activates complete packages.

Default: update packages are created

Serie M/ Tools 6.26

37

The Repository Synchronization Tool

Parameter

printurl

getscript <filename>

putscript <filename>

Explanation
• -mirrorProjectDeletions: Removes M/TEXT projects that do not exist

in the Repository any more from the Resource cache.

Default: missing projects are not deleted

• -autoCleanup: This parameter can be used to delete old packages in
the database when complete packages (-completePackageMode) are
synchronized.

• -DeleteResourceVersionsOlderThan:<days> Deletes historized

versions of resources whose validity expired before the specified
time.

Default: All historized versions are kept.

Outputs the value of the last synchronized URL to the console.

Loads the current server-side repository synchronization script and
saves it in the file entered here.

Saves the contents of the entered file as a server-side repository
synchronization script.

8.2.3 Return error codes

Return Code

Explanation

0

1

3

4

5

The program ran without errors.

One or more command line parameters is missing or incorrect.

The repository synchronization tool could not login under the user in
question on the Serie M/ Server.

The M/USER user does not have the correct access rights for the action
to be carried out.

The connection information (in seriem.ini) is incorrect, or the Serie M/
Server is not running.

Serie M/ Tools 6.26

38

9. The PWCRYPT Encryption Tool

The command line tool pwcrypt.cmd performs the password encryption in the Serie M/
environment. At delivery it is located in the \AddOns\MTextCS\Tools directory.

To use the program, the following steps are required:

• Copy the tool to the target\bin\mtext-tools directory generated by the assembly tool.

• Call it. The pwcrypt.cmd tool opens a dialog in which a password to be encrypted can be

entered.

The Encrypt button outputs the password in encrypted form in the second field and can be
copied e.g. for the entry in a configuration file.

Example for use under UNIX:

clp=$JAR_HOME/mtextUtil-6.15.0.jar:$JAR_HOME/kwutil-6.15.0.jar:$JAR_HOME/
mtextTools-6.15.0.jar
$JAVA_HOME/bin/java -classpath $clp de.kwsoft.mtext.tools.EncryptionTool -E TEST

Serie M/ Tools 6.26

39

10. The MUser Hash tool

Encrypted passwords within the Serie M/ can be available by entering a technical password or
can be stored in a password file. The password file has priority. If this file does not exist, the
encrypted password is pulled from the ini.

The MUserHash tool creates such a password file. To enable an automated password encryption
process, the tool supports passing the required arguments (password file name and password)
as command line parameters as an alternative to console input, so that no additional input is
required:

java -cp <path to muser.jar>;<path to kwutil.jar> de.kwsoft.muser.impl.util.MUserHash \
[<password file> <password>]

The file name is passed as the first command line parameter. If this is not available, it will be
requested by the program. The password is passed as the second command line parameter. If
this is not available, this parameter is also queried.

To create the M/USER Java password file (*.pwd) without passing arguments, perform the
following steps:

1.

Calling muser.jar:

java -cp <path to muser.jar>;<path to kwutil.jar> de.kwsoft.muser.impl.util.MUserHash

2.

After this call, the user must specify a file name with extension for the password file (we
recommend: *.pwd) and then enter the password for the DB user.

3.

The password file created in this way must be entered under the PasswordFile entry.

Serie M/ Tools 6.26

40

11. M/TEXT Counting Service

The aim of this integrated "counting service" is to evaluate the number of pages and documents
produced within a certain period of time. The count is based on the destinations. A web service
is available for requesting the count results, which can be used to retrieve the count data for
specific time periods.

11.1 What exactly is counted?

• per destination produced pages (z.B. PDF, AFP, PCL,OMS)

For page-oriented destinations (AFP, PCL, PDF, ...) both documents and pages are counted.
For frozen DOM output (without pages, generated by TONIC HTML or Scriptable Renderer) a
document is counted as one page. (If the output target is set to pageless, the whole sequence
is counted as one page).

For the destination OMS, both documents and pages are counted if the MFD sent to M/OMS
contains formatted pages, and only documents if the MFD is only a wrapper around the frozen
DOM.

• incoming documents and pages to M/OMS (licensing relevant)

These are:

"M/OMS input from M/TEXT" - counted by M/OMS upon receiving from M/TEXT

"M/OMS input from InputX" - counted by M/OMS upon receiving from M/OMS Input X

"M/OMS input from M/OMS-API" - counted by M/OMS upon receiving via the M/OMS API

This means that the counting of documents sent from M/TEXT to M/OMS is done twice: once
through the OMS destination (counted by the M/TEXT renderer) and once as the "M/OMS input
from...." destination (counted by M/OMS upon receipt or splitting).

11.2 Configuration

The following configuration settings in the server.ini file are optional and may only be changed
in consultation with kwsoft.

An improper change of the setting can have a negative effect on the overall
performance of the system!

[MTextServer|CountingService]
FlushInterval=n
FlushPagesCount=x
FlushDocumentsCount=y

"n" = The interval between 1 and 5 minutes
"x" = The number of pages between 1 and 1000
"y" = The number of documents between 1 and 1000.

The configuration is optional and is set by default to n = 5, x = 1000 and y = 1000

Serie M/ Tools 6.26

41

M/TEXT Counting Service

11.3 Result of M/TEXT Counting Service -
Web Service

A rest web service is available for retrieving the counting results. This allows you to request the
pages produced for a specific destination and a specific time period.

There are queries for all counting results by year. The path for this query is .../counting/stats/
all, e.g. http://localhost:8080/counting/stats/all.

The query "Count results by year" returns entries that were created in a specific year. There are 2
query parameters (year and destination) in this query. Both parameters are optional. If the year
parameter is not specified, the year will be set to the current year. If the destination parameter
is specified, this query will return count results from a specific year and a specific destination.
The path for this query is .../counting/stats/year, e.g. http://localhost:8080/counting/stats/
year?year=2022&destination=afp

The query "Count results in date range" returns entries created in a specified date range.
This query has 3 query parameters (from, to and destination). The from and to parameters
are required, the destination parameter is optional. If the destination parameter is
specified, the query returns entries in the specific date range and destination. The path
for this query is .../counting/stats/range, e.g. http://localhost:8080/pcs/stats/range?
from=2022-10-09&to=2022-10-10&destination=afp

11.4 Result of M/TEXT Counting Service -
Data-Visualization-App

This web service is assembled with the mtext-counting-ws component.

The web UI can be accessed at http://<host address>/counting/stats

The web page displays the license information at the top, which is contained in the license file
that is saved in the project configuration and activated on the server.

Below this is a list of the destinations that were used in the selected period, with the quantities of
documents and pages that were printed to the respective destination.

On the right-hand side, it is possible to select a destination and a time period.

The “Download” button retrieves the results for the current selection as an XML file that can be
saved on the hard disk.

Serie M/ Tools 6.26

42

