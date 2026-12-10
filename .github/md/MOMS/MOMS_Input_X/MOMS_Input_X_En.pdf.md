Serie M/ 6.26
Program Description
M/OMS Input X
This manual was released at 23.04.2026

Copyright © 2026 kühn & weyh Software GmbH
Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents
1. Architecture of M/OMS Input X .............................................................................................. 1
1.1. M/OMS Input X at a glance ......................................................................................... 1
1.2. How the Input X Runner works ................................................................................... 2
1.3. Process configurations ................................................................................................ 4
1.4. Tasks........................................................................................................................... 4
2. Program functions ................................................................................................................. 5
2.1. Possible use cases for the scripts ............................................................................... 5
2.2. JavaScript Engine ........................................................................................................ 5
2.3. Provided context objects ............................................................................................. 5
2.4. The AFPWorker ........................................................................................................... 6
3. Script examples ..................................................................................................................... 9
3.1. AFP - Reading and mapping NOPs .............................................................................. 9
3.2. AFP - Reading and mapping TLEs ................................................................................ 9
3.3. AFP - Splitting a document ........................................................................................ 10
3.4. AFP - Filtering documents ......................................................................................... 11
3.5. Example complete script ........................................................................................... 11
3.6. Using the script without workers (AFP, PDF or PCL) ................................................... 12
3.6.1. Example metadata mapping .......................................................................... 12
4. Operation of Input X ............................................................................................................ 14
4.1. Calling up Input X Runner (CLI) ................................................................................. 14
4.1.1. Document processing .................................................................................... 14
4.1.2. Eraser management ....................................................................................... 15
4.1.3. Information commands .................................................................................. 16
4.1.4. Complete option list for run_inputx.bat .......................................................... 16
4.1.5. Examples for calling the Input X Runner ........................................................ 18
4.2. Calling up Input X Runner REST ................................................................................ 18
4.2.1. Authentification (query parameters) ............................................................... 18
4.2.2. Path-based job start ....................................................................................... 19
4.2.3. Upload-based job start (multipart) ................................................................. 20
5. Web interface ...................................................................................................................... 23
5.1. Introduction .............................................................................................................. 23
5.2. Calling up the web interface ..................................................................................... 23
5.3. Monitor tasks ............................................................................................................ 23
5.4. Create process configurations................................................................................... 24
5.5. Script templates........................................................................................................ 24
5.6. Configure Eraser ....................................................................................................... 25
M/OMS Input X 6.26 iii

1. Architecture of M/OMS Input X
1.1 M/OMS Input X at a glance
M/OMS Input X enables the integration of finished documents, which are already available
in an output format such as AFP or PDF, into the production process of Serie M/. These are
typically documents from external systems that are not created with M/TEXT. Input X allows
these documents to be seamlessly integrated into the regular M/OMS processing workflow and
continued processing together with the documents created in M/TEXT.
Once the documents have been integrated via Input X, they can be continued processing within
M/OMS with all the intended and format-compatible processing steps.
A typical example is the transfer of PDF files to M/OMS, where they are automatically split and
provided with a DataMatrix before being processed together with the other M/TEXT documents
in a batch.
Figure 1.1. The architecture of Input X
Input X consists of the Input X Runner, which performs the document processing as a command
line program or REST web service call, and the Input X web interface, which can be used to
display and monitor the individual processing operations. SSO functionality is integrated into
the management and runner service and is implemented via a configured login provider, as with
other products from Serie M/.
As input, the Input X Runner expects the document to be processed (AFP, PDF, PCL) with an
optional metadata file containing additional metadata for processing in the Input X process
configuration.
Input X prepares the document including its metadata according to the configured process logic
and then transfers the generated output documents to M/OMS.
For flexible document processing, the individual processing steps in the Input-X process
configurations are controlled via JavaScript scripts. Function libraries with special functions for
AFP and PDF processing are available to the scripts.
M/OMS Input X 6.26 1

Architecture of M/OMS Input X
1.2 How the Input X Runner works
The following data is transferred to Input X as input:
• One document (AFP, PDF, PCL)
• An optional metadata file ("backpack file") containing further metadata relevant for continued
processing in Input X and M/OMS (e.g. split targets and parameters). This file can be in
the form of XML or another format and can be used as further data input in the process
configuration script.
Alternatively, to process several documents simultaneously, a directory containing all print files
with optional metadata files can be transferred.
Input X transfers the incoming document into the internal system format of Serie M/, the so-
called MFD (M/TEXT Finalizable Document). Flexible processing options are available, which are
coded in the process configuration script. For example, metadata can be read from AFP NOPs
or TLEs, document and page metadata can be manipulated, and entire document pages can be
reordered or omitted.
Figure 1.2. Input X Runner
In the final step, Input X generates a transfer document in MFD format for the M/OMS, in which
the input file is embedded.
Technically, embedding the print document in the MFD output is not a conversion. The
vector instructions of the print formats (e.g. AFP) are therefore not converted into MFD
instructions. Instead, as many pages as the document has are provided in the MDF file.
The corresponding page of the input document is then displayed on each of these MFD
pages, so that the resulting document is visually reconstructed in M/OMS. However, as
the underlying pages remain unchanged in the original format, these MFD documents
are subject to processing restrictions, e.g. no text areas can be reworked via M/OMS.
The metadata processed by the script is converted into the M/OMS control job format (MCJ). MFD
and MCJ are then sent to M/OMS.
M/OMS Input X 6.26 2

