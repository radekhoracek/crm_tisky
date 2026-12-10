Serie M/ 6.26

Testing the editor performance on your client system

Benchmark

This manual was released at 22.04.2026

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

1. Benchmark for the user editor .............................................................................................. 1
1.1. How the TONIC UI Benchmark works ......................................................................... 1
1.2. Calling up the benchmark ........................................................................................... 2
1.3. Results of the benchmark ........................................................................................... 3
1.4. Individual benchmarks ................................................................................................ 4
1.4.1. Structure of the configuration file .................................................................... 5
1.4.2. Calling an individual benchmark ...................................................................... 8
1.4.3. Standard benchmark in your environment ....................................................... 8

Benchmark 6.26

iii

1. Benchmark for the user editor

The M/TEXT TONIC user editor was realized according to the architecture model of an HTML5-
based rich client browser application. The program code for displaying the interface and
processing user input runs in the browser (as JavaScript code) in such applications. The server
is responsible for delivering the application code and the data to be processed to the browser
and for receiving and saving changed data. This architecture model was introduced in order
to outsource the presentation logic of applications from the central server systems to the
decentralized client systems, thus achieving the maximum form of scaling for interactive
processing scenarios with regard to load distribution.

The performance of the client system on which the browser and thus the client code is executed
is therefore of elementary importance for the high-performance functioning of a rich client
browser application.

To analyze the performance of the client system and the browser running on it, kwsoft® has
developed a product-specific benchmark test. It simulates document processing in the M/TEXT
TONIC user editor with benchmark documents specially developed for the test.

1.1 How the TONIC UI Benchmark works

The TONIC UI Benchmark application is a browser application that simulates predefined actions
in the user editor, such as entering text or reformatting the document, which takes place at
runtime after a major change to the document by the user. The user editor is not displayed. The
duration of the individual actions is logged as a result and all results are displayed in an overview.

The TONIC UI Benchmark allows you to easily test whether your client system is large enough in
terms of hardware and browser to allow comfortable use of the TONIC user editor.

Note on virtualization solutions

When using virtualization solutions (e.g. Citrix), the browser in which the M/TEXT TONIC
user editor is executed does not run on the user's actual hardware, but on that of the
virtualization server. In this scenario, the performance of this server and the number of
users sharing the server's resources are therefore important for the performance of the
client application.

Benchmark 6.26

1

Benchmark for the user editor

1.2 Calling up the benchmark

You can use the benchmark test developed by kwsoft®, which is prepared on
kwsoft's own server. The address of the kwsoft® benchmark server is https://
benchmark626.demo.kwsoft.cloud/mtext/app/ui/benchmark. When you call up the benchmark,
you will need the following login details:

When you run the benchmark, resources are loaded from the benchmark server into your
browser. The execution of defined actions in the loaded documents is then simulated. The
duration of the calculations provides information about the performance of your client system in
relation to the requirements of the TONIC user editor.

By default, the benchmark works with benchmark documents prepared by kwsoft®. However,
it is also possible to run the test in your environment and with your templates and resources.
An individual test can be useful, for example, to test the effects of major changes in your
templates in the TONIC user editor. You can find more information on creating individual TONIC
UI benchmarks in Section 1.4, “Individual benchmarks”.

Benchmark 6.26

2

Benchmark for the user editor

1.3 Results of the benchmark

While the benchmark is running, the results of the individual test steps are displayed in tabular
form in the browser.

After the benchmark has been performed, a page summarizing the results is displayed. A
block is displayed here for each open template, in which all operations performed are listed
with the required runtimes. If the test is carried out with the standard benchmark documents,
the percentage performance compared to stored reference values (100%) is also displayed
in the Score column. If the values are less than 100%, the tested system is slower than the
reference system. If the values are higher, the tested system is faster. The client system on
which the reference values were determined is a laptop with an Intel(R) Core (TM) i7-10510U
CPU@1.80GHz, 4 cores and 8 logical processors. The release date of the processor system is Q3
2019. The benchmark results are interpreted in cooperation with kwsoft®.

