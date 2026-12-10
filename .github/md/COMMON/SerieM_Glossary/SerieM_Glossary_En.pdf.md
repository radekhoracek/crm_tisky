Serie M/ 6.26
Serie M/ Glossary
This manual was released at 13.04.2026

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
1. Glossary ................................................................................................................................. 1
1.1. Terms in the context of the Serie M/ ........................................................................... 1
1.2. Terms in the context of M/TEXT TONIC ..................................................................... 17
Serie M/ Glossary 6.26 iii

Glossary
1. Glossary
1.1 Terms in the context of the Serie M/
Term Context Short Definition Explanation
$Variable M/TEXT Variable for accessing This notation is used to access the data source in M/TEXT templates and models at runtime.
data at runtime
In the document template, the notation $customer.name is used to procure the
customer's name from the data source and insert it into the document.
Data is provided in standardized form through the use of Data modells and Mapping, so that
data access in M/TEXT via templates or models uses the same procedure, although the source
may change.
Activation package M/TEXT Resource package for An activation package contains new or altered resources for a project.
transfer to the server
M/Workbench It can only be activated by users with the correct authorization. The package can be released
immediately or with an inbuilt delay on a previously selected server.
The actual distribution and activation is then carried out by the activation server.
AFP: NOP and TLE M/TEXT Tags in the AFP data NOP = No Operation record
stream
M/Workbench TLE = Tag Logical Element
M/OMS Notations in the form of tags within an AFP print data stream that are not displayed or printed.
Often used to save information on the document itself (metadata, archive keys, index keys
and so on). The tags can be read easily and can be used to control subsequent processes, for
example by referencing a required resource file.
Application M/OMS DO DO Processing A specific, named configuration under which a M/OMS DO run is executed. The application
configuration element specifies the Job definition, document selection, sorting, grouping and, if necessary, the date of
dispatch.
Application server Infrastructure Runtime environment An application server provides a runtime environment for the server-side of a client-server
for the server-side application as realized within the Serie M/ System.
of a client-server It provides specific services such as transactions, directory services, authentication and more. In
application a cluster, it can use load-balancing to provide both system stability and scalability.
Serie M/ Glossary 6.26 1

Glossary
Term Context Short Definition Explanation
Attachment (M/OMS) M/OMS Document You can use the supplement extension to electronically add an attachment to the document.
attachment See also Enclosure.
Attachment M/OMS DO Document Part of the document defined via M/TEXT or M/OMS that can be recognized as an attachment
(M/OMS DO) attachment by M/OMS DO. It is included in the calculations, just like a physical enclosure. See also
Enclosure.
Attachment (M/TEXT) M/TEXT Document In the M/TEXT Editor it is possible to add one or more attachments to the end of a document.
attachment Before the attachments are added they should be saved in a graphic format or as a PDF file.
Whether or not this option is available in the Editor is configured during definition of the
Document template.
Barcode M/TEXT Optoelectronic An optoelectronic readable font that can be scanned via a camera or scanner and processed
readable 1D code electronically (see also Markings).
M/OMS
Creating and editing Text creation Batch operation A batch scenario is the automatic creation or processing of many (generally similar)
documents in a batch application scenario documents. The term refers to processing both larger and smaller numbers of documents,
M/TEXT and the technical processing method may vary. This is because a simpler processing method
is usually more desirable for smaller numbers of documents, whereas there is generally more
value placed on performance for larger numbers.
Enclosure M/OMS Enclosure from the Usually an enclosure added by an enveloping machine, that is, an enclosure that physically
enveloping machine exists. See also Attachment (M/TEXT), Attachment (M/OMS), Attachment (M/OMS DO).
M/OMS DO
Distribution Center M/OMS DO DPAG (German Distribution center for DPAG (German Post corporation) letters. The distribution center's main
(BZ) Post corporation) task is to sort and distribute mail to target areas, that is Leitzone (leading zones, LZ - defined
distribution point by the first number in a German postal code), Leitregionen (leading regions, LR - defined by the
first two numbers in a German postal code), and postal codes.
BZA (distribution M/OMS DO DPAG distribution The initial Briefzentrum (distribution center), that receives the mail. The postal code is then
center outflow) center outflow used to send the mail to the target distribution center.
BZE (distribution M/OMS DO DPAG distribution The target Briefzentrum (distribution center), from which the mail will be delivered.
center inflow) center inflow
Cockpit M/OMS web interface M/OMS administration interface
Collectfile M/OMS File in its final print See Collect print file.
format
Collectfile parameter M/OMS Persistent value for Application parameter that can be set for a collectfile.
the collect print file
Collect print file M/OMS File in its final print A file in its final print format (e.g. AFP) that contains the print data streams for many individual
format documents. Depending on the file format, collect print files offer the option to file recurring
Serie M/ Glossary 6.26 2