Architecture of M/OMS Input X
Figure 1.3. Internal structure of the generated MFD file
The difference between embedding and conversion is crucial here. In a conversion, the output
document would no longer contain the original AFP data. Instead, the vector instructions (e.g.
text output, drawing lines, watermarks, etc.) would be translated from the AFP representation/
language into the MFD representation and inserted directly into the MFD. A converted document
could no longer be technically distinguished from a document generated by M/TEXT.
The same actions take place in M/OMS as are applied to MFD documents from M/TEXT: The
splitter module splits the input control job into the split target control jobs, assigns the M/OMS
parameters to the documents and creates an entry in the database for each split target. The
documents are then available for further batch processing.
Figure 1.4. Internal process of the Input-X-Runner
M/OMS Input X 6.26 3

Architecture of M/OMS Input X
1.3 Process configurations
Process configurations define which operations and processing steps are applied to documents
before they are transmitted to M/OMS via Input X. They define the complete process logic that
determines how, when and under what conditions documents are processed, transformed and
forwarded.
A typical example of this is the assignment of metadata from an AFP file to the corresponding
M/OMS parameters or the formal adaptation of an AFP file, for example by changing the layout,
structure or control information. In addition, process configurations can also contain complex
conditional logic that determines which documents pass through certain processing paths.
The use of process configurations offers advantages in operational and technical operations:
• High flexibility: processes can be quickly adapted to changing requirements without
modifying the code.
• Central controllability: All relevant parameters and process definitions are bundled in a
consistent configuration.
• Transparent traceability: All processing steps can be fully documented and checked.
• Efficient maintenance: Changes to processes are configuration-based, which reduces
development costs and the risk of errors.
• Scalability: New processes or extensions can be easily integrated without affecting existing
processes.
1.4 Tasks
A task represents the complete sequence of document processing and transmission, which is
started on the basis of a process configuration in the runtime system. All the necessary steps
are carried out within this task - from reading and validating the input data, to preparing and
transforming the documents, through to output and delivery to M/OMS. Each task thus forms a
self-contained processing unit that comprises all the relevant process steps of a document run.
You can view tasks in the Input X web interface. Each task displays information on
• ID of the process
• Process configuration used
• Start time and end time of processing
• Status (e.g. in progress, completed, failed)
• as well as possible further actions such as view details or delete
This display enables the web application to monitor all ongoing processing operations, quickly
identify and rectify errors, track individual process steps and provide a real-time view of the
entire document flow.
M/OMS Input X 6.26 4

2. Program functions
2.1 Possible use cases for the scripts
®
In the scripts, you can use the libraries provided by kwsoft to prepare documents and metadata
for M/OMS.
For example:
• Splitting documents
• Reading metadata from documents
• Importing a document-accompanying metadata file (backpack file)
• Mapping metadata to M/OMS parameters and split targets
• Adaptation of documents
2.2 JavaScript Engine
The Rhino script engine is integrated into Input X. It is used to execute all scripts that are
created as part of the process configuration. Rhino enables JavaScript scripts to be executed
from Java programs. Using the Rhino engine, Rhino-specific language features are available
to the JavaScript scripts in addition to the classic JavaScript syntax. Among other things, these
enable the import of Java classes and the creation of Java interface implementations directly in
JavaScript within the scripts.
Example of importing Java classes:
var Charset = Packages.java.nio.charset.Charset;
Example of own implementation of a Java interface:
var NOPHandler = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.handler.api.NOPHandler;
var MyNOPHandler = new JavaAdapter(NOPHandler, {
handle: function(data, currentDocument, totalDocumentCount) {
// Hier steht der Fachcode
}
});
2.3 Provided context objects
The Input X Runner script has a number of objects available at runtime with which the script can
interact. The script can access these objects as variables.
1. LOGGER (class: de.kwsoft.logging.Log)
Contains a logger for logging output during the execution of the script.
M/OMS Input X 6.26 5