Not all times listed are exclusively related to the calculation on your client system. When opening
the document, for example, the utilization of the benchmark server and the connection to the
server are also decisive for the duration of the action. The following graphic shows all actions
that involve the benchmark server on a gray background. The entries highlighted in red result
exclusively from the computing times on your client system and are therefore the decisive values
for assessing the performance of your system in relation to the actions in the TONIC user editor.

Benchmark 6.26

3

Benchmark for the user editor

1.4 Individual benchmarks
You can use the available kwsoft® benchmark server to test the performance of the TONIC
user editor in your existing environment. The address of the benchmark server is https://
benchmark626.demo.kwsoft.cloud/mtext/app/ui/benchmark.

In this case, the benchmark is carried out using standard templates and test cases developed by
kwsoft®.

The TONIC UI Benchmark is an integral part of the TONIC user interface and is therefore also
available in the system you are running. This allows you to run the test using your own templates
and resources. An individual test can be useful, for example, to test the effects of major changes
to your templates in the TONIC user editor.

A TONIC UI benchmark is configured in a file with the extension .benchmark. You can
create .benchmark files in several projects. The demo project Demo_Benchmark, which you
receive via the welcome page of M/Workbench, contains the benchmark configuration for the
standard benchmark documents from kwsoft® (Default.benchmark).

The .benchmark file contains information on which templates should be opened in the
simulation, which user editor actions should be performed and which values the results should
be compared with. The .benchmark file is based on XML.

Create a new file and insert the following element in the Source tab:

<benchmark xmlns="urn:kwsoft:mtext:tonic:benchmark"> </benchmark>

Benchmark 6.26

4

Benchmark for the user editor

Insert subordinate elements via the context menu (in the Design tab) or using autocomplete
(Source tab).

1.4.1 Structure of the configuration file

Element

Benchmark

Element Description

Benchmark is the root element of the .benchmark file. It has the
following attributes:

• name - Name of the benchmark. This is displayed in the browser.

• logLevel - Defines the minimum log level for the logging information

to be displayed in the browser during the execution of the
benchmark test. The values are error, warn, info, trace, trace_low. The
default is info.

• keepLog - By default, the log is deleted when the benchmark test
is completed and only statistics and errors are displayed. Set the
attribute keepLog="true" to keep all log entries when the benchmark
test is completed.

OpenDocument

Opens an existing TONIC document and performs some editing steps
on it.

Attributes of OpenDocument:

• documentName - Name of the document to be opened. It is possible

to open both runtime documents and documents synchronized
from the workspace into the resource store of the server database.
The value can be a relative path or just the document name. In the
second case, the document is searched for in the home directory of
the logged-in user. The value can also be an absolute path starting
with a backslash to open a document from a specific folder. Use an
absolute path starting with \library to open a document that has
been synchronized with the workspace in the resource store.

\home\userA\TablesAndParts

Benchmark 6.26

5

Benchmark for the user editor

Element

Element Description
• repeat - Number of repetitions of the entire OpenDocument action
- open a document, perform the specified actions and close the
document again.

OpenTemplate

Creates a document from a template using the test data specified in the
DataSourceConfiguration element.

Attributes of OpenTemplate:

• project - Name of the project in which the template is stored

• template - Path to the template relative to the specified project

• repeat - number of repetitions of the entire OpenTemplate element -
create a document from a template, perform the specified actions on
it and close the document again

DataSourceConfigurationDataSourceConfiguration is a sub-element of OpenTemplate and can
be repeated several times. It is required to assign concrete data to the
call parameters of the template. The test data must be stored in the
workspace and synchronized.

Attributes of DataSourceConfiguration:

• name - name of the data source

• uri - absolute path to the resource of the data source in the
workspace. Currently only XML data sources are supported.