Glossary
Term Context Short Definition Explanation
objects (embedded images etc.) that appear in several documents in a memory-saving manner.
This is done by saving the object data only once in the print stream, and referencing it as many
times as necessary.
A collect print file is produced by a stack and contains all documents within the stack. The file
is in its final print format (e.g. AFP) and contains the print data streams for many individual
documents. Depending on the file format, collect print files offer the option to file recurring
objects (embedded images etc.) that appear in several documents in a memory-saving manner.
This is done by saving the object data only once in the print stream, and referencing it as many
times as necessary.
Consolidator M/OMS DO Venture that offers The consolidator prepares mail by processing and consolidating different letters and deliveries
services for preparing in advance for DPAG, so that they are ready to be sent and delivered. The goal is to use the
mail advanced preparation to secure shipping discounts.
Specifically, the consolidator collects the outgoing mail, franks it if necessary, sorts it according
to the type of mail and the postal code, stores it in postal crates in accordance with DPAG
guidelines, and delivers it to Deutschen Post AG distribution centers.
Control job M/OMS File with information A file that contains metadata on a document, information on the document's split targets, and
on split targets the actions to be taken with the document, such as adding sheets, pages, marking and so on.
used to process a
document
Data binding M/TEXT Consolidation of Based on data binding, the data is made available at runtime, and the document is generated
all source files and according to the rules defined in the document template.
M/Workbench information used to
generate a document Data binding consolidates all information regarding which (dynamic) template is used for each
document type and how the document type is provided with data through mapping. It thus
serves as the basic framework for generating a document.
Data mapping M/TEXT Rules for data The term data mapping refers to classification rules for the exchange or transformation of data
processing between between different source and target systems.
M/Workbench source and output.
In the context of M/TEXT, data mapping defines all the resources required for creating a
document:
• Models = Text and Logic
• (Dynamic) Document template = Template containing the model
• Data binding = Assigning a data source to a document template
• Data model = Assigning source data to data model nodes
Serie M/ Glossary 6.26 3

Glossary
Term Context Short Definition Explanation
• Data source = XML
• Mapping = Assigning a data source to a data model
Datamatrix Code M/TEXT Optoelectronic An optoelectronic readable font that can be scanned via a camera or scanner and processed
readable 2D code electronically. In this case, a 2D code is used (see also Markings).
M/OMS
Data model M/TEXT User defined model Data models offer a user-defined abstract view of the source data. They include a defined
of the source data, as group of data that can be structured in a hierarchy and processed. Individual data fields such
M/Workbench required for output. as 'Title', 'Given Name', or 'Date' are known as data model nodes. These nodes are assigned
element nodes from an XML file or from WebServices.
Data models can contain both static and virtual (calculated) values (see Virtual data model
node).
All nodes are available for creating dialogs.
Data models are writable; that is, the data instance saved to the document can be expanded/
overwritten using entries in the model dialog (in place of local variables).
Data provider M/TEXT Element for targeted A data provider is used to call up data from a data source. The name of the data provider is that
calling of data from a of the node defined in the data model, the character $ is used as a prefix.
M/Workbench data source
Data source M/TEXT Data vendor, for Business applications or Webservices can both be used as data sources. Generally, they transfer
example a business the customer data to the M/TEXT Java API as an XML data stream.
M/Workbench application
To develop Datamodels in M/Workbench, you will only require an XSD file. The structure for the
XML file transferred at runtime can be read from this file. However, it makes more sense to use
XML files containing data for testing purposes. The XML data stream for DataMapping includes
the actual data, the type of document (DataBinding), and, if desired, parameters for targeted
Mapping.
Destination M/TEXT Document output A destination (= target) is a name that must be provided to documents ready for printing.
format and target The settings for a particular output format are defined under this name in the M/TEXT
M/Workbench configuration. The destination defines both an output format and an output target (e.g. printer,
OMS, preview). The destination export-application/pdf, for example, which is configured in
M/OMS
M/TEXT, determines that an output file will be created in PDF format.
Document M/TEXT Logical contents of a The term document refers to a document's logical contents, that means the text, the images,
document attachments and metadata. Depending on the context, the term is used for a test-document
M/OMS (M/Workbench), an M/TEXT document (or document instance), the outermost element of the
M/OMS DO
Serie M/ Glossary 6.26 4

Glossary
Term Context Short Definition Explanation
M/Workbench DOM (TONIC), a formatted document in the form of an MFD file, an input document, split target
or a print file.
Document collection M/OMS Documents output in The number of documents generally added to a collect print file. Depending on the context,
a collect print file may also be referred to as simply a Collection. (See Collect print file.)
Document parameter M/OMS Valid parameter A valid set of values for a split target for parameters configured in M/OMS. Depending on
value-set for a split context, may also be referred to as a MOMS parameter or simply a Parameter.
target
Document template M/TEXT A template created Templates provide the basic structure for Document creation by providing, for example,
in M/Workbench for paragraph and regular style sheets, layout definitions, plain text etc. In addition, the templates
M/Workbench initial generation of a contain definitions for the data models to be used during document creation, that is the
document mapping and data sources. This means that the models and data required for a particular
document are opened and made available by the document template. The templates
themselves are not altered when opened, and create a result that can be expanded either
by the system or manually (e.g. address information or special arrangements). Document
templates use the file extension .mtxt.
Templates are usually provided to the user via the M/TEXT Editor's template search tree. The
search tree is created either statically by the data bindings assigned during the definition, or
dynamically via selection of metadata values (Dynamic template).
DPAG M/OMS DO Deutsche Post Postal service: Deutsche Post AG
AG (German Post
Corporation)
Dark document Text creation Creating an individual A "dark" scenario is a use case in which a document is created by a leading (business)
creation/processing document in the application during a user's work sequence and then transferred by the program (in the
M/TEXT background of a work background) to the next document processing step. This is done without the user ever seeing
sequence the document in question.
Dynamic template M/TEXT Document template In contrast to a static Document template, the dynamic template generates documents with
that compiles the flexible length and composition based on the underlying data. The template uses function calls
M/Workbench document based on (loops, conditions, etc.) to check the data contained in the data source at runtime and reacts
the data source accordingly.
A dynamic template places the exact number of invoice item models that it finds in
the data source into the document.
Eclipse Eclipse Standard Eclipse, the Java Open Source product from the Eclipse community, is a programming tool, a
development flexible platform for software development.
environment in many
Serie M/ Glossary 6.26 5