Program functions
2. context (class: de.kwsoft.inputx.preprocessor.DocumentContext)
Context class, which contains the information regarding the input files (document and
backpack file), as well as, for example, the output path for processed documents.
3. afpWorker (class: de.kwsoft.inputx.preprocessor.afp.AFPWorker),
pdfWorker (class: de.kwsoft.inputx.preprocessor.pdf.PDFWorker) and
pclWorker (class: de.kwsoft.inputx.preprocessor.pcl.PCLWorker)
These objects are available in the script for the respective file format, depending on the
process configuration setting. These classes provide the high-level API for the typical use
cases for preparing documents and metadata for output to M/OMS.
Handler instances for individual document processing steps are registered in the *Worker
objects, and the workers also contain the logic for processing the input document.
Various functionalities can be activated there via feature flags. For more information, see
Section 2.4, “The AFPWorker”.
Currently, only the AFPWorker provides functionality. PDFWorker and PCLWorker are
planned for future extensions.
4. outputBuilder (class: de.kwsoft.inputx.preprocessor.OutputBuilder)
The outputBuilder is a data structure that collects the output documents with their
associated metadata during document processing. It ultimately forms the interface of
the script with the downstream document transfer to M/OMS. Using the high-level API
of the *Worker objects, the OutputBuilder is set up in the background, but the process
configuration script also has direct access to the object, so that you can also dispense with
the use of the *Worker objects and instead process the documents directly via the script,
e.g. with the low-level API of the AFPBox or PDFBox.
Detailed information about the API of the classes mentioned can be found in the
corresponding JavaDocs.
2.4 The AFPWorker
The AFPWorker provides the high-level API for processing AFP documents. It was specially
developed for Input X and implements a standard processing procedure. afpWorker is available
in the JavaScript script as a global object. The functionality in the background is implemented as
a Java class.
The process and the API were designed to encapsulate the underlying low-level API of the
AFPBox and to map the typical processing requirements. The AFPWorker is implemented as a
facade and can also be bypassed by the script writer using the API of the AFPBox directly.
M/OMS Input X 6.26 6

Program functions
Figure 2.1. Procedure for using the AFPWorker
The specific document processing code is made available as callback code (also known as a
handler). This is done by providing the handler code as shown below and registering it with the
AFPWorker. The AFPWorker then calls the callback methods of the handlers in its process at the
appropriate time.
The handlers are provided by implementing a Java interface in the JavaScript code:
// Declare Java classes for the usage in this script
// Example: NOPHandler is a Java interface of the AFP Worker API which can be implemented
// with usecase specific code in this script
var NOPHandler = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.handler.api.NOPHandler;
// ...
// Declare Usecase specific code, this is an example for a handler to be called for
// handling AFP NOP nodes
var MyNOPHandler = new JavaAdapter(NOPHandler, {
handle: function(data, currentDocument, totalDocumentCount) {
// This user code will be called later during AFPWorker.run()
}
});
afpWorker.registerNOPHandler(MyNOPHandler);
afpWorker.run()
Technically speaking, you could also register a JavaScript function as a handler directly in
the Rhino engine. The "cumbersome" way of implementing a Java interface was chosen
for compatibility reasons.
The following diagram shows schematically how the AFPWorker calls the handler callbacks
registered by the script during the execution of its run() method.
M/OMS Input X 6.26 7

Program functions
Figure 2.2. Detailed technical sequence in the AFPWorker with callbacks in handler code
The sequence of the run() method is divided into the following steps:
1. Direct processing of AFP structure fields (e.g. changing or removing fields such as TLEs).
This operation is optional and is only carried out if at least one SFMapper is registered.
2. Splitting the AFP file into several fragments (if the AFP file is a collect file with several
documents).
This operation is optional and is only carried out if a SplitDocumentAssigner is set.
3. Filter output files (e.g. if certain documents in the AFP collect file are to be skipped).
This operation is optional and is only carried out if at least one OutputDocumentHandler is
registered.
4. Metadata mapping (e.g. directly reading metadata from NOP or TLE structure fields and
entering it in the output metadata of the split targets).
This operation is optional and is only carried out if at least one NOP or TLE handler is
registered.
5. Creation of the output structure in the OutputBuilder for continued processing.
M/OMS Input X 6.26 8