Actions

Sub-element of OpenTemplate or OpenDocument

After a document is opened and received from the server by
OpenTemplate or OpenDocument, the application automatically
performs actions that would be required to display it in the editor first -
parse the document XML (DESERIALIZE), load referenced resources and
fonts (PRELOAD), load the metrics of the fonts used in the document
(PRELOADFONTS), create part instances, depending on forEach and
visibleIf evaluation (INSTANTIATE) and format the document (FORMAT).
Additional actions that simulate user interaction can be specified as
sub-elements of the Actions element.

InstantiateDocument

Sub-element of Actions

Executes the part instantiation again. In the editor, this happens when
the user changes some data in the input area or inserts a new model
into the document.

Attributes of InstantiateDocument:

• repeat - Number of repetitions. The default is one

FormatDocument

Sub-element of Actions

Formats the entire document. In the editor, this occurs when the user
makes a "major" change that goes beyond the insertion or deletion of a
single character.

Attributes of FormatDocument:

• repeat - Number of repetitions. The default is one

Benchmark 6.26

6

Benchmark for the user editor

Element

InsertText

Element Description

Sub-element of Actions

Simulates the character-by-character typing of text at a specific
position. Two types of events are logged - INSERT, if the editor was
able to quickly process the character insertion by reformatting only
one paragraph, or INSERTSLOW, if the editor had to reformat the
entire document when the character was inserted. The latter occurs,
for example, when a new line is created in the current paragraph,
potentially affecting the pagination behavior of the subsequent
content.

Attributes of InsertText:

• elementId - specifies the location where the text is to be inserted.
The application searches for the first element with the specified ID
attribute. The text is inserted in the first span within this element.

• repeat - Number of repetitions. The default is one

The content of the element is the text to be inserted. The benchmark
application currently only supports the insertion of plain text. It is not
possible to simulate the insertion of new paragraphs or data elements.

SaveDocument

Sub-element of Actions

Enables the document to be saved on the server. This is mainly used
to open the document in the editor, e.g. to check whether the changes
made in InsertText have been made as expected or to see how the
numbers of the benchmark "feel" when they are actually used in the
editor.

Attributes of SaveDocument:

• documentName - The document is saved under this name in the user
folder. The name can end with one or more asterisks, which leads
to a name with a number at the end according to the usual M/TEXT
syntax. The number is incremented by one for each saved document.

Etalons

Sub-element of OpenTemplate or OpenDocument

Etalons allow you to specify the expected average time that a
benchmark action should take on an "average" computer. If specified,
the application compares the actual values with the etalon and displays
a percentage value. Values less than 100% mean that the currently
tested machine is slower than the etalon, values greater than 100%
mean that it is faster.

The values are given as subordinate elements of etalons:

Etalon

Attributes of etalon:

• name - name of the action as displayed in the benchmark summary

(FORMAT, INSTANTIATE, ...)

• duration - the expected average duration in milliseconds

Benchmark 6.26

7

Benchmark for the user editor

1.4.2 Calling an individual benchmark

To run a custom benchmark, enter the benchmark URL in your browser, followed by the location
of your benchmark configuration

<server>/mtext/app/ui/benchmark/<project>/<folder>/<custom benchmark name>.benchmark

1.4.3 Standard benchmark in your environment

To run the demo benchmark, create the Demo_Benchmark project using the sample projects on
the Welcome page of M/Workbench. Synchronize the project with the server and then enter the
following address in your browser

<server>/mtext/app/ui/benchmark

The templates in the Demo_Benchmark project use a font called Standard. This must be
configured in the font collection used by the editor. Alternatively, the font name in the style
collection Demo_Benchmark\Default.styleCollection can be changed to an existing font. In the
default configuration, the font is mapped to DejaVu Sans Condensed. If possible, the same or a
similar font should be selected.

Benchmark 6.26

8