Glossary
Term Context Short Definition Explanation
sectors, and an RCP The central elements are the editors (for viewing and processing resources) and the views
framework (expanded information on projects and resources).
®
The M/Workbench development and administration tool from kwsoft uses Eclipse RCP as a
platform for developing resources for the M/ applications. It makes use of both standard views
and M/ specific views which are integrated into M/Workbench as plugins.
Editor Eclipse Editing area for Editors are Eclipse windows in which documents are displayed for editing.
resources
The appropriate editor will be opened depending on the type of document to be edited.
Envelope M/OMS Paper casing for a Casing made of paper and enclosure(s).
letter
M/OMS DO For M/OMS and M/OMS DO, an envelope is a group of one or more documents defined by basic
sorting and grouping. (e.g. name or insurance policy number)
Event M/OMS Control event used to A workflow event (e.g. attainment of a particular status), that is used to trigger application
define the workflow specific functions.
Extension M/OMS Function for targeted Extensions are modules that are available for use configuring splitters and stacks. The
configuration of extensions configured within a stack determine the stack's functionality.
splitters and stacks.
Basic extensions for generating cover sheets, markings, groups and so on are included with
the product, and a license for additional extensions can be purchased if necessary. It is also
possible to implement company-specific extensions in order to add specific functions.
Extension pack M/OMS Grouping of Extension packs combine stack extensions into a functional group outside of the stack
extensions definition.
Font M/TEXT The font displayed on The font is the typeface with which a text within a defined character set is printed or displayed
the screen or used for on the screen. There are two types of fonts, pixel-based Bitmap fonts and vector-based Outline
M/OMS printing. fonts such as Truetype (*.TTF) or PostScript.
M/Workbench Fonts and their font metrics are considered document creation resources and are administered
using M/Workbench. In M/Workbench, the range of available fonts is announced to the system
and it is decided whether or not the fonts should be embedded or referenced. If performance
is important (for example in bulk processing situations) it is best to reference the fonts (in the
printer, for example) in order to minimize the file size. If, however, reliable replication for long-
term archiving is the most important aspect (for example when printing ISO standard PDF/As),
the fonts should be embedded.
Fragment (Fragment M/TEXT Context specific Fragment projects make it possible to provide different resources depending on the context.
Project) resource selection For this to work, all fragment dependent project resources (models, graphics, etc.) are stored in
M/Workbench within a project special fragment projects within the base project.
Serie M/ Glossary 6.26 6

Glossary
Term Context Short Definition Explanation
Resource selection takes place using the command .FRAGMENT.
Framework Eclipse Framework for a A framework is a development framework for object oriented or component based software
development development.
M/Workbench
®
kwsoft products use this term in several contexts:
• Eclipse provides the framework for resource development in M/Workbench.
• There is also the 'model framework', which refers to the directory structure (structure,
hierarchy, dependencies, inheritance) for projects, models, variables, metadata and so on.
Freeing M/OMS Electronic Freeing is the electronic prepayment of postal goods. Machine readable labels are added to the
prepayment for mail address field of the letter and the shipping fees are paid to the postal service electronically.
M/OMS DO
Input document M/OMS Document sent to A document, including Control job, sent to M/OMS from another application, for example from
M/OMS for further M/TEXT.
processing
Insertion points M/TEXT Positions defined Positions that can be defined within a document template into which document text and/or
within the document defined models can be added. The rest of the document is write protected.
M/Workbench for text input
Interactive document Text creation Interactive application An interactive scenario is a use case in which the M/TEXT Editor is displayed to an (official)
creation/processing scenario document processor at a certain point in their workflow so that they can edit a text. They are
M/TEXT thus working interactively with the M/TEXT Editor.
Intermediate format M/TEXT Apache FOP format, MFD is an intermediate format used internally by M/TEXT, and is based on the intermediate
used as a basis for format defined in Apache FOP (Formatting Objects Processor).
the MFD format
Interpreted document M/OMS Document state after A document created by interpreting the document originally sent to M/OMS with help from the
the control job has processing instructions cached in the stack control job.
been implemented
Jadice Viewer M/TEXT Platform independent This document viewer from the company levigo supports the professional archive format. The
document viewer platform independent viewer, implemented in Java, creates the core of the Jadice document
from levigo; can be platform. It can be integrated into appropriate applications or used as a full-fledged viewer for
integrated processing documents, including documents compiled virtually. It offers a variety of annotation
options while maintaining the legally proscribed retention of the original document. The viewer
is capable of displaying all common document formats.
®
As part of an OEM partnership, kwsoft has embedded the Jadice Viewer into the M/TEXT
Attachment Composer. You can thus use drag&drop to paste documents or parts of documents
Serie M/ Glossary 6.26 7