3. Script examples
Under /Inputx/Examples https://ftp.kw-data.de/release/_Documentation/6.26/
exampleFiles/DocsExampleFiles626.zipyou will find an example PDF and an example
AFP file including processing scripts in the product, which can be used to gain an
understanding of how it works.
3.1 AFP - Reading and mapping NOPs
When is this useful: If the AFP document contains metadata in the NOP structure fields from
which M/OMS split targets are to be derived.
What happens: The script searches all NOPs in the AFP document and adds split targets
depending on the content.
When it is executed: The handle function is called for each NOP in the document.
var String = Packages.java.lang.String;
var Charset = Packages.java.nio.charset.Charset;
var NOPHandler = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.handler.api.NOPHandler;
var NoOperation = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.model.NoOperation;
var myNOPHandler = new JavaAdapter(NOPHandler, {
handle: function(data, currentDocument, totalDocumentCount) {
const outputMetadata = currentDocument.getOutputMetadata();
var nopData = new String(data, Charset.forName("IBM500"));
if (nopData.contains("SPLITZIEL_ARCHIV")) {
outputMetadata.addTarget("ARCHIV");
} else if (nopData.contains("SPLITZIEL_LOKAL")) {
outputMetadata.addTarget("LOKALDRUCK");
}
}
});
afpWorker.registerNOPHandler(myNOPHandler);
afpWorker.run()
Result: Documents with "SPLITZIEL_ARCHIV" in NOPs are forwarded to the archive, others to
local printing.
3.2 AFP - Reading and mapping TLEs
When is this useful: If the TLEs are read out in the AFP document and checked against various
predefined split targets, they should then be assigned to the appropriate split target.
What happens: The script searches all TLEs in the AFP document and adds split targets
depending on the content.
When it is executed: The handle function is called for each TLE in the document.
M/OMS Input X 6.26 9

Script examples
var TLEHandler = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.handler.api.TLEHandler;
var myTLEHandler = new JavaAdapter(TLEHandler, {
handle: function(name, value, currentDocument, totalDocumentCount) {
const outputMetadata = currentDocument.getOutputMetadata();
if (name == "SPLITZIEL_ARCHIV" && value == "J") {
outputMetadata.addTarget("ARCHIV");
} else if (name == "SPLITZIEL_LOKAL" && value == "J") {
outputMetadata.addTarget("LOKALDRUCK");
}
}
});
afpWorker.registerTLEHandler(myTLEHandler);
afpWorker.run()
Result: Documents with "SPLITZIEL_ARCHIV" in TLEs are forwarded to the archive, others to local
printing.
3.3 AFP - Splitting a document
When is this useful: If the input document is an AFP collect file, but the individual fragments are
to be continued processing in M/OMS.
What happens: The script splits an AFP document into several separate documents based on
special markers (NOPs with "POSYDOKANF").
When it is executed: The getDocumentNumber function is called for each structured field in the
AFP document.
Note: The function returns the integer number of the document to which the current structure
field is to be assigned. The number must be equal to or greater than the last document number
returned. The returned document number is compared by the AFPWorker with the last number
returned and if the current number is greater, the document is split before the current structure
field.
var Charset = Packages.java.nio.charset.Charset;
var SplitDocumentAssigner = \
Packages.de.kwsoft.inputx.preprocessor.afp.splitting.api.SplitDocumentAssigner;
var currentDocumentNumber = 1;
var documentStarted = false;
var mySplitDocumentAssigner = new JavaAdapter(SplitDocumentAssigner, {
getDocumentNumber: function(structuredField) {
if (structuredField instanceof NoOperation) {
var text = structuredField.getText(Charset.forName("IBM500"));
if (text.contains("POSYDOKANF")) {
if (documentStarted) {
return ++currentDocumentNumber;
} else {
documentStarted = true;
return currentDocumentNumber;
}
}
}
return currentDocumentNumber;
}
});
afpWorker.setSplitDocumentAssigner(mySplitDocumentAssigner);
afpWorker.run()
Result: A large AFP document is split into several smaller documents. Each time "POSYDOKANF"
is found in a NOP, a new document begins.
M/OMS Input X 6.26 10

Script examples
3.4 AFP - Filtering documents
When is this useful: The input document is an AFP collect file and a SplitDocumentAssigner
has been registered, which splits the AFP file into several partial fragments. Individual split
documents should now be excluded from further processing (and output to the M/OMS), e.g. a
technical start document.
What happens: The script excludes certain documents from further processing, based on the
document number or the input metadata. The OutputDocument.excludeDocument() method
marks the document so that it is no longer considered in the further course of the AFPWorker.
When is it executed: After splitting, the handleDocument function is called for each output
document created.
var OutputDocumentHandler = \
Packages.de.kwsoft.inputx.preprocessor.afp.output.OutputDocumentHandler;
var myOutputDocumentHandler = new JavaAdapter(OutputDocumentHandler, {
handleDocument: function(currentDocument, inputMetadata, totalDocumentCount) {
const documentNumber = currentDocument.getDocumentNumber();
// Counting starts with 1
if (documentNumber == 1) {
currentDocument.excludeDocument();
}
}
});
afpWorker.registerOutputDocumentHandler(myOutputDocumentHandler);
afpWorker.run()
Result: The first document is excluded from further processing. Useful if the first split document
is a test document that is not to be processed further.
3.5 Example complete script
What happens: This script combines three functions: NOP mapping, document splitting and
document filtering in a single script. By registering the three handler objects, the AFPWorker
executes the three associated phases (see Section 2.4, “The AFPWorker”).
When is it executed? Calling afpWorker.run() executes the AFP processing code and calls the
registered handlers in the corresponding phases as a callback.
var String = Packages.java.lang.String;
var Charset = Packages.java.nio.charset.Charset;
var NOPHandler = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.handler.api.NOPHandler;
var NoOperation = Packages.de.kwsoft.inputx.preprocessor.afp.metadata.model.NoOperation;
var SplitDocumentAssigner = \
Packages.de.kwsoft.inputx.preprocessor.afp.splitting.api.SplitDocumentAssigner;
var OutputDocumentHandler = \
Packages.de.kwsoft.inputx.preprocessor.afp.output.OutputDocumentHandler;
var myNOPHandler = new JavaAdapter(NOPHandler, {
handle: function(data, currentDocument, totalDocumentCount) {
const outputMetadata = currentDocument.getOutputMetadata();
var nopData = new String(data, Charset.forName("IBM500"));
if (nopData.contains("SPLITZIEL_ARCHIV")) {
outputMetadata.addTarget("ARCHIV");
} else if (nopData.contains("SPLITZIEL_LOKAL")) {
outputMetadata.addTarget("LOKALDRUCK");
}
M/OMS Input X 6.26 11

Script examples
}
});
var currentDocumentNumber = 1;
var documentStarted = false;
var mySplitDocumentAssigner = new JavaAdapter(SplitDocumentAssigner, {
getDocumentNumber: function(structuredField) {
if (structuredField instanceof NoOperation) {
var text = structuredField.getText(Charset.forName("IBM500"));
if (text.contains("POSYDOKANF")) {
if (documentStarted) {
return ++currentDocumentNumber;
} else {
documentStarted = true;
return currentDocumentNumber;
}
}
}
return currentDocumentNumber;
}
});
var myOutputDocumentHandler = new JavaAdapter(OutputDocumentHandler, {
handleDocument: function(currentDocument, inputMetadata, totalDocumentCount) {
const documentNumber = currentDocument.getDocumentNumber();
if (documentNumber == 1) {
currentDocument.excludeDocument();
}
}
});
afpWorker.registerNOPHandler(myNOPHandler);
afpWorker.setSplitDocumentAssigner(mySplitDocumentAssigner);
afpWorker.registerOutputDocumentHandler(myOutputDocumentHandler);
afpWorker.run()
Result: The script executes all three operations:
1. Reads NOPs and adds split targets
2. Splits the document using "POSYDOKANF" markers
3. Excludes the first document from processing
3.6 Using the script without workers (AFP,
PDF or PCL)
The script can also be used without using the functions of the Worker, for example if the
document does not need to be split or read out and the metadata is already available in
backpack files.
3.6.1 Example metadata mapping
What happens: The script reads metadata directly from an XML backpack file and adds it via the
OutputBuilder without using the worker functionalities. This can be useful if neither document
splitting nor NOP or TLE processing is required.
When is it executed: The script runs once without ever using the AFP, PDF or PCL worker.
M/OMS Input X 6.26 12

Script examples
var String = Packages.java.lang.String;
var Charset = Packages.java.nio.charset.Charset;
var DocumentBuilderFactory = Packages.javax.xml.parsers.DocumentBuilderFactory;
var InputSource = Packages.org.xml.sax.InputSource;
var StringReader = Packages.java.io.StringReader;
outputBuilder.newDocument(context.getInputDocumentFilePath());
var inputMetadataBytes = context.getInputMetadata();
var inputMetadataString = new String(inputMetadataBytes, Charset.forName("IBM500"));
var factory = DocumentBuilderFactory.newInstance();
var builder = factory.newDocumentBuilder();
var inputSource = new InputSource(new StringReader(inputMetadataString));
var doc = builder.parse(inputSource);
targetList = doc.getElementsByTagName("target");
for (var i = 0; i < targetList.getLength(); i++) {
var target = targetList.item(i);
var medium = target.getAttribute("medium");
outputBuilder.addTarget(medium);
}
var parameterList = doc.getElementsByTagName("parameter");
for (var i = 0; i < parameterList.getLength(); i++) {
var parameter = parameterList.item(i);
var name = parameter.getAttribute("name");
var value = parameter.getAttribute("value");
outputBuilder.addParameter(name, value);
}
Result: Split targets and M/OMS parameters are read from the XML backpack file and added to
the output document. The main document remains unchanged.
M/OMS Input X 6.26 13