Glossary
Term Context Short Definition Explanation
into M/TEXT documents. These documents can come from a variety of sources, including
archives, the desktop, Office programs and so on. The compound documents created this way
can be displayed in the Editor and processed as normal in the M/OMS Output Management
System.
®
Java EE System architecture Java Enterprise kwsoft products are implemented as Java EE applications and use 100% Java Code. Java EE
Edition, software stands for Java Enterprise Edition and is software architecture for transaction-based execution
architecture for of Java based applications. Shared, multi-layered applications can be developed based on this
transaction-based specification. The components run on a Java EE Application Server that contains certain basic
execution of Java functions (JBoss Application Server).
based applications.
Job M/OMS DO M/OMS DO Run Call from M/OMS DO and the resulting output, e.g. transferring an individual Job-ID to M/OMS.
Job definition M/OMS DO A job definition compiles four Partners together in a configuration. It also provides information
on whether or not container and palette production is to be included in the configuration.
Leitbereich (leading M/OMS DO Distribution within a A number range within the postal code in which the entire range can be found within a LR. That
area, LB) LR (leading region), a is, the first two numbers of the postal codes are the same for the entire area.
range of postal codes
e.g. 79001-79299 for Each community is assigned - depending on the number or residents - one or more numbers
Freiburg im Breisgau after the first two regional numbers. Very low numbers are assigned to PO boxes and the next
lowest are reserved for companies who receive large amounts of mail. The highest numbers
within the LB are assigned to individual delivery areas and are the numbers found in the large
majority of addresses within the community.
LBs play an important role when mailing letters. Clients can target entire regions to be covered
with advertisements and offers using the LB areas.
Example: 79001-79299 is the LB for Freiburg im Breisgau
Leitregion (leading M/OMS DO Distribution within Summary of a postal code area supplied by a distribution center. In most cases this is the first
region, LR) a LZ (leading zone), two numbers of the postal code.
1st and 2nd positions
within the postal There can be up to ten LRs in a LZ.
code.
Example: The postal code 79110 in Freiburg im Breisgau is part of LR 79 and is handled by
distribution center (BZ) 79.
license.xml M/Workbench License file for It is only possible to start M/Workbench with a valid license file.
M/TEXT version
Live update M/Workbench Automatic update of Within M/Workbench, the model code and corresponding sample document are edited
test documents together during a Live Update, so that the changes made to the model code appear
immediately (live) in the sample document.
Serie M/ Glossary 6.26 8

Glossary
Term Context Short Definition Explanation
Mailing M/OMS DO Mail from DPAG / PIN. Consists of sheets, enclosures and an envelope.
Mapping M/TEXT Rules for assigning Mappings are a key part of the document's flexible data supply. They contain the rules for
data to a data model assigning elements/attributes from a Data source to the data model's nodes. In this way,
M/Workbench business applications and document creation remain completely disconnected from one
another from a functional standpoint. Mapping can then be used to flexibly combine the two
with one another in a standardized manner. See also Submapping.
Markings M/TEXT Label output Markings, or labels, can be printed in M/TEXT and M/OMS.
documents
M/OMS A label can be printed in a variety of different formats: as a barcode, data matrix, OMR or as
text.
These formats are predominately used in the text processing/output management domains, in
particular for regulating mail processing. Or they are added to outgoing documents in order to
automatically process returns.
Metadata M/TEXT Descriptive or Metadata or metainformation is data that contains descriptive or sequencing information on
sequencing other data.
M/Workbench information on other
data The term 'Metadata' is used differently for a variety of Serie M/ products.
In M/TEXT, metadata is assigned to individual projects or files. It can affect the entire project or
individual objects only. There are predefined standard metadata, but user defined metadata
based on specific company requirements are also available.
At their simplest, metadata serve dynamic and in certain contexts targeted resource selection
and authorization in the entire data mapping area.
In M/OMS M/OMS parameters are used to transport metadata.
MFD M/TEXT An internal page MFD (M/TEXT Finalisable Document) is the name of the internal page description format used
description format by M/TEXT and M/OMS. It contains the complete formatted document that, for example, is
M/OMS used by M/TEXT and created by the Intermediate Format Renderer for display in Preview. The format is based on
M/OMS the Intermediate format defined in Apache FOP (Formatting Objects Processor). Subsequent
rendering processes (e.g. in M/OMS) are based on the MFD or intermediate format, and use it
to create the desired output or end format (e.g. AFP or PDF).
Model M/TEXT (Logical) text editing A generic reusable component in M/TEXT templates that can consist of text, graphics, dialog
unit boxes for user input, external program calls, and/or program logic. Without logic, they are just
M/Workbench Plain text models
M/TEXT models are prefixed by # and use the file extension .mtxm. M/TEXT TONIC models have
the extension .model.
Serie M/ Glossary 6.26 9

Glossary
| Term | Context | Short Definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
Model Dialog M/TEXT Interface for manual A model dialog is the graphic user interface defined in the M/TEXT Model for manually
|     |     | compilation of data | compiling data. |
| --- | --- | ------------------- | --------------- |
M/Workbench During model processing, a dialog is displayed if the model logic requires the user to make
corrections or expansions or be sent to additional model dialogs.
M/OMS parameter M/OMS Persistent document A parameter configured in M/OMS. May be called a parameter, document parameter or
metadata document attribute depending on the context. Every Split target can be assigned its own set
M/OMS DO of M/OMS parameters. Identical parameters can be assigned differing values if they are in
different split targets for the same document. Indexed parameters are saved in the database,
non-indexed parameters are available in MCJ only. Every M/OMS parameter is defined using a
data type (character, integer, etc.).
It is possible to define any number of extra parameters in addition to the predefined
parameters.
M/TEXT Project M/TEXT Logical grouping A M/TEXT project is a container with resources, for example models, graphics, model search
|     |             | element for text | trees, documents, procedures, templates etc. |
| --- | ----------- | ---------------- | -------------------------------------------- |
|     | M/Workbench | resources        |                                              |
OMR Marking M/TEXT Optoelectronic Optical Mark Recognition (OMR) is a technique for computer supported recognition of labels on
|     |     | readable 1D code | paper. (See also Markings) |
| --- | --- | ---------------- | -------------------------- |
M/OMS
Page M/OMS One side of a sheet Front or back side of a paper sheet. See also Sheet.
M/OMS DO
Page description M/TEXT File format for A Page description language (or Page description format ) describes the exact structure of a
language/Page formatted pages formatted Page as it should appear in an output program or device (e.g. pdf file or printer) after
| description format | M/OMS |     | being processed. |
| ------------------ | ----- | --- | ---------------- |
M/OMS DO
Parallel stack M/OMS Stack process A process that only processes some of the split targets in a stack; other parallel stacks process
|     |     | for processing a | other split targets simultaneously. |
| --- | --- | ---------------- | ----------------------------------- |
partial number of
documents within a
stack
Parallel stack collect M/OMS Collect print file for a A print file that contains all print data streams created in a parallel stack. A parallel collect print
print file parallel stack file does not have to be a valid collect print file. A valid collect print file in output format is only
created after a final compilation process.
Serie M/ Glossary 6.26 10

Glossary
Term Context Short Definition Explanation
Parallel stack starter M/OMS Coordination stack The part of the stack process that distributes the documents to be processed into parallel
for parallelization of stacks and then starts the parallel stacks.
stack processes
Partner (DPAG) M/OMS DO Deutschen Post AG Deutschen Post customers are known as partners.
business partner
Partners take on one or more of the following roles:
• Sender
• Consignor
• Optimizer
• Payor
PCL / PJL M/TEXT Printer command PCL (Printer Control Language) was developed by Hewlett Packard and is a printer command
languages from language based on Escape sequences.
M/OMS Hewlett Packard
PJL (Printer Job Language), initially used by HP as a PCL expansion for exchanging status
M/Workbench messages between printer and computer, is now mostly supported by PostScript printers.
Just like the NOPs and TLEs in the AFP data stream, (see AFP) PCL/PJL supports COMMENT
escape sequences. These sequences mark a line as a comment that is not included in the
output.
PDF/A and PDF/UA M/TEXT PDF format standards PDF/A (Portable Document Format / Archive) is the ISO standard for use of the PDF format
for long term archiving. PDF/A specifications are first and foremost targeted at reliable
M/OMS reproduction of the document, and thus all the resources belonging to the document, such
as fonts, color profile, etc. are embedded. In addition, the format supports encryption, blocks
M/Workbench
certain PDF functions and can be read by screen readers.
PDF/UA (Portable Document Format / Universal Accessibility) is the standard for accessible
documents, that is documents suitable for people with visual impairment and mobility issues.
The format includes options such as the ability to change the font, color, background, keyboard
operation, the correct reading sequence for use of screen readers, voice recognition and so on.
PDF/VT M/TEXT PDF format standards PDF/VT is an international standard published in August 2010 as ISO 16612-2. It defines the
use of PDF as an exchange format optimized for variable document printing (VDP) and for
M/OMS transactional printing. Generally, PDF/VT is based on PDF/X-4 and PDF/X-5, and supports
features from PDF 1.6, including transparency, layers and, using ICC output intents, ICC based
M/Workbench
color management. PDF/VT also makes it possible to declare nested groups of graphic objects
in order to support efficient processing of recurring content (text, graphic or image).
Serie M/ Glossary 6.26 11

Glossary
| Term | Context | Short Definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
Starting with Version 6.6, M/TEXT supports conformity level PDF/VT-1.
PDF (ZUGFeRD) M/TEXT PDF Format for In 2014, the Zentrale User Guide des Forums elektronische Rechnung Deutschland (the central
Electronic Invoices user guide for electronic invoices in Germany), or ZUGFeRD, was introduced. The goal was to
M/OMS establish a format for invoicing information that could be read both electronically, by machines,
and normally, by people. The Serie M/ PDF renderer now supports PDF/A-3 with a variety of
|     | M/Workbench |     | configuration options and as many attachments as necessary. |
| --- | ----------- | --- | ----------------------------------------------------------- |
The ZUGFeRD-XML is created externally using the business application. A PDF document that
conforms with ZUGFeRD standards is generated via the API, .PGM Java and virtual data model
nodes (Javascript).
(Persistent) Resource M/TEXT (Persistent) cache A cache is a (usually local) temporary storage method that increases access speed; resources
Cache in the form of a and documents requested by the server are saved in the persistent cache and do not need to
database on the client be transferred from the server the next time they are opened. The object is updated from the
server only if changes have been made to it in the interim.
The M/TEXT Cache on the Client is persistent (lat. Persistere = to remain, abide), that means it is
saved permanently and will remain in place even if it is not receiving power. It is organized as a
database and contains resources (models, graphics, etc.) to allow quick access to the document.
The system uses the Java-based relational database Apache Derby. In the offline version of
M/TEXT, Derby is used in place of the server database.
Perspective Eclipse M/Workbench Individual selection and arrangement of views, editors, as well as menu and symbol bars.
interface that can be
|     | M/Workbench | configured     |                             |
| --- | ----------- | -------------- | --------------------------- |
| PIN | M/OMS DO    | Postal service | Postal service: PIN MAIL AG |
Plain text model M/TEXT Plain text model Plain text models are models that only contain formatted text, that is, they do not contain any
logic. They are created in the M/TEXT Editor in WYSIWYG mode and typographically designed.
M/Workbench
The term is used frequently in a variety of text and document systems. This function is known
as 'Autotext' in OpenOffice and MS Word.
| Premiumadress     | M/OMS DO | Digital address      | A DPAG service:                      |
| ----------------- | -------- | -------------------- | ------------------------------------ |
| (premium address) |          | maintenance, address |                                      |
|                   |          | validity check       | • Address validity check on location |
• Digital address maintenance via comparison with current databases
• Flexible choice of seven product options
Serie M/ Glossary 6.26 12