4. Operation of Input X
4.1 Calling up Input X Runner (CLI)
This section presents the command line parameters of the Input X Runner, which are grouped
according to their respective areas of application.
4.1.1 Document processing
4.1.1.1 Options for document processing
| Option     | Abbreviation | Description             | Required      |
| ---------- | ------------ | ----------------------- | ------------- |
| --document | -d           | Path to the document to | Yes (or -dir) |
be processed
| --metadata | -m  | Path to metadata file | No  |
| ---------- | --- | --------------------- | --- |
(XML)
|          |     | Process configuration | Yes |
| -------- | --- | --------------------- | --- |
| --config | -c  |                       |     |
name
| --directory | -dir | Path to the directory | Yes (or -d) |
| ----------- | ---- | --------------------- | ----------- |
containing multiple
documents
| --metadata-file- | -mfe | File extension for       | No  |
| ---------------- | ---- | ------------------------ | --- |
| extension        |      | metadata file, beginning |     |
with ".".
4.1.1.2 Possible combinations
| Parameter | Description                            |     |     |
| --------- | -------------------------------------- | --- | --- |
| -d + -c   | Process document without metadata file |     |     |
run_inputx.bat -d examples/diagrams.afp -c \
StandardConfig
| -d + -c + -m | Process document with explicit metadata file |     |     |
| ------------ | -------------------------------------------- | --- | --- |
run_inputx.bat -d examples/diagrams.afp -m examples/
diagrams.xml -c StandardConfig
The content of the metadata file can be freely
interpreted by the process configuration script. You
are therefore not restricted to XML here. You can find
an example at Section 3.6, “Using the script without
workers (AFP, PDF or PCL)”.
M/OMS Input X 6.26 14

Operation of Input X
Parameter Description
-dir + -c Process directory with multiple documents
run_inputx.bat -dir examples -c BatchConfig
-dir + -c + -mfe Process directory with multiple documents and associated
metadata files
run_inputx.bat -dir examples -mfe .xml -c BatchConfig
Notes on directory processing
• All .afp, .pdf or .pcl files in the directory are
processed automatically
• When called with -mfe, a metadata file with the
same base name is searched for each document
and provided to the script. Example: diagram.afp
is automatically associated with diagram.xml (if
available) if .xml is specified when -mfe is called.
4.1.2 Eraser management
Eraser configurations enable the automatic deletion of old tasks based on configured retention
periods.
4.1.2.1 Eraser options overview
Option Abbreviation Argument Description
--list-erasers -le - Shows all available Eraser configurations
run_inputx.bat --list-erasers
Output example:
Available Eraser \
Configurations:
- daily-cleanup (ACTIVE) - \
Retention: 30 days
- weekly-cleanup (INACTIVE)
- Retention: 90 days
- monthly-archive (ACTIVE)
- Retention: 365 days
--execute-eraser -e <Eraser-ID> Executes a specific Eraser
run_inputx.bat -e daily-
cleanup
Inactive Erasers can also be
executed with this command
M/OMS Input X 6.26 15

Operation of Input X
| Option | Abbreviation | Argument | Description                        |     |
| ------ | ------------ | -------- | ---------------------------------- | --- |
|        | -            | -        | Executes all Eraser configurations |     |
--execute-all-
erasers
run_inputx.bat --execute-all-
erasers
This command executes all
configured Erasers (regardless
of ACTIVE/INACTIVE status).
This can be useful for
manual or automatic cleanup
operations, for example
4.1.3 Information commands
4.1.3.1 Information options overview
| Option    | Abbreviation | Argument | Description                            |     |
| --------- | ------------ | -------- | -------------------------------------- | --- |
|           |              | -        | Displays help                          |     |
| --help    | -h           |          |                                        |     |
| --version | -v           | -        | Displays the software version          |     |
| --list-   | -lc          | -        | Lists available process configurations |     |
configurations
run_inputx.bat -lc
Output example:
 - StandardConfig
 - BatchConfig
 - HighQualityConfig
 - FastProcessingConfig
4.1.4 Complete option list for run_inputx.bat
| Option    | Abbreviation | Argument |     | Description           |
| --------- | ------------ | -------- | --- | --------------------- |
| --help    | -h           | -        |     | Displays help         |
| --version | -v           | -        |     | Displays the software |
version
| --list- | -lc | -   |     | Lists available process |
| ------- | --- | --- | --- | ----------------------- |
configurations
configurations
| --document | -d  | path |     | Path to the document  |
| ---------- | --- | ---- | --- | --------------------- |
| --metadata | -m  | path |     | Path to metadata file |
| --config   | -c  | name |     | Process configuration |
name
| --directory | -dir | path |     | Path to the directory |
| ----------- | ---- | ---- | --- | --------------------- |
containing documents
M/OMS Input X 6.26 16