Glossary
| Term | Context | Short Definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
Preview M/TEXT Preview of M/TEXT: Preview of a document as it will be generated. M/OMS: Using the M/OMS-GUI, you
documents, jobs, files, can display input documents, control jobs, target control jobs, stack control jobs, interpreted
|     | M/OMS | and so on. | documents and print documents. |
| --- | ----- | ---------- | ------------------------------ |
M/Workbench
Printfile M/TEXT File in its final print A file created from an Interpreted document in its final output form (e.g. PDF, Postscript or PCL).
|     |     | format | This may refer to a single document or a Collect print file. |
| --- | --- | ------ | ------------------------------------------------------------ |
M/OMS
| Printjob | M/OMS  | Printing process | Printing a collect print file. |
| -------- | ------ | ---------------- | ------------------------------ |
| Project  | M/TEXT |                  | See M/TEXT Project.            |
M/Workbench
| Project Explorer | M/Workbench | Display of projects | The project explorer displays |
| ---------------- | ----------- | ------------------- | ----------------------------- |
and resources in the
|     | Eclipse |     | • Projects |
| --- | ------- | --- | ---------- |
workspace
• Folder for the resources
• Resources
Project Reference M/TEXT Project dependencies Project references declare interdependent projects and allow resources from an
interdependent project access to resources from another project.
M/Workbench
Renderer M/TEXT Process for A renderer is a server module that transforms the internal MFD format into the desired
transforming the file output format. There are a variety of renderers integrated into the Serie M/ System, e.g. for
M/OMS
into its output format the formats AFP, PDF, PDF/A, PCL, Postscript, TEXT, TIFF, JPEG, PNG and HTML. Renderers are
defined and configured in a configuration file within M/Workbench.
M/Workbench
Rendering can also refer to screen output. For example, every web browser makes use of HTML
rendering, that is, it implements HTML as a display on the screen. In graphic design, rendering
refers to the implementation of sketches and rough drafts as realistic models/images.
Reprint Stack M/OMS Reprint stack Special stack that repeats certain processing steps for certain split targets that have already
been processed within a stack; usually by reprinting.
Runtime parameter M/OMS Non-persistent A parameter available for document creation at runtime that is not saved persistently. Runtime
|     |     | variable when | parameters allow for data exchange between extensions. |
| --- | --- | ------------- | ------------------------------------------------------ |
processing in M/OMS
Runtime parameters are not connected to a specific document, and are only available during
the stack run. They can be transferred when the stack is opened, set by the stack or set and
formatted explicitly by the parameter setter extension.
Serie M/ Glossary 6.26 13

Glossary
Term Context Short Definition Explanation
Scaling Software architecture Flexible adjustment Scaling refers to the behavior of programs in regards to resource requirements as input
capabilities for amounts grow, or the ability to adjust software to changing requirements.
Infrastructure processing volume
For the Serie M/, the most interesting aspect is known as horizontal scaling, that is distribution
of functions to additional servers (blade server concept). This distribution of requests is part of
the middleware service package. This behavior is supported by the stateless architecture in the
M/TEXT product component.
Excellent scalability is essential for the program to handle both temporary peaks in demand
and fundamental increases in processing volume by simply adding additional server processes.
The application itself does not need to be changed in any way.
Sheet Text editing Sheet of paper Piece of paper, usually DIN A4. A sheet has two Pages.
Output management
Split target, target, M/OMS Assigns output pages Assigns output pages to the target medium. These assignment metadata are archived in a
split document to the target medium control job file and the accompanying data record by M/OMS parameters. The control jobs
belonging to all split documents from a single input document refer to the input document's
document binary data (MFD).
Splitter M/OMS Splits documents for The splitter uses the information from the control job to create one or more target control jobs
split targets and registers these split targets in the database. M/OMS commands (.OCL MSPLIT etc.) are used
within the document to control which document pages will be used to create a split target, as
well as the target medium it is to be classified as (print, archive, etc.). A new data record with an
individual Split_Id and accompanying M/OMS parameters (specific if desired) is created in the
M/OMS table MOMS_SPLIT_DOC for every new split target.
Spooler / Spooling M/OMS System for Spoolers are memory, for example within operating systems, in which printing tasks are
System organization and collected and administered before being processed. This is done based on important points
administration of such as security, cost saving measures, organization or print management. On a larger scale,
printing tasks spoolers are referred to as Managed Print Services (MPS), which are downstream from the
output management.
Stack M/OMS Process for A process that, based on its selection criteria, processes one or more split targets and generally
processing split implements a specific output channel for creating print files, saving documents in the archive
targets to an output or sending e-mails. The procedure for processing stack documents is defined using the
file combination of stack extensions within the stack configuration. Each extension takes on a
specific task, for example creating a cover sheet, affixing markings or printing a document.
Stacks can work parallel or in series, and may be opened either as online stacks, that is
recurring, or batch stacks, which are processed only once. Stacks are started using the M/OMS
WebGUI, the command line tool 'momscmd', via the M/OMS API or the stack starting extension
within the stack itself.
Serie M/ Glossary 6.26 14

Glossary
Term Context Short Definition Explanation
Stack control job M/OMS Control job for a split A control job file based on a target control job which contains additional information created
document containing within a stack run, such as cover sheets and markings.
all the information on
the stack run
Stack Run Parameter M/OMS Serves to embed These are parameters which can each be set a value for a stack run using Stack-Extensions in
information for the order to save application specific information for each stack run. These can be displayed with
stack run MomsCmd. Stack run parameters are only valid for the current run.
Submapping M/TEXT Recurring mapping Submapping maps commonly recurring mapping structures. It is based on a relative root node,
structure via which mapping for subnodes can also be made available for mapping on other data models.
M/Workbench See also Mapping.
System Stability Infrastructure Protection from System stability is the defined stability against system failure.
system failure
There is no such thing as 100% system stability; instead, we consider high system stability or
high system availability for IT applications. High system stability is achieved using redundancies,
that is, multiple instances for functions and data. If an instance fails, redundant instances take
over continued operations without any interruption in service.
In the Serie M/, system stability is guaranteed by unlimited cluster-capability. The failover
cluster can take over the function of the failed cluster completely, so that there is no SPOF
(single point of failure) that could completely disable the system.
Target control job M/OMS Information for a split A control job file that only contains information for a split target.
target
Teamsupport Eclipse Eclipse function for The Eclipse function "Teamsupport" embeds version control systems such as Git, Subversion,
integrating version PVCS, SourceSafe or ClearCase into the IDE.
M/Workbench control systems
Template M/TEXT Template for Templates provide the basic structure for document creation by providing, for example,
uniform creation of paragraph and regular style sheets, layout definitions, plain text etc. The templates themselves
M/Workbench documents are not altered when opened, and create a result that can be expanded by the system or
manually (e.g. address information or special arrangements). (See also Document template and
Dynamic template).
Variable M/TEXT Placeholder for as Variables are containers for any number of expressions. M/TEXT Variables are always strings,
many expressions as however their contents can be tested for the type whole number, real number, data and string,
M/Workbench required or compared to a value list.
Depending on the contents of the variable, both document construction and formatting can be
controlled.
Serie M/ Glossary 6.26 15

Glossary
Term Context Short Definition Explanation
Variable names begin with *, variable definitions are saved as XML files with the extension .var.
An explanatory comment simplifies their use in the model code.
(See also $Variable.)
Version Serie M/ Resources saved Resources are saved centrally within a version control system. The version control system takes
Administration based on the version care of saving different versions of resources, authorization management and configuration
M/Workbench management (organization into, for example, trunk, branches and tags).
M/Workbench can be implemented with or without a version control system. It is basically
able to support any version control system that is Teamsupport-capable (e.g. Subversion, CVS,
ClearCase, Dimensions, MKS, PVCS, GIT).
View Eclipse Part of the Eclipse/ A view in Eclipse or M/Workbench consists of individual windows, known as “Views,” which
M/Workbench graphic together define the functionality of a Perspective.
M/Workbench interface
Views can be arranged as desired using Drag&Drop.
M/Workbench contains a series of views specially designed for developing text resources in
M/TEXT.
Virtual data model M/TEXT Calculated nodes in a Data models can contain virtual nodes that can be ascertained using, for example, JavaScript
node data model functions.
M/Workbench
Data sources often need to be transformed for use in a template (e.g. converting the data
format, concatenation, filtering list elements). To simplify model development, the function and
logic for this transformation is stored in the data model, or, more accurately, in the virtual or
calculated data model nodes.
Example: European data formats within the data source are implemented in an American
format, or the decimal point used as a standard thousands separator in European languages is
switched for the comma used in English.
Webservice System architecture Helps interaction A Webservice supports direct and independent interaction between application programs on
between applications different platforms. Webservices exchange XML based messages via internet based protocols.
on various platforms Webservices are addressed using a unique URI (Uniform Resource Identifier).
In the Serie M/ System, the Webservice API is addressed by M/TEXT or M/OMS using its
internally defined address and does not have to use a service broker.
WeightCalc M/OMS DO Module for M/OMS DO module for distributing documents into several envelopes and for calculating rates.
calculating the
allotment of
envelopes and
calculation of rates
Serie M/ Glossary 6.26 16

Glossary
| Term | Context | Short Definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
Working set Eclipse Grouping element for Projects in M/Workbench can be grouped into work sets. These can be shown or hidden
|     |     | projects | individually. |
| --- | --- | -------- | ------------- |
M/Workbench
Workspace Eclipse Project root directory The workspace is a directory that saves M/Workbench projects and settings.
Several workspaces can exist in parallel. Exactly one workspace is opened per Eclipse instance.
|     | M/Workbench |     | This workspace is selected when starting M/Workbench. |
| --- | ----------- | --- | ----------------------------------------------------- |
VCS In the context of a version control system, the workspace is a directory containing working data
that has been checked out of a version control system.
XMP – Extensible M/TEXT Procedure for Standard procedure for embedding metadata into binary files.
| Metadata Platform |     | embedding metadata |     |
| ----------------- | --- | ------------------ | --- |
into binary files. XMP is based on open standards and embeds the formal language RDF (Resource Description
Framework), which is published by the World Wide Web Consortium. The metadata are
integrated into different applications in accordance with a unified schema, so that the files can
still be read by other programs.
1.2 Terms in the context of M/TEXT TONIC
| Term | Context | Short definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
Action link User interaction An action link A typical example of a workflow is the 4-eyes principle. A possible workflow step here is saving,
|     |     | executes a script that | forwarding and closing the document. |
| --- | --- | ---------------------- | ------------------------------------ |
typically includes a
workflow step.
Container Structure tree Contains and Document content must be nested in containers. There are static containers for logo, recipient,
|     |     | positions the | HRA etc.. These are inserted in regions that have a fixed position and size. |
| --- | --- | ------------- | ---------------------------------------------------------------------------- |
document content
If the document content does not fit into a static container, then an error message occurs.
The "running content" is created in a non-static container, which is inserted in the Body region.
Optional containers are produced only if there is enough space (whitespace management).
| Content area | Perspective M/TEXT | Shows the content of | You can choose between |
| ------------ | ------------------ | -------------------- | ---------------------- |
|              | TONIC              | a resource           |                        |
• Design
Serie M/ Glossary 6.26 17