Operation of Input X
| Option           | Abbreviation | Argument       | Description        |
| ---------------- | ------------ | -------------- | ------------------ |
|                  |              | File extension | File extension for |
| --metadata-file- | -mfe         |                |                    |
| extension        |              |                | metadata file,     |
beginning with ".".
| --list-erasers | -le | -   | Lists available Eraser |
| -------------- | --- | --- | ---------------------- |
configurations
| --execute-eraser | -e  | ID  | Executes a specific |
| ---------------- | --- | --- | ------------------- |
Eraser configuration
| --execute-all- | -   | -   | Executes all Eraser |
| -------------- | --- | --- | ------------------- |
configurations
erasers
All paths that the user can define in Input X can alternatively be specified as cloud
storage paths. This applies, for example, to paths for input documents and metadata.
M/OMS Input X 6.26 17

Operation of Input X
4.1.5 Examples for calling the Input X Runner
Examples of calling the Input X Runner on the command line.
Example 1: Processing a single AFP document
run_inputx.bat -d examples/diagrams.afp -c StandardConfig
Example 2: Processing a PDF document with metadata
run_inputx.bat -d examples/diagrams.pdf -m examples/diagrams.xml -c HighQualityConfig
Example 3: Process all documents in a folder
run_inputx.bat -dir examples -c BatchConfig
Example 4: List and use process configurations
# Step 1: View available configurations
run_inputx.bat -lc
# Step 2: Use the desired configuration
run_inputx.bat -d examples/diagrams.pdf -c StandardConfig
Example 5: Eraser workflow
# Step 1: View available Erasers
run_inputx.bat -le
# Step 2: Run the specific Eraser
run_inputx.bat -e daily-cleanup
# Or: Run all Erasers at once
run_inputx.bat --execute-all-erasers
4.2 Calling up Input X Runner REST
This section explains the options and the process for calling the Input X Runner via the REST
interface.
4.2.1 Authentification (query parameters)
Authentification is carried out via query parameters and applies uniformly to both endpoints.
The following parameters must be passed for Authentification:
• user = user name to identify the requesting client
• password = Encrypted password (encrypted using pwcrypt) or alternatively:
• passwordplain = Unencrypted password in plain text. This parameter should only be used in
exceptional cases, as it is not recommended for security reasons.
Example:
?user=<username>&passwordplain=<password>
M/OMS Input X 6.26 18

Operation of Input X
or (recommended):
?user=<username>&password=<encrypted_password>
4.2.2 Path-based job start
This endpoint enables a job to be started based on path information that refers to a file system
accessible from the server. The transfer parameters and the behavior correspond functionally to
the call of the Input X Runner CLI.
Endpoint:
POST http://<hostname>:<port>/inputx/api/runner/job
4.2.2.1 Functionality
The job is initialized and executed based on the transferred file system paths, provided that
the specified paths are readable and accessible to the server. Processing is asynchronous. This
means that several jobs can be started in parallel. Processing takes place in the background
without the calling client being blocked.
The maximum number of simultaneously processed jobs can be configured using the property
inputx.async-job.pool-size (in the application.properties). This setting can be used to control
how many jobs the Input X Runner REST service can process in parallel.
• Excessive parallelization can lead to increased system load.
• The configuration should be adapted to the available system resources.
JSON fields (according to the CLI flags)
Option Description Required
document Path to the document Yes (or
directory)
metadata Path to metadata file No
config Process configuration name Yes
directory Path to the directory containing Yes (or document)
multiple documents
metadata-file-extension File extension for metadata file, No
beginning with ".".
4.2.2.2 Possible combinations
Parameter Description
document + config Single document without metadata
document + config + metadata Single document with metadata
directory + config Directory without metadata matching
M/OMS Input X 6.26 19