Glossary
| Term | Context | Short definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
• Code
• Scripts
• Meta data
Content link User interaction A content link leads to Purpose: With this link, fields of a field group can be jumped to specifically. In the text area, for
|     |     | the text area or to the | example, containers can be jumped to in order to enter or add texts. |
| --- | --- | ----------------------- | -------------------------------------------------------------------- |
data area
Data area M/Workbench The data area offers Field groups and single fields can be inserted.
the possibility to
|     | User interaction | define data fields for |     |
| --- | ---------------- | ---------------------- | --- |
the user editor.
Data view M/Workbench Displays which data The data is displayed with the respective data node and, if the data source is used, also with the
|     |                    | from which data | value. |
| --- | ------------------ | --------------- | ------ |
|     | Perspective M/TEXT | model is used   |        |
TONIC
DOM Structure tree Hierarchical model for DOM (Document Object Model) as a hierarchical model with the main elements
document template
|     |     | design | • Document |
| --- | --- | ------ | ---------- |
• Section
• Container
• Paragraph
• Span
and others.
Field User interaction Data field in the data Is linked to a data model node. Enables the control of e.g. customer data (see also Data area).
area
Field group M/Workbench Combination of A typical example for the combination of single fields to a field group is the recipient address,
|     |         | individual fields to | which consists of the fields |
| --- | ------- | -------------------- | ---------------------------- |
|     | Eclipse | form a logical unit. |                              |
• Salutation
User interaction
• First name
• Last name etc.
Serie M/ Glossary 6.26 18

Glossary
| Term  | Context          | Short definition | Explanation                       |
| ----- | ---------------- | ---------------- | --------------------------------- |
| Guide | User interaction | Used for guided  | Two types of linking are possible |
document editing by
|     |     | the user | • Content link |
| --- | --- | -------- | -------------- |
The Field groups or elements in the document created in the data area can be controlled via
guide entries.
• Action link
license.xml M/TEXT License file for M/TEXT can only be started with a valid license file. The license file is bound to the respective
|     |     | M/TEXT version | M/TEXT version. The validity of the license file can be found in the XML file. |
| --- | --- | -------------- | ------------------------------------------------------------------------------ |
Paragraph / Par Structure tree A paragraph in The paragraph contains one or more span elements. The paragraph as well as the contained
|     |     | the document is | span elements can be formatted using styles. |
| --- | --- | --------------- | -------------------------------------------- |
represented by a
DOM element par.
Part Structure tree A part is used to A Part encapsulates one or more elements of the document model to create logic or assign
|     |     | dynamize documents. | editing permissions. |
| --- | --- | ------------------- | -------------------- |
Perspective M/TEXT M/Workbench User interface in The standard configuration consists of Project explorer, Structure tree, Content area and the
TONIC M/Workbench for Properties view, Data view and Problems view.
TONIC projects
 Problems view M/Workbench Display of errors, The "Problems" view is used to display descriptions of errors, for example, and it is possible to
|     |                    | warnings or  | jump to the position of the error in the code by double-clicking. |
| --- | ------------------ | ------------ | ----------------------------------------------------------------- |
|     | Perspective M/TEXT | information. |                                                                   |
TONIC
Properties view M/Workbench Displays the The properties are always adapted to the corresponding element.
properties for the
|     | Perspective M/TEXT | individual elements of |     |
| --- | ------------------ | ---------------------- | --- |
|     | TONIC              | the structure tree     |     |
Section Structure tree Logical document Layouts and output targets are assigned at section level.
within the physical
document.
Span Structure tree Smallest unit in the Part of a paragraph for example with texts, data, graphics, page numbers, footnotes, flags, form
|                |                    | document model    | fields.                       |
| -------------- | ------------------ | ----------------- | ----------------------------- |
| Structure tree | Perspective M/TEXT | Displays the DOM  | The DOM structure consists of |
|                | TONIC              | structure of a    |                               |
|                |                    | document template | • Document                    |
(.template) or model
• Section
Serie M/ Glossary 6.26 19

Glossary
| Term | Context | Short definition | Explanation |
| ---- | ------- | ---------------- | ----------- |
• Container
• Paragraph
• Span
These elements are arranged hierarchically and are subject to clearly defined rules for nesting.
The structure tree can be shown and hidden.
User interaction User interaction Components are the In the user interaction, content and action links are prepared for the guide in the user editor.
|     |     | guide and the data | Data fields are stored in the Data area. Here the user can enter or check data. The user |
| --- | --- | ------------------ | ---------------------------------------------------------------------------------------- |
|     |     | area               | interaction can be created                                                               |
• in a document template
• in a model
Using the user interaction in conjunction with a module enables reusability in other document
templates.
Serie M/ Glossary 6.26 20