Operation of Input X
Parameter Description
directory + config + metadata-file- Directory with metadata matching
extension
4.2.2.3 Call examples (here using curl in Windows cmd)
Below you will find examples of API calls using curl in the Windows command line (cmd) to
illustrate the request structure and parameter transfer:
Document without metadata:
curl -X POST "http://<hostname>:<port>/inputx/api/runner/job?user=...&passwordplain=..."
-H "Content-Type: application/json"
-d "{\"document\":\"C:/data/diagrams.afp\",\"config\":\"StandardConfig\"}"
Document with metadata:
curl -X POST "http://<hostname>:<port>/inputx/api/runner/job?user=...&passwordplain=..."
-H "Content-Type: application/json"
-d "{\"document\":\"C:/data/diagrams.afp\",\"metadata\":\"C:/data/diagrams.xml\",\"config
\":\"StandardConfig\"}"
Directory:
curl -X POST "http://<hostname>:<port>/inputx/api/runner/job?user=...&passwordplain=..."
-H "Content-Type: application/json"
-d "{\"directory\":\"C:/data/examples/\",\"config\":\"BatchConfig\"}"
Directory + metadata-file-extension:
curl -X POST "http://<hostname>:<port>/inputx/api/runner/job?user=...&passwordplain=..."
-H "Content-Type: application/json"
-d "{\"directory\":\"C:/data/examples/\",\"metadata-file-extension\":\".xml\",\"config\":
\"BatchConfig\"}"
4.2.2.4 Responses
• 202 Accepted: Response contains job Id and further information.
Example: {"jobId": "ae24e926-5c9f-4b90-b6b3-739fd94d2ca0", "message": "Job accepted
and running in the background. Use jobId to track or correlate with task data.", "status":
"accepted"}
• 400 Bad Request: Incorrect call, for example due to missing config parameter. Example
response for missing config parameter: {"error": "configurationName is required and must not
be blank"}
• There is no explicit response for an internal server error, as the job is processed
asynchronously and the response is already returned before the job is processed!
Information about the status of the respective job can be viewed using the JobId in
the web interface.
4.2.3 Upload-based job start (multipart)
Endpoint:
POST http://<hostname>:<port>/inputx/api/runner/job/upload
M/OMS Input X 6.26 20

Operation of Input X
4.2.3.1 Functionality
A single document (optionally including metadata) is uploaded to the Input X Runner server. The
upload job is processed synchronously, ensuring that the file can only be accessed by the calling
system.
The upload job is deliberately designed for processing individual documents and is
particularly suitable for smaller files. For larger documents, the upload and subsequent
processing within Input X can lead to performance losses. It is therefore recommended
to consider alternative processing methods for larger documents.
Multipart parts (according to the CLI flags)
Option Description Required
document document Yes
metadata Metadata file No
config Process configuration name Yes
4.2.3.2 Possible combinations
Option Description
document + config Single document without metadata
document + config + metadata Single document with metadata
4.2.3.3 Call examples (here using curl in Windows cmd)
Upload without metadata:
curl -X POST "http://<hostname>:<port>/inputx/api/runner/job/upload?
user=...&passwordplain=..."
-F "document=@diagrams.afp"
-F "config=StandardConfig"
Upload with metadata:
curl -X POST ""http://<hostname>:<port>/inputx/api/runner/job/upload?
user=...&passwordplain=..."
-F "document=@diagrams.afp"
-F "metadata=@diagrams.xml"
-F "config=StandardConfig"
4.2.3.4 Responses
• 202 Accepted: Return contains jobId.
Example: {"jobId": "6cdd9bab-bd4f-4510-8131-dd09465936e3"}
• 400 Bad request: Incorrect call, for example due to missing config parameter. Example
response for missing config parameter: {"error": "Upload job request is required (multipart:
document + config)"}
M/OMS Input X 6.26 21

Operation of Input X
• 500 Server error: internal server error that occurs during the Input Xprocess. Example: {"error":
"Job processing failed (jobId=ceaa7687-8ac5-42ac-a7c8-a392205c491d)"}
Log output from the server contains information about the error scenario.
M/OMS Input X 6.26 22

5. Web interface
5.1 Introduction
The Input X web application fulfills two central functions:
1. Creation and management of process configurations
Process configurations define which operations and processing steps are carried out on
documents before they are transmitted to M/OMS via Input X. An example could include
the assignment of metadata of an AFP file to corresponding M/OMS parameters or the
formal adaptation of an AFP file. These configurations are flexible and enable precise
control of document processing.
2. Monitoring and management of tasks
A task represents the entire process of document processing and transmission through
Input X. The web application provides a comprehensive overview of all relevant tasks,
including information on their status, duration and progress. This enables efficient
monitoring and tracking of the processing procedures in real time.
5.2 Calling up the web interface
Call the URL http://<hostname>:<port>/inputx.
5.3 Monitor tasks
A task represents the complete sequence of document processing and transmission that is
started based on a process configuration in the runtime system.
1. Open the Input X web interface.
2. Open the Tasks tab.
All existing tasks are displayed.
M/OMS Input X 6.26 23

Web interface
5.4 Create process configurations
Process configurations define which operations and processing steps are applied to documents
before they are transmitted to M/OMS via Input X.
1. Open the Input X web interface.
2. Open the Process Configurations tab.
3. Enter your script.
5.5 Script templates
Script templates enable the standardized definition of process sequences without having to
develop each new use case.
A script template therefore forms the basis for recurring or complex processing scenarios.
Different variants or use cases can already be modeled in the preparation phase, which can be
flexibly activated and used at a later date. This allows future process requirements to be taken
into account in advance and implemented efficiently.
You can create and edit script templates in the Input X web interface.
M/OMS Input X 6.26 24

Web interface
5.6 Configure Eraser
Eraser configurations are used to remove specific content without having to delete everything
straight away. They can be configured so that they carry out the housekeeping of task data
efficiently and automatically.
It is possible to create Eraser configurations via the New button:
M/OMS Input X 6.26 25

Web interface
The previously created Eraser configurations can be displayed and executed via the Settings icon
in the navigation bar.
M/OMS Input X 6.26 26