Serie M/ 6.26
User manual - Administration and Configuration
M/Workbench for M/TEXT
This manual was released at 24.04.2026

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
1. What is new? ......................................................................................................................... 1
1.1. New Features in Release 6.26 ..................................................................................... 1
I. Administration ........................................................................................................................ 3
2. Introduction ................................................................................................................... 4
2.1. An Overview of the Functions ............................................................................. 4
2.2. The Position of M/Workbench in the Serie M/ ..................................................... 5
2.3. Eclipse – The Development Environment ............................................................ 5
2.3.1. M/Workbench and Eclipse ........................................................................ 5
2.3.2. Key Terms in the Eclipse Framework ........................................................ 6
2.3.3. Shortcuts and Buttons ............................................................................. 7
2.4. User Authorisation .............................................................................................. 8
2.5. M/Workbench Configuration file ......................................................................... 9
2.5.1. Language of the M/Workbench Interface ................................................ 11
2.6. Calling M/Workbench ........................................................................................ 12
2.6.1. Changing the path of the license file ...................................................... 12
2.7. Improve performance ....................................................................................... 12
3. Perspectives and Views in M/Workbench ..................................................................... 14
3.1. Perspectives...................................................................................................... 14
3.1.1. What Perspectives have been pre-defined in M/Workbench? .................. 14
3.1.2. Administrating Perspectives ................................................................... 18
3.2. The Views .......................................................................................................... 21
3.2.1. The 'Styles and Layouts' View ................................................................. 24
3.2.2. The View Dictionary Enhancement Suggestion ....................................... 26
4. The M/User Plug-in ...................................................................................................... 30
4.1. Overview........................................................................................................... 30
4.2. Companies and Departments ........................................................................... 31
4.2.1. Creating and Administrating Companies................................................ 31
4.2.2. Creating and Administrating Departments ............................................. 32
4.3. The Users ......................................................................................................... 33
4.3.1. Creating a user ...................................................................................... 33
4.3.2. Base Data of the User ............................................................................ 35
4.3.3. Attributes of the User ............................................................................ 37
4.3.4. Roles of the User ................................................................................... 38
4.3.5. M/TEXT Values of the User ..................................................................... 39
4.4. M/User Attributes ............................................................................................. 41
4.4.1. Free and Default Attributes.................................................................... 42
4.4.2. Attribute Dictionaries ............................................................................. 42
4.4.3. Creating and Administrating Attributes .................................................. 43
4.4.4. The Default Attributes for M/OMS and M/TEXT in Detail ......................... 45
4.5. M/User Roles .................................................................................................... 54
4.5.1. Role Directories ...................................................................................... 54
4.5.2. Creating and Administrating Roles......................................................... 56
4.6. User and Role Rights for the M/TEXT Editor Folder ............................................ 59
4.6.1. Adding user rights .................................................................................. 60
4.6.2. Removing user rights ............................................................................. 60
4.6.3. Defining user rights ................................................................................ 61
4.6.4. Refreshing user data in M/User .............................................................. 62
4.6.5. Setting the columns of the USER RIGHTS view ........................................ 62
4.6.6. Setting filters for the USER RIGHTS view ................................................. 62
4.7. Configuration of the System ............................................................................. 63
4.8. Global M/USER Functions in the SERVERS View ................................................. 64
4.8.1. Importing M/User Data .......................................................................... 65
4.8.2. Refreshing M/User Data ......................................................................... 65
4.8.3. Changing the User Password ................................................................. 65
5. Operating Serie M/ With Multiple Clients ..................................................................... 67
M/Workbench for M/TEXT 6.26 iii

Table of Contents
II. Configuration ....................................................................................................................... 68
6. Serie M/ Configuration ................................................................................................. 69
6.1. Welcome Dialog ................................................................................................ 69
6.2. The Configuration Project ................................................................................. 70
6.2.1. The Components of the Configuration Project ........................................ 71
6.3. Administrating the Configuration Files .............................................................. 72
6.3.1. Create configuration files ....................................................................... 72
6.4. Troubleshooting after Configuration ................................................................. 73
6.4.1. View configuration details ...................................................................... 74
6.5. Server Configuration ......................................................................................... 74
6.5.1. Creating a Server Descriptor .................................................................. 74
6.5.2. The *.serverconfig File ........................................................................... 76
6.5.3. Server Specific Properties ....................................................................... 77
6.6. Configuration of the Software Updates ............................................................. 81
6.7. Units of Length for M/TEXT Commands ............................................................ 81
6.8. Using rulers ...................................................................................................... 82
6.9. Configuration of the Spell Check ....................................................................... 82
6.9.1. Creating an Exceptions Table .................................................................. 83
6.9.2. Adjusting an Exceptions Table................................................................ 83
6.10. Editing templates ............................................................................................ 85
6.11. Database Table MXCSServerInfo ...................................................................... 87
6.12. The User Rights via M/USER ............................................................................ 87
6.13. Personalize M/Workbench ............................................................................... 88
6.13.1. Opening and adjusting user specifications ........................................... 88
6.13.2. Some Settings in Detail ........................................................................ 88
6.14. Color Management in M/TEXT ......................................................................... 89
6.14.1. Color models ........................................................................................ 89
6.14.2. Color profile ......................................................................................... 90
6.14.3. Color profile in M/TEXT........................................................................ 91
7. The M/TEXT Configuration File ..................................................................................... 92
7.1. Defining Global Settings .................................................................................... 92
7.1.1. Defining Symbolic Names of Paper Sources and Output Trays ................ 95
7.1.2. Fonts available in the Editor ................................................................... 96
7.2. Destinations (Output Channels) ........................................................................ 97
7.2.1. Open Destinations ................................................................................. 97
7.2.2. Destination Types ................................................................................... 98
7.2.3. The Destination Defaults...................................................................... 101
7.2.4. Defining Destinations ........................................................................... 105
7.3. Setting up Fonts .............................................................................................. 113
7.3.1. Inserting a Font Set .............................................................................. 116
7.3.2. Adding an Alias .................................................................................... 116
7.3.3. Check boxes and radio buttons in PDF forms ....................................... 117
7.3.4. Adding Referenced Fonts ..................................................................... 117
7.3.5. Inserting Fonts ..................................................................................... 118
7.3.6. AFP Fonts ............................................................................................. 118
7.3.7. PCL Fonts ............................................................................................. 119
7.3.8. PostScript Fonts................................................................................... 123
7.4. Defining a Renderer ........................................................................................ 124
7.4.1. AFP renderer options ........................................................................... 125
7.4.2. HTML renderer ..................................................................................... 152
7.4.3. Paged HTML renderer options ............................................................. 157
7.4.4. M/TEXT intermediate format renderer options (MFD) ........................... 161
7.4.5. PCL renderer options ........................................................................... 162
7.4.6. PDF renderer options ........................................................................... 174
7.4.7. PNG Renderer Options ......................................................................... 191
7.4.8. PostScript renderer options .................................................................. 195
7.4.9. SVG Renderer Options.......................................................................... 202
7.4.10. TIFF renderer options ......................................................................... 205
M/Workbench for M/TEXT 6.26 iv

Table of Contents
7.4.11. TONIC HTML renderer options ........................................................... 210
7.4.12. TONIC Scriptable renderer options ..................................................... 240
7.4.13. TXT Renderer Options ........................................................................ 242
7.4.14. Persistent Image Cache ...................................................................... 243
7.4.15. Replace images (AFP, PCL, PDF, PostScript) ......................................... 243
7.5. Adding Regression tests .................................................................................. 244
7.6. Autocompletion............................................................................................... 245
7.6.1. Define autocompletion ......................................................................... 246
7.7. Defining an Eraser .......................................................................................... 247
7.7.1. Types of Erasers ................................................................................... 248
7.7.2. To add an Eraser: ................................................................................. 248
7.7.3. Functions in the Eraser view ................................................................. 251
7.8. Configure translation services ......................................................................... 252
7.9. Define resources access policies ..................................................................... 253
7.9.1. Processing Rules .................................................................................. 253
7.9.2. Add resources access policies .............................................................. 253
7.9.3. Example of Resources access policies ................................................... 254
8. Supported Formats and Special Output Formats ....................................................... 255
8.1. Supported Formats ......................................................................................... 255
8.1.1. Supported Input Formats..................................................................... 255
8.1.2. Supported Output Formats .................................................................. 256
8.2. Special Formats ............................................................................................... 256
8.2.1. VDP and Transaction Printing with PDF/VT ........................................... 257
8.2.2. Electronic Invoices (ZUGFeRD).............................................................. 265
8.2.3. Accessible PDF/UA Documents ............................................................. 266
8.2.4. Generating HTML with M/TEXT ............................................................. 271
M/Workbench for M/TEXT 6.26 v

1. What is new?
Our products are continuously improved and developed. All new features, compatibility
notes, improvements and corrections for Release 6.26 can be found in the
corresponding ReleaseNotes.
A selection of the changes that are particularly worth mentioning is listed below.
1.1 New Features in Release 6.26
Automated translation
• You can now integrate a translation service (DeepL or other AI systems supported by the
LangChain4j library, such as OpenAI) with M/TEXT to automatically translate document
content and user interface elements for the M/TEXT TONIC user editor. You will need a valid
license from a translation service provider. The prompt for LangChain4j-supported systems
is configured in the M/TEXT configuration file under Translation Service (see Section 7.8,
“Configure translation services”). For more information on setup, please refer to the manual
'Installation Guide'.
Renderer
• You can now read and process comments left by users in the TONIC user editor in the TONIC
HTML Renderer and the TONIC Scriptable Renderer. To do this, use a Freemarker template (see
Section 7.4.11.2, “FreeMarker Template parameters”).
• A new option, Disable full font embedding in interactive forms, has been added to the PDF
Renderer configuration in the mtext.conf.xml. This allows you to control the full embedding
of TTF fonts in PDFs containing interactive forms in order to reduce the PDF file size. The
option is disabled by default to ensure compatibility with earlier versions (see Disable full font
embedding in interactive forms).
Destinations
• The default PDF reader engine has been switched to PDFBox 2.x. This replaces the internal
implementation based on an older version of PDFBox. The internal PDF reader can still be used
if it is explicitly configured in mtext.conf.xml. However, it is obsolete and will be removed in a
future version (see PDF Reader Engine).
• A new destination configuration option <pdf-signatures-mode>, has been implemented for
destinations. It allows to specify whether signatures in PDF attachments should be preserved
during rendering (see PDF Signature Processing).
Compatibility violation:
The default value Remove results in incompatible behavior, as PDF signature elements
are now removed by default and replaced with a rectangle. The decision to use this
default value was made intentionally. Rendering a PDF attachment alongside the
rest of the document content invalidates PDF signatures. Previously, these invalid
signatures were retained, and how they were handled depended on the PDF viewer
and its behavior.
Autocompletion
• Autocompletion now supports the assignment of both hyperlinks and alternative text to
replaced text. (see Section 7.6.1, “Define autocompletion”).
M/Workbench for M/TEXT 6.26 1

What is new?
Eraser
• A Favorites eraser has been added. It allows you to delete favorites from users who are no
longer active and from groups (roles) that no longer exist (see Section 7.7.1.3, “Favorites
Eraser”).
Dictionaries
• Users of the M/TEXT TONIC Content Hub Editor or the M/TEXT TONIC user editor can now
request dictionary entries. Therefore, a new view, Dictionary Enhancement Suggestion, has been
introduced. It allows you to decide whether suggestions from the text editors for adding words
to the extension list of the central spell checker dictionaries (mspell.exceptions_<language>.xml)
will be included or rejected (see Section 3.2.2, “The View Dictionary Enhancement Suggestion”).
User interface M/Workbench
• It is now possible to configure the displayed colors and font styles for elements in the structure
tree. The configuration is set in the user preferences (M/TEXT TONIC – Content Designer –
Structure Tree Display) (see Section 6.13.2, “Some Settings in Detail”).
• A new option, Show validation errors in Problems View, is now available in the user preferences.
This feature allows you to optionally display the validation errors shown in the Data view as red
data node names in the Problems view as well (see Section 6.13.2, “Some Settings in Detail”).
M/USER
• New M/OMS default attributes have been introduced. These allow you to configure user
rights for most of the actions and tabs available in the cockpit (see Section 4.4.4, “The Default
Attributes for M/OMS and M/TEXT in Detail ”).
Security
• You can now control which sources are allowed to load resources for graphics, attachments,
etc. For details on configuration, see Section 7.9, “Define resources access policies”.
AI Integration
• The Serie M/ now supports the Model Context Protocol (MCP). A new Serie M/ MCP server is
available as a module for Quarkus, enabling AI agents to interact with the M/TEXT and M/OMS
Integration Adapter Webservice and the TONIC user editor. For more information, please refer
to the manual 'Serie M/ with Quarkus'.
Diagnosis
• To analyze M/Workbench performance, log data is now written by default using the Java Flight
Recorder (JFR) diagnostic tool.
Please note that the directory where the data is written must exist and be writable when
M/Workbench starts. Adjust the path so that it matches the path configured in the wb.ini file
for the Workbench log files. For more information, see ???.
M/Workbench for M/TEXT 6.26 2

Part I Administration

2. Introduction
Creating and outputting documents is a multi-layered field. It involves
• writing texts,
• procuring and integrating data,
• creating a suitable layout,
• collecting and sorting documents,
• assigning documents to various output media and, finally, output itself.
M/Workbench supports the development of such text applications. It guides the user in a
standard graphic design environment through the entire process of creating and outputting
documents, from analysing the documents to releasing them.
The results of the application design are reliability, flexibility and efficiency.
You will need the license file License.xml to start M/Workbench. Please see the manual
"'Installation Guide", Chapter "Starting M/Workbench" for more details.
2.1 An Overview of the Functions
M/Workbench is the design and administration environment of M/TEXT which is technically
implemented as an Eclipse plug-in.
You can use M/Workbench to create, edit and administrate all document-oriented resources of
the projects with the associated variables, models, forms and templates. The resources can be
edited with editors specifically designed for the resource type.
All resources can be included in a version administration system so that you can always access
earlier versions. You have test and debugging tools at your disposal and are supported by the
code completion function when creating model codes. Finally, within the deployment framework,
packets are made, released on schedule for repository synchronisation and then distributed.
M/Workbench for M/TEXT 6.26 4

Introduction
2.2 The Position of M/Workbench in the
Serie M/
2.3 Eclipse – The Development Environment
Eclipse is a platform, via which integrated development environments (e.g. for the creation of
Java applications) can be provided.
Eclipse offers various perspectives, views and editors. When dealing with perspectives, you select
and allocate views and editors on the monitor, which are tailored to a particular work situation.
The editors are used to edit and save resources; the views contain further information about the
project and the resources that the user is currently processing.
In contrast to changes within the editors, changes within the views are saved immediately.
You can find more information about Eclipse at https://help.eclipse.org/2019-09/
index.jsp
2.3.1 M/Workbench and Eclipse
M/Workbench uses Eclipse as a programming tool to develop software.
M/Workbench for M/TEXT 6.26 5

Introduction
A number of standard views are provided directly by the platform. Other special M/TEXT views
are incorporated as plug-ins.
There are two types of installations:
• workbench.exe and the Eclipse plug-ins install the entire environment or
• the plug-ins are integrated in an existing Eclipse development environment, whereby it is
possible to have several Eclipse versions in parallel.
2.3.2 Key Terms in the Eclipse Framework
In the following you will find some explanations of terms that are given by Eclipse and are also
used in this manual.
2.3.2.1 Working sets
A working set is a group of projects that comply with freely selected criteria. You can thus achieve
a broader overview within a workspace.
Only the resources of the assigned projects are shown within working sets.
When you create a new project, you have the possibility of assigning it to a working set.
2.3.2.2 Perspectives
Perspectives are complete sets of menu and icon bars, views and editors.
They can be configured to a large extent and user-defined constellations can be saved and
reloaded.
You will find more information in the chapter Section 3.1.1, “What Perspectives have
been pre-defined in M/Workbench?”.
2.3.2.3 Views
In Eclipse, views are small windows displaying job areas from different angles. Drag and drop
these windows to assign them:
• in the form of tabs that are activated by clicking on them,
• in the form of permanently visible windows or
• in the form of fast views, which can be assigned as icons to a bar that can be positioned
anywhere. You have to click on the icon to display the view.
The individual views of M/Workbench are described in the chapter Section 3.2, “The
Views”.
M/Workbench for M/TEXT 6.26 6

Introduction
2.3.2.4 Projects
There are different types of projects (Java, J2EE, plug-in, M/TEXT ...). When you create a project,
you define the type – and thus decide upon an internally defined template that provides a range
of necessary settings.
Depending on the type of project selected,
• the project receives one or more natural labels that reflect the project type (.project file).
These labels influence the context menus and setting possibilities.
• certain libraries are entered in the class path (.classpath file)
• a particular directory structure is created.
Any number of projects can be administrated in a workspace, whereby a distinction is made
between an application project and a library project.
You can use project references to define links between individual projects and you can pool
together several projects in a container.
Within a project, you can create directories in the form of folders where objects or resources are
stored. When new documents or models are created, the new objects are assigned to a container
or a single project.
For information on M/TEXT projects, the distinction between application and library
projects, and project references, refer to the manual ' Ressource management in Serie
M/ '.
2.3.2.5 Editors
Editors are viewing windows, e.g. when models are developed, the source code, with emphasis
on the syntax, is displayed in a suitable editor. There is also a WYSIWYG editor (M/TEXT editor for
documents and live updates) and editors that display tree structures (e.g. the XML editor).
By nature, editors take up most of the space in the program window. If several editors are open,
they are shown as tabs. Click on the desired tab to bring the editor to the foreground. Tabs can
also be fixed so that the associated source text is not closed accidentally.
You can assign editors largely by dragging and dropping, and a file can be opened simultaneously
in several editors.
When you open a resource for the first time, it will be opened in the appropriate editor
(e.g. the model editor to define models). After that, every time the resource is opened, it
will always be opened in the editor in which you edited it last.
2.3.3 Shortcuts and Buttons
In the following you will find some helpful shortcuts as well as explanations of important icons
that can help you use the Eclipse interface. An overview of all key combinations in M/Workbench
can be found in the user defaults (Window - User defaults) under General - Keys.
M/Workbench for M/TEXT 6.26 7

Introduction
Option Explanation
M/Workbench menu bar
<Ctrl + Shift + L> Show Active Keybindings
Undo
, <Ctrl + Z>
Redo
, <Ctrl + Y>
Debug as ...: context dependent debugging options
Run as ...: context dependent program options
Search options (M/TEXT, File search, Java search, JavaScript search)
Back to last edited object (drop down list)
, <Ctrl + Q>
Back to last opened object (drop down list)
, <Alt + <- >
Forward to the last opened object (after Back to ...)
, <Alt + -> >
VIEWS menu bar
View settings (eg. columns to be shown, selection of active dialog, collapse or expand
options).
Update
, <F5>
Expand all folders
Collapse all folders
Link with editor: The project explorer is linked to the currently open editor in a way
that the opened object appears in bold type in the explorer.
Minimize the view.
Maximize the view.
There are also additional options available which are context specific, and are documented
where relevant.
2.4 User Authorisation
The M/USER plug-in contains the user administration of the Serie M/.
When using M/Workbench, companies, departments and employees are registered using the
M/USER plug-in. The plug-in is also used to define the attributes and roles via which settings and
authorization are distributed for Serie M/ programs.
In addition, the plug-in regulates runtime environment authorization for productive use cases.
You will find more information in Chapter 4, The M/User Plug-in.
M/Workbench for M/TEXT 6.26 8

Introduction
2.5 M/Workbench Configuration file
The configuration file workbench.ini is part of the M/Workbench directory and offers the
possibility to make various settings for working with M/Workbench.
After assembly, the ini file contains the following content, which can be customized according
to your environment. The entries relevant to the Serie M/ are explained in the table below. Each
option and each argument to an option must be on a separate line.
Entry Explanation
-vm Specification of the JVM to be used
The value must be the full absolute or relative path to the
Java executable, not just the Java home directory. The -
vm option has to be added after the other Eclipse-specific
options (such as -product, --launcher.*, etc.), but before the
-vmargs option, since everything after -vmargs is passed
directly to the JVM.
-vm
path\to\javaw.exe
-vmargs Any arguments can be passed to the JVM, which is then started
(e.g. -Xmx to set the maximum Java heap size)
-Dkwsoft.env.globalcontext When launching the Java VM, system properties can be set using the
-D command-line parameter. These system properties can then be
retrieved in Java using System.getProperty(<Property-Name>).
In the Serie M/, for example, this is used to specify the location of the
INI file to be read, e.g. -Dkwsoft.env.globalcontext=./ini/wb.ini
M/Workbench for M/TEXT 6.26 9

Introduction
Entry Explanation
-Djdk.xml.xpathExprOpLimit Java 11 introduced new XML processing limits, that can result in invalid
XPath expressions:
https://www.oracle.com/java/technologies/javase/11-0-15-
relnotes.html
This restriction can be removed with the following entry:
-Djdk.xml.xpathExprOpLimit=0
-Xmx Sets the initial Java heap size.
Java provides sensible default values for memory allocation (~25% of
available system memory for M/Workbench).
-Xms Extended memory specification
Java provides sensible default values for memory allocation (~25% of
available system memory for M/Workbench).
-Dkwsoft.env.checkout.conf Configuration file for the behaviour of Connect version management
system in the welcome screen. Without this configuration, the function
in the welcome screen cannot be used / is greyed out.
The configuration file specified here (by default
checkout.conf.properties in the same directory as the configuration
file workbench.ini) can have the following parameters:
Examples:
type=GIT
url=https://git.kwsoft.de/path/to/repo.git
user=ABC
password=xxx
branchToCheckout=master
branchesToFetch=master
cloneToWorkdir=C:/SerieM/workspace
remoteName=origin
type=SVN
url=https://svn.kwsoft.de:443/svn/seriem
user=ABC
password=xxx
The type parameter must be specified, all other parameters are
optional and are requested by the user if required.
Usually, the remaining parameters are not listed in the file, so that
the user of M/Workbench must enter the corresponding values
themselves. The parameters for detailed setting of the repository to be
connected, such as user, password, branchesToClone etc., can be used
for targeted preparation of M/Workbench, e.g. for demo purposes, and
should not be used for productive operation.
-XX:StartFlightRecording Information on using the Java Flight Recorder (JFR) diagnostic tool.
Individual values:
• disk=true|false: Specifies whether data should be written to the disk
during recording. Default: false.
• dumponexit=true|false: Instructs JFR to save the recording when the
JVM or M/Workbench is shut down. Default: true.
• filename=path/to/recording.jfr: Specifies the path and name of the
file in which the recording should be saved. Default: ./log/recording-
basic.jfr
M/Workbench for M/TEXT 6.26 10

Introduction
Entry Explanation
By default, JFR writes data to the ./log directory (SerieM/workbench/log).
If this directory does not exist or is not writable, M/Workbench cannot
start. This can happen if you have configured a different directory for
the wb logging appender in the wb.ini file. Make sure that the directory
specified here under filename matches the directory specified under
[Logging|Appender|wb|options] File in the wb.ini file.
-XX:StartFlightRecording=disk=false,dumponexit=true,
filename=./log/recording-basic.jfr
-XX:FlightRecorderOptions Additional options for the Java Flight Recorder (JFR) diagnostic tool
Individual values:
• memorysize: The total storage capacity used to store JFR data, in
bytes. It indicates the amount of data that is cached before being
written to the disk (Default: 30M).
-XX:FlightRecorderOptions=memorysize=30M
2.5.1 Language of the M/Workbench Interface
You can also set the language of the M/Workbench interface in the configuration file
workbench.ini. To set the English language, for example, write the following two lines at the
beginning of the Ini-file:
-nl
en_GB
..
..
The following languages are available for the Workbench user:
• cs_CZ
• de_DE
• en_EN or en_GB
• fr_FR
• it_IT
• nl_NL
Alternative:
• Insert the following two lines at the end of the Ini-file:
-Duser.language=en
-Duser.country=UK
• The dialog language of the M/Workbench interface can also be controlled via the
language settings of the operating system, but will then apply for all software.
M/Workbench for M/TEXT 6.26 11

Introduction
2.6 Calling M/Workbench
M/Workbench is started via the program workbench.exe. Subsequently, the workspace must be
specified, in which the storage of the projects takes place.
To be able to work with M/Workbench, you need the individual license key license.xml,
which must be located in the directory of M/Workbench.
Important: In future versions, the license file must be available as a resource in the
Configuration project and deployed to the server. At startup, M/Workbench checks
whether this is already the case. If applicable, a dialog offers to copy the file accordingly.
You can download this license file via our support portal Jira. The file has a limited
validity period, i.e. it must be renewed annually. Before the expiration date, you will
receive a corresponding notice:
If M/Workbench does not start, check whether the directory used to store JFR analysis data
exists and is writable (see Section 2.5, “M/Workbench Configuration file”). The workbenchc.exe
program writes additional data to the console, which you can use to identify the source of the
problem.
2.6.1 Changing the path of the license file
By default, the M/Workbench license file is located in the same directory as workbench.exe. The
path can be changed via the kwsoft.env.license system property. The property can be set with the
line -Dkwsoft.env.license=<license file location> in workbench.ini.
If the <license file location> value contains the ${version} string, it will be replaced by the major
and minor version numbers of M/Workbench. This allows, for example, storing licenses for
different versions in subdirectories and accessing them via a configuration entry that does not
change across different versions. For example, place the license file in \\myserver\kwsoftLicenses
\6.26\License.xml and reference it with:
-Dkwsoft.env.license=\\myserver\kwsoftLicenses\${version}\License.xml
2.7 Improve performance
The following measure may significantly improve the startup time of M/Workbench under certain
circumstances:
• Skip the Microsoft Defender exclusion check at startup. Check the box here:
M/Workbench for M/TEXT 6.26 12

Introduction
• Regular saving: Save your work frequently to avoid data loss and performance drops.
• Window management: Avoid opening too many windows at the same time to reduce memory
consumption and increase clarity.
• Project selection: Only relevant projects: Only include those projects or repositories in your
workspace that are currently required for development.
• Deactivate projects: Close projects that are not required so that they are not included in the
build process (context menu of the project in the Project Explorer: Close project).
• Monitoring and management of the working memory: Activate the heap status in the
M/Workbench settings to keep an eye on the current memory usage of the JVM (Window - User
preferences - General - Show heap status).
Manual memory release: Temporary memory peaks can be cleaned up manually using the
dustbin symbol in the heap status display.
• Recommended hardware:
RAM: For smooth operation, especially with extensive workspaces, 10 to 16 GB RAM should be
planned for.
Processor: A multi-core processor with a medium to high clock rate (e.g. Intel Core i5 or i7
from 2.2 GHz) is recommended in order to process computationally intensive processes
efficiently.
Screen resolution and monitor size: A minimum resolution of 1920x1080 ensures a clear
display. A monitor from 24 inches offers sufficient space for the editor, project explorer and
other windows.
Storage medium: An SSD (Solid State Drive) is strongly recommended as it enables
significantly faster loading times and better overall system performance.
M/Workbench for M/TEXT 6.26 13

3. Perspectives and Views in
M/Workbench
The appearance of M/Workbench can be flexibly adapted to the needs and working methods
of the user. For this purpose, the various functions such as file and repository organization,
editors, data view and many other function groups are arranged in draggable areas. Usually, the
open files are arranged in the middle area in so-called editors, while other tools are displayed on
the left, right and below the editors in so-called views. You can change the size and position of
the views and editors by dragging sliders between the areas with the mouse or by dragging the
respective tabs at the top to a different position with the mouse.
3.1 Perspectives
The arrangement of views and editors in the interface is stored in a so-called perspective. A
perspective consists of a complete set of views, editors, menu bars and toolbars. It bundles views
that are frequently needed in a particular work situation. Perspectives can be saved and restored
to provide the elements needed for common work situations. Thus, you can switch between
different perspectives to get a working environment adapted to the situation.
Perspectives are largely configurable and the adaptation of the current perspective is
automatically saved by M/Workbench and restored the next time you switch to this perspective.
3.1.1 What Perspectives have been pre-defined in
M/Workbench?
The program comprises the following perspectives:
• a developer perspective for M/TEXT Classic
• a developer perspective for M/TEXT TONIC
• a server perspective (M/TEXT Servers)
• an M/USER perspective (M/USER)
• and an Eclipse debug perspective (DEBUG)
• a PCL viewer (M/View for PCL), which displays PCL files, commands and fonts used
• an AFP-Viewer (See separate product description 'M/View for AFP')
When the program is started, the M/TEXT perspective will be opened by default.
3.1.1.1 The developer perspective
The M/TEXT administrator tailors the M/TEXT perspective to the needs of project development.
The developer perspective is available for both M/TEXT CLASSIC and M/TEXT TONIC.
M/Workbench for M/TEXT 6.26 14

Perspectives and Views in M/Workbench
The following provides a short explanation for some of the relevant views in each perspective.
Special views are listed separately. (See Section 3.1.1.1.1, “The developer perspective M/TEXT
Classic” and Section 3.1.1.1.2, “The developer perspective M/TEXT TONIC”)
View Functions
Project explorer An overview of all defined projects, its sub-folders and components in
this work section.
Properties The properties of the currently marked component are defined here.
M/TEXT/Data Models In a treeview you see which models are available in which projects.
From this view you can drag&drop data models directly to a model
form or a model dialog.
M/TEXT/M/TEXT configuration The current settings in mtext.conf.xml are displayed. Under "Active
Environment," you can select the environment for which you want to
view the current M/TEXT configuration. Environment-specific variables
are resolved for each selection and affect the result. (see ???). Double-
clicking opens the configuration at the currently selected position.
After making changes to server-specific property files
named <ServerName>.<Product>.conf.properties, or after
switching the active environment, you must revalidate the
configuration files (using the Validate option in the context
menu).
M/TEXT/Project dependencies The references of the currently selected project to other projects or
project resources are shown in a treeview.
M/TEXT/Reference Hierarchy For some resources (eg. template) there is a context menu option
"open reference hierarchy". With this option you get to see in a
treeview which resources (models, data models, ...) are used by this
resource.
The Reference Hierarchy corresponds to the content of the
"Used Resources" list of the "Overview" tab.
Errors Error messages, warnings and information are shown here.
3.1.1.1.1 The developer perspective M/TEXT Classic
For the perspective M/TEXT Classic there are the following additional relevant views:
View Functions
M/TEXT/Syntax-Tree Overview of the code for the active element (model, form, or document
template), displayed as a tree structure. Double click on an element
within the syntax tree to highlight the relevant area within the code.
M/TEXT/Test cases List of test cases defined for document template that is currently
active.
3.1.1.1.2 The developer perspective M/TEXT TONIC
For the perspective M/TEXT TONIC there are the following additional relevant views:
View Functions
Data This view is used to display and manage the data defined in the current
element and the defined test cases.
M/Workbench for M/TEXT 6.26 15

Perspectives and Views in M/Workbench
3.1.1.2 The server perspective M/TEXT Servers
The M/TEXT Servers perspective is the interface between M/Workbench and runtime
environments. It is used for general administration tasks, e.g. used by the administrator to
activate packets.
For more information about resource management in the MTEXT resource store, refer
to the manual ' Ressource management in Serie M/ '.
The perspective comprises the following views:
View Functions
Folders List of folders in the M/TEXT user interface of the environment and the
associated documents; all activated M/Workbench projects and the
associated resources.
A search dialog for searching for folders can be called up via the
context menu or <Ctrl + F>.
Documents A list of documents of the M/TEXT editor folder currently marked in the
folder tree, as well as its status.
User rights Rights of users or roles for individual folders (see Section 4.6, “User
and Role Rights for the M/TEXT Editor Folder”).
Packages Overview of all activated packets
Server All servers defined via the server descriptors. Server name and
description are shown in the way that they have been saved in the
database (see "Server Configuration" in the manual ' Ressource
management in Serie M/ ').
Server Info Information about the configuration and status of the selected server.
M/Workbench for M/TEXT 6.26 16

Perspectives and Views in M/Workbench
Information about the server currently used and its database will be provided via the
MXCSServerInfo database table.
3.1.1.3 The user administration perspective M/USER
The M/USER perspective is used to administrate users in M/TEXT and M/OMS. It offers the
following views:
View Functions
Companies List of defined firms and departments for user administration. Mark a
department in order to show the assigned users in the user view.
Folders List of folders in the M/TEXT user interface of the environment and the
associated documents; all activated M/Workbench projects and the
associated resources. (The folders are administrated in the M/TEXT
Servers Perspective).
A search dialog for searching for folders can be called up via the
context menu or <Ctrl + F>.
Users List of users and their 'personal details'.
Roles List of roles in which diverse rights (attributes) can be summarised.
Attributes List of attributes via which the rights are distributed.
User rights Rights of users or roles for individual folders (see Section 4.6, “User
and Role Rights for the M/TEXT Editor Folder” ).
System Configuration Special administrator settings (see Section 4.7, “Configuration of the
System” ).
Properties You can edit the values of the currently selected elements in the
properties view (e.g. companies, departments or users).
You will find more information about how to use the M/USER perspective in Chapter 4,
The M/User Plug-in.
M/Workbench for M/TEXT 6.26 17

Perspectives and Views in M/Workbench
3.1.1.4 The debug perspective DEBUG
The DEBUG perspective is used to diagnose, find and remove errors in the M/TEXT environment.
Amongst others, it comprises the following views:
• Debug: The debug run is executed. In the view you see which element is checked andif the
debug refers to preview or to explain.
• Variables: This view shows all valid variables and variable values at the very position of the
model code.
• Breakpoints: In the model source you can define breakpoints in the source via the context
menu that is opened on the left bar of the code view. At these positions the debug run is
interrupted.
• Code, Editor of the currently opened resource.
• Outline: For xml files such as mtext.conf.xml or moms.conf.xml an outline of the elements is
displayed.
• Console: An explain of preview of a model are displayed under Console together with the
messages defined under .DEBUG (<message>), messages with the parameter ERROR are shown
in red color.
Further information on debugging can be found in the manuals for the text
administration (M/TEXT TONIC or M/TEXT Classic).
3.1.2 Administrating Perspectives
The M/TEXT perspective will be shown by default. There are two ways to open more perspectives:
Choose Window – Open perspective in the menu or the symbol right side of the M/Workbench
toolbar.
M/Workbench for M/TEXT 6.26 18

Perspectives and Views in M/Workbench
3.1.2.1 How to switch between perspectives ?
Click on the Perspectives tab at the top right in M/Workbench, e.g.
3.1.2.2 How to configure a perspective
To configure a perspective go to Window – Perspective – Customize perspective. Or right mouse click
on an active perspective, e.g. Customize Option
The Customize perspective dialog will be opened:
You can allocate sub-items to individual menus under Shortcuts.
In the sub-menu File – New it is possible, using the available options, to directly start
the assistant for creating TONIC document templates and TONIC layout packets in the
TONIC perspective.
You can activate pre-defined command groups via the check boxes under Action Set Availibility:
M/Workbench for M/TEXT 6.26 19

Perspectives and Views in M/Workbench
• Select a command group to display, on the right, which commands for this command group
will be inserted in detail in the menu bar and/or the symbol bar.
• In the interface, activate the command group via the check box.
3.1.2.3 How to save a perspective
To save a perspective go to Window – Save as Perspective. Or right mouse click on the tab of an
active perspective, e.g. , Save as... option.
The following dialog will be opened:
• If you enter a new name, the settings will be saved as a new perspective.
M/Workbench for M/TEXT 6.26 20

Perspectives and Views in M/Workbench
• If you select a name from the list, the stored list will be overwritten by the current settings.
3.1.2.4 How to reset a perspective
To reset a perspective go to Window – Reset Perspective. Or right mouse click on the tab of an
active perspective, e.g. , Reset … option.
• Confirm in order to activate the default settings for the perspective.
3.1.2.5 How to close a perspective
Choose Window – Perspective – Close Perspective. Or right click on the icon of a active perspective,
e.g. , and choose Close.
3.2 The Views
Several views form a perspective, whereby each view covers a part of the functionality of the
perspective.
Documents, models, forms, variables and the like are part of developing of an M/TEXT
project. The M/TEXT perspective therefore possesses these individual views which
altogether make it possible to develop a project completely.
The following view directories are available under the menu item Window – Show view:
M/Workbench for M/TEXT 6.26 21

Perspectives and Views in M/Workbench
A number of general views are defined in M/Workbench. In the M/TEXT section, you will find the
views that were specifically developed for M/Workbench.
In the menu, the views that are currently open will be shown above the directories and
are themselves inactive in the directories.
The following table provides an overview of some views.
View Functions
General Here an overview only of Eclipse views. You will find more
information under http://www.eclipse.org/documentation/.
(in extracts)
M/Workbench for M/TEXT 6.26 22

Perspectives and Views in M/Workbench
View Functions
• Bookmarks: Bookmarks within the projects will be listed. A
description, the affected resources and the project path of
each bookmark will be shown.
• Classic search: A standard dialog to search for documents
and files will be opened. You can also call up the dialog using
the icon.
• Console: This view shows what programs would usually
output on the console of the operating system.
• Error: Error Messages, warnings and informations are issued
• Internal Web Browser
• Markers: All elements that still need processing will be
listed (e.g. tasks or errors in the syntax). A description, the
affected resources and the project path of each marking will
be shown.
• Navigator
• Palette: This view is dependent on the context. It shows the
available objects, e.g. the various field types for the model
dialog in the model designer; the forms that can be inserted
in a form in the form designer.
• Progress
• Project explorer: The projects of the work section and its
resources will be shown in a directory tree.
• Properties: Define properties of the currently marked object
in this view.
• Search: The search results of the general search will be listed
together with path, document names and number of hits.
• Tasks: All the tasks or bugs to be removed, which were
defined in models with the .TODO comment or .FIXME
comment instruction, will be listed in this view. These
instructions apply only to M/Workbench; they will be ignored
completely during runtime.
Debug All views to diagnose, find and remove errors in the M/TEXT
environment.
You will find more information under Section 3.1.1.4,
“The debug perspective DEBUG”.
M/OMS • Stack: This view shows:
• the extensions involved in processing the stack
• the times at which they are called and
• any dependencies to existing or newly created resources.
You can find additional information in the section
"Stack pass visualizations and the extensions they
use" in the manual 'Configuring and Administrating
of M/OMS'.
• Stack cascades: This view graphically displays the individual
dependencies or the start behavior of stacks in hierarchical
order.
M/Workbench for M/TEXT 6.26 23

Perspectives and Views in M/Workbench
View Functions
Detailed information can be found in the chapter
"Graphical representation of stack configurations"
in the manual Configuring and Administrating of M/
OMS'.
M/TEXT All views in the development context of M/Workbench.
For more information see under Section 3.1.1.1, “The
developer perspective ”, Section 3.1.1.2, “The server
perspective M/TEXT Servers” and Section 3.2.1, “The
'Styles and Layouts' View”.
M/USER All views in the context of the user authorisation and
administration within M/TEXT.
For more information see Section 3.1.1.3, “The user
administration perspective M/USER”.
Views for version administration The views offered here depend on the version administration
system and the plug-in you are using. e.g. For the SubVersion,
these are among others:
• SVN Annotate: This view shows comments about a file that
is saved in the version administration system. Mark the file
and select Team – Show comments in the context menu.
• SVN Properties: The names and values of properties will be
shown.
• SVN Repositories: The available repositories of the version
administration system will be shown. However, you can
create new ones.
Team The following views are available for administrating versions of
Eclipse:
• History: The history of a document, model, variable ... will be
shown.
• Synchronize
XML Here you can find helpful views for working with XML files.
3.2.1 The 'Styles and Layouts' View
The Styles and Layouts ´ view provides an overview of the styles and layouts available for the
document or project. It is also simple to edit styles and layouts, or create new ones, using this
view.
Select Window – Show view – Other – M/TEXT – Styles and Layouts from the menu to open the view.
The editor provides the two tabs Style (Default) and Layout that show all styles and layouts of the
entire project of the ones of the currently active resource.
M/Workbench for M/TEXT 6.26 24

Perspectives and Views in M/Workbench
Use the button to switch between styles/layouts of project or selected resource.
3.2.1.1 Editing Layouts and Styles via Properties
In the Properties view selected style/layout properties can be edited.
Simply click on the selected attribute ('redColor') within the Properties area to highlight
it. There, you can change the value ('blue'). The attribute that has been changed will be
displayed in bold in the Styles and Layouts view. At the same time, the change is entered
into the Editor ('#direct debit') and into the resource where the layout has been defined
(('#DOCUMENT_DEFAULTS').
Save the resource with the changed attribute
( Save changed models).
M/Workbench for M/TEXT 6.26 25

Perspectives and Views in M/Workbench
3.2.1.2 Defining Styles and Layouts via Document Editor
The Document Editor has a direct connection to the Styles and Layouts view:
• If you highlight a paragraph within the document, the relevant layout or paragraph template
will be selected in the view.
• Paragraph layouts can be edited directly in the Document Editor: To do this, activate the
icon Enable Editing in document editor, before adjusting any properties belonging to the
highlighted paragraph. Once complete, the paragraph template that has been altered is
displayed in italics in Styles and Layouts. The paragraph template is saved using the option
Apply changes to style in the context menu.
3.2.1.3 More Functions
Function Description
Create new style/layout
in menu bar and context menu
In the following menu, you can add an additional template to the
current resource's basic paragraph template, or that of another
resource.
This is also true for creating a new layout.
Delete Style/Layout
in menu bar and context menu
Undo / Redo The <Ctrl + Z> and <Ctrl + Y> shortcuts are supported.
The activities within the Styles and Layouts view can be
undone back to the moment that the view was opened. This
includes the changes, save, and deletion procedures for
different resources.
3.2.2 The View Dictionary Enhancement Suggestion
The view Dictionary Enhancement Suggestion contains the words suggested by the text editors for
inclusion in the extension list for the spell check dictionaries (mspell.exceptions_<language>.xml).
Select from the menu Window – Show View – Other... – M/TEXT – Dictionary Enhancement Suggestion,
to open the view.
The following registers are configured:
• User
M/Workbench for M/TEXT 6.26 26

Perspectives and Views in M/Workbench
• Suggested word
• Language
• Comment
• Date
• State (open, included, rejected)
The following functions are available via the buttons:
•
Rebuild spell check dictionaries in the Configuration project
•
Include all selected suggestions for dictionary enhancements in dictionaries
•
Reject all selected suggestions for dictionary enhancement
•
Refresh (F5 key)
•
Show open requests
•
Show rejected requests
•
Show included requests
3.2.2.1 Include a suggestion in dictionaries
To include a suggestion for dictionary enhancements, proceed as follows:
1. Open the view Dictionary Enhancement Suggestion.
2. Place the mouse pointer on the line with the corresponding entry.
Multiple selections are also possible.
3. Select from the context menu Include suggestion. Alternatively, click on the corresponding
button in the button bar.
M/Workbench for M/TEXT 6.26 27

Perspectives and Views in M/Workbench
3.2.2.2 Reject a suggestion for dictionary enhancement
To reject a suggestion for dictionary enhancements, proceed as follows:
1. Open the view Dictionary Enhancement Suggestion.
2. Place the mouse pointer on the line with the corresponding entry.
Multiple selections are also possible.
3. Select from the context menu Reject suggestion. Alternatively, click on the corresponding
button in the button bar.
3.2.2.3 Rebuild spell check dictionaries
The included suggestions are added to the expansion list for the spelling dictionaries
(mspell.exceptions_<language>.xml) by generating the spell checker dictionaries.
Proceed as follows:
1.
Click the button for generating spell check dictionaries in the Configuration project.
2. Synchronize your Workspace.
M/Workbench for M/TEXT 6.26 28

Perspectives and Views in M/Workbench
You have regenerated the spell check dictionaries and synchronized the workspace.
M/Workbench for M/TEXT 6.26 29

4. The M/User Plug-in
4.1 Overview
The M/USER perspective is used to centrally administrate user profiles and control access rights
to all Serie M/ products.
With the introduction of metadata, the meaning of M/USER has changed in
M/Workbench: The definition of users and the compilation of roles is used for the
targeted assignment of templates and models, which in turn imply the distribution of
responsibilities. Information on the use of metadata can be found in the manuals 'M/
TEXT TONIC - Text administration' and 'M/TEXT Classic - Text administration'.
The fixed personal data of individual users are compiled under Companies, and supplemented
by special attributes and roles, in which the users are assigned decisive properties, rights and
competencies for their particular company.
The program encompasses the following data sections:
• Companies and departments. You will find more information under Section 4.2, “Companies
and Departments”.
• Users. You will find more information under Section 4.3, “The Users”.
• Roles are fixed attribute groups that can be assigned in their entirety to users. You will find
more information under Section 4.5, “M/User Roles”.
• Attributes – used to allocate rights and competencies. They are defined freely and later
assigned to users and roles. You will find more information under Section 4.4, “M/User
Attributes”.
• User rights for separate runtime folders are defined via this tab.
• Editorial rights specifies whether a user can see and edit a project folder in M/TEXT TONIC
Content Hub.
• Content Hub VCS configuration: The Git hosting platforms and repositories accessed by
M/TEXT TONIC Content Hub in Git mode are stored here. Further information can be found in
the manual M/TEXT TONIC Content Hub - Installation and Configuration
• System configuration (only if you have administrator rights): You will find more information
under Section 4.7, “Configuration of the System”.
The user data are lodged on the server. There has to be a server connection in order
for you to view and edit the data (CONNECT option in the context menu of the SERVER
view).
M/Workbench for M/TEXT 6.26 30

The M/User Plug-in
Notes:
Within the register USER RIGHTS (Column: User or role name), USERS, ROLES and
ATTRIBUTES, under the list, there is a filter for targeted selection of entries; '*' and '?' are
supported.
All changes in the M/USER plugin are identified by an asterisk * in front of the changed
element and bold letters until they are saved.
The Folders view is used to administer the runtime folders, projects and favorites.
Favorites folders can also be renamed in the Folders view.
In M/TEXT Classic, there is an auto-import function that loads personal favorites from
property files and saves them in the database if the database does not yet contain any
personal favorites for the current user. It may happen that the favorites are recreated
when the client is restarted after renaming the personal favorites folder.
4.2 Companies and Departments
M/User provides you with an overview of the organisation of your enterprise. The employees
assigned to the marked organisational unit are shown in the right half of the window.
4.2.1 Creating and Administrating Companies
1. Select superior company
2.
Click or use the context menu of the Companies view, Add Company option
A *New company will be inserted in the companies tree.
4.2.1.1 Naming a company
1. Select *New company
2. In the Properties view, enter a name under the Name property
M/Workbench for M/TEXT 6.26 31

The M/User Plug-in
The name of the company will be inserted in the companies tree.
4.2.1.2 Describing a company
1. Select *New company
2. Add a description of the company under Description in the Properties view
4.2.1.3 Deleting a company
1. Select company
2.
Click or use the context menu of the Companies view, Delete option
The company provided it has not been assigned other companies, departments or users will be
removed from the companies tree.
4.2.2 Creating and Administrating Departments
1. Select superior company or department
2.
Click or use the context menu of the Companies view, Add Department option
A *New department will be inserted in the companies tree.
4.2.2.1 Naming a department
1. Select *New department
2. Enter a name under the Name property in the Properties view
The name of the department will be inserted in the companies tree.
M/Workbench for M/TEXT 6.26 32

The M/User Plug-in
4.2.2.2 Describing a department
1. Select *New department
2. Add a description of the department under Description in the Properties view
4.2.2.3 Deleting a department
1. Select department
2.
Click or use the context menu of the Companies view, Delete option
The department provided it has not been assigned other departments or users will be removed
from the companies tree.
4.3 The Users
4.3.1 Creating a user
1. Select department
2.
Click (in the Users view) or us the context menu of the Users view, Add Users option
The new user will be inserted in the Users view. Use the Properties view to assign the user the
following information and values:
• Basic data: These are personal and contact data, absences and details about the validity
period of the user rights. You will find more information under Section 4.3.2, “Base Data of the
User”.
• Attributes that are assigned to the user. You will find more information under Section 4.3.3,
“Attributes of the User”.
• Roles that are assigned to the user. You will find more information under Section 4.3.4, “Roles
of the User”.
• M/TEXT rights that are assigned to the user. These are partly covered by the attributes, which
automatically adjust themselves to the settings under M/TEXT. You will find more information
under Section 4.3.5, “M/TEXT Values of the User”.
4.3.1.1 User as Test User
This option allows to execute the "testing of rights" within M/Workbench (eg. test of defined
field types). To do so the data of the defined test user are provided to the internal data model
$currentUser when testing documents in M/Workbench.
M/Workbench for M/TEXT 6.26 33

The M/User Plug-in
• Without test user there are just a few data from the Windows login available (like eg.
LoginId).
• To define a test user a server has to be connected. The test user then will be cached
in M/Workbench and the data are available even if there is no connection to a server.
Select a user in the list and use the context menu of the Users viewand select the option Use a test
user.
The user can immediately be used as test user. He will also be added to the Test users view which
is also saved als testusers.xml file in the Configuration project:
Here, you find all the users that have been declared to be a test user.
• Use the option SET AS CURRENT of the context menu to declare the user being the current test
user.
• You can also use the context menu to remove a user from the test user list.
4.3.1.2 Deactivating a user
It is possible to temporarily deactivate a user. The user and all the associated data and rights are
thus rendered inactive. In contrast to the delete function, the user is retained within the system
and can be reactivated at any time.
Select active user in the list and click (in the Users view) or use the context menu of the Users
view and select the Deactivate option
Use the icon in the USERS view to determine whether deactivated users are
displayed in the list.
4.3.1.3 Activating a user
A deactivated user, whose data and rights have been saved in the database, can be reactivated.
Select deactivated user in the list and click (in the Users view) or use the context menu of the
Users view, Activate option
Check whether deactivated users are displayed ().
M/Workbench for M/TEXT 6.26 34

The M/User Plug-in
4.3.1.4 Exporting selected users
All selected user definitions can be exported from the user list as an XML file.
Select all users that you want to export. In the context menu of the Users view select the option
Export selected users.
A standard export dialog will be opened.
Select a directory where you wish to save the XML file and confirm.
The XML file will be stored in the defined directory. The data will also remain in the user list of the
USERS view.
4.3.1.5 Deleting a user
User definitions with all the associated data and rights can be deleted definitively from the
database.
Select a user and click or use the context menu of the Users view, Delete user option.
The user definition will be removed from the list.
You will find information about the temporary deactivation in the Section 4.3.1.2,
“Deactivating a user” section.
4.3.1.6 Copy a user
User definitions can be duplicated, which simplifies the creation of multiple user definitions with
similar settings.
Select a user and click or use the context menü of the Users view, Copy user option.
4.3.2 Base Data of the User
The user list contains the basic data of the user from the name section and from other contact
information.
Enter the basic data via the Properties view.
Select a user and open Base data of the Properties view (double click).
M/Workbench for M/TEXT 6.26 35

The M/User Plug-in
Name and Login ID must be stated in order for the user data to be saved.
Property Explanation
Absence Periods, in which the user is not present. State the dates of the first and last
days of absence. By default, the current date will be suggested in support. You
can also enter manually a reason for the absence.
Validity The user data can have a time restriction, e.g. when an intern works at the
company for a number of months only. User data do not have a time restriction
by default. The current date is set as the time limit. You can keep this setting or
change it by stating the valid date format.
Names The First Name field is optional; you have to fill the Name and Login ID fields
in order for the user data to be saved.
The GUID will be set automatically. You can copy it using the context menu.
Security The Password appears in coded form, i.e. cannot be read on the screen.
Other Info Reports to User: The current user informs the users selected here about his/
her activities. Click on the field with the left mouse key to display and select
from the defined users.
Language: Click on the field with the left mouse key to display and select from
the languages. The selected language will be set as the dialog language for the
Serie M/ products – provided it is available. Otherwise, the default language
(German) will be used as the dialog language.
Vertreter: In this dialog, individual proxy users can be assigned to the user.
M/Workbench for M/TEXT 6.26 36

The M/User Plug-in
4.3.3 Attributes of the User
The attributes have to be defined. You will find more information under Section 4.4, “M/
User Attributes”.
Define the attributes to be assigned to a user via theProperties view.
4.3.3.1 Adding attributes
Select a user and open Attributes of the Properties view. Click or use the context menu, Add
item option.
The Select attributes dialog will be opened.
• Select one or more attributes and confirm with OK.
Besides the free attributes of the list, only the default attributes listed under
Section 4.4.4, “The Default Attributes for M/OMS and M/TEXT in Detail ” are relevant.
The attribute will be taken over into the attribute list of the user. The value of the attribute is
established in another step (see Section 4.3.3.3, “Assigning an attribute value”).
4.3.3.2 Displaying the list of attributes
M/User attributes are defined in various sections (e.g. authorisation or configuration setting) and
sorted according to the product.
You can choose whether the names of the attributes and their values are displayed in a simple
list or whether the directory tree of the attributes is also displayed.
Click in the icon bar of the Atributes window.
M/Workbench for M/TEXT 6.26 37

The M/User Plug-in
4.3.3.3 Assigning an attribute value
In general, attribute values are assigned automatically to users too when roles are distributed.
If you wish to customise this value individually, you can do that here under the attribute
properties of the user.
Prerequisite: The user has received the relevant User can overwrite authorisation via the
context menu.
4.3.3.4 User may overwrite
Part of the role definition is made up of the values of the attributes that make up a role. You can
use this option to overwrite these values for a particular user.
Use the context menu, User can overwrite option
4.3.3.5 Removing an attribute
To remove an attribute, select it in the list and click or use the context menu, Remove item
option. Attributes that the user has inherited from a role cannot be deleted.
You can only select the entry itself and not any superior directory. The directory will be
deleted automatically when all the entries it contains have been deleted.
4.3.4 Roles of the User
Prerequisite:
The roles have to be defined. You will find more information under Section 4.5, “M/User
Roles”.
Define which roles are assigned to a user via the Properties view.
1. Select user
2. Open Roles of the Properties view (double click)
M/Workbench for M/TEXT 6.26 38

The M/User Plug-in
4.3.4.1 Adding a role
1. Select user
2. Open Roles of the Properties view
3.
Click or use the context menu, Add item option
The SELECT ROLE dialog will be opened.
• Select one (or more) roles and confirm your selection with the OK button.
The role will be taken over in the role list of the user.
The value of the attribute within the role is part of the role definition.
You will find more information about theUser can overwrite option in the Section 4.3.3.4,
“User may overwrite” section.
4.3.4.2 Removing a role
Select a role in the list and click or use the context menu, Remove entry option.
4.3.5 M/TEXT Values of the User
In this tab, you can define special settings for user authorisations when running M/TEXT.
When you configure the M/TEXT rights, the assigned attribute values will automatically be
adjusted in the Attributes of the user tab. The following table shows the attributes that have been
assigned to a particular right.
If you change the Default setting by clicking the checkbox, the user-specific right will be listed in
bold letters. To restore the default setting again you can use the button.
M/Workbench for M/TEXT 6.26 39

The M/User Plug-in
Property Explanation
Document admin The user may execute all document-related actions in the server
perspective of M/Workbench (unlock, delete and print).
Server connection in M/Workbench=True
Assigned Attribute:
DocumentAdmin=Yes
Package admin The user may activate packages.
Server connection in M/Workbench=True
Assigned Attribute:
PackageAdmin=Yes
User rights admin The user may execute all M/User-related actions (e.g. modify user
attributes, add users and assign rights to folders/documents).
Server connection in M/Workbench=True
Assigned Attribute:
UserRightsAdmin=Yes
Use client API The user may log onto the client part of the M/TEXT Java API, so that
he/she can use the editor via the API. He/She can therefore execute
edit, explain, preview and print locally.
M/Workbench for M/TEXT 6.26 40

The M/User Plug-in
Property Explanation
Assigned Attribute:
UseClientApi=Yes
Use server API The user may log onto the server part of the M/TEXT Java API. He/She
can therefore execute all actions via the API – except edit, explain,
preview and print locally.
Assigned Attribute:
UseServerApi=Yes
For more information see the M/TEXT Java-API chapter of the
manual "M/TEXT Interfaces".
Server connect from The user can connect to the selected server via M/Workbench.
M/Workbench
Assigned Attribute:
UseControlCenter=Yes
Use M/TEXT GUI The user may user the standalone editor.
Access via the client API is permitted.
Assigned Attribute:
ManageOfflinePrinting=Yes
Manage offline printing This right applies to the offline client and determines whether the user
may delete print jobs during the synchronisation process.
Assigned Attribute:
UseControlCenter=Yes
Use editorial interface This right determines whether the user may use the Content Hub
editing system.
Assigned Attribute:
UseContentHub=Yes
4.4 M/User Attributes
By attributes, we mean special characteristics via which you can describe employees in the
context of the company. You can access these characteristics when you, say, wish to assign
specific authorisations and competencies for the Serie M/ products.
You can define attributes freely or access predefined attributes to configure and distribute rights.
Roles can be made up of certain combinations of attributes that apply to a number of
employees. These attribute combinations are assigned in their entirety to employees, so
allocating individual attributes and their values is unnecessary.
You will find more information under Section 4.5, “M/User Roles”.
M/Workbench for M/TEXT 6.26 41

The M/User Plug-in
4.4.1 Free and Default Attributes
You can define attributes freely (see Section 4.4.3.1, “Creating attributes”).
Default attributes are also at your disposal to configure and allocate rights. These default
attributes are imported along with imported M/USER data (see Section 4.8.1, “Importing M/User
Data”).
Within the framework of configuring rights for M/TEXT, the default attributes are predefined in
the CONFIG and RIGHTS folders. You cannot edit them for the most past, but you can customise
some of them for individual projects. (Attributes that can be edited are marked in the
following).
You will find more information about default attributes under Section 4.4.4, “The
Default Attributes for M/OMS and M/TEXT in Detail ”.
4.4.2 Attribute Dictionaries
Both the individually defined and the default attributes are administrated in the ATTRIBUTE view.
They work in the same way but are shown differently: the default attributes are shown as inactive
(grey), since their definitions may only be changed in the individual M/TEXT rights section.
4.4.2.1 Creating an attribute dictionary
1. Select folder in the Attribute view
2.
Click or use the context menu, Add dictionary option
3. Select *New folder under directory selected beforehand
M/Workbench for M/TEXT 6.26 42

The M/User Plug-in
4. Enter the folder name under NAME in the PROPERTIES section
The name of the directory is not case sensitive.
5. Enter the description of the folder under DESCRIPTION in the PROPERTIES section
Use the PROPERTIES view also when you wish to change the definition of the directory
later.
4.4.2.2 Deleting an attribute dictionary
Select folder in the Atribute view and click or use the context menu, Delete item option.
4.4.3 Creating and Administrating Attributes
Attributes are created in the attribute dictionaries and then defined in detail via the properties.
4.4.3.1 Creating attributes
Select directory in the Attribute view and click or use the context menu, Add attribute option.
The attribute is added to the directory as a *New attribute.
4.4.3.2 Defining attributes
The attribute is defined in the PROPERTIES view (double click) whereby the validity, name,
description and type of the attribute are stated:
Define the attribute values and allocate the attributes to users or roles via the USERS or
ROLES view.
M/Workbench for M/TEXT 6.26 43

The M/User Plug-in
Property Value / Explanation
Misc In addition to the name, you can give the attribute a description.
Names A name of your choice.
We recommend that you define a meaningful name.
Attribute names are not case sensitive.
Other Info / Type Choose from a list to assign the attribute type. The default value is BOOLEAN.
• Character sequence: any character string
• Integer: integer
• Boolean: yes / no
• Date: date entry
• Currency: currency entry with 4 places after the decimal point
• Integer section: sequence of integers (e.g. 2-4)
• Date section: a time period (e.g. 01.10.2010 - 31.10.2011)
• Currency section : ordered section of currency entries (e.g. 100,- to 1.000,-)
• Character sequence section: several ordered character strings (e.g. A-Z)
• Character sequence list: several unordered character strings (e.g. '123',
'1-100', 'rxw')
• Integer list: unordered integers (e.g. 7, 3, 6-8 13)
• Boolean list: several values (e.g. yes, yes, no, yes)
• Date list: several date entries (e.g. 01.05.2010, 20.06.2008, 07.03.2011)
• Currency list: several currency entries (e.g. 10,-; 50,- to 100,-; 25,-)
• Blob: File, whose content is saved as a binary character string, e.g. a graphic.
Validity The validity of a role is unlimited by default though it can be restricted for a
period.
4.4.3.3 Moving attributes
You can use the mouse to move attributes in other directories to any level you wish. The
attributes will be removed from the original directory.
4.4.3.4 Deleting attributes
Select attribute in the Attribute view and click or use the context menu, Delete item option.
M/Workbench for M/TEXT 6.26 44

The M/User Plug-in
4.4.4 The Default Attributes for M/OMS and M/TEXT
in Detail
The configuration and rights for M/OMS and M/TEXT are predefined via a limited number of
attributes. By default, all these attributes are set in such a way that the rights for new roles and
users are given.
To simplify rights management, the General folder contains higher-level rights that control
similar functions across different views. For example, the right to export data from individual
tables can be revoked for all tabs/views by setting the right General.ExportData=false.
Please refer to the table to see which specific rights are affected by higher-level rights.
4.4.4.1 M/OMS default attributes
| Folder | Attribute/Explanation | Explanation |
| ------ | --------------------- | ----------- |
M/OMS configuration attributes
| MOMS | MOMSWebGUISettings | Blob in the database, in which the |
| ---- | ------------------ | ---------------------------------- |
settings of the M/OMS Cockpit for
each user is saved.
| MOMS | MOMSWebGUISettings2 | Blob in the database, in which the |
| ---- | ------------------- | ---------------------------------- |
settings of the M/OMS Cockpit for
each user is saved.
| MDO | MDOWebGUISettings | Blob in the database, in which the |
| --- | ----------------- | ---------------------------------- |
settings of the M/OMS Cockpit for
each user is saved.
M/OMS authorisation attributes
| MOMS | MOMSAllowWebGUI        | The M/OMS Cockpit may be used. |
| ---- | ---------------------- | ------------------------------ |
|      | MOMSWebGUIAdminErasers | The ERASER tab may be edited   |
(execution rights).
|     | MOMSWebGUIAdminInputDocs | Editing jobs can be adjusted (e.g. |
| --- | ------------------------ | ---------------------------------- |
split again, output).
|     | MOMSWebGUIAdminLogs | Only allow authorised users to |
| --- | ------------------- | ------------------------------ |
download log files.
|     | MOMSWebGUIAdminRuntime | Active stacks (batch or online) can |
| --- | ---------------------- | ----------------------------------- |
be edited (e.g. stop, start again).
|     | MOMSWebGUIAdminSplitDocs | M/OMS parameters may be |
| --- | ------------------------ | ----------------------- |
adapted on the SPLITLIST tab.
|     | MOMSWebGUIAdminStackRun | Already processed stack runs can |
| --- | ----------------------- | -------------------------------- |
be administrated on the STACKRUN
tab (e.g. print collect file, delete
stack).
|     | MOMSWebGUIAdminStackStart | You can start stacks with this |
| --- | ------------------------- | ------------------------------ |
attribute under START STACK.
| MDO | MDOAllowWebGUI | The M/OMS DO Cockpit may be |
| --- | -------------- | --------------------------- |
used.
| ActiveStacks | AllowView | Allows the display of the Active |
| ------------ | --------- | -------------------------------- |
Stacks tab.
Default is Yes
|     | StopStacks | Allows selected active stacks to be |
| --- | ---------- | ----------------------------------- |
stopped.
M/Workbench for M/TEXT 6.26 45

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation |
| ------ | --------------------- | ----------- |
Default is Yes
Enables authorization of:
• StackRuns.StopStacks
| CollectFiles | AllowView | Allows the display of the Collect |
| ------------ | --------- | --------------------------------- |
Files tab.
Default is Yes
Enables authorization of:
• StackRuns.ShowCollectFiles
|     | DeleteCollectFiles | Allows collect printfiles to be |
| --- | ------------------ | ------------------------------- |
deleted.
Default is Yes
Authorization required from:
• General.DeleteCollectFiles
|     | DownloadCollectFiles | Allows the download of collect |
| --- | -------------------- | ------------------------------ |
printfiles.
Default is Yes
|     | EditTableSettings | Allows changing table settings on |
| --- | ----------------- | --------------------------------- |
the Collect Files tab.
Default is Yes
Authorization required from:
• General.EditTableSettings
|     | ExportData | Allows data export. |
| --- | ---------- | ------------------- |
Default is Yes
Authorization required from:
• General.ExportData
|     | PrintCollectFiles | Allows printing of collect printfiles: |
| --- | ----------------- | -------------------------------------- |
Default is Yes
|     | ReprintCollectFiles | Allows reprinting of collect |
| --- | ------------------- | ---------------------------- |
printfiles:
Default is Yes
| Erasers | AllowView | Allows the display of the Erasers |
| ------- | --------- | --------------------------------- |
tab.
Default is Yes
|     | StartCollectFileErasers | Allows stack printfile erasers to be |
| --- | ----------------------- | ------------------------------------ |
started.
Default is Yes
Authorization required from:
• Erasers.StartErasers
• General.DeleteCollectFiles
M/Workbench for M/TEXT 6.26 46

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation                   |
| ------ | --------------------- | ----------------------------- |
|        | StartDocumentErasers  | Allows document erasers to be |
started.
Default is Yes
Authorization required from:
• Erasers.StartErasers
|     | StartErasers | Allows Erasers to be started. |
| --- | ------------ | ----------------------------- |
Default is Yes
Enables authorization of:
• Erasers.StartCollectfileErasers
• Erasers.StartDocumentErasers
• Erasers.StartOnlineErasers
• Erasers.StartStackrunErasers
|     | StartOnlineErasers | Allows online erasers to be started. |
| --- | ------------------ | ------------------------------------ |
Default is Yes
Authorization required from:
• Erasers.StartErasers
|     | StartStackrunErasers | Allows stack run erasers to be |
| --- | -------------------- | ------------------------------ |
started.
Default is Yes
Authorization required from:
• Erasers.StartErasers
• General.DeleteStackRuns
|     | StopAdhocErasers | Allows ad hoc erasers to be |
| --- | ---------------- | --------------------------- |
stopped.
Default is Yes
Authorization required from:
• Erasers.StopErasers
|     | StopErasers | Allows for stopping erasers. |
| --- | ----------- | ---------------------------- |
Default is Yes
Enables authorization of:
• Erasers.StopAdhocErasers
• Erasers.StopOnlineErasers
• Erasers.StopTimedErasers
|     | StopOnlineErasers | Allows stopping online erasers. |
| --- | ----------------- | ------------------------------- |
Default is Yes
Authorization required from:
• Erasers.StopErasers
M/Workbench for M/TEXT 6.26 47

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation                         |
| ------ | --------------------- | ----------------------------------- |
|        | StopTimedErasers      | Allows time-triggered erasers to be |
stopped.
Default is Yes
Authorization required from:
• Erasers.StopErasers
| General | ChangePassword | Allows changing the password. |
| ------- | -------------- | ----------------------------- |
Default is Yes
|     | DeleteCollectFiles | Allows collect files to be deleted. |
| --- | ------------------ | ----------------------------------- |
Default is Yes
Enables authorization of:
• CollectFiles.DeleteCollectFiles
• Erasers.StartCollectfileErasers
|     | DeleteStackRuns | Allows stack runs to be deleted. |
| --- | --------------- | -------------------------------- |
Default is Yes
Enables authorization of:
• Erasers.StartStackrunErasers
• StackRuns.DeleteStackRuns
|     | EditTableSettings | Allows changing the table settings |
| --- | ----------------- | ---------------------------------- |
of the tabs.
Default is Yes
Enables authorization of:
• CollectFiles.EditTableSettings
• InputDocs.EditTableSettings
• SplitDocs.EditTableSettings
• StackRuns.EditTableSettings
• UserSettings.EditTableSettings
|     | ExportData | Allows data export. |
| --- | ---------- | ------------------- |
Default is Yes
Enables authorization of:
• CollectFiles.ExportData
• InputDocs.ExportData
• SplitDocs.ExportData
• StackRuns.ExportData
|     | PreviewDocs | Enables document preview. |
| --- | ----------- | ------------------------- |
Default is Yes
Enables authorization of:
• InputDocs.PreviewDocs
M/Workbench for M/TEXT 6.26 48

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation |
| ------ | --------------------- | ----------- |
• SplitDocs.PreviewDocs
|     | ShowDeactivatedCtrls | Controls the display or hiding of |
| --- | -------------------- | --------------------------------- |
controls for which the user does
not have rights.
Default is Yes
| InputDocs | AllowView | Allows the display of the Input |
| --------- | --------- | ------------------------------- |
Documents tab.
Default is Yes
|     | EditTableSettings | Allows changing the Table Settings |
| --- | ----------------- | ---------------------------------- |
on the Input Documents tab.
Default is Yes
Authorization required from:
• General.EditTableSettings
|     | ExportData | Allows data export. |
| --- | ---------- | ------------------- |
Default is Yes
Authorization required from:
• General.ExportData
|     | PreviewDocs | Enables document preview for |
| --- | ----------- | ---------------------------- |
processing jobs.
Default is Yes
Authorization required from:
• General.PreviewDocs
|     | ResplitDocs | Allows processing orders to be split |
| --- | ----------- | ------------------------------------ |
again.
Default is Yes
|     | StartInstantStacks | Allows stacks to be started. |
| --- | ------------------ | ---------------------------- |
Default is Yes
| SplitDocs | AllowView | Allows the display of the Split List |
| --------- | --------- | ------------------------------------ |
tab.
Default is Yes
|     | EditParameterValues | Allows changing document |
| --- | ------------------- | ------------------------ |
parameters with on the Split List
tab.
Default is Yes
|     | EditTableSettings | Allows changing table settings on |
| --- | ----------------- | --------------------------------- |
the Split List tab.
Default is Yes
Authorization required from:
• General.EditTableSettings
|     | ExportData | Allows data export. |
| --- | ---------- | ------------------- |
Default is Yes
M/Workbench for M/TEXT 6.26 49

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation |
| ------ | --------------------- | ----------- |
Authorization required from:
• General.ExportData
|     | PreviewControljobs | Allows previewing of collect |
| --- | ------------------ | ---------------------------- |
printfiles.
Default is Yes
|     | PreviewDocs | Allows document preview of the |
| --- | ----------- | ------------------------------ |
control job or a document preview
interpreted with the control job of
the split target.
Default is Yes
Authorization required from:
• General.PreviewDocs
|     | ShowSiblings | Allows sibling documents to be |
| --- | ------------ | ------------------------------ |
displayed.
Default is Yes
|     | StartInstantStacks | Allows instant stacks to be started. |
| --- | ------------------ | ------------------------------------ |
Default is Yes
| StackRuns | AllowView | Allows the display of the Stack Runs |
| --------- | --------- | ------------------------------------ |
tab.
Default is Yes
|     | DeleteStackRuns | Allows stack runs to be deleted. |
| --- | --------------- | -------------------------------- |
Default is Yes
Authorization required from:
• General.DeleteStackRuns
|     | EditStackrunParameters | Allows editing of stack run |
| --- | ---------------------- | --------------------------- |
parameters.
Default is Yes
|     | EditTableSettings | Allows changing the table settings |
| --- | ----------------- | ---------------------------------- |
on the Stack Runs tab.
Default is Yes
Authorization required from:
• General.EditTableSettings
|     | ExportData | Allows data export. |
| --- | ---------- | ------------------- |
Default is Yes
Authorization required from:
• General.ExportData
|     | ResetSplitDocs | Allows stack runs to be split again. |
| --- | -------------- | ------------------------------------ |
Default is Yes
|     | ShowCollectFiles | Allows collect files to be viewed. |
| --- | ---------------- | ---------------------------------- |
Default is Yes
Authorization required from:
M/Workbench for M/TEXT 6.26 50

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation |
| ------ | --------------------- | ----------- |
• CollectFiles.AllowView
|     | StopStacks | Allows stopping of active stacks. |
| --- | ---------- | --------------------------------- |
Default is Yes
Authorization required from:
• ActiveStacks.StopStacks
StartStack AllowStackDocumentPreview Allows the preview of the
documents to be processed.
Default is Yes
|     | AllowView | Allows the display of the Start |
| --- | --------- | ------------------------------- |
Stacks tab.
Default is Yes
|     | EditDocumentSelection | Allows editing of document |
| --- | --------------------- | -------------------------- |
selections.
Default is Yes
|     | StartStacks | Allows stack runs to be started. |
| --- | ----------- | -------------------------------- |
Default is Yes
|     | StopTimedStacks | Allows time-triggered stack runs to |
| --- | --------------- | ----------------------------------- |
be stopped.
Default is Yes
SystemSettings AllowQuarkusProperties Allows viewing of Quarkus
configuration properties.
Default is Yes
|     | AllowQuarkusSensibleData | Allows sensitive data to be viewed |
| --- | ------------------------ | ---------------------------------- |
within the Quarkus configuration
properties.
Default is Yes
|     | AllowView | Allows the display of the Settings - |
| --- | --------- | ------------------------------------ |
System Settings tab.
Default is Yes
|     | ChangeLogLevel | Allows the log level to be changed. |
| --- | -------------- | ----------------------------------- |
Default is Yes
|     | DownloadConfigXml | Allows the configuration XML to be |
| --- | ----------------- | ---------------------------------- |
downloaded.
Default is Yes
|     | DownloadConfigXmlWithEnv | Allows the configuration XML to |
| --- | ------------------------ | ------------------------------- |
be downloaded with environment-
specific values.
Default is Yes
|     | DownloadLogs | Allows the download of log files. |
| --- | ------------ | --------------------------------- |
Default is Yes
| UserSettings | AllowView | Allows the display of the Settings - |
| ------------ | --------- | ------------------------------------ |
User Settings: tab.
Default is Yes
M/Workbench for M/TEXT 6.26 51

The M/User Plug-in
| Folder | Attribute/Explanation | Explanation                         |
| ------ | --------------------- | ----------------------------------- |
|        | EditTableSettings     | Allows to change the table settings |
in the tab. Settings - User Settings: .
Default is Yes
Authorization required from:
• General.EditTableSettings
|     | EditUserSettings | Allows the user settings to be |
| --- | ---------------- | ------------------------------ |
changed.
Default is Yes
4.4.4.2 M/TEXT default attributes
| Folder | Attribute | Explanation |
| ------ | --------- | ----------- |
M/TEXT configuration attributes
MText DaemonClientJMSSubscriberId If set, the attribute value is used by
the Daemon Client as "Subscriber
ID" when registering into JMS
notification service.
In other words, applications can
use the value specified in the
attribute to open the Daemon
Client for a given user.
|     | HomeFolder | M/TEXT folder that is opened when |
| --- | ---------- | --------------------------------- |
the program is started. You can
state the start folder when defining
users and roles.
|     | VCSPassword | Coded password to log into the |
| --- | ----------- | ------------------------------ |
version administration system.
|     | VCSUserName | User name to log into the version |
| --- | ----------- | --------------------------------- |
administration system.
M/Workbench for M/TEXT 6.26 52

The M/User Plug-in
| Folder | Attribute | Explanation |
| ------ | --------- | ----------- |
M/TEXT authorisation attributes
| MText | ContentHub | AssignToMe, ResolveConflicts, |
| ----- | ---------- | ----------------------------- |
SourceEditing, Tenants, and
| (see Section 4.3.5, “M/TEXT Values |     | VCSConfig define settings     |
| ---------------------------------- | --- | ----------------------------- |
| of the User” )                     |     | specifically for M/TEXT TONIC |
Content Hub users. Further
information can be found in the
manual M/TEXT TONIC Content Hub -
Installation and Configuration'.
|     | DocumentAdmin | The role or user may execute all |
| --- | ------------- | -------------------------------- |
document-related actions in the
M/Workbench server perspective
(unlock, delete and print).
|     | FavoritesAccess | When defining users and roles on |
| --- | --------------- | -------------------------------- |
the M/TEXT tab, you can determine
access to favourites: Full access,
no access or read only.
For more information
see the manual Ressource
management in Serie M/.
|     | ManageOfflinePrinting | The role or user is allowed |
| --- | --------------------- | --------------------------- |
to modify the list of printed
documents when synchronizing the
offline client to the server.
|     | PackageAdmin | The role or user may activate |
| --- | ------------ | ----------------------------- |
packages.
|     | UseClientApi | The role or user may log onto |
| --- | ------------ | ----------------------------- |
the client part of the M/TEXT Java
API, in order to use the editor via
the API. Edit, explain, preview
and printing locally can thus be
executed.
|     | UseContentHub | Determines whether a user |
| --- | ------------- | ------------------------- |
can use Content Hub. Further
information on all attributes and
user management for M/TEXT
TONIC Content Hub can be found
in the manual 'M/TEXT TONIC
Content Hub - Installation and
Configuration'.
M/Workbench for M/TEXT 6.26 53

The M/User Plug-in
| Folder | Attribute        | Explanation                       |
| ------ | ---------------- | --------------------------------- |
|        | UseControlCenter | The role or user can be connected |
to the selected server via
M/Workbench.
|     | UseMTextGui | The role or user may use the |
| --- | ----------- | ---------------------------- |
standalone editor.
|     | UserRightsAdmin | The role or user may execute all |
| --- | --------------- | -------------------------------- |
actions regarding M/User (e.g.
modify user attributes, add users
and assign rights to folders/
documents).
|     | UseServerApi | The role or user may log onto the |
| --- | ------------ | --------------------------------- |
server part of the M/TEXT Java API,
and can thus execute all actions
via the API – except edit, explain,
preview and print locally.
Folders/<Folders of the user _rights User right for the individual folders
| interface> |          | of the user interface.       |
| ---------- | -------- | ---------------------------- |
|            | folder-1 | General access rights to the |
M/TEXT folders.
You cannot start M/TEXT
without this right.
4.5 M/User Roles
Roles are groups of predefined attributes with attribute values.
It is not seldom that a multitude of attributes, in the same combination and with the same value,
have to be assigned to a number of employees. These attributes can be combined in roles and
then assigned to an employee as a collection of attributes with values.
Roles allow you to work more rationally and provide greater clarity in administrating
rights.
M/User roles are administrated via the ROLES view of the M/USER perspective.
4.5.1 Role Directories
Roles are created and administrated in the roles directories of the M/USER ROLES view.
M/Workbench for M/TEXT 6.26 54

The M/User Plug-in
4.5.1.1 Creating the role dictionary
1. Select folder in the Roles view
2.
Click or use the context menu, Add dictionary option
3. Select *New dictionary under the dictionary selected beforehand
4. Enter the folder name under NAME in the PROPERTIES section
Role names are based on the functions of the individual roles, i.e. the role names
indicate the settings involved.
The name of the directory is not case sensitive.
5. Enter the description of the new dictionary under DESCRIPTION in the PROPERTIES section
Use the PROPERTIES view even if you wish to change the definition of the dictionary
later.
4.5.1.2 Deleting the role dictionary
Select folder in theRoles view and click or use the context menu, Delete option.
M/Workbench for M/TEXT 6.26 55

The M/User Plug-in
4.5.2 Creating and Administrating Roles
Roles are created in the roles directories and then defined in detail via properties. Attributes,
users and M/TEXT settings are also allocated to roles via the PROPERTIES view (double click).
4.5.2.1 Creating roles
Select directory in the Roles view and click or use the context menu, Add role option.
The role will be inserted in the directory as a *New role.
Roles called in the M/TEXT model language are subject to a couple of naming
restrictions. Their name may not contain the following characters:
<blank> , * < > ) { } [ ] ! ? " + - : ; / % = ^ ' ` & <tab> <nbsp>
For more information about accessing M/USER roles via Data Provider see M/TEXT
Classic - Text administration", in the "Available M/USER data" chapter.
.
There are four tabs in the PROPERTIES view that you can use to define the role:
• Base data: Here, state validity, name and description of the role (see Section 4.5.2.2, “Defining
base data of the role”).
• Users: Here, select the users to whom the role should be assigned. (Otherwise, you can also
assign the role via the ROLES tab of the user.) (see Section 4.5.2.3, “Defining users with the
role”).
• Attributes: Here, assign attributes and attribute values to the role (see Section 4.5.2.4,
“Defining attributes for the role”).
• M/TEXT: Here, define the M/TEXT settings for the role – they will be taken over in the
configuration of the attributes (see Section 4.5.2.6, “Defining M/TEXT settings for the role ”).
4.5.2.2 Defining base data of the role
M/Workbench for M/TEXT 6.26 56

The M/User Plug-in
Property Value / Explanation
Tab: Base data
Misc In addition to the name, you can give the role a description.
Names A name of your choice.
We recommend that you define a meaningful name.
Role names are not case sensitive.
Validity The validity of a role is unlimited by default though it can be restricted
for a period. The current date is set as the period limit. You can keep
this setting or change it by stating the valid date format.
4.5.2.3 Defining users with the role
Tab: Users
Defining the user to whom the role will be assigned
Add user Function call:
•
• Context menu, ADD ITEM option
A list of users defined in M/User will be opened from
which you can select one or more names.
Click on in the menu bar of the SELECT
USERS dialog in order to show the users
sorted according to companies and
departments.
Delete user Function call:
•
• Context menu, REMOVE ITEM option
The marked user(s) will be removed from the list.
User can overwrite Function call:
Context menu, USER CAN OVERWRITE option
The attribute values, defined within the role, may be
adjusted individually for this user.
M/Workbench for M/TEXT 6.26 57

The M/User Plug-in
4.5.2.4 Defining attributes for the role
By default, every role has the default M/TEXT rights, as listed under Section 4.5.2.6, “Defining
M/TEXT settings for the role ”.
These settings can, however, be specified in greater detail.
Context menu, User can overwrite option
4.5.2.5 Defining attribute values for the role
The definition of the role includes not only attributes but also concrete attribute values. These
values are defined via the properties of the allocated attributes.
Depending on the attribute type, values are suggested, manually entered or defined via a dialog.
4.5.2.6 Defining M/TEXT settings for the role
As with the definition of a user, the basic settings for the use of M/TEXT assign a role full access
to all central functions.
Define the M/TEXT settings of the roles via check boxes on the properties tab. Default settings
are shown below:
M/Workbench for M/TEXT 6.26 58

The M/User Plug-in
You will find more information about the meaning of the individual options and relevant
attributes in the Section 4.3.5, “M/TEXT Values of the User” section.
4.5.2.7 Moving roles
You can use the mouse to move roles in other directories to any level you wish. The roles will be
removed from the original directory.
4.5.2.8 Deleting roles
1. Select role in the Roles view
2.
Click or use the context menu, Delete option
4.6 User and Role Rights for the M/TEXT
Editor Folder
Basically, you have to assign rights so that you can administrate and edit the folders and
assigned documents in the M/TEXT editor. Assign rights within the framework of the USER
RIGHTS in the M/TEXT server perspective. The assignment of rights is based on the roles
rights and user rights as defined in M/User. Conversely, folder rights that are defined here for
individual users or roles will be taken over in the attribute list of the user or the role in M/User.
M/Workbench for M/TEXT 6.26 59

The M/User Plug-in
In M/User the folder structure will be shown at the same time in the rights
administration window, attributes will be stored under the name „_rights“.
The following rules apply to the assignment and transfer of rights:
• If rights have been defined for a superior folder, they will automatically be transferred to the
subordinate folder (bequeathed).
• If you change individual rights at a subordinate level, the „bequeathing“ will be lifted and all
individual rights have to be re-assigned.
The following shows the list of rights for the folder currently selected in the directory tree of the
M/TEXT editor.
The first column shows whether the rights have been taken on from the superior folder.
Possible options here are Inherited or Not inherited.
The origin of the user rights can be
• a role
• a user or
• a role that was tailored to a specific user.
4.6.1 Adding user rights
1. Select a folder in the FOLDERS view and
2.
click on , to assign the rights to the folder to another user or role.
Add user access rights option in the context menu
4.6.2 Removing user rights
1. Select a folder in the FOLDERS view and
M/Workbench for M/TEXT 6.26 60

The M/User Plug-in
2.
click on , to revoke the rights to the folder from a user or a role.
Remove access rights option in the context menu
If you have deleted a user or role from the list and add it to the list again, you have to
add all the individual rights again.
4.6.3 Defining user rights
1. Select a folder in the Folders view and
2. a user or a role under User rights.
3. Open the Properties view via the menu command Windows – Show View – Other – General –
Properties.
All the possible folder rights for documents and folders are shown in the Properties column.
Here, you also define whether a user/role has the right to unlock documents of this
folder in M/Workbench (see the manual "Ressource management in Serie M/", chapter
"Unlocking documents").
The Value column indicates whether the user/role has the right (YES/NO). The folder rights for
new users and roles are set at Yes by default.
Don't forget to save the user right changes with <Ctrl + S>.
The following matrix displays user rights as defined via folder-1. (See Section 4.4.4.2, “M/TEXT
default attributes”).
M/Workbench for M/TEXT 6.26 61

The M/User Plug-in
4.6.4 Refreshing user data in M/User
You can transfer to M/User any changes to user data you have made in M/Workbench.
1. Selecting and Starting a Server
2. Context menu – Refresh M/USER data
4.6.5 Setting the columns of the USER RIGHTS view
You can tailor the columns of the view.
1.
Click on in the icon bar of the view and
2. select Column settings.
The following columns are available:
4.6.6 Setting filters for the USER RIGHTS view
You can determine who is shown in the list.
1.
Click on in the icon bar of the view and select Show.
M/Workbench for M/TEXT 6.26 62

The M/User Plug-in
2. Here, you can select or de-select
4.7 Configuration of the System
You need administrator rights to view or edit settings in the system configuration of the
M/User perspective.
The SYSTEM CONFIGURATION view allows you to use superior settings in the configuration of
individual M/_ SERIES products.
The various setting possibilities are shown in the following graphic. A short description of the
currently marked field is shown below the list. You may enter values in the right-hand column of
the list. A dialog corresponding to the value type is at your disposal to assist with entering your
values.
If you wish to change the M/User authentification for the M/TEXT Editor use the
DefaultLogin entry of the ENGINE section. (The entries PasswordDuration,
PasswordHistoryDeep, PasswordMinimumLength and PasswordWarnInterval
are not yet supported.) For more information consult the chapter "M/USER Windows
Authentification" in the manual "Serie M/ Configuration Files".
M/Workbench for M/TEXT 6.26 63

The M/User Plug-in
4.8 Global M/USER Functions in the
SERVERS View
Within the SERVERS view M/User data can be imported and refreshed. Furthermore the current
user can change his password for the server connection.
M/Workbench for M/TEXT 6.26 64

The M/User Plug-in
4.8.1 Importing M/User Data
In case you would like to take on existing M/USER data for your system, you can use the import
function to import data from an XML file.
The data can relate to the entire data stock of an M/USER installation (companies, departments,
users, attributes and roles – as well as their combinations).
1. Open M/User perspective
2. Connect to a server in the Servers view
3. Context menu of the Servers view, Import M/User data option
4. In the default open dialog, select an XML file with the M/User data
5. Open button
The M/User data will be transferred to the COMPANIES view and the USERS list.
This function can also be executed via the command line. To do so, call class
de.kwsoft.mtext.tools.muser.MUserImport:
MUserImport <user> <password> <XML M/User File> [<options>]
Possible options are:
-cleanDB: Flag indicating that the current content of the M/User database should be
deleted.
4.8.2 Refreshing M/User Data
Select this option to validate changes in the M/User data immediately.
1. Open M/User perspective
2. Connect to a server in the Servers view
3. Context menu of the Servers view, Refresh M/User data option
You will get the message: Request to update the data successfully sent. The updated data will be
transferred to the server and are valid immediately.
The external (standalone) application M/USER ADS/LDAP Synchronisation can be used
to import user data from other systems to M/USER. These data will automatically –
without any manual refresh – be synchronized with the M/USER data in M/Workbench.
4.8.3 Changing the User Password
In the SERVERS view each user with a server connection can change his password.
1. Open theServers view
2. Log in on a server
3. Context menu of the ServersS view, option Change password
M/Workbench for M/TEXT 6.26 65

The M/User Plug-in
4. Define the new password and confirm
For the purposes of data protection, the standard registration is immediately following
the change the first usage.
M/Workbench for M/TEXT 6.26 66

5. Operating Serie M/ With Multiple
Clients
The Serie M/ can be operated in a multi-client capable manner. Dependent on the organizational
requirements, a variety of operational modes may be used:
• One separate M/TEXT and M/OMS instance per client.
• A separate M/TEXT instance for each client and a shared M/OMS instance for all clients.
• A shared M/TEXT and M/OMS instance for all clients.
In operational modes in which multiple clients are operating within a single instance, it may be
necessary to separately manage client-specific templates and resources. This separation is done
using differing namespaces, realized via client-specific projects with a unique client prefix in the
project name. By creating appropriate project hierarchies, it is nonetheless possible to share
resources between clients using shared base projects.
The client-specific prefix, to be used by the client's template administrators when creating new
projects, is defined in the M/Workbench configuration file wb.ini in the M/Workbench directory /
ini:
[M/TEXT]
Mandator=<mandator prefix>
The prefix cannot contain the following characters: "/", "\" and ":".
M/Workbench for M/TEXT 6.26 67

Part II Configuration

6. Serie M/ Configuration
M/Workbench also serves as a place to maintain and administer configurations for existing
M/TEXT, M/OMS, and M/OMS DO runtime environments.
Basic definitions, such as connection settings for the servers, standard system languages, date
and time formats, number representation, fonts to be used, parameters for set renderers, and
stack definitions are defined in the graphic editors. Just like other resources, these configuration
files are managed within projects and transferred to the server via repository synchronization.
6.1 Welcome Dialog
The welcome dialog of M/Workbench allows a first configuration of the workspace. This dialog
opens automatically when M/Workbench is started for the first time. Later you can access the
dialog via the option Help - Welcome.
You can execute the following actions via the Welcome screen:
Create standard configuration: The standard project Configuration will be created. All the
configuration settings for all associated projects will be made in
it.
The Configuration project is created as a library project (see
section "Application and Library Project" in the manual '
Ressource management in Serie M/ '). All the projects of the
work section, which access the settings in this project, have to
be connected with the Configuration project via the PROJECT
REFERENCES.
The default configuration, which is created via
the Welcome dialog, is adapted to the start-
M/Workbench for M/TEXT 6.26 69

Serie M/ Configuration
up framework for M/TEXT TONIC. Simpler
example configuration files mtext.conf.xml and
moms.conf.xml can alternatively also be included in
the configuration project via File - New or File - Import
respectively.
This manual only deals with mtext.conf.xml, that
is the configuration of the M/TEXT application.
Configuration of M/OMS and M/OMS DO is discussed
in the relevant administration manuals for those
products.
Due to the interdepencies between
the moms.mdo.conf.xml and
moms.mdo.providers.conf configuration files these
are manually created. For more information please
consult the chapter "Installation and Configuration of
M/OMS DO" of the manual "Installation Guide".
Create sample project: The sample projects Demo_ and Bsp_ are created. The Demo_
projects are based on the standard configuration and reference
the Framework project.
If you wish, you can create sample projects here as visual aids
for an own application. The M/TEXT TONIC sample projects are
described in the 'M/TEXT TONIC - Text administration' manual.
Connect to version control system: The Serie M/ resources (templates, models, configuration
files, ...) are managed in a version management system. You
can use this function to load the Workspace from the version
management system when setting up M/Workbench for the
first time.
Information on activating and configuring this
function can be found in Section 2.5, “M/Workbench
Configuration file” (especially the parameter -
Dkwsoft.env.checkout.conf in the file workbench.ini).
Further information on resource management with
the Serie M/ can be found in the manual Ressource
management in Serie M/.
6.2 The Configuration Project
For each workspace there is exactly one project Configuration, which contains the central
configuration settings for all projects.
Like any M/TEXT project, this project must be synchronized with the server so that all resources
are available on the server.
M/Workbench for M/TEXT 6.26 70

Serie M/ Configuration
The created directories as well as available resources are adjusted to the starter
framework and are used there. The meaning of the individual files is explained in the
documentation available in the workspace.
6.2.1 The Components of the Configuration Project
In the Configuration project, the following central components of the configuration are managed,
among others:
Configuration files Explanation
mtext.conf.xml This is the general configuration file, in which all central configuration settings
are saved (e.g. general configuration, configuration of the formatter, the
renderer, the destinations).
You will find more information under Chapter 7, The M/TEXT
Configuration File.
moms.conf.xml This is the comprehensive configuration file for M/OMS. All central
configuration settings are saved here (e.g. general configuration, time formats,
stacks, stack extensions, splitter configurations, preview formats ...).
You will find more information in the manual "Configuring and
Administrating of M/OMS".
M/Workbench for M/TEXT 6.26 71

Serie M/ Configuration
Configuration files Explanation
This is the comprehensive configuration file for M/OMS DO. All central
moms.mdo.conf.xml configuration settings are saved here (e.g. general configuration, configuration
of mail service providers and price lists).
You can find more information in the manual 'M/OMS Dispatch
Optimizer' (MOMS_DO_Administration_De.pdf, only available in
german).
Server-specific There can also be server-specific configuration files with the name
configuration files <servername>.serverconfig (e.g. demo.serverconfig), in which the descriptors
for a server are lodged.
You will find more information under Section 6.5, “Server
Configuration”.
Exception tables of the The XML name given here refers to the German exception table. Other
spell check. exception tables for other languages and countries are also available on
request.
You will find more information in the manual 'M/TEXT Classic - Text
administration' and Configuring the Spell Check.
Files for configuring the M/TEXT TONIC: default.editor.layout.xml (User Editor configuration),
user interface editor.layout.modifications.xml (changes to User Editor configuration for
specific projects), default.portal.layout.xml (standard interface configuration),
default.contenthub.layout.xml (Content Hub interface configuration). You
can find more information in the section “Configuring the Editor” in the manual
'M/TEXT TONIC - Text administration' or in the section "Customize user interface"
in the manual 'M/TEXT TONIC Content Hub - Installation and Configuration'.)
For M/TEXT Classic: editor.ui.layout.xml, preview.ui.layout.xml,
documentlist.ui.layout.xml: Files for configuring the user interface - for the
editor, the preview and the document list respectively. (You will find more
information under Section 6.3.1, “Create configuration files” and in the section
"Create layout files for the user interface configuration" in the manual 'M/TEXT
Classic - Text administration'.
Collection for user The file data-node-subtypes.conf.xml contains default settings for user
defined data types defined data types. Data model nodes can reference one of these data types
from any project as a Subtype and adopt the default settings. You can create the
file via the menu File – New – Other... – M/TEXT Data Modelling – Data Types.
6.3 Administrating the Configuration Files
Via the Welcome dialog, the Configuration project is automatically created with the configuration
files. The configuration created via the Welcome dialog is tailored to the startup framework.
However, additional configuration files can also be created or imported.
A configuration editor is available for the configuration files. You can make settings in the
graphical editor on the Design tab or directly in the XML code.
6.3.1 Create configuration files
The configuration files of the Serie M/ can also be created under the menu item File – New –
Other.
M/Workbench for M/TEXT 6.26 72

Serie M/ Configuration
The configuration files created in this way may differ from the files created via the Welcome
dialog. If you want to use the starter framework with the sample projects, create the default
configuration via Help - Welcome.
This manual deals specifically with the M/TEXT configuration file (see Chapter 7, The
M/TEXT Configuration File). Renaming the configuration files, e.g. for test reasons, is
possible. However, please note that only the respective original name is applied for a
synchronization.
6.4 Troubleshooting after Configuration
Various causes in M/Workbench can lead to e.g. warnings being issued or errors occurring. These
are already recognizable in the project explorer of M/Workbench, where you are informed about
errors or warnings by small overlays at the resource names.
M/Workbench for M/TEXT 6.26 73

Serie M/ Configuration
A warning for a project resource is marked by default by a yellow triangle with exclamation mark,
an error by a red square with white 'x'. A user-controlled markup is possible via Window - User
Preferences under General - Appearance - Deactivate decorations for labels, e.g. if other plugins
display markers at the same position. (See also chapter "Dealing with errors" in the manual
'M/TEXT Classic - Text Administration').
6.4.1 View configuration details
To view the configuration details, open Help - About M/Workbench from the menu and select the
Installation Details button.
The dialog M/Workbench Installation Details opens:
It includes the following tabs:
• Installed software: list of installed software, with the possibility to update, uninstall and
retrieve general, copyright and license agreement information.
• Installation protocol: Installation details
• Features: Separately installed features with provider, version and ID
• Plug-ins: Separately installed plug-ins with provider, version and ID
• Configuration: Configuration log
6.5 Server Configuration
Servers are announced in M/Workbench via server descriptors. For this purpose, an XML
<servername>.serverconfig file is saved for each server.
Server descriptors do not have to be activated.
6.5.1 Creating a Server Descriptor
Mark a project and choose File – New – Other – M/TEXT Configuration – Server.
M/Workbench for M/TEXT 6.26 74

Serie M/ Configuration
Fields Explanation
Container We recommend saving the container in the Configuration project, where it can
be accessed by all projects. It is also possible to define separate servers for
individual projects.
File name Name of the new M/TEXT server
This name must match (case sensitive) the name ...
• that you see in the M/TEXT server perspective in the SERVER
view once a connection has been created in Connection Status
(Connected to "<server name>"),
• and with the name with which you designate the server's
properties file (<servername>-moms.conf.properties) (see
Section 6.5.3, “Server Specific Properties”).
Description The description will appear during activation in order to clearly identify the
server (see section "Trigger of repository synchronization via M/Workbench" in
the manual 'M/Workbench PART 2 - Administration and Design' ).
Package numbering You can also define a Package numbering. This is useful if you use different
servers for different contexts (e.g. development -> 10.0.0.n, quality assurance ->
20.0.0.n, production -> 30.0.0.n). (You will find more information in the Serie M/
Concepts manual (SerieM_Konzepte_De.pdf, in german). You can define the
same number range for all servers if you prefer to work without number
ranges.
Server type This is where you designate the server type. You can select from:
Select JBoss 7 to configure WildFly settings.
URL connection Connection URL to connect to the selected server.
M/Workbench for M/TEXT 6.26 75

Serie M/ Configuration
Click on Finish to create the server descriptor for the M/TEXT server. The serverconfig file will be
opened.
6.5.2 The *.serverconfig File
The server descriptor definition file *.serverconfig contains all the necessary information for
connecting to the Serie M/ server.
In addition to metadata (name, description), the connection URL to the server is entered here as
well as additional classes for SSO authentication (e.g. login provider for SSO) and additional JAX-
RS filters. Optionally, OpenID Connect can be used and configured for authentication.
Fields Explanation
Connection URL URL to be used to establish a connection to the M/TEXT server.
Example: http://localhost:8080
JAX-RS component Enables the addition of additional JAX-RS components that are registered
before each REST communication request (see https://docs.oracle.com/
javaee/7/api/javax/ws/rs/core/Configurable.html#register-java.lang.Class-). This
feature is typically used in connection with SSO.
The internal communication module uses the Jersey Client, which has some
built-in features and filters to support BASIC and DIGEST authentication.
You will find an example component class after assembly in the directory
TARGET\bin\mtext-examples\CSProxyRestAuthentication.
Login provider Optional specification of a login provider for login and authentication
Fields Explanation
useOidc true|false: Flag that specifies whether an OIDC identity
provider should be used for REST communication.
M/Workbench for M/TEXT 6.26 76

Serie M/ Configuration
Fields Explanation
endpointUri URL under the key “authorization_endpoint”, which can be
determined by calling <base URL of the OIDC server>/.well-known/
openid-configuration
tokenUri URL under the key “token_endpoint”, which can be determined
by calling <base URL of the OIDC server>/.well-known/openid-
configuration
redirectUri URL des Moduls M/TEXT Internal Connector, usually<Basis-URL
des M/TEXT Servers>/mtext-internal-connector
clientId Client ID within the OIDC server.
secret Secret assigned to the client ID (optional) in the OIDC server.
accessCode Parameter in the HTTP response of the OIDC server that
contains the authorization code for the user, which is used in
further communication. When using OIDC, this entry has the
fixed value code.
Install your own REST request filter or login provider
All servers for which a server descriptor has been defined within the workspace are
displayed in the server perspective. Use the name to distinguish between the different
servers. Further information can be found in Section 3.1.1.2, “The server perspective
M/TEXT Servers”.
You can integrate your own login provider or JAX-RS component classes into
M/Workbench by having the assembly process integrate them into the custom
connector. Further information can be found in the section "Installing your own REST
request filter or login provider" in the manual 'Installation Guide'.
6.5.3 Server Specific Properties
If there are a number of servers available, then individual parameters in the system
configuration can be declared as server (or environment) specific settings.
There are two possibilities:
1. Server specific variant for mtext.conf.xml (M/TEXT only)
In addition to mtext.conf.xml, serverspecific mtext.conf.xml's can also exist. They are named as
follows:< serversystemname >-mtext.conf.xml. At runtime, both the general mtext.conf.xml
and server specific mtext.conf.xml, which represents the current server system, are taken
into account.
This is useful, for example, if server specific destinations are required: Destination
X, for which the renderer part is defined in the common mtext.conf.xml, and then
(different) post processors in a server specific mtext.conf.xml defined for Test and/
or Prod. Another use case is if destinations are required that need only exist on
one server system.
2. Moving configuration parameters to server specific property files (M/TEXT, M/OMS,
M/OMS DO)
Values from certain configuration file parameters can be stored in sever specific property
files or Ini files. The syntax for these 'outsourced' values is "config-param:<name>".
M/Workbench for M/TEXT 6.26 77

Serie M/ Configuration
At runtime, the outsourced value is first searched for in the current Ini file. If it is not
present there, it is searched for in the server specific property file (e.g. <serversystemname>-
moms.conf.properties).
The parameter's format within the property file is name=value.
In the Ini file, the search takes place
• in the section [mtextConfigParams] for M/TEXT configuration parameters
• in the section [M/OMS] for M/OMS configuration parameters
• and in the section [M/OMS DO] for M/OMS-DO configuration parameters.
This mechanism only works for certain environment related configuration
parameters. These parameters all have the option "Change to environmentally
specific parameter" on offer in the graphic Designer's context menu.
• The file name for the file output postprocessor in M/TEXT is (<post-
processor:output-file>)
• for M/OMS it is, for example <collectRootFoldername=config-
param:collectRootFoldername>
• in M/OMS DO, the parameters <Configuration:resourceDestination> (data
output target) and <Configuration:jobsRootFolderName> (root folder for the
output documents) can be defined as server specific parameters.
The following proceding follows from this:
• First, the environment specific parameters are defined within the configuration files as such
(see Section 6.5.3.1, “Defining environment specific parameters”.
• They are then extracted from mtext.conf.xml and moms.conf.xml and entered into the
server specific property files (see Section 6.5.3.2, “Creating server specific property files”).
Alternatively, they can be entered into the server.ini.
6.5.3.1 Defining environment specific parameters
The parameters to be set as environment specific parameters are defined in mtext.conf.xml and
moms.conf.xml, although in this case the environment is understood to be an M/TEXT database,
for which a server name is assigned when the spreadsheet is created (e.g. development, text or
production).
1. Open a configuration file, e.g. moms.conf.xml
2. Focus the value field for the configuration parameter, e.g. Root folder for stack print files
3. Context menu, option Change to environment specific parameter
This option is only available for variables that can be set as environmentally
specific. To reset an environmentally specific variable as a fixed value, select the
option Reset to value in the context menu.
Environmentally specific variables are presented as follows in design mode:
M/Workbench for M/TEXT 6.26 78

Serie M/ Configuration
In the code, the prefix "config-param:" is entered before the value:
6.5.3.2 Creating server specific property files
In order to be put into use, environment specific parameters must be extracted and saved to
server specific property files.
1. Select the Configuration project
2. Context menu, option New – Server specific configuration parameters
3. Choose the desired parameter file:
<servername> is the name given to the logical server network when creating the
Serie M/ database. This name can be found in the Serie M/ database descriptive
data record in the spreadsheet MXCSSERVERINFO, column SISERVER (see
Section 6.11, “Database Table MXCSServerInfo”). It can subsequently be changed
using SQL script.
4. Copy all variables declared as environmentally specific from the code in the
mtext.conf.xml, moms.conf.xml and moms.mdo.conf.xml to the newly created file and
expand the variable with a value valid for the special server.
5. In addition to this, you must, for each parameter, paste a line to the file using the following
values<parameterName>=<value>.
collectRootFolderName=\\opt\\serie-m\Dokumente\\oms\
\collectwork
Please note that on Microsoft Windows, file system paths must be specified with
'\\' (double backslash) instead of a single backslash. Alternatively, the directory
separator "/" (slash) used under Unix can be specified.
6. Save the file.
M/Workbench for M/TEXT 6.26 79

Serie M/ Configuration
7. The properties file will be transferred to the Active Environment list in the Configuration
view. Select one of the available environments. The selection of an Active Environment in
the Configuration view is necessary to provide the required values for the environment-
specific configuration parameters. If this is not done, the validation fails.
• If the configuration files contain environment specific variables, it is important
to note that they will be activated in conjunction with the relevant server specific
property file.
• The values will be validated as the variables are implemented, e.g. individual
parameters are declared as mandatory fields and must be executed in the
properties file.
8. Finally, the configuration files have to be synchronized with the environment specific
parameters and the server specific property files, and the application server has to be
restarted in order to read the new information (see section "Repository Synchronization" in
the manual 'M/Workbench PART 2 - Administration and Design').
9. At runtime the configuration files' environment specific variables are replaced with the
server specific values for the selected environment. These values are also displayed in the
Cockpit under Settings – System settings.
Please note that values will be validated during variable implementation. Individual
parameters are, for example, declared as required fields and must be executed
appropriately in the properties file.
6.5.3.3 Server specific properties in the ini file
In order to allow each node in a cluster to have different values for environment specific
parameters, you can also define the parameter directly in the file server.ini. The values set in
server.ini have priority over the values in the file server.properties.
The name of the environment specific parameter determines which Ini section is searched for a
value.
• If it does not contain a point, the system searches in the respective standard areas of the
products.
• If the name does contain a period, the section is located before the period, and the name of
the entry in server.ini is located after it.
The entry in the server.ini:
[Test]
collectRootFolderName=
Values from the file server.ini are not available in M/Workbench at the time of
configuration.
In order to avoid configuration errors, you can also set a dummy parameter in the
properties files (see Section 6.5.3.2, “Creating server specific property files”). In this
way a concrete value can be made available when testing the M/TEXT or M/OMS
configuration.
M/Workbench for M/TEXT 6.26 80

Serie M/ Configuration
6.6 Configuration of the Software Updates
Software updates can be executed via M/Workbench - either automatically when the programme
is started or manually.
When the M/Workbench programme is started, it checks whether updates are available for the
installed software. If this is the case, you will get a corresponding message.
In order to receive this message, you must have activated the option Automatic updates
in the user data.
You can also call this function manually via Menu – Help – Check for Updates
You can set individual preferences under Window – Preferences – Install – Update:
In the event that compatibility problems arise with the currently loaded Java
®
Development Toolkit (e.g. in the model designer), you can install a JDT from the kwsoft
update site using Help – Install New Software.
6.7 Units of Length for M/TEXT Commands
Numerical data <nn> can be entered using different units of length, for example 5mm.
The unit will be added to the number with no space between the two. Use a dot as decimal
separator.
M/Workbench for M/TEXT 6.26 81

Serie M/ Configuration
The following units are supported:
• mm
• cm
• inch
• pt (1/72 inch)
• mpt (1/1000 pt)
• mgraf (1/100 mm)
If no unit is defined, the default is cm. Within the M/Workbench properties view, the
unit is automatically converted to cm.
6.8 Using rulers
Via View - Ruler a horizontal and a vertical ruler can be displayed in the editor area. The "zero
point" of the rulers is in the top left corner of a current region. The vertical ruler is purely
informative, the horizontal ruler can be used to control the following:
• Tabs: In the upper left corner of the editor area, the tab stop to be placed can be defined by
mouse click. Available are tab stop left ( ), tab stop right ( ), tab stop decimal ( ) und tab
stop centred ( ).
A tab stop is inserted by clicking on the horizontal ruler and can be moved to the desired
position using Drag&Drop. To remove a tab stop, it must be dragged outside the ruler. The
positions are rounded to steps of 2.5 mm.
•
Indents: Via the markings on the horizontal ruler, the entire indent left/right ( ) and the
indent of the first line ( ) of a paragraph or a table cell can be set. The positions are rounded
to steps of 2.5 mm.
•
Table columns: The width of table columns can be changed via the markers ( ) on the
horizontal ruler
6.9 Configuration of the Spell Check
The spell check and hyphenation in M/TEXT documents and resources are based on prepared
dictionaries. These are placed in a directory during installation. Define this directory under the
[M/Spell], Data= entry in the ini-file.
The additional exceptions tables are defined and administrated in a language- and
country-specific XML file within the framework of the Configuration project (e.g.
mspell.exceptions_en_GB.xml). Here, you have to decide whether words from the dictionary
should be considered incorrect (excludes) or whether words, which are not in the dictionary,
should be accepted (includes).
In M/TEXT TONIC, files in TONIC dictionary format are used for spell checking. For each language
a .bin and a .json file must be available. These can be generated via a wizard from the spelling
dictionaries of M/SPELL or Hunspell or from word lists.
M/Workbench for M/TEXT 6.26 82

Serie M/ Configuration
In addition, the parts of the mspell.exceptions table that relate to spell checking can be
transferred to the spell checking files via the wizard. The hyphenation exceptions are specified
in M/TEXT TONIC within the hyphenation files. The details on how to create the spell check
and hyphenation files in TONIC can be found in the manual M/TEXT TONIC - Text administration
beschrieben.
6.9.1 Creating an Exceptions Table
1. Open Configuration project
2. Context menu New - XML - XML file
Activate the check box Show all Wizards.
3. Give the exceptions table a name (e.g. mspell.exceptions_fr_FR.xml)
4. Select Create XML file from an XML schema file
5. Click on Select XML Catalog entry
6. Select address http://www.kwsoft.de/mspell/exceptions
7. Select Finish in the Select root element dialog.
The new exceptions table will be inserted in the configuration project.
6.9.2 Adjusting an Exceptions Table
Open exceptions table in the Configuration project
You can maintain the tables under SOURCE via the options of the context menu. An internal
comparison with the XML schema (mspell.exceptions.xsd) will occur at the same time.
All changes and adjustments in the exceptions table are available as soon as
M/Workbench is re-started.
M/Workbench for M/TEXT 6.26 83

Serie M/ Configuration
6.9.2.1 Includes
Store terms that you wish to enter manually in the dictionary under Includes.
<includes>
<word>TEXT</word>
<word>kühn&weyh</word>
</includes>
Hyphenation is normally a component of all words in the dictionaries. You can define special
rules for individual words in the exceptions tables:
• A word with set underlines may be split at the position of the underline.
• An underline prefixing a word prevent the word from being split.
• The system will calculate the hyphenation positions when no underlines are set for a word.
6.9.2.2 Defining the use of upper and lower case
In general, the following applies to include-entries in the exceptions tables:
• If words are written in small letters, they will be accepted when written in both upper and
lower case.
• If words are written in capital letters, they will be accepted only when written in capital letters.
However, you can use the enforce-case attribute to define that a word is only accepted in the
stated way.
<includes>
<word enforce-case="true">kühn</word>
<word enforce-case="true">weyh</word>
</includes>
You can also insert the enforce-case attribute under Includes on the SOURCE tab.
6.9.2.3 Excludes in the XML code
Store terms that have been pre-defined in the dictionary, but which you wish to exclude under
Excludes.
<excludes>
<word>fileÖffnen</word>
<word>Filedisk</word>
</excludes>
6.9.2.4 Excludes with an explicit suggestions list
Under Excludes, it is possible to define concrete alternatives for incorrect words.
<excludes>
- <!--
Attribute word: the word to be excluded
Attribute additional: return only the following suggestions or
should they be additionaly to the calculated suggestions.
-->
M/Workbench for M/TEXT 6.26 84

Serie M/ Configuration
- <word-with-suggestions word="Zweit-Fahrzeug-Tarif" additional="false">
<correct>Zweitfahrzeugtarif</correct>
</word-with-suggestions>
- <word-with-suggestions word="daß" additional="true">
<correct>dass</correct>
<correct>das</correct>
</word-with-suggestions>
</excludes>
6.9.2.5 Blacklist check during free text entry
Free text entry can be checked against customer specific blacklist. This allows users to avoid
outdated terms, incorrect spelling, and so on.
Typical examples of these words are names for special fees, maternity leave, which may
now be expressed more neutrally as parental leave, or company-specific terms such as
M/OMS DO, which should not be written as m-OMS DO.
Definition of the blacklist is carried out centrally and language-specific in the M/SPELL exclusion
table. It can contain words and combinations of words (reject), offer alternatives (suggest),
and make use of regular expressions (regular-expression).
Hyphenation can simultaneous be defined for suggested words. Suggestions are automatically
recognized as correct.
<blacklist>
<entry>
<reject>maternity leave</reject>
<suggest>parental leave</suggest>
</entry>
<entry>
<reject>dwarf</reject>
<suggest>little person</suggest>
<suggest>vertically challenged</suggest>
</entry>
<entry>
<reject>tramp</reject>
<suggest>person of no fixed residence</suggest>
</entry>
<entry>
<reject regular-expression="true">m[\-\.\\]?oms do</reject>
<suggest>M/OMS DO</suggest>
</entry>
<entry>
<reject regular-expression="true">m[\-\./\\]?oms[\-./\\]?do</reject>
<suggest>M/OMS DO</suggest>
</entry>
<entry>
<reject regular-expression="true">m[\-\.\\]?text tonic</reject>
<suggest>M/TEXT TONIC</suggest>
</entry>
<entry>
<reject regular-expression="true">m[\-\./\\]?text[\-./\\]?tonic</reject>
<suggest>M/TEXT TONIC</suggest>
</entry>
</blacklist>
6.10 Editing templates
This section applies to M/TEXT TONIC. In M/TEXT Classic, test documents are defined in
the project properties.
M/Workbench for M/TEXT 6.26 85

Serie M/ Configuration
It is possible to edit models in the Content Hub and in M/Workbench. You can provide editing
templates so that the model is embedded in a context in which the data provision, position in the
document, conditions, etc. are more realistic. For the Content Hub, editing templates are the only
way to edit models directly without inserting them into a template. If an editor works on a model
in an editing template, she can only change the model. Although the editing template is visible in
the editor area, it cannot be changed. Only the structural elements of the model are displayed in
the Structure area.
Editing templates are created and managed in M/Workbench. An editing template is a normal
template that contains a model call with the Editing placeholder (name pattern) property. A model
takes the place of this "marked" model when it is opened in the Content Hub or in M/Workbench.
The resource model-editing-templates.met (editing template assignment) contains a list of all
models that are to be opened in the project or subordinate projects in editing templates.
When a model is opened, the "closest" editing template assignment in which a name pattern
applies to the model is used. If a model requires specific data provision, you must ensure that
this is guaranteed in the editing template at the insertion point. If the type of model does not
match the first insertion point found (e.g. a ContainerPart model does not match a SectionPart
reference), the model cannot be opened with the editing template.
Example of an editing template assignment model-editing-templates.met, in which all
models located in a Model folder are assigned to the EditTemplate editing template. The
insertion point must also be correctly defined in the EditTemplate template.
When a model is opened, the system first searches for a suitable name pattern in
the nearest editing template assignment. The first target found is used, not the most
specific target.
To create an editing template, proceed as follows:
• Open M/Workbench.
• Consider the number and storage location of the editing template assignments model-editing-
templates.met in your workspace. Note that when you open a model, the editing template
assignments are searched through one after the other, starting with the assignment in the
current project, then in the referenced projects and finally in the Configuration project. The first
occurrence of a matching name pattern is used to select the editing template.
• If you want to use more than one editing template assignment in the Configuration project,
use the New - Other wizard to create an empty editing template assignment model-editing-
templates.met in a project.
• Create/copy a template that is similar in structure to other templates in your framework or
project. You can name this template, for example, Editingtemplate.template.
• Insert a model for which the template is to be used as an editing template when the model is
opened on its own.
• Focus on the model reference in the structure tree and open the Properties view. Select the
Editing placeholder (name pattern) property.
M/Workbench for M/TEXT 6.26 86

Serie M/ Configuration
• Specify all models for which the template is to be used as an editing template here. You can
specify individual templates, complete folders or other name patterns in the form of regular
expressions.
• Save the template. The nearest editing template assignment model-editing-templates.met is
updated automatically. If you do not yet have an editing template assignment in the project or
a referenced project, the file is automatically created in the Configuration project.
• If a model from the project explorer is now opened in the Content Hub or in M/Workbench, it is
displayed in the context of the "next" configured editing template for which the name pattern
in the editing placeholder matches. The template cannot be changed.
6.11 Database Table MXCSServerInfo
Information about the server and the database used is stored in this table. The latest
information is provided in the M/Workbench server view.
The server can only be started if this table exists. This ensures that the required
database information is available in the M/TEXT installation.
Information on repository synchronization can be found in the manual 'Ressource
management in Serie M/'.
SIGUID GUID of the database. This unambiguous ID is automatically generated when
the M/TEXT server is started for the first time and connects with the database.
SIServer Name of the server. The database administrator assigns the name when the
M/TEXT database is created (e.g. TEST, PRODUKTION, QA). The name should be
unique so that M/Workbench users know which server they are connected to.
The system itself falls back on the SIGUID for unique values.
SIDescription Server description. This description is shown in the M/Workbench server view.
SIDatabaseVersion Version of the database schema. In future versions, it should be ensured
that the version of the database schema is compatible with the current
implementation.
SIUseActivationPackages This flag controls whether new resources are activated using activation
packages. In newly created databases, the creation of activation packages is
deactivated by default (0 or negative value), in existing databases it is activated
(positive value).
SIUncommitedPackages If this value is 0, it is not possible to activate resources that are not under
version control.
SILatestActivationDate The date of the last activation is stored in the database here.
SIRepositoryURL URL of the repository
SISecret A secret value for encrypted client-server communication is saved here. It is
assigned via the following assembly tool entry:
mtext-server.database-secret=
6.12 The User Rights via M/USER
Authorisations in M/Workbench are based on M/User, Serie M/ user administration system.
There, users, attributes and roles are defined which are accessed during logon and the allocation
of user rights for folders, models and documents.
M/Workbench for M/TEXT 6.26 87

Serie M/ Configuration
6.13 Personalize M/Workbench
It makes sense to allow users to structure the programme individually not only because of the
concrete restrictions of the work environment, but also because everyone has his/her own way
of working and preferences.
It is therefore possible for you to adjust certain settings of the M/Workbench interface according
to your own needs. For example, you determine the plug-ins to be started automatically when
the programme is started, or assign editors to specific file types.
6.13.1 Opening and adjusting user specifications
Choose Window - Preferences.
The Preferences view will be opened. On the left, you will see different areas for which you can
define and adjust your own entries. Settings marked in the left sections will be displayed in the
right half of the view. They can also be changed here.
Please also note the notes given within the dialogs themselves.
In the Preferences view, there is a filter function that allows you to search for specific settings.
6.13.2 Some Settings in Detail
This chapter describes some settings in detail. Please also note the notes given within the dialogs
themselves!
Notes about how to proceed
•
Once you have made changes to the settings, confirm with . The
changes will then be implemented in all the tabs of the user details and directly in the
program at the same time.
•
Use to undo all the changes you have made to the currently opened
tab of the user details.
Use the <F1> key to access an online Help to most of the dialogs, views and editors. You can
structure the Help window via the user details.
Under General - Editors - File Associations you can specify for each file type with which editor it
should be opened. For example, specify a JavaScript editor for editing *.es6 files.
Open *.i18n files with a JSON editor. You can add this editor via Help - Install new
software.... Under Work With, specify for example http://boothen.github.io/Json-Eclipse-
Plugin/.
Under M/TEXT TONIC - Content Designer, the option Allow only printable characters in inserted text
can be used to specify that only characters of the current font or a specified code page are
allowed in the text. By default, this option is disabled.
Under M/TEXT TONIC – Content Designer – Structure Tree Display it is now possible to configure the
displayed colors and font styles for elements in the structure tree.
M/Workbench for M/TEXT 6.26 88

Serie M/ Configuration
Under M/TEXT TONIC – Content Designer, there is a function called Show validation errors in
Problems View. When enabled, the validation errors displayed in the Data view as red data node
names are also reported in the Errors view.
In the section M/TEXT Classic – Source Editor, there is the option Always use full name (absolute
path) when inserting model calls to control whether model calls are generated using an absolute
or relative path per default. The default is the relative path.
In the section M/TEXT Classic – Source Editor – Content Assist, define the kind of support for the
code input:
Option Explanation
Show deprecated instructions Here, define whether obsolete instructions
(.COL, .STR, .STF, .EST, .OR, .ORN, .NOT, .IFN, .AND, .ANN) should also be
shown in the list of instructions of the code input.
Insert single proposals Once an instruction is unambiguous, it will automatically be inserted
automatically completely in the code (code completion).
6.14 Color Management in M/TEXT
This chapter describes how to work with color models and color profiles in M/TEXT.
6.14.1 Color models
Computer technology uses a variety of mathematic models to express colors. The most common
are:
• The additive color model RGB: The colors are expressed in the intensity of the primary colors
red, green, and blue. The colors are created by three light sources that each project light in
one of the primary colors. The RGB color model is used with devices that project light (e.g. LCD
screens). If you look very closely, you will see that each pixel is made from three very small
LED diodes. When all the colors are turned off, that is, the intensity of red, green and blue
is zero, the pixel appears black on the screen. When all three project the maximum amount
of light possible, the pixel is white. Different colors can be created using a combination of
different intensities of each of the three primary colors. The intensity of each light component
can be expressed as a percent of the maximum intensity (0% to 100%), or usually as a number
between 0 and 1. If this is the case, white is expressed as RGB(1,1,1). It is often the case that
computer technology saves each color component as a byte number. As the positive numbers
that can be saved in a byte all sit between 0 and 255, each color intensity is assigned a number
from this range. 0 indicates an intensity of 0%, 255 an intensity of 100%.
You will find more details and background information under http://en.wikipedia.org/
wiki/RGB.
• The subtractive color model CMY(K): The colors are expressed using three or four basic
colors - cyan, magenta, yellow and (optionally) black. These colors cover the originally white
light source. The CMYK color model is often used for printing - the paper, originally white, is
covered with small dots in cyan, magenta, yellow and black. In order to achieve a variety of
intensities in the basic colors, more, or alternatively, fewer dots are placed close together, so
that the human eye views them as a single dot in the color in question. Just like RGB colors,
CMYK colors are expressed in the intensity of the base components (0-1) or, as is usual with
computers, in byte numbers between 0 and 255.
M/Workbench for M/TEXT 6.26 89

Serie M/ Configuration
You can find more information on the background and history under http://
en.wikipedia.org/wiki/CMYK.
• The L*a*b* color model and other derivatives of the CIE XYZ color model print colors using
components that are created based on how the human eye perceives things as opposed
to how the color itself is created. Behind this color model is a complicated theory and
complicated mathematics, however it is capable of printing all colors and light intensities that
are visible to the human eye, and the colors produced in this way are independent of the
device that is creating the color.
You can find more details and information on the background and history under
http://en.wikipedia.org/wiki/CIE_XYZ_color_space and http://en.wikipedia.org/wiki/
Lab_color_space.
6.14.2 Color profile
If colors are printed using RGB or CMYK, you might expect that they are always the same,
regardless of the printing device used. Unfortunately this is not the case. For example, if a certain
amount of cyan, magenta, yellow and black are used by your desktop inkjet printer, the color on
the paper will be different to the color that you see if you were to view photography printed in a
minilab that used the same amount of ink on high gloss photography paper.
Color profiles have to be added in order to describe how a CMYK or RGB color will look after it
is printed with a certain device, and also in order to be able to select the correct CMYK or RGB
value to print a specific color from a device. Basically, a device's color profile determines how
a RGB or CMYK value has to be converted to an independent color model such as L*a*b or
CIE XYZ - and vice versa. In this context, the device independent color models are often called
profile connection spaces, or PCSs.. If color profiles have been defined for two devices, special
software can determine that the colors from one device match the colors from the other. For
example, if you have a JPG image taken with a digital camera and wish to print it using an inkjet
printer, the software can use the camera's color profile (which specifies how to convert the
photographed subject's colors from the JPG image into RGB values), convert the graphic into a
device independent L*a*b* model, and then use your printer's color profile to convert the colors
to CMYK values that are sent to the printer. This workflow is designed to ensure that the colors
on the paper match reality as closely as possible.
Of course, it is no surprise that there are limits. For example, the colors and light intensities
that can be created using a printer are very limited in comparison to those that can be created
on an LCD screen. The colors on the paper are created by reflecting light in the environment,
and the printer cannot create anything whiter than the empty page. The colors that you see
are also dependent on the color of the light source that you use to view the image - in daylight,
you will see a different image than the one you can view under a fluorescent light bulb or in
the moonlight. The LCD screen, on the other hand, works with light it produces itself, and can
therefore produce many more colors and light intensities.
The color range, or gamut, that can be printed using a color model or a physical device can
therefore only cover part of the color profile. This means that when colors are converted, parts
of the information may be lost, as the conversion to the target profile can only be done to the
closest value.
You will find more information under http://en.wikipedia.org/wiki/Color_profile.
M/Workbench for M/TEXT 6.26 90

Serie M/ Configuration
6.14.3 Color profile in M/TEXT
Currently all color values that can be entered into M/TEXT (font colors and colors of graphic
objects in M/GRAF commands) are entered using a RGB color profile, using the sRGB color profile
defined here: http://www.w3.org/pub/WWW/Graphics/Color/sRGB.html. For some image formats
(e.g. tiff) it is possible to paste the source color profile into the image file, or to reference it. When
reading or converting this type of image to the destination output format, M/TEXT will take this
color profile into account. The color profile sRGB is used when the image file does not specify a
color profile.
For information on configuring the color profile in the renderers see Section 7.4.1, “AFP
renderer options” and Section 7.4.6, “PDF renderer options”.
M/Workbench for M/TEXT 6.26 91

7. The M/TEXT Configuration File
The Configuration project contains the central configuration file mtext.conf.xml. This XML
file is opened via the configuration editor to change settings in it. The XML file can be given
various settings in the areas Global, Destinations, Fonts, Renderer, Regression tests,
Autocompletion and Eraser, which are explained below.
The respective subnodes are only visible if they have been added via the context menu.
The settings of this file are used in the M/TEXT plugins of M/Workbench and after
activation on the M/TEXT server and in the M/TEXT user interface.
7.1 Defining Global Settings
The global settings also influence all output formats as well as the document editor and the
preview. Some of the settings are also transferred via the API (de.kwsoft.mtext.api.Environment).
In the Project Explorer, open the mtext.conf.xml file in the Configuration project and select the
Global node. There you will find the following settings.
M/Workbench for M/TEXT 6.26 92

The M/TEXT Configuration File
Option Explanation
General
Default language Language for spell checking, hyphenation, and country-specific
formatting of data model nodes in the document. Can be overridden
via the Document Language metadata.
Sign Password Checked An electronic signature in the document is done by entering the login
password. The comparison with this password can be switched off
here.
Generate resource usage meta If this option is set, information about the models used in the
data document is generated in the output.
In M/TEXT TONIC documents, additional information about images
used as well as attachments is generated.
If a graphic is used in a document in which the resolution is not stored,
Source resolution this value is assumed as the resolution. It can therefore have an effect
on the size of the graphic (width and height). The default value when
using a graphic is 72 dpi.
Interpret following characters as This option generally only applies to M/TEXT Classic. In
M/TEXT control characters M/TEXT TONIC, the characters are not interpreted as control
characters but are output. With the setting Interpret selected
M/TEXT control characters (^_;<Axx>) also in data for M/TEXT
M/Workbench for M/TEXT 6.26 93

The M/TEXT Configuration File
Option Explanation
TONIC documents (see below), some special characters can
also be interpreted as control characters in M/TEXT TONIC.
The characters listed here are control characters in M/TEXT Classic.
If such characters are passed in a data model node, they are treated as
control characters, which means, for example, that an underscore (_) is
not printed because it stands for a conditional hyphen.
Interpreting as a control character can be generally switched off here
for all data model nodes and also activated again at selected data
model nodes.
Interpret selected M/TEXT control With this option, some of the selected characters can also be
characters (^_;<Axx>) also in data interpreted as control characters in M/TEXT TONIC if they are
for M/TEXT TONIC documents transferred in the data or calculated in data model scripts.
If this option is activated, the M/TEXT TONIC formatter replaces the
selected Classic control characters with the corresponding TONIC
control characters when a <Data> element is processed in the
document. Only the characters that are configured in the data model
for the referenced data node (or that were inherited from the global
configuration) are replaced.
Some classic control characters have no meaning in TONIC (# -
model character, . - command, ' - string) or have no corresponding
TONIC control character ( < - typography, _ - conditional hyphen).
These control characters are ignored by this function and output as
characters. Control characters supported in M/TEXT TONIC are ^ -
protected space, _ - optional hyphen, ; - tabulator, <axx> - Unicode
character.
Highlight local variables when If this option is activated, local variables will be highlighted in the Editor
resolving M/TEXT models when resolving an M/TEXT model. Local variables belonging to resolved
models will be converted into unnamed bookmarks.
Produce errors on invalid data If this option is activated, a formatting error will be produced in the
node references in M/TEXT event that a data model node that does not exist is referenced in a
documents document’s paragraph.
Using, for example, $DATA.name.instance(5) in a document with a data
model named $DATA that contains only a single instance of the sub-
node “name” will still be valid if this option is activated, and will output
an empty value (even though there is only one instance of the sub-
node and you are attempting to reference the sixth).
If this option is activated and you wish to print something
like $DATA, you must enter the $ character as <A0024>, e.g.
{{<A0024>DATA.node1 }}. If this option is activated, the masked version
will be inserted if the user presses the $ key on the keyboard within the
Editor.
Default: false
Handling of DOCTYPE This setting determines whether XML files with a special content are
declarationen in data XMLs processed by M/TEXT as input.
The following options can be selected:
• Disallow external references - only the !DOCTYPE declaration
without external entity references is allowed (default)
• Allow - allowed are !DOCTYPE declarations in any form
• Disallow - disallows any !DOCTYPE declaration
Format for classic M/TEXT variables
M/Workbench for M/TEXT 6.26 94

The M/TEXT Configuration File
Option Explanation
Long date format Variables are checked against this format when checking for a valid
date.
Format of the *MT-SDATE in procedures
Format of the date in electronic signature
Short date format *98 in procedures
Time format Format in the *92 in procedures
Decimal separator Comma and point are permitted.
Default: ,
This value is used in a floating-point calculation and in decimal
tabulator formats. The setting can be overwritten in the document
by .DEC.
Thousands separator Definition of the thousands separator
Position of minus signs in Specifies the position of the minus sign for negative numerical values.
numbers
Default Text Offset
M/TEXT Classic only.
Only has an effect if the margin settings top/left have not been set by a SECTION statement in the
document.
Left Offset of the printer start point to the right.
Top Offset of the printer start point downwards.
7.1.1 Defining Symbolic Names of Paper Sources and
Output Trays
Symbolic paper and output trays can bedefined in the global section of mtext.conf.xml. These
have the advantage that a numerical value no longer has to be transferred with the property
Output tray in the Layout (TONIC) or the .SECTION instruction (Classic). Instead, the pre-defined
symbolic trays can be accessed in the source code via code completion.
.SECTION paperSource=SymbolicPaperSource outputTray=SymbolicTray
.SECTION paperSource=1 outputTray=2
The symbolic names can assign paper sources, output trays, medium maps and overlays to
PostScript, PCL and AFP renderers.
Once the paper sources and output trays have been defined, the symbolic names will be
displayed in the selection box of the renderer definition.
A default output tray has to be defined for each renderer before the tray can be given a symbolic
tray name.
For more information see Section 7.4.1.7, “Adding Paper Sources” and Section 7.4.1.8,
“Adding Output Trays” for the AFP renderer or in the corresponding sections of the
other renderers.
To define a symbolic output or paper tray name, open the mtext.conf.xml file. Select Global –
Add Symbolic Paper Sources or Add Symbolic Output Trays via the context menu.
M/Workbench for M/TEXT 6.26 95

The M/TEXT Configuration File
7.1.2 Fonts available in the Editor
Here you define the fonts that should be available in the M/TEXT user interface. Only these fonts
can be used there via a combo box with free text.
In addition, the fonts defined here are offered as a selection when defining model dialogs and
forms.
Define a name (blanks are not permitted!). This will be assigned as an alias to a font name in the
FONTS section.
7.1.2.1 Adding a font
To add a font, select in the mtext.conf.xml from the context menu Global – Fonts available in the
editor the option Add Font Family.
The names of the font families have to be in upper case and may not contain blanks.
Syntax example
M/Workbench for M/TEXT 6.26 96

The M/TEXT Configuration File
7.2 Destinations (Output Channels)
Destinations (output channels) are a collection of settings that are defined for the output and
export of documents on an output medium.
The settings are part of the mtext.conf.xml. They access the standard definitions or fonts and
renderers, which can be adjusted individually here.
With the output, the formatter always works with the font metrics that are defined for the
current destination.
For testing purposes, you can use the user data (Window – Preferences – M/TEXT –
Destination-Test) to determine that the OMS destination settings are to be used for
output from OMS and Preview.
7.2.1 Open Destinations
You can insert new destinations, or edit or delete existing destinations within the framework of
the M/TEXT configuration. To do this, open the file mtext.conf.xml in the Configuration project.
M/Workbench for M/TEXT 6.26 97

The M/TEXT Configuration File
7.2.2 Destination Types
In the DESTINATIONS area you can create as many destinations as you like, e.g. for export,
preview, transfer to the output manager system or different output formats:
M/Workbench for M/TEXT 6.26 98

The M/TEXT Configuration File
7.2.2.1 Destination standard values and basic destinations:
inheriting values
In order to simplify the definition of destinations, we have developed a two-part system for
bequeathing values in the DESTINATIONS area.
• Basic settings are determined in Destination Defaults that are valid for all destinations,
unless they are individually adjusted in said destinations.
• You can also use the option Base destination, available in each additional destination, to
access adjusted settings from existing destinations when creating a new destination definition.
In the base definition drop-down menu you will find all destinations available for
selection, however you do not have to select a base destination. (<Empty value>).
7.2.2.2 Export destination
Create separate export destinations whose name starts with the prefix export-. When you export
documents using the API method Job.exportDocument(), only the export destinations are
used.
When calling the API export method (Job.exportDocument()), specify the destination name
without the export- prefix in the targetFormat parameter. The method uses the destination
named "export-<targetFormat>". This way you can directly see in the mtext.conf.xml file which
destinations are used for export.
M/Workbench for M/TEXT 6.26 99

The M/TEXT Configuration File
7.2.2.3 Export destination (PDF)
When exporting a document as a PDF via the user editor (in the user interface under Print - PDF
or File - Export... or via the function Show document as PDF), the destination export-application/
pdf is used.
If you want to export a document via the API with the destination export-application/pdf, use
application/pdf in the parameter targetFormat.
-->
<destination name="export-application/pdf">
<renderer mime-type="application/X-kw-pdf"
xmlns:renderer="http://www.kwsoft.de/mtext/ext/renderer/pdf" />
</destination>
7.2.2.4 Export Destination (for the HTML editor)
To be able to use the HTML editor define a destination called export-image/png with a renderer
PNG and activate it.
For more information see Adding a Renderer.
<destination name="export-image/png">
<renderer mime-type="image/png"
xmlns:renderer="http://www.kwsoft.de/mtext/ext/renderer/png">
</renderer>
</destination>
7.2.2.5 Preview destination
A special destination is defined for the WYSIWYG in the M/TEXT editor and for the preview with
local printing. This destination is called preview.
Only the following sections are relevant for this destination:
• Global settings (except for the use of the metric correction)
• Reference to the font set: The preview destination fonts o are used for the WYSIWYG
formatting in the editor and the display in the editor and preview.
Only the M/TEXT intermediate format renderer can be used for the preview destination.
Post-processor settings will be ignored in the preview destination.
You will find more information under Inserting Fonts.
7.2.2.6 Destination OMS
Define (in capital letters!) the destination OMS as the output management system (e.g. M/OMS
®
from kwsoft ) for the M/TEXT output.
M/Workbench for M/TEXT 6.26 100

The M/TEXT Configuration File
• This destination is used when you select the print out on central printer option in the
M/TEXT editor.
• An OCL-handling routine and a post-processor are also supplied for the destination.
• In case that M/TEXT and M/OMS run on different servers the Destination OMS has to exist on
both servers and to be configured identically.
• Only the M/TEXT intermediate format renderer can be used in connection with this
destination.
Transfer of the MFD and MCJ files to the M/OMS server takes place indirectly via the
M/TEXT server. For this option, you will need to install and activate the M/OMS clients.
M/Workbench creates a control job with the model's Workspace status and sends it,
together with the formatted MFD, to the M/TEXT server.
<destination name="OMS">
<renderer mime-type="application/X-mtext-intermediate-format">
<enable-metrics-correction>true</enable-metrics-correction>
</renderer>
<ocl-handler class=
"de.kwsoft.moms.client.ocl.converter.OCLCommandHandler"/>
</ocl-handler>
<post-processor class=
"de.kwsoft.moms.client.postprocessor.OmsPostProcessor"/>
</post-processor>
</destination>
7.2.2.7 Destination for any output targets
You can define any names for all other destinations (e.g. afp or pdf). The values of these
destinations are also based on the standard destination.
7.2.3 The Destination Defaults
A standard destination with values and a font set is at your disposal. This acts as the basis for all
other destinations. At the levels of concrete destinations, these basic settings can be adjusted
individually.
For more information see Section 7.2.2.1, “Destination standard values and basic
destinations: inheriting values”.
7.2.3.1 The Standard Values in Detail
The following provides an example of the standard destination values and explains individual
options.
M/Workbench for M/TEXT 6.26 101

The M/TEXT Configuration File
Option Explanation
General
Render barcodes as bitmap If this option is set, (2D) barcodes are generated as bitmap, which may
improve the quality.
Target resolution The target resolution is applied in the following scenarios:
• When generating a barcode into an image, if the Generate barcodes
as bitmap switch is set.
PCL Renderer
• Maximum resolution to which images are converted when the
<scale-bitmaps> false </scale-bitmaps> switch is set.
Supported resolution values are: 75, 100, 150, 200, 300, 600.
• Image Fallback
PDF Renderer:
• For converting unsupported 'Paint and Stroke' when rendering
graphic objects in SVG attachments.
• Image fallback for PCL attachments.
PS Renderer
• Image fallback for PCL attachments.
PNG, TIFF Renderer
• Target resolution
AFP Renderer
• Specifies the general unit used in AFP documents to indicate the
dimensions and/or positions of various AFP objects/areas (such as
pages, texts, graphics, images, containers, etc.).
• Resolution for rendering raster images, but this also depends on
other configuration items and on the source images. Basically, if
a source image needs to be resampled and the configured target
resolution fits within the allowed range, the resolution defined here
will be used for the newly generated image.
Apply font metrics correction When rendering to MFD format, the Enable font metrics correction
when available option on the renderer can be used to enable additional positioning
M/Workbench for M/TEXT 6.26 102

The M/TEXT Configuration File
Option Explanation
information for the text to be written to the MFD. Using this
information, the renderers that generate the desired output format
(AFP, PCL...) can compensate for any differences in the font metrics of
the target format fonts.
If a correction is possible, i.e. if information is contained in the MFD, it
will be performed when rendering to the target format if this option is
not explicitly set to false.
A typical error pattern for a font metrics correction that is not turned
on is incorrect justification or incorrect spacing within a line when
changing fonts.
TrueType fonts are used to create the MFD document, later
TrueType fonts are used to convert it to PDF format and PCL
printer fonts are used to convert it to PCL destinations. In
this situation, font metrics correction should be enabled
in the OMS destination and used in the PCL destination. In
the PDF Destination the use of the correction can also be
disabled in this case, especially since the PDF renderer uses
the same TrueType fonts as the OMS Destination.
Show hidden/protected elements The images and texts marked as hidden in the M/TEXT document
are rendered in the output only if this option is set in the destination
used. (Hidden elements: style property Hidden in TONIC or FONT/
COVERED/PROTECT flag in font dialog or .IMAGE Hidden=True property
in Classic).
Please note that this also applies to the destination OMS. If
the option is not set in the destination OMS, the texts and
images marked with hidden will not be transferred to OMS
and can then also not be output in the preview formats or
stacks used in OMS.
Use value description for This option influences the value assignment of comboboxes
comboboxes in documents in the output format. If the option is activated,
comboboxes are filled with the descriptions that are defined for the
assigned data model node in the Validation tab in the list of Allowed
values. If the option is deactivated, the values themselves are used.
This applies both to the display when using comboboxes interactively
and to the printout of the combobox values.
Replacement char for chars For special characters that are not available in the font used, a
missing in renderer substitute character can be defined here that is to be used in the
output. This prevents errors during rendering and any associated
batch aborts.
The substitute character defined here is not used
• in the print preview. Here, a [] is output instead.
• in bitmap renderers, print preview, and local printing if
the character not present in the font occurs in SVG. In this
case, Apache Batik uses a system font that can display the
character.
PDF Reader Engine Selection of the PDF reader engine to be used.
Possible values:
• Internal - M/TEXT's own PDFBox 1.7-based implementation is used.
This option is deprecated and will be removed in a future version of
M/TEXT.
• Apache PDFBox 2.x (default)
M/Workbench for M/TEXT 6.26 103

The M/TEXT Configuration File
Option Explanation
The reason why the configuration is not done via the
renderer but via destinations is because the formatter also
needs the PDF reader. Having two destinations with different
implementations of the PDF reader engine is technically
possible, but can reduce cache efficiency if the same PDF
images/attachments are interpreted by the two destinations
one after the other.
PDF Signature Processing Selecting PDF signature processing for PDF attachments. The reason is
that digital signatures in PDF attachments lose their validity when they
are embedded in another PDF document.
Possible values:
• Remove (Default) - Signatures in PDF attachments and their graphical
representations are removed. Empty signature fields are retained.
This is a good choice for PDF destinations.
• Keep original - The graphical representation of the signatures in PDF
attachments is preserved, but these are not valid digital signatures.
• Replace with placeholder image - Signatures in PDF attachments
are replaced with an empty rectangle that indicates where the
signature was originally located. This is a good option for printable
destinations (except PDF destinations) to keep track of where the
original signature was located.
• <Blank value> - causes the value from the destination defaults to be
used in other destinations.
PDF attachment fonts mapping This option can be used to define how external fonts should be used in
attachments.
Allowed values are:
• strict
• fuzzy
If set to strict, each external font must be configured exactly, otherwise
an error will be reported.
When set to fuzzy, an attempt is made to resolve the font even if there
is only one version with a different style and/or weight. The special
placeholder any is also allowed in the font specification.
A "bitmap-generating font set" is used as the primary (and therefore
preferred) source for assigning external fonts. Only if no bitmap-
generating character set is defined, the regular character set is used
as a second option. The list of available fonts in the regular font
configuration does not depend on the destination type. All usable fonts
are available for rendering attachments (except native fonts).
M/Workbench for M/TEXT 6.26 104

The M/TEXT Configuration File
7.2.4 Defining Destinations
1. Open the file mtext.conf.xml in the project Configuration
2. Open the Destination section
3. Choose Add Destination in the context menu
The definition of a destination consists of the general entries (see Section 7.2.3, “The Destination
Defaults”), from the agreement on the base destination (see the entry Base destination) as well
as the following optional areas which can be added via the context menu::
• AFP Resources
• Bitmap Generating font set (see Section 7.2.4.2, “Add bitmap generating font sets”)
• Font Set: reference to a font set that is defined in the fonts section – and, if desired, also
additional specific font settings for the destination (see Section 7.2.4.11, “Adding a font set”)
• KEY Handler: definition of a KEY-handler, i.e. of an object that processes the metadata of the
document defined with .KEY (see Section 7.2.4.4, “Adding a KEY handler”)
• Metadata Keys (see Section 7.2.4.5, “Defining Metadata Keys”)
• OCL Handler: definition of an OCL-handler, i.e. of an object that implements .OCL commands.
(The M/OMS-specific .OCL commands are implemented via the M/OMS OCL-handler.) (see
Section 7.2.4.4, “Adding a KEY handler”)
• PCL resources (see Section 7.2.4.7, “PCL ressources”)
• Position on page (see Section 7.2.4.8, “Position on the Page”)
• Post processor: definition of a post-processor, that is, of an object that sends the rendered
print output stream (e.g. PDF, PCL, AFP, PostScript) to the target medium (e.g. file, printer,
FTP, M/OMS), and that can also post-process the output if need be (e.g. sign PDF) (see
Section 7.2.4.9, “Inserting a post-processor”)
• Printer Info Provider: definition of a PrinterInfoProvider with URI printer info configuration
(for background information see the manual "M/TEXT Interfaces" and for the implementation in
the mtext.conf.xml see Section 7.2.4.3, “Add Printer Info Provider”).
• Renderer (see Section 7.2.4.10, “Adding a renderer”)
• Watermark (see Section 7.2.4.12, “Adding a watermark”)
Destinations can be tested via the document editor. You will find more information
under "Testing Document Output" in the manual 'M/TEXT TONIC - Text administration'.
7.2.4.1 Add AFP resources
Here resources are specified that may be used in AFP attachment documents and are not
embedded in them.
If AFP files included in M/TEXT documents reference external resources, specify here where these
resources are stored.
1. Open Destination
2. Choose Add AFP Resources in the context menu
M/Workbench for M/TEXT 6.26 105

The M/TEXT Configuration File
3. Select AFP Resources
4. For each resource choose Add AFP Resource in the context menu
The details of the setting options can be found in Section 7.4.1.12, “Add AFP Resources”.
The name of the resource or a regular expression for the name is specified (e.g. C0.{4} for all
resources that have a six-character file name starting with C0) and the project/folder where the
resources are stored is specified in the Base URI field.
Any file name extension present in the file name must be entered in the Extension field.
If the name of the external resource differs from the name of the resource used in the
document, this is entered in the Alias field.
7.2.4.1.1 Image mapping
Images included in AFP attachment documents can be replaced with images from the Resource
Store (see Section 7.4.1.11.1, “Configure the AFP renderer to map images to page segments or
overlays”).
7.2.4.1.2 Embedding overlays and page segments
Images included in AFP attachment documents can be replaced with overlays and page
segments from the Resource Store (see Section 7.4.1.11.1, “Configure the AFP renderer to map
images to page segments or overlays”).
7.2.4.1.3 Embedding medium maps
If an external medium map is defined in the SECTION statement (mediumMap=NAME), then one
can enter in the medium map embedding where these medium maps are located so that they
can be embedded in the AFP data stream. For Name you have to enter " * ", for Extension " mm
" and for Base-URI the project where the medium maps are stored (e.g. mtx://Configuration/
MediumMaps).
7.2.4.1.4 Font name mapping
The fonts used in an AFP attachment document can be mapped here to a font defined in the font
set used. That is, the mapping determines which font configured in the destination is used to
represent the font used in the AFP attachment document.
M/Workbench for M/TEXT 6.26 106

The M/TEXT Configuration File
7.2.4.2 Add bitmap generating font sets
If a document contains individual characters not available in the configured fontset, the system
can create these characters on-the-fly during the rendering process.
This is done via the option Add bitmap generating font sets of the destination where you define
the font set containing the TrueType Fonts for generating the characters. These font sets will be
used automatically if a character is output in the text that is not defined in the original font. The
missing characters are created on-the-fly and embedded into the output stream as raster font
characters.
1. Open a destination.
2. Choose Add Bitmap Generating Font Sets in the context menu
3. Select a font set with TTF fonts
7.2.4.3 Add Printer Info Provider
Printer information can be managed centrally in an XLM file and read out by a printer info
provider. Implementation and XML are to be specified under this menu item.
Background information about the Printer Info Provider and the procedure for creating
your own Printer Info Provider are described in the manual 'M/TEXT Interfaces'.
1. Open a Destination and add a printer info provider via the context menu.
2. Under Class, specify the Java class of the Printer Info Provider to be used.
3. If the information about the printers is managed centrally in an XML file, select this file
under Printer Info Resource URL.
7.2.4.3.1 Printer Info Configuration
The printer info configuration file contains the assignment to physical trays for each printer and
for each symbolic input and output tray. A distinction is made according to output format.
Via File - New - Other... - Printer info configuration you can create a sample configuration which you
can adapt. The following graphic shows an example configuration.
M/Workbench for M/TEXT 6.26 107

The M/TEXT Configuration File
In the PCL tray selector, the media type can be specified in addition to the physical paper tray.
However, selection by media type is not supported by all PCL printers. The format for this is:
Paper tray;Media type
You can specify only the media type as a tray selector. Then the format is as shown in the
following example graphic.
For the pure specification of the physical paper tray number without media type no semicolon is
necessary.
7.2.4.4 Adding a KEY handler
Definition of a class for processing KEY statements in the document.
In the Global section of mtext.conf, the Generate resource usage metadata option can be used
to specify that a .KEY statement with name and number of occurrences is generated in the
document for each model.
.KEY MT-MODELREF,#Name(n)
M/Workbench for M/TEXT 6.26 108

The M/TEXT Configuration File
Furthermore, any .KEY statements with value pairs can be freely defined in models, which can
then be written into the document and read out via a so-called key handler. This information can
then be further processed, e.g. for statistical purposes.
To add a KEY handling routine to a destination, select the destination and choose Add KEY
Handling Routine from the context menu.
The implementation of a key handler is described in the manualM/TEXT Interfaces.
7.2.4.5 Defining Metadata Keys
Metadata keys are used to define metadata that are assigned values in M/TEXT models or in OMS
stacks and included in the print data stream (e.g. as NOP in the AFP data stream).
To define a metadata key, select a Destination and choose Add Metadata Keys from the context
menu.
The General section can be used to define the new metadata key:
Specify the name for the metadatum as well as the name of the parameter (value). For the
output of the parameter, an output format can also be specified here as well as a default value.
For information on assigning the metadata, see the section on the .KEY instruction in
the manual 'M/TEXT Classic Commands', in the manual 'M/TEXT TONIC - Text administration'
and in the section "Metadata for the renderer" in the manual 'Configuring and
Administrating of M/OMS'.
For the metadata output, see Properties of the renderer.
7.2.4.6 Adding an OCL handler
Definition of a class for processing OCL instructions in the document.
For the destination OMS, the OCLCommandHandler must be entered here, which generates the
control job for M/OMS from the OCL MSPLIT commands or the output settings defined in TONIC.
Mark a Destination and choose Add OCL Handler in the context menu.
M/Workbench for M/TEXT 6.26 109

The M/TEXT Configuration File
7.2.4.7 PCL ressources
This option allows the font configured in M/TEXT to be referenced as a PCL print font under a
specific PCL typeface ID.
To display a list of fonts used in a PCL file with their PCL typeface IDs, open the
file in the PCL Viewer and select the Printer fonts option in the PCL Fonts view.
Then map this font ID to a desired font configured in the destination's font-set.
This configuration of typeface mappings is required to emulate the printer fonts expected by the
PCL documents (different PCL printers may have different fonts installed). This typeface mapping
is only possible with TrueType and OpenType fonts.
The PCL typeface mapping also supports the specification of a symbol set which is allowed for
the font. The font won't be bound to a different symbol set unless there is no other option.
7.2.4.8 Position on the Page
With these settings, the entire print output (text and images) can be moved on the page. This can
be used, for example, to compensate for different start positions of different printer types.
For M/TEXT Classic the following applies: If the position on the page has already been changed
under Default Text Offset in the global settings or in the document, the value specified here will
be added to the one there (see also .OCL PAGE_CONTROL TEXT_OFFSET_X in the manual 'M/TEXT
Classic Commands').
7.2.4.9 Inserting a post-processor
Optional definition of a postprocessor to which the formatted M/TEXT document (MFD) is
passed.
The post-processor is responsible for moving the data stream to the destination (file, printer,
OMS …). Optionally, it can execute various actions in the output before it transfers the output to
the destination.
Mark a Destination and choose Add Post Processor in the context menu.
The post-processor is identified via a class attribute. The following three post-processors are pre-
installed in M/TEXT:
M/Workbench for M/TEXT 6.26 110

The M/TEXT Configuration File
• File Output Postprocessor:
The document is written to the file system under the name specified here. The following
placeholders can be used for the structure of the name:
${documentName} – is replaced with the name of the document
${ext} – is replaced by the file name extension according to the renderer used
${counter} – counter to ensure unique name assignment
• M/OMS Post Processor: The document is transferred to the output management system
M/OMS.
• Printing Postprocessor: The document is transferred to the print service (printer) entered
here.
In case the configured print service is not found, an error is output in the server log file
and the available printers are also listed there.
7.2.4.10 Adding a renderer
The standard settings for the renderers are supplied and can be adjusted in the RENDERER
section of the configuration. When you select a renderer here (i.e. in the context of a special
destination), the default values that you defined will be shown and you can adjust them
especially for the destination. Selecting a renderer for a destination takes place via the MIME-
type. All renderers supported by M/TEXT are available. Each renderer type has a separate set of
configuration settings.
Every renderer type has a separate set of configuration settings.
You will find more information under Defining a Renderer.
To add a Destination to a Renderer mark the Destination and choose Add Renderer in the contxt
menu.
M/TEXT has the following renderers:
• AFP (mime-type = application/X-kw-afp) → IBM Advanced Function Printing
• PCL (mime-type = application/X-kw-pcl) → Printer Command Language level 5e
• PDF (mime-type = application/X-kw-pdf) → Portable Document Format
• PostScript (mime-type = application/X-kw-postscript)
• TIFF (mime-type = image/tiff) → Tagged Image File Format
• M/TEXT Intermediate Format (mime-type = application/X-mtext-intermediate-format) →
FastInfoset encoded XML serialization of the intermediate format
7.2.4.11 Adding a font set
Here, state the font set, which was defined beforehand in the font section that should be used
for this destination. You can add other details to your selection.
M/Workbench for M/TEXT 6.26 111

The M/TEXT Configuration File
A font set has to be defined for every destination. If none is given, the font set from the
Destination Defaults will be used.
You will find more information about fonts under Section 7.3, “Setting up Fonts”.
To add a font set to a destination mark the Destination and choose Add Font Set in the context
menu.
The fonts from the font set that are used during rendering to this destination also
depend on the selected renderer type: the renderer generally uses font types that are
compatible with each other:
• PDF → TrueType and Type1
• PS → Type1
• PCL → PCL Fonts
• AFP → AFP Fonts
7.2.4.12 Adding a watermark
By defining a watermark, a watermark is applied to the (print) output independently of the
document.
This option is used, for example, in server-specific configurations for test or development
environments to mark test prints in a special way.
Mark the Destination and choose Add Watermark in the context menu.
You can create a watermark group by selecting Add watermark in the context menu of the
watermark group.
You can define several watermarks that will be printed dependent on the type of page and page
orientation, as well as the paper feed. If several watermarks that meet these conditions are
defined for a document's pages, they will all be printed in the sequence they were defined in. If
no limitations for use are entered for a watermark, it will always be printed.
Watermarks can also be created for M/TEXT TONIC documents by using destinations.
However, the watermark resource can be an M/TEXT Classic model or SVG graphic. For
more information, see the "Watermarks" section in the manual 'M/TEXT Classic - Text
administration'.
M/Workbench for M/TEXT 6.26 112

The M/TEXT Configuration File
Option Explanation
Resource Specification of a SVG graphic or a M/TEXT Classic model of the watermark type
(also for TONIC documents)
Left Positioning on the page
Top Positioning on the page
Layer Output after or before the text
Use
Page orientation Portrait | Landscape | Any page orientation
The watermark will be applied only to the pages whose orientation matches the
value specified here.
Page type Front | Back | Any page type
The watermark will be applied only to the pages whose type matches the value
specified here.
Comma-separated list
Paper feed
The watermark will be applied to the pages for which one of the paper
trays specified here has been defined (M/TEXT Classic: .SECTION statement,
parameter paperSource. TONIC: paperSource property in the layout).
A NONE entry causes the watermark to be printed on all pages for which no
paper tray has been defined.
BLANKO,NONE
The renderer will insert the watermark on every page of the selected destination until a new
watermark is defined or the watermark output is cancelled.
7.3 Setting up Fonts
In the Fonts area, the context menu is used to create one or more font sets that will be used in
the configured destinations.
For error-free rendering, all fonts occurring in the document must be defined in the font set used
and must be available on the server. The location on the server can either be specified globally
for the font set in a base URL or entered directly with the font name.
M/Workbench for M/TEXT 6.26 113

The M/TEXT Configuration File
The name used in the M/TEXT document is specified when defining the font triplet. Alternatively,
the name used in the document can also be defined as an alias and the associated font triplet
specified there.
It is important to note that in M/TEXT Classic you cannot use font names that contain a space in
the name and the mapping is case sensitive.
The following figure shows the possible definition variants, here for the characteristic "normal".
For the font DejaVu Sans Condensed the name used in the document was entered at the font
triplet, for DejaVu Serif Condensed an alias is used and DejaVu Sans Mono is defined under the
original font name. Since this contains spaces, it can only be used in M/TEXT TONIC.
Usage in M/TEXT Classic:
M/Workbench for M/TEXT 6.26 114

The M/TEXT Configuration File
Usage in M/TEXT TONIC:
A triplet is defined for each characteristic of a font (normal, bold, italic, bold-italic) and the
associated font is referenced in the font file URL in the resource store.
The fonts required for the respective output format can be generated directly from TrueType
or OpenType fonts into the target format during rendering. For rendering to svg, the svg fonts
(*.woff) are also required. These are either additionally announced by name in the font file URL
in the SVG font URL:
Or the directory in which the *.woff files are to be found is defined at the renderer. These must
then have the same name as the defined TrueType / OpenType font.
M/Workbench for M/TEXT 6.26 115

The M/TEXT Configuration File
For rendering to AFP, PCL, and Postscript, the output-specific fonts can also be held in resource
storage and used in the destinations.
7.3.1 Inserting a Font Set
A font set is pre-set as the STANDARD-FONTS.
In order to insert a font set, go to the mtext.conf.xml file and select the option Add font set in
the Font node context menu.
Font Set Explanation
General
Name Name of the font set that is used for referencing from the destination.
Base URL for fonts Instead of the automatic recognition of the system fonts, you can state
a base directory of the fonts in a M/Workbench project or in the file
system.
mtx://ProjectName/DirectoryName/ResourceName
or alternatively:
file:///<path in the file system>
mtx://Fonts/TrueType/Garamond.ttf
file:///c:/m/server/data/fonts/PCLFonts
7.3.1.1 TrueType fonts (TTF)
In general, the standard font set contains TrueType fonts that are used in local printing, and by
TIF- and PDF-renderers.
7.3.2 Adding an Alias
The font name alias is used to map a symbolic font name in the M/TEXT editor ("from-name")
onto a font name in the font definition ("to-name"). You can use the alias to reference more than
one symbolic font name of the document to a font name that is defined for a destination.
M/Workbench for M/TEXT 6.26 116

The M/TEXT Configuration File
In M/TEXT fonts from models are referenced in capital letters. Access to the font files
is case-sensitive. If the font file has the name Garamond.ttf, then you have to write
the name exactly like this to access the file. The alias definition sees to the necessary
conversion: GARAMOND, Garamond.
In order to add an alias, go to the mtext.conf.xml file and select the option Insert font Name Alias
in the Font Set node context menu.
Alias for the Font Name Explanation
From Name Name of the font family used in the document.
To Name Font name as configured or as found in this font set.
7.3.3 Check boxes and radio buttons in PDF forms
In output formats where all fonts must be embedded (e.g., PDF/X or PDF/A), it is necessary to
configure a replacement font for ZapfDingbats in the mtext.conf.xml file. If this is not done,
differences in appearance may occur during output, as the required Unicode characters of the
Dingbats block may not be available depending on the font used and its character set. In such
cases, a non-embedded (referenced) ZapfDingbats font is automatically used when rendering
check boxes and radio buttons in PDF forms.
In PDF formats where not all fonts need to be embedded, however, it is not necessary to
configure a replacement font. ZapfDingbats is one of the standard fonts supported by all
common PDF viewers and can be displayed without additional embedding.
mtext.conf.xml with Font Levibats as a replacement font for ZapfDingbats
7.3.4 Adding Referenced Fonts
By default, the fonts used in the document are embedded in the output format. If all or
individual fonts are not to be embedded, these fonts can be excluded in the font set via the
context menu Add Referenced Fonts.
In the name input field, the name of the font that is to be referenced only is entered. Regular
expressions are also allowed here, e.g. for all defined fonts ".*" (the dot for all arbitrary
characters, the asterisk for any number of occurrences) or "DejaVu.*" for all step types whose
name begins with "DejaVu" (Java util regex pattern).
M/Workbench for M/TEXT 6.26 117

The M/TEXT Configuration File
7.3.5 Inserting Fonts
Here, you write fonts in the current font set. You have to provide metric information for every
font definition. Use the font-triplet element for identification.
You can insert the following fonts in the font set:
• AFP (Outline)
• AFP (Raster)
• AFP (TrueType)
• PCL (Printer)
• PCL (Raster)
• PCL (Scalable)
• PCL (TrueType)
• SVG
• TTF/Type1
7.3.6 AFP Fonts
When defining AFP vector and raster fonts, the type (outline, raster), the Code page to be used and
the Character set must be specified, for raster fonts the latter for each font size. Like the fonts,
the code page must be stored in the directory specified at Base URL.
AFP Outline and AFP Raster fonts can be created via a wizard in M/Workbench on TrueTypeFonts.
Since the wizard also makes the definitions in the configuration at the same time, the font set
and a directory for the fonts must first be created - if they do not already exist.
The wizard is called up via File - New - Other - M/TEXT Configuration - AFP Font. In a dialog, the
desired fonts can then be selected from the fonts installed in the system in the required
characteristics and (for raster fonts) sizes.
M/Workbench for M/TEXT 6.26 118

The M/TEXT Configuration File
7.3.7 PCL Fonts
PCL can be output via the following font configurations:
• PCL printer font metrics: *.TFM files contain only font metrics, they are not integrated in the
output file; the font must therefore be available in the printer.
• PCL soft fonts are integrated in the PCL output file, either as raster soft fonts (unscalable, so
a font has to be defined for each font size, font type and font style) or as TrueType soft fonts
(scalable outline font).
7.3.7.1 PCL printer fonts (*.TFM)
For printing with Printer Fonts, the fonts from the printer are used, but the font metrics must still
be available for formatting in M/TEXT.
M/Workbench for M/TEXT 6.26 119

The M/TEXT Configuration File
Optionally, the font ID can be entered to ensure that a specific font is selected from the TFM file.
If nothing is specified here, the first font of the TFM file will be used.
7.3.7.2 PCL Soft Fonts
PCL soft fonts are always integrated in the PCL output file - regardless of whether they are raster
or outline fonts.
The PCL soft fonts have to be created via one of the 8-bit code pages (e.g. Win, ISO). Several soft
fonts therefore have to be generated (one per code page) in order to use several code pages (=
characters that are not available on one code page). These fonts have to have different names
in the document (e.g. Arial for the Western code page Win-1252, and Arial CE for the Central
European code page Win-1250).
7.3.7.2.1 PCL raster soft fonts
PCL raster fonts must be present and configured in all font sizes that are present in the
document.
M/Workbench for M/TEXT 6.26 120

The M/TEXT Configuration File
PCL raster soft fonts can be generated
• either 'on the fly' from TTF files with rasters
• or must be available separately for each font, font size, font style used.
Use 300 DPI bit-mapped fonts, since all printers are not capable of processing
resolution-specified bit-mapped soft fonts with an arbitrary DPI-value (600, 1200 ...).
To define PCL raster soft fonts, select the Fonts - Font Set node and choose Add Font - PCL (Raster)
from the context menu.
7.3.7.2.2 Scalable PCL soft fonts
Scalable PCL soft fonts (Outline, PCLETTO) can
• be created 'on the fly' from TTF files (Section 7.3.7.2.3, “TrueType PCL fonts (converting into PCL
soft fonts)”),
• or be created and provided beforehand via the class
de.kwsoft.mtext.fop.pcl.fonts.apps.TTFConverter.
If scalable fonts are used, a triplet must be defined for each characteristic of a font (normal, bold,
italic, bold-italic) and the font to be used must be entered under Font.
M/Workbench for M/TEXT 6.26 121

The M/TEXT Configuration File
To define Scalable PCL soft fonts, select the node Fonts - Font Set and choose Add Font - PCL
(Scalable) from the context menu.
7.3.7.2.3 TrueType PCL fonts (converting into PCL soft fonts)
TrueType Fonts can be converted 'on the fly' into scalable fonts (PCLETTO).
To define TrueType PCL fonts, select the node Fonts - Font Set and choose Add Font - PCL (TrueType)
from the context menu.
Font data URL: If no qualified path is given (eg. mtx://fonts/ttf) the superior base-URL of the font
set defines the path.
TTF PCL Soft Font Configuration
M/Workbench for M/TEXT 6.26 122

The M/TEXT Configuration File
<font-set name="PCL TTF">
<font-base>Configuration/Fonts/PCL TRUETYPE</font-base>
<font-name-alias from-name="GARAMOND" to-name="Garamond" />
<font xmlns="http://www.kwsoft.de/mtext/ext/renderer/font/pcl-truetype">
<pcl-font type="truetype" embed-url="GARA.TTF"></pcl-font>
<font-triplet name="Garamond" style="normal" weight="normal" />
</font>
<font xmlns="http://www.kwsoft.de/mtext/ext/renderer/font/pcl-truetype">
<pcl-font type="truetype" embed-url="GARABD.TTF"></pcl-font>
<font-triplet name="Garamond" style="normal" weight="bold" />
</font>
<font xmlns="http://www.kwsoft.de/mtext/ext/renderer/font/pcl-truetype">
<pcl-font type="truetype" embed-url="GARAIT.TTF"></pcl-font>
<font-triplet name="Garamond" style="italic" weight="bold" />
</font>
</font-set>
7.3.8 PostScript Fonts
For PostScript renderers, the Type 1 PostScript Fonts *.pfb and the corresponding metric files in
the *.pfm or *.afm format can be used directly. The metric files have to be located in the same
directory as the *.pfb file.
PostScript fonts and metric files can also be created from TrueType fonts with the help of tools
such as TTF2PT1. The output contains the fonts, by default, unless a "referenced-fonts" tag
excludes them.
To define PostScript-Fonts, select the node Fonts – Font Set and choose Add Font – PostScript
option from the context menu.
M/Workbench for M/TEXT 6.26 123

The M/TEXT Configuration File
7.4 Defining a Renderer
The Renderer section configures the default settings for different renderer types, with each
renderer having its own set of settings. These settings are used when a renderer is used in a
destination - unless they are overridden within the destination.
To define a renderer, select the Renderer node and choose Add Renderer from the context menu.
The following MIME types are offered for selection:
• AFP
• Dummy
• Extract attachment
• HTML
• M/TEXT Intermediate Format
• MTXM
• PCL
M/Workbench for M/TEXT 6.26 124

The M/TEXT Configuration File
• PDF
• PNG
• Paged HTML
• PostScript
• SVG
• TIFF
• TONIC HTML
• TONIC Scriptable
• TXT
If you select the MIME type in the editor, the necessary entries will be queried.
Hyperlinks
PDF and HTML renderer support hyperlinks. All renderers with an output format not
supporting hyperlinks print simple text instead.
7.4.1 AFP renderer options
Below you will find the possible options explained in detail under each of the corresponding
categories:
M/Workbench for M/TEXT 6.26 125

The M/TEXT Configuration File
AFP Renderer Explanation
General
MIME Type AFP
Default font conversion Format for fonts generated on-the-fly during rendering, default is Vector font.
format
For fonts generated on-the-fly see Section 7.2.4.2, “Add bitmap
generating font sets”.
Temporary File Location Directory for temporary files created during rendering.
M/Workbench for M/TEXT 6.26 126

The M/TEXT Configuration File
AFP Renderer Explanation
This temporary file is needed …
• if Page Segments, Overlays and Medium-Maps are not referenced
• if fonts are not referenced
• for images
• for .OCL PAGE_CONTROL instructions (eg. selection of duplex mode, printer
tray, output tray). Here, the medium maps for the resource group are created
(for more information see .SECTION in the M/TEXT Commands Reference
(MTextCommands_En.pdf)).
Default GOCA line end Defines the line end type to be used for vector graphics.
type
With the setting Do not generate the command is not written to the output.
Landscape mode The output in landscape format can be controlled by the following settings:
Swap page width and height: The specifications for width and height are
swapped, e.g. for A4 the sheet size is specified as 297mm width and 210mm
height.
Rotate content clockwise: Each object on the page is rotated clockwise.
Rotate content counterclockwise: Each object on the page is rotated
counterclockwise.
Use AFP "page rotation" command: The rotate page command is written to
the data stream which rotates the entire page content.
AFP command "landscape" command: The landscape command is written to
the data stream.
Output format Document|Overlay|Page-segment
By default, the AFP renderer creates AFP documents. However, overlays and/or
page segments can also be created via the renderer.
Overlays are objects used as a 'background' for the output. They usually contain
fixed information such as column headings or other descriptive labels in a
form. A page segment also contains information that is outputted into a form,
however a page segment usually contains dynamic information.
Please note: if graphics are included in overlays, the resource
handling for Bitmap=inline must be set.
AFP structured fields size AFP structured fields size limit
limit
Default: 32767
Default GOCA line join Defines the line connection type to be used for vector graphics.
type
With the setting Do not generate the command is not written to the output.
This setting determines when the medium maps are referenced for page
Medium map referencing control.
Only when page properties are changed (optimized)
At the start of each logical document (repeating)
On each sheet (repeating)
On each page (repeating)
Portrait mode For pages in portrait mode page orientation can be specified:
• Regular corresponds to the normal orientation (default setting).
M/Workbench for M/TEXT 6.26 127

The M/TEXT Configuration File
AFP Renderer Explanation
• Reversed rotates the page by 180 degree.
Omit version metadata Suppresses the creation of NOP commands with version information in the AFP
output document.
Default: The function is not set.
Insert real empty pages If two consecutive pages have the same page type (front, back) in duplex
in duplex printing printing, you can specify here whether the resulting blank page should be a real
printed page.
Default: The function is not set.
Use n-up mode to Forced front and/or back pages are defined in the medium map via Sheet
indicate front pages page=Front|Back Page and setting the N-Up Mode to 1-up.
Setting the N-Up option to switch to front pages may cause problems with
some printing systems, and can be turned off using this option.
Generate GOCA- If the normal line width default command is not (yet) supported by the print
Command "normal line system used, generation can be suppressed using this option.
width default"
Render hyperlinks as If this option is set, hyperlinks will not be highlighted in the text (no color and
normal text underlining).
AFP Renderer Explanation
Resource location This section sets whether resources are stored once in the resource group or at
the point of use (on each page / in each document).
Bitmap Storage of bitmaps (raster graphics)
Inline (at location of usage, rucurring, not reusable): The number of times
the graphic is referenced is the number of times it is entered into the print file.
Print file (at file start, non-recurring.reusable): The graphic is transferred to
the resource group once.
Storage of vector graphics
GOCA
Inline (at location of usage, recurring, not reusable): The number of times
the graphic is referenced is the number of times it is entered into the print file.
Print file (at file start, non-recurring,reusable): The graphic is transferred to
the print file once.
Vectorized PDF Storage of embedded vectorized PDFs
(PDF Handling: Einbettungsformat: AFP)
M/Workbench for M/TEXT 6.26 128

The M/TEXT Configuration File
AFP Renderer Explanation
Inline (at location of usage, rucurring, not reusable): The number of times
the graphic is referenced is the number of times it is entered into the print file.
Print file (at file start, non-recurring.reusable): The graphic is transferred to
the resource group once.
AFP Image Storage of AFP graphics
Inline (at location of usage, recurring, not reusable): The number of times
the graphic is referenced is the number of times it is entered into the print file.
Print file(at file start, non-recurring, reusable): The graphic is transferred to
the resource group once.
External Resources only • By default (without a hook) the AFP renderer first renders to a termporary
file. Only at the end of the rendering it merges this temporary file with
dynamically generated resources to the target stream.
• Setting a hook specifies that the generated AFP will only use static (pre-
prepared) resources and that no dynamic resources (e.g. for images, medium
maps, ...) will be generated during the rendering. This option is utilized to
optimize the rendering by directly rendering to the target stream.
Please note: The options External Resources only and Store embedded
resources inline can affect each other. When the AFP renderer
produces runtime resources (i.e. on-the fly fonts, overlays, page
segments etc), some combination can lead to invalid output AFP
documents.
Store embedded Deviating from the default setting, it is possible to specify that embedded
resources inline resources are always stored inline at the point of use (on each page / in each
document).
Embedded resources are resources that
• have been inserted into the document via the menu Insert - Attachment from
file / Picture from file or
• resources mounted via a URL pointing to the file system, if the entry
cachedExternalURLs=file: in server.ini is not set.
If this option is used in combination with PDF Handling - Embedded
format - PDF, the PDF will be embedded in each page of the AFP. This
can result in a very large AFP file.
Please note: The options External Resources only and Store embedded
resources inline can affect each other. When the AFP renderer
produces runtime resources (i.e. on-the fly fonts, overlays, page
segments etc), some combination can lead to invalid output AFP
documents.
M/Workbench for M/TEXT 6.26 129

The M/TEXT Configuration File
AFP Renderer Explanation
Images
The following settings are valid only if there is no defined color print profile.
Color Mode Defines the image mode.
Possible values
• b+w: All the images are converted into grey shades. This selection
is usefull for test prints or if the printer does not support color
printing.
With the option Maximum resolution (DPI) on raster image conversion
(maxBitmapResolution) not set color images are converted to black
and white for black and white AFP. The images are dithered to the
AFP target resolution.
• Color: Color printing permitted.
With the option Maximum resolution (DPI) on raster image conversion
(maxBitmapResolution) not set the bitmap data is put into the
output in the original size.
Allow CMYK color space This option is only available in color mode.
usage in image output
• False (no tick): All bitmaps are converted to sRGB color space and then
placed in the AFP output stream.
The option Allow image output in original format must be inactive.
• True (tick): CMYK resources are not converted to sRGB, but instead
embedded directly into the AFP output stream.
This benefits performance. However, you have to ensure that the
AFP processor can process the resources.
Bits per pixel This option is only available in b+w mode.
If the value is set at 1 bit per pixel, the result is black and white, if the value is
set at 4 or 8 bits per pixel then the output also includes gray scale. 4 and 8 only
present as different when outputting bitmap images. If this is the case, each
pixel is reproduced with either 4 or 8 bits, providing a more varied gray scale
for the 8 bit option. Selecting 4 or 8 makes no difference to text and vector
graphics - these are created using a gray scale determined by the relevant AFP
command.
Default: 8
Possible values: 1,4 or 8
Image output format Besides the TIFF for all formats, also an AFP resource (*.afp) can be used as an
image - provided that the target format is AFP.
Select one of the following options:
M/Workbench for M/TEXT 6.26 130

The M/TEXT Configuration File
AFP Renderer Explanation
• AFP bitmap for all image formats
• AFP bitmap for all, except JPEG and TIFF (keep in original format)
• TIFF for all image formats: The temporary resource file is evaluated before
the output stream is output. Bitmap images in TIFF format will not be
converted, and will be entered directly into the AFP stream.
Also use this option to i.e. convert pdf pages that previously have been
converted to bitmaps into the TIFF format.
In document design, it is important to check that the TIFFs are
compatible with the software and hardware used to create the AFP
stream (e.g. if you are using a black and white printer check that all
images are black and white). If this is the case, the AFP process will
be much faster (images do not have to be converted, compressed
image formats can be embedded in the AFP output and the AFP
stream is smaller).
TIFF compression The parameter is only available for native images (TIFF for all image
method formats).
Select one of the following compression methods which will then be used for all
TIFFs in the AFP output stream:
• None
• LZW
• ZLib
• PackBits
• JPEG
With None the TIFFs are prcessed without compression.
Image compression LZW compression can be defined for raster graphics.
enabled: The graphics are compressed.
disabled (Default): The raster graphics are processed without compression.
There are also new optional subelements "compression" for specific image
types to overwrite a value set by common "compression" attribute. Every
"compression" element has two mandatory attributes: Attribute "image-
type" specifies an individual image type and attribute "enabled" switches
compression on/of for the image type. Allowed values for "image-type" are
"cmyk", "gray-scale-4", "gray-scale-8", "monochrome" or "rgb". Allowed values
for "enabled" are "true" or "false". These subelements are not visible from
Workbench GUI at the moment.
Additionally to the general compression therer are optional subelements
for image types that overwrite the common compression attribute. Every
subelement has two mandatory attributes:
The image-type attribute specifies an individual image type (allowed values:
"cmyk", "gray-scale-4", "gray-scale-8", "monochrome", "rgb").
The enabled attribute switches compression on/off for the image type.
The the moment these subelements are not implemented in the
M/Workbench GUI but have to be entered in the source code.
Example: general image compression is enabled:
<compression image-type="cmyk" enabled="true"/>
M/Workbench for M/TEXT 6.26 131

The M/TEXT Configuration File
AFP Renderer Explanation
<compression image-type="gray-scale-4" enabled="false"/>
<compression image-type="gray-scale-8" enabled="false"/>
<compression image-type="monochrome" enabled="false"/>
<compression image-type="rgb" enabled="true"/>
This setting requires that graphics are not converted to TIFF graphics
(native="forced").
When extracting a page The option defines how native multi-page images are embedded.
from a multi-page graphic
The setting is optional and only takes effect if the “native” attribute is set to true
or forced.
Possible settings are:
• Embed complete original graphic: The entire original resource is embedded
unchanged as a multi-page object. The desired pages are selected from it.
The effectiveness of the embedding and how many resources are saved
depends on the image complexity and the number of pages.
• Embed only extracted pages : Only the individual pages required are
extracted from an initial multi-page resource and embedded as single-page
objects. The embedding is done exclusively for the previously selected pages
in a newly created native image object.
Maximum resolution Number of bits per pixel.
(DPI) on raster image
conversion If set, the bitmap size will be reduced depending on the size of its target area.
Both with and without the conversion to black and white, it is made sure that
the resolution of bitmap data against its target area is not bigger than the
configured value.
The maxBitmapResolution is set to 300dpi. If the original PDF contains
a photograph of 3618x5120 pixels which is printed into an area of
3.4 x 4.8 cm this means that there are 2700 pixels of the bitmap per
one inch (2700dpi resolution) of its area on paper. The bitmap of
3618x5120 pixels will be scaled down to 402x569 pixels - without
losing print quality at a 300dpi printer.
The parameter has no influence on images in native format.
AFP Renderer Explanation
PDF Handling
M/Workbench for M/TEXT 6.26 132

The M/TEXT Configuration File
AFP Renderer Explanation
Embedding format Select the option PDF to embed a native PDF directly into the AFP stream.
This allows for fast rendering and results in the smallest AFP output with PDF
attachments.
However, the AFP Consumer must support embedded PDFs.
Embedded native PDFs can be displayed as graphics using DocBridge
View SW.
Create a single bitmap This tag, which can be set as an option, automatically renders all PDF pages into
from each PDF page a bitmap if the value is set as True.
<renderer mime-type="application/X-kw-afp"
xmlns:renderer="http://www.kwsoft.de/...
mtext/ext/renderer/afp">
...
<renderer:convert-pdf-to-bitmap>true
</renderer:convert-pdf-to-bitmap>
...
</renderer>
Default: False
In this case, all PDF attachments and images undergo the standard
vectorizing procedure.
This general setting can be limited using the following parameter;
Max. amount of AFP objects created.
If required, this option can also be set manually for older Workbench
versions without carrying out a Workbench update.
If you select the PDF vectorizing process, it is not possible to embed the PDF
page into the AFP stream once and then reference it multiple times.
For this reason, if you need to connect many documents to one another in the
OMS and then attach the same PDF file to every document, we recommend
converting the PDF to a bitmap and using the print file level for the bitmap
resource.
<renderer:convert-pdf-to-bitmap>true
</renderer:convert-pdf-to-bitmap>
...
<renderer:default-resource-levels bitmap=
"print-file"/>
Recommendation
An even better solution in this case is to convert the PDF to single
page Tiffs and use them as the attachment. Prepare an AFP overlay
for every Tiff and install it either directly to the printer or configure
the AFP renderer so that it uses the overlays prepared in the resource
store.
Maximal amount of AFP This option limits the number of AFP objects (bitmaps and vector graphics)
objects created created when rendering a PDF in an AFP. That is, if the number of objects
selected is exceeded by a PDF page, the entire page will be saved as a bitmap.
• -1 (Default): No limit.
• 0: This is the setting in which all PDFs are rendered as bitmaps.
All other settings are interpreted as the maximum number of graphic elements
(bitmaps or vector graphics) that will be created in the AFP renderer during PDF
vectorization.
M/Workbench for M/TEXT 6.26 133

The M/TEXT Configuration File
AFP Renderer Explanation
Texts that are rendered as pure AFP text objects are not included in
this number.
7.4.1.1 Color profiles in the AFP renderer
In the standard AFP renderer configuration, all colors are written into the AFP stream exactly as
they would appear in M/TEXT (e.g. as RGB values with the color profile sRGB). No color profile will
be assigned to the AFP stream, the color values will simply be marked as RGB values. In order
to use other color models or profiles in the AFP stream, you have to enter an ICC color profile
resource to the AFP renderer configuration. You should be able to get the necessary ICC color
profile from your printer hardware manufacturer or printer service.
For tests you could use, for example, the following link: http://www.adobe.com/support/
downloads/iccprofiles/icc_eula_win_end.html.
Special color profiles are imported into M/Workbench as follows:
In the standard AFP renderer configuration, all colors are written into the AFP stream exactly as
they would appear in M/TEXT (e.g. as RGB values with the color profile sRGB). No color profile will
be assigned to the AFP stream, the color values will simply be marked as RGB values. In order
to use other color models or profiles in the AFP stream, you have to enter an ICC color profile
resource to the AFP renderer configuration. You should be able to get the necessary ICC color
profile from your printer hardware manufacturer or printer service.
For tests you could use, for example, the following link: http://www.adobe.com/support/
downloads/iccprofiles/icc_eula_win_end.html.
Special color profiles are imported into M/Workbench as follows:
Once you have defined an output color profile, all image settings specified in the image
section of the AFP renderer configuration (color/black and white images/color depth,
CMYK conversion) will be ignored. All images will be created using the color spectrum
defined by the new color profile.
Output profile Explanation
General
Type The following values are available:
AFP Color Resource: This selection installs a reference to a pre-
installed AFP color management resource, or CMR, in the "document
level resource environment group" of the AFP stream.
M/Workbench for M/TEXT 6.26 134

The M/TEXT Configuration File
Output profile Explanation
Internal sRGB color profile: Graphics will be converted using the
internal sRGB color profile. M/TEXT colors will not be converted, as it is
assumed that they are already within the sRGB color space.
Custom ICC color profile: The ICC color profile entered into the URI
field is used to convert all images and M/TEXT colors.
AFP Name This name references the resource that you entered as an AFP color
resource under Type. It must be written exactly as it is configured in
the processing AFP system (e.g. by the InfoPrint resource manager or a
similar tool).
ICC Color Profile File File name of the ICC profile used to convert colors so that they can be
processed by the AFP processing system, and as they are specified in
the AFP color management resource.
ISOcoated_v2_300_eci.icc
Embedded If this option is activated, the internal sRGB color profile will be
converted to an AFP color management resource and embedded in the
AFP data stream.
Referenced If this option is active, a reference to the sRGB color management
resource is added. The name of this reference will be generated using
information from the ICC color profile. It will either be embedded in the
AFP data stream using the option URI or installed in the target system
prior to this.
M/TEXT Color Value Conversion Select how font and vector graphic colors are converted into the AFP
output:
• According to ICC color profile
• To RGB without ICC color profile consideration
• To CMYK without ICC color profile consideration
CMYK Black Correction This parameter ensures that only the CMYK 'K' component (black) is
used if the color is to be output in gray scale.
7.4.1.2 Color model specific image compression
You have the option of separately configuring image compression for each image type.
This is embedded into the AFP renderer configuration as follows:
1. Open mtext.conf.xml in the Configuration-Project
2. Under Renderer open the area Renderer: AFP
3. Context menu, Option Color model specific image compression
M/Workbench for M/TEXT 6.26 135

The M/TEXT Configuration File
Explanation
General
Color model: Following graphic types are available:
• CMYK
• RGB
• 4-Bit-grayscale
• 8-Bit-grayscale
• Monochrome
Compression • disabled
• enabled
7.4.1.3 Color Mappings
You can use color mappings to replace a specific color or range of colors with a color in the AFP
renderer.
Color mappings are added via the AFP renderer's context menu by selecting Add color mapping
and then selecting Add color mapping or Add color range mapping in the entry's context menu.
The following values have to be set for a color mapping:
Field Description
Color value Specifies the color to be replaced. Must be entered
as an RGB value (e.g. 255,255,255) or a CMYK value
(e.g. 100,100,100,100).
AFP color recognition Specifies the replacement color. Must be entered as
a hexadecimal value (see list below).
M/Workbench for M/TEXT 6.26 136

The M/TEXT Configuration File
Field Description
Scope of validity • All
• Raster graphics (IOCA)
• Text (PTOCA)
• Vector graphics (GOCA)
The following values have to be set for a color range mapping:
Field Description
Color value from Specifies the start of the range to be replaced. Must
be entered as an RGB value (e.g. 255,255,255) or a
CMYK value (e.g. 100,100,100,100).
Color value to Specifies the end of the range to be replaced. Must
be entered as an RGB value (e.g. 255,255,255) or a
CMYK value (e.g. 100,100,100,100).
AFP color recognition Specifies the replacement color. Must be entered as
a hexadecimal value (see list below).
Scope of validity • All
• Raster graphics (IOCA)
• Text (PTOCA)
• Vector graphics (GOCA)
M/Workbench for M/TEXT 6.26 137

The M/TEXT Configuration File
Potential AFP recognition values:
|        | GOCA graphics (vector) | PTOCA text      | IOCA images (raster) |
| ------ | ---------------------- | --------------- | -------------------- |
| 0x0000 | default                | default         | default              |
| 0x0001 | Blue                   | Blue            | Blue                 |
| 0x0002 | Red                    | Red             | Red                  |
| 0x0003 | Magenta                | Magenta         | Magenta              |
| 0x0004 | Green                  | Green           | Green                |
| 0x0005 | Cyan                   | Cyan            | Cyan                 |
| 0x0006 | Yellow                 | Yellow          | Yellow               |
| 0x0007 |                        | default         | White                |
| 0x0008 | color of medium        | Black           | Black                |
| 0x0009 |                        |                 | Dark Blue            |
| 0x000A |                        |                 | Orange               |
| 0x000B |                        |                 | Purple               |
| 0x000C |                        |                 | Dark Green           |
| 0x000D |                        |                 | Dark Turquoise       |
| 0x000E |                        |                 | Mustard              |
| 0x000F |                        |                 | Gray                 |
| 0x0010 |                        | Brown           | Brown                |
| 0xFF00 |                        | default         | default              |
| 0xFF01 |                        | Blue            | Blue                 |
| 0xFF02 |                        | Red             | Red                  |
| 0xFF03 |                        | Magenta         | Magenta              |
| 0xFF04 |                        | Green           | Green                |
| 0xFF05 |                        | Cyan            | Cyan                 |
| 0xFF06 |                        | Yellow          | Yellow               |
| 0xFF07 |                        | default         | default              |
| 0xFF08 |                        | color of medium | color of medium      |
| 0xFFFF |                        | default         | default              |
7.4.1.4 Naming Resources in the AFP data stream
The eight character resource names in the AFP data stream consist of three sections:
• resource type
• OMS parallel stack ID (optional)
• counter (If you do not work with parallel stacks this section is also used for the counter.)
1. The resource type comprises from 1 up to 3 characters. The following identifiers are used:
| Identifier | Resource type            |     |     |
| ---------- | ------------------------ | --- | --- |
| A          | ACTIVE_ENVIRONMENT_GROUP |     |     |
| B          | BAR_CODE                 |     |     |
M/Workbench for M/TEXT 6.26 138

The M/TEXT Configuration File
Identifier Resource type
C OBJECT_CONTAINER
D DOCUMENT
E OBJECT_ENVIRONMENT_GROUP
F FORM_MAP
G GRAPHIC
I IMAGE
J IM_IMAGE
L RESOURCE_GROUP
M MEDIUM_MAP
O# OVERLAY
P PAGE
Q PAGE_GROUP
R RESOURCE
S# PAGE_SEGMENT
T PRESENTATION_TEXT
T1# CODEPAGE
U IMAGE_SEGMENT
C0# CHARSET
The only exception is the fixed name "XXXXXXXX" which is used by the
concatenator tool to store medium maps collected from all concatenated
documents.
2. The OMS parallel stack Id includes two characters. If the AFP data stream is generated
from a parallel stack the number of the parallel stack (1-n) is stored to avoid conflicts. The
value is Base36 encoded, if necessary with leading zeroes.
Parallel stack number 23 = N (base36) results in the characters 0N.
If you do not work with parallel stacks this section is also used for the counter.
3. The counter covers the rest of the 8 digits that are available for the resource name.
Depending on the length of the resource type identifier and the optinal OMS parallel stack
Id it's character number vary.
The counter corresponds to the sequential number per resource type. Counting begins with
1, the step distance is 1. The counter value is Base36 encoded, if necessary with leading
zeroes.
7.4.1.5 Bitmaps, Tiffs and JPEGs in the AFP-renderer
Color conversion is also carried out for bitmaps. If this is the case, each pixel will be converted
individually from the source color profile to the color profile defined in the AFP configuration. If
the image input format does not support a color profile, or if it does not contain any information
on its color profile, sRGB will be used as a default.
If you have determined that the original format is to be maintained, images in TIFF and JPEG
format will be entered into the AFP stream without undergoing any conversion. This setting is
M/Workbench for M/TEXT 6.26 139

The M/TEXT Configuration File
particularly recommended if you require the use of color management, as the color conversion
process is very slow. If you wish to use this setting, prepare the bitmaps in TIFF and JPEG format
and use a single color profile (generally sRGB or Adobe RGB for RGB images, or the profile
recommended by your printing service) if you are preparing the images in CMYK. Configure the
color profile that you used in the AFP renderer and ensure that you have activated the check box
original format. The color profile information will then be entered into the AFP stream. The TIFF
and JPEG images that you have prepared using the correct color profile will be embedded, and
the M/TEXT colors and images in other formats will be converted to the specified color profile.
There are additional configurations available for bitmaps that have a size of 1 bit. As a default,
these images are transparent in AFP.
Open the M/TEXT configuration file mtext.conf.xml and, in the code view, navigate to the AFP
renderer element renderer:images. Here, add the bitmap-background-correction element and
assign the following values to it:
• none: no correction. This the correct option for situations in which the background of each
image should match the color of the medium
• use-triplet (default in color mode): this creates a triplet with suitable color specifications. This
option is only allowed in color mode, as this avoids potential problems with black and white
printers.
• convert: monochromatic 1-bit images are converted to 8 bit images, two colored 1 bit images
are converted to 24 bit RGB images.
• repaint (default in b+w mode): a new area with an assigned background color will be created
behind the original image.
Examples
These settings are used to convert a bitmap graphic to black and white:
<renderer:images bitmap-background-correction="convert"
mode="color" native="false" />
These settings are used to attach a 1 bit graphic to the last page of a PDF. The colors
used in the bitmap differe from black and white.
<renderer:images bitmap-background-correction="convert"
mode="color" bits-per-pixel="1" native="false" />
7.4.1.6 Transparent PNG in the AFP renderer
AFP does not fully support transparent images. The AFP renderer flattens transparent images.
In these cases, the AFP renderer displays an existing background color. Support for image
reduction only applies to M/TEXT TONIC documents.
Please note:
Transparency flattening occurs automatically. Existing graphics that are to be displayed
in AFP output without transparency must not contain any transparency.
7.4.1.7 Adding Paper Sources
Paper trays in the configuration control from which paper tray the paper is to be pulled during
printing. In addition, medium maps and overlays can be assigned to specified paper trays or
M/Workbench for M/TEXT 6.26 140

The M/TEXT Configuration File
symbolic paper trays. A distinction is made between the general default paper tray (Default
paper source) of the target printer and specifically selected paper sources (paper source).
To do this, highlight a Renderer and select the option Add Paper Sources from the context menu.
Option Description
Base URL for medium maps Specify here the path to the directory where the used medium maps
are located, for example mtx://Configuration/Medium_Map. The
specification of the resource in the subordinate medium map refers to
the directory specified here.
Base URL for overlays Directory where the used overlays are located.
7.4.1.7.1 Adding a Default Paper Source (physical)
By selecting the default paper source, you can specify from which paper tray the target printer
will pull the paper by default.
To configure the default paper source, select the Paper Sources node and choose Add Default
Paper Source (Physical) from the context menu.
The number entered in Default Paper Source (physical) is inserted into the AFP paper tray
command.
Only numerical values can be assigned for trays under AFP.
7.4.1.7.2 Adding a physical paper source
Here, a concrete physical paper source of the printer or a media type is assigned to a symbolic
paper tray name. The symbolic paper tray name is referenced in the layout of the template used.
Mark Paper sources an choose Add Physical Paper Source Name in the context menu.
Option Description
Symbolic Paper Source Name Specifies for which symbolic paper tray name the paper tray settings
apply. The Symbolic Paper Source Name is referenced in the document
via the Paper sorce parameter of the layout (TONIC) or the .SECTION
statement (Classic).
Physical Paper Source Name Specifies the fixed number of a printer paper tray.
The name given here is a symbolic name that is referenced in
the document via the parameter PaperSource of the .SECTION
instruction.
Only numerical values can be assigned for trays under AFP.
7.4.1.7.3 Medium maps and overlays for paper sources
Medium maps and overlays can be assigned to specified paper sources. To add a mapped paper
source in an AFP renderer configuration, proceed as follows:
M/Workbench for M/TEXT 6.26 141

The M/TEXT Configuration File
1. Open the configuration file mtext.conf.xml.
2. Open the Renderer: AFP context menu and select Add Paper Sources.
3. In the Paper Sources element context menu, select Add Mapped Paper Source Name.
You can also select Add default paper source (mapped). This is used when no symbolic paper
tray is specified in the document.
4. Select a Symbolic Paper Source Name. If there is no name available, you can create a
symbolic paper source in the structure tree under Global, context menu Add Symbolic Paper
Source and assign a name to it.
5. You can now add Medium Map and Overlay to the mapped paper source in the structure
tree.
Medium Maps must have a name consisting of precisely eight characters. If only the name of the
medium map has been entered, it will only be referenced and must already be available in the
printer environment. If a specific resource is also specified, the renderer includes the resource in
the output stream and references the resource from all pages that contain the specified symbolic
paper source.
In this case, the name of the medium map has to be the same name given within the medium
map resource. Only one medium map can be defined per mapped paper source.
An Overlay must have a name consisting of precisely eight characters. If only the name of the
overlay has been entered, it will only be referenced and must already be available in the printer
environment. If the resource name is also specified, the renderer includes the resource in the
output and the resource references pages with the specified paper source. You can also specify
an offset from the left and the top of the page. There is no limit to the number of overlays in a
mapped paper source.
7.4.1.8 Adding Output Trays
Here, determine the paper tray via which the target printer will output paper by default.
Mark the renderer and choose Add Output Trays in the context menu.
M/Workbench for M/TEXT 6.26 142

The M/TEXT Configuration File
• Enter a Standard Output Tray (physical) of the addressed printer. This will be used when no tray
has been given explicitly for the output. If no standard output tray is defined here, the output
tray that is defined as the default in the printer will be used.
Only numerical values can be assigned for trays under AFP.
7.4.1.8.1 Adding an output tray
This option defines a concrete output tray in the printer.
Mark Output Trays and choose Add Physical Output Tray Name in the context menu.
Option Description
Symbolic Output Tray Name The name given here is a symbolic name that is referenced in the
document via the Output tray parameter of the layout (TONIC) or
the .SECTION statement (Classic).
Physical Output Tray Name Here it is assigned the value of a printer output tray.
7.4.1.9 Adding finishing presets
Finishing is the process in which functions such as folding, hole punching or saddle stitching and
other post-processing are carried out at the same time as printing. The finishing presettings can
be used to configure "stapling commands" directly in the print output stream, for example.
In Serie M/, finishing settings that are to be used in M/OMS during rendering are provided in file
form. These files are format-specific. For the AFP renderer, the finishing settings are transferred
in Medium Finishing Controls. Medium Finishing Control makes it possible to define the various
finishing options for different types of media.
Only one finishing setting can be made per template in the Serie M/. If this is not
sufficient, this must be set up using M/OMS.
The various finishing settings required are each stored in a separate file and registered in
mtext.conf.xml in the AFP renderer settings.
To do this, select the Renderer node and add an entry for each finishing preferences file in the
context menu via the Finishing presets option by assigning a symbolic name.
This symbolic name is then used in the M/OMS stack in the renderer configuration.
Attribute Explanation
Name Specification of a name that can be used to refer to the finishing
presets, e.g. in the renderer extension within the M/OMS configuration
file moms.conf.xml.
M/Workbench for M/TEXT 6.26 143

The M/TEXT Configuration File
Attribute Explanation
Medium Finishing Control Example of a "block stapling" finishing setting in the Medium Finishing
Control for AFP:
7.4.1.10 Adding metadata
To generate the output-specific metadata, a metadata block must be defined within the renderer
definition in the mtext.conf.xml configuration file.
To do this, select the Renderer node, choose Add Metadata from the context menu and Add Item
from the context menu of the created metadatum.
By default, these metadata apply to the entire document. However, they can also be applied to
pages or jobs (s. Section 7.4.1.10.1, “Define scopes”).
When documents are rendered, neutral metadata is converted to output-specific metadata.
The AFP metadata has the format NOP or TLE.
The option "Generate TLE Attribute Qualifier Triplet" allows you to set whether the
optional Attribute Qualifier field should be generated into a TLE record.
M/Workbench for M/TEXT 6.26 144

The M/TEXT Configuration File
7.4.1.10.1 Define scopes
The output-specific metadata can be defined for specific scopes:
Scope Explanation
Job The metadatum is valid for a complete job (collect file).
Document The metadatum is valid for a single M/TEXT document (or an entry in the split
list) within a job.
.KEY ValidFor=document Name,Value
Each document contains a metadata value that is set during rendering. If the
metadata value changes, a new job begins.
The metadatum is valid only for the page where the metadatum is set.
Page
.KEY ValidFor=page Name,Value
The metadate is generated on the first page of a job. A new job starts whenever
a new metadatum is set.
7.4.1.10.2 Add item
Attribute Explanation
Name Text field for entering the name
Value Text field for entering the value
Description Descriptive text
Encoding Name of an available Java character set for which there is an
equivalent in AFP.
Produce if empty This attribute controls whether metadata is created if no value is found
for the corresponding key.
URL An external file or an M/TEXT resource can be entered here instead of a
value.
This is normally only used when XMP metadata is to be
written to PDF files. For AFP it makes little sense to write the
contents of an XML file to an AFP NOP or TLE.
M/Workbench for M/TEXT 6.26 145

The M/TEXT Configuration File
Name, value, and encoding are useful for TLE because all of these attributes can be
specified in a TLE record.
7.4.1.11 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• If you are rendering in AFP or PostScript, the graphics can be loaded to the printer
in advance and then referenced from the print files. During this process, graphic
mapping supports mapping from the original graphics to the resource names on the
printer.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF). If you are rendering in AFP,
graphics can be prepared in advance as AFP page segments or overlays.
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
M/Workbench for M/TEXT 6.26 146

The M/TEXT Configuration File
Image Mapping Explanation
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
If you wish to configure both image to image mapping and mapping
from an image to an AFP resource, you may find that the image name
assigned by AFP resource mapping has already been changed by
image to image mapping.
(Image to image mapping is processed first, followed by mapping to a
resource.)
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
M/Workbench for M/TEXT 6.26 147

The M/TEXT Configuration File
Image Mapping Explanation
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
Alias Name of the AFP resource that is to be used in place of the original image.
References to groups previously defined in a search expression can be used
with the usual $ notation.
The name of the AFP resource must have exactly 8 characters. If the
resulting alias is longer, it will be cropped.
Type For AFP:
• Image: Starts image to image mapping.
• Page-Segment: A page segment will be referenced instead of the original
image in the AFP output stream.
• Overlay: An overlay will be referenced instead of the original image in the
AFP output stream.
You will find more information under Section 7.4.1.11.1, “Configure
the AFP renderer to map images to page segments or overlays”.
Please also note the information in Section 7.4.1.12.1, “Naming AFP
resources”.
• Container: In the AFP output stream, an external resource is generated as
an IOB (Include Object) instead of the original image. The Container type has
special options:
• Object type name:
Specifies the name of an object type that is stored in a container. In the
code, the object-type-name must exactly match one of the predefined
object type names or be set to the value other.
• Object type ID:
M/Workbench for M/TEXT 6.26 148

The M/TEXT Configuration File
Image Mapping Explanation
If the object type name is set to other (in the code or via the GUI), the
object type ID specifies the component ID as defined in the MO:DCA
specification. Possible values are:
Object type ID Component ID
5 IOCA FS10
11 IOCA FS11
12 IOCA FS45
13 EPS
14 TIFF
15 COM Set-up
16 Tape Label Set-up
17 DIB, Windows Version
18 DIB, OS/2 PM Version
19 PCX
20 Color Mapping Table (CMT)
22 GIF
23 AFPC JPEG Subset
24 AnaStak Control Record
25 PDF Single-page Object
26 PDF Resource Object
34 PCL Page Object
45 IOCA FS42
46 Resident Color Profile
47 IOCA FS45 Tile Resource
48 EPS with Transparency
49 PDF with Transparency
51 TrueType/OpenType Font
53 TrueType/OpenType Font Collection
54 Resource Access Table
55 IOCA FS40
56 UP3i Print Data
57 Color Management Resource (CMR)
58 JPEG2000 (JP2) File Format
60 TIFF without Transparency
61 TIFF Multiple Image File
62 TIFF Multiple Image - without
Transparency - File
63 PDF Multiple Page File
64 PDF Multiple Page - with
Transparency - File
65 AFPC PNG Subset
66 AFPC TIFF Subset
67 Metadata Object
68 AFPC SVG Subset
M/Workbench for M/TEXT 6.26 149

The M/TEXT Configuration File
Image Mapping Explanation
Object type ID Component ID
69 Non-OCA Resource Object
• Contains an Object Environment Group:
Whether the container also contains an object environment group or not.
Defaults to false.
7.4.1.11.1 Configure the AFP renderer to map images to page segments or
overlays
The AFP renderer can be set in such a way that the images are replaced by prepared AFP
resources (page segments or overlays).
First, M/TEXT is searched for resources. If no resources are found, the name will be used and it is
assumed that the resource is defined in the receiving environment.
In the image mapping configuration, the option Type is available for the AFP renderer. This option
defines whether the mapping creates Images, Overlays or Page Segments.
If the AFP resources are not on the receiving output device, configure your renderer in
such a way that the resources are transferred to the AFP stream from M/TEXT.
As soon as the AFP resource mapping is configured, the renderer must learn where the M/TEXT
resources are, as they are only referenced in the AFP output stream, not embedded. They should
be available on the output device under the name you have entered.
To define graphic mappings for resources, proceed as follows:
1. Highlight the renderer
2. Context menu, option Add resources
3. Highlight resources
4. Context menu, option Add overlay embedding or Add page segment embedding
Graphic mapping Explanation
Name Name of the page segment or overlays when mapping a graphic to one of the
resources. This can also be created using the command .OCL IPS or .OCL OVL.
You will find more information under the M/TEXT Commands
Reference (MTextCommands_En.pdf).
You can also use wildcards in this process, as described under Section 7.4.1.11,
“Add graphic mapping for resources”.
"ABC*": All page segments with the prefix ABC will be transferred to
the AFP output stream.
Name (regular Name of the resource as a regular expression.
expression)
If this value is set, the entry Name is ignored.
M/Workbench for M/TEXT 6.26 150

The M/TEXT Configuration File
Graphic mapping Explanation
Base URI Path under which the renderer searches for resources.
Usually this is a M/TEXT project (e.g. mtx://myProject).
Extension The file extension for the resource; this is what is searched for - no leading dot.
abc, if all page segments are saved as resources in M/TEXT with the
file extension abc.
Alias Name of the AFP resource that is to be used in place of the original resource.
Generally, this entry can remain empty, so that the name is the same as that
from the OCL command or from image to resource mapping. However, this
entry provides an additional degree of flexibility, as it allows for simple back and
forth placement of AFP resources without having to adjust the model.
The name of the resource that the renderer searches for to paste into the AFP
stream is compiled as follows:
<base-URI>\<Alias>.<Extension>
The value of the <Alias> is the same as the original name, if the field alias
remains empty during configuration.
7.4.1.12 Add AFP Resources
AFP resources used in AFP documents are specified here.
If AFP files included in M/TEXT documents reference external resources, specify here where these
resources are stored.
1. Open Destination
2. Choose Add AFP Resources in the context menu
3. Select AFP Resources
4. For each resource choose Add AFP Resource in the context menu
The name of the resource or a regular expression for the name is specified (e.g. C0.{4} for all
resources that have a six-character file name starting with C0) and the project/folder where the
resources are stored is specified in the Base URI field.
Any file name extension present in the file name must be entered in the Extension field.
If the name of the external resource differs from the name of the resource used in the
document, this is entered in the Alias field.
M/Workbench for M/TEXT 6.26 151

The M/TEXT Configuration File
7.4.1.12.1 Naming AFP resources
The name of the AFP resource or image that is compared to the configuration is a valid URI
string. It uses RFC 3986 percent escaping for disallowed characters. The same escaping must be
used in the name or regular expression field in the configuration, otherwise the configuration
entry cannot find the resource.
The following characters of the original resource name remain unchanged:
dddd[a-z], [A-Z]
[0-9]
-_.!~*'()@:$,;/?:=
All other characters must be specified using percent encoding based on UTF-8.
For example, to find an image name á b.jpg, you must enter %C3%A1%20b.jpg in the
configuration. (%C3%A1 is the UTF-8 value of á, %20 is the space character).
It is recommended not to use special characters (including spaces) and characters with
diacritics in image names (including folder names) when image-to-image mapping is
required in renderers.
7.4.1.13 Add medium map embedding
If an external MM is defined in the SECTION statement (mediumMap=NAME), then one can
enter in the medium map embedding where these medium maps are located so that they can
be embedded in the AFP data stream. For Name you have to enter " * ", for Extension " mm
" and for Base-URI the project where the medium maps are stored (e.g. mtx://Configuration/
MediumMaps).
1. Open Renderer
2. Context menu, Option Add AFP Resources
3. Choose AFP-Resources
4. Context menu, Option Add medium map embedding
7.4.2 HTML renderer
The HTML renderer takes its orientation not from the page layout but from the document
structure. In this way, the document content can be created in pure HTML, and can be formatted
using client specific style sheets if so desired.
You can find more detailed information under Section 8.2.4, “Generating HTML with
M/TEXT”.
M/Workbench for M/TEXT 6.26 152

The M/TEXT Configuration File
Output Profile Explanation
General
MIME Type HTML (application/X-kw-html-structured)
Generate MIME parts (ZIP Per default only the HTML code of the document is rendered. Activate
archive): the checkbox to also render the objects of the document (e.g. images).
Cascading Style Sheet (CSS)
You can find more information on CSS under Section 8.2.4, “Generating HTML with M/TEXT”.
Embedded As a default, the CSS referenced is that on the server. You can use this
check box to integrate the CSS in the HTML output document. Thus
you can make sure that the document is shown with the correct font
on the recipient's browser.
Convert to inline styles Use this option to activate the resolving of the configured CSS style
definitions into HTML inline style attributes.
Background information
This is the syntax of the CSS transformer:
CssTransformer.jar -css:<path_to_css>
-html:<path_to_html> -out:<path_to_html>
URI URI for the Cascading Style Sheet; must be defined in advance.
The URI can be entered as absolute path and as relative path to
M/TEXT project subfolders. Thus, the usage of different project specific
stylesheets is allowed with a single destination.
Valid relative URI's are:
• mtx:style.css
• style.css
• mtx:styles/style.css
• styles/style.css
Document information
M/Workbench for M/TEXT 6.26 153

The M/TEXT Configuration File
Output Profile Explanation
Title Here you can enter a document title for the header.
Author The name of the registered user will be entered into the document
header automatically unless another name is entered here.
Copyright The values entered here will be pasted into the document header as
copyright information.
HTML Template
URI Select an html template. The URI can be entered as absolute path and
as relative path to M/TEXT project subfolders.
Html templates can be used to embed parts of the renderer output
using placeholders. The html template is based on the Apache
FreeMarker templating language.
Example:
<renderer
mime-type="application/X-kw-html-structured"
xmlns:renderer="http://www.kwsoft.de/mtext/
ext/renderer/html-structured">
<renderer:referenced-css>
<renderer:embedded>true</renderer:embedded>
<renderer:uri>mtx:styly/1/mtext.css
</renderer:uri>
</renderer:referenced-css>
<renderer:doc-info>
<renderer:title>Title</renderer:title>
</renderer:doc-info>
<renderer:html-template>
<renderer:uri>mtx://TEXT-27233/templ.html
</renderer:uri>
</renderer:html-template>
</renderer>
You will finde more information about Apache FreeMarker
under http://freemarker.org/docs/index.html.
7.4.2.1 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
M/Workbench for M/TEXT 6.26 154

The M/TEXT Configuration File
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
M/Workbench for M/TEXT 6.26 155

The M/TEXT Configuration File
Image Mapping Explanation
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
7.4.2.2 Add referenced graphics
This setting allows you to include graphics that are included in document templates as hyperlinks
in an HTML. These can then be reloaded from the Internet at the recipient.
To do this, you refer in your model to a graphic that is available in the resource store (e.g. .IMAGE
Url=\\Graphics\Logo.png). To replace the graphic with a hyperlink when outputting a document
as HTML, proceed as follows:
1. Select HTML renderer
2. Context menu, option Add Referenced Image
3. Select referenced graphics
M/Workbench for M/TEXT 6.26 156

The M/TEXT Configuration File
4. Context menu, option Add Name
5. Under Image name, add the name of the graphic with extension.
6. Under Base-URL, enter the URL where the graphic is to be reloaded.
Add a reference in the mtext.conf.xml file for each graphic that you want to replace in the HTML.
7.4.3 Paged HTML renderer options
The paged HTML renderer creates instantly presentable HTML pages with a set layout/page
reproduction. The document contents are formatted and placed as on printed pages, all graphics
are in fixed positions, end/footnotes are set. Each individual line is contained in the HTML as an
absolute positioned div block with fixed word spacing.
For more information see Section 8.2.4, “Generating HTML with M/TEXT”.
Output Profile Explanation
General
MIME Type Paged HTML (application/X-kw-html)
Specify fallback font The Embedded has to be active to make the Paged HTML
renderer embed the used TTF fonts in the generated HTML
document.
With this option the indicated font is completed by an alternative font.
<style type="text/css">
@font-face {
font-family: 'EAAAAH+DejaVuSansCondensed';
src: url(data:font/truetype;charset=utf-8;base64,
AAEAAAATAQA......
}
</style>
M/Workbench for M/TEXT 6.26 157

The M/TEXT Configuration File
Output Profile Explanation
<div style="font-family:'EAAAAH+DejaVuSansCondensed',
'SANS'; font-size:12.0pt">
The <style> block with @font-face embeds the DejaVuSansCondensed
font in the HTML.
In the <div> block the font is referenced in the font-family. Additionally,
the alternative font 'SANS' is defined. It is used if the browser does not
support the original font (which might occur in older browser versions).
Generate MIME parts (ZIP archive) Per default only the HTML code of the document is rendered. Activate
the checkbox to also render the objects of the document (e.g. images).
Replace soft hyphen by minus For quite often errors occur with soft hyphens in email messages
character edited by mail clients the renderer can be configured in a way that soft
hyphens at the end of a line are replaced by 'normal' hyphens (minus
characters).
Activate the option to replace soft hyphens at the end of a line by
'normal' hyphens (minus character) (default: inactive).
Document information
Title Here you can enter a document title for the header.
Author The name of the registered user will be entered into the document
header automatically unless another name is entered here.
Copyright The values entered here will be pasted into the document header as
copyright information.
7.4.3.1 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
M/Workbench for M/TEXT 6.26 158

The M/TEXT Configuration File
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
M/Workbench for M/TEXT 6.26 159

The M/TEXT Configuration File
Image Mapping Explanation
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
7.4.3.2 Add referenced graphics
This setting allows you to include graphics that are included in document templates as hyperlinks
in an HTML. These can then be reloaded from the Internet at the recipient.
To do this, you refer in your model to a graphic that is available in the resource store (e.g. .IMAGE
Url=\\Graphics\Logo.png). To replace the graphic with a hyperlink when outputting a document
as HTML, proceed as follows:
1. Select Paged HTML renderer
2. Context menu, option Add Referenced images
3. Select referenced graphics
4. Context menu, option Add Name
5. Under Image name, add the name of the graphic with extension.
6. Under Base-URL, enter the URL where the graphic is to be reloaded.
M/Workbench for M/TEXT 6.26 160

The M/TEXT Configuration File
Add a reference in the mtext.conf.xml file for each graphic that you want to replace in the HTML.
7.4.4 M/TEXT intermediate format renderer options
(MFD)
The M/TEXT intermediate format renderer creates the M/TEXT internal format MFD.
• This is used (default) when no renderer has been stated in a destination.
• If M/OMS is used as the output system, this renderer has to be defined for the destination
OMS.
• This renderer is also always used for the preview in M/TEXT.
Other renderers that you enter for the preview destination will be ignored.
MFD Renderer Explanation
MIME Type MTEXT intermediate format
("application/XX-mtext-intermediate-format")
Enable font metric correction This option permits calculations which are necessary in order to make
font-metric corrections when rendering from the intermediate to the
end format.
You will find more information under Standard Destination.
Include document structure You can edit document structure information when creating a
information document in the M/TEXT intermediate format (MFD). If you tick the
check box 'enable-document-structure-information', it will create
a structure tree and transfer the structure information from the
commands .FORM and .FORMFIELD as well as the description of the
interactive form fields. It is then available in the event that output takes
place in a format requiring structure information. (e.g. PDF/UA).
You will find more information under Section 8.2.3,
“Accessible PDF/UA Documents”.
M/Workbench for M/TEXT 6.26 161

The M/TEXT Configuration File
MFD Renderer Explanation
Include TONIC DOM
Specifies that the creation of the frozen DOM takes place.
When formatting a TONIC document to a destination with M/TEXT
Intermediate Format renderer, the TONIC DOM can be included in
the rendered result (MFD). This is required to allow to process the
MFD later by the TONIC HTML and TONIC Scriptable renderers (see
Section 7.4.11, “TONIC HTML renderer options” and Section 7.4.12,
“TONIC Scriptable renderer options”).
true: TONIC DOM inclusion into the MFD is possible. The inclusion of
the TONIC DOM is then dependent on the output paging parameter of
a sections output target element:
• The TONIC DOM inclusion is done, if in a document the output
paging parameter of any sections output target is set to unknown or
pageless.
• If the output settings parameter is not explicitly set, then its default
value is unknown. This means that in this case the TONIC DOM
inclusion is also done.
false: The TONIC DOM inclusion is never done, even not, if any
sections output paging parameter would explicitly be set to pageless.
Freezing of the DOM
When included in the MFD, the M/TEXT TONIC DOM gets "frozen" to
the state that is valid at the time the document is being formatted,
to make sure, that the content of the document cannot change when
rendered via TONIC HTML/Scriptable renderers later. The DOM
freezing is done in two steps:
1. The current state of the resources referenced from the document
is preserved by storing the hash uniquely identifying the state of
the resources into the frozen DOM.
2. The results of the execution of all JavaScript expressions in
the document and in the referenced resources (models, data
models) is preserved in the frozen DOM. This is to prevent getting
different results when rendering later in expressions that may
rely on current date or results of a web service call.
For more details, refer to the chapter "Output paging" in the
manual "M/TEXT TONIC - Text administration".
7.4.5 PCL renderer options
Below you will find detailed explanations of the available options under the corresponding
categories:
M/Workbench for M/TEXT 6.26 162

The M/TEXT Configuration File
PCL Renderer Explanation
General
MIME Type PCL
Disable compression for Soft fonts are not compressed during creation.
generated soft fonts
Enable Color PCL Color support will be activated (PCL 5c).
Default: False
With False, all colors will be converted into grey shades.
Disable PJL Defines whether the printer language PJL (Printer Job Language) is
permitted for the rendered output. Set this value at True, if the printer
does not support this function.
Default: False
By default, the output contains the following information that the PCL-
renderer makes available in the PJL-header:
• Print Job Name
• Resolution information
• Copy (via .OCL PAGE_CONTROL COPY)
• Collation (via .OCL PAGE_CONTROL COLLATION)
Consider font text offset in HPGL The value "true" should be set for pcl printers which ignore the left
character positioning offset of softfont characters on the first position of printed text in
hpgl mode. If this option is true then the left offset is added to the x-
coordinate of text position.
In HPGL mode it might happen that a PCL printer ignores the left offset
of softfont characters on the first position of printed text.
M/Workbench for M/TEXT 6.26 163

The M/TEXT Configuration File
PCL Renderer Explanation
In this case click the checkbox (true) to add the left offset to the x-
coordinate of text position.
Default: False
Disable HPGL Per Default the HPGL (Hewlett-Packard Graphics Language) is active. If
your printer does not support this language you can de-activate it with
this option.
Render hyperlinks as normal text Use this option to render hyperlinks to normal text in the output
document.
Scale bitmaps to target resolution Per default ( false ) bitmaps are only scaled if they are bigger than
needed.
With the option set to true bitmaps are always scaled to the desired
size - unless they already have that size.
The resolution corresponds to the target resolution that is
defined for the destination which is in use.
Default font conversion format When rendering AFP images that contain fonts that are not configured
the imares are generated on the fly.
The AFP raster and outline fonts (PFB) are converted to an AWT font in
a way that they can be processed.
For the document output, the renderer per default executes an on
the fly conversion to a raster format. (Thus, the configuration remains
compatible with former versions and consistent with <pcl-font>.)
Alternatively, you can select scalable to generate scalable fonts. All
AFP devices support scalable fonts. Furthermore, they are smaller than
bitmaps and independent of the output device's resolution.
Resolution (DPI) for generated This option allows you to specify the resolution (in dpi) used for raster
raster soft fonts soft font creation. Possible values are 300 and 600.
If the resolution is to be 600 dpi, for some printers the resolution
600 dpi must also be specified. To do this, set the value of the target
resolution under Destinations - Destination - pcl to 600.
If you do not enter a value here, the renderer produces raster soft
fonts without a specific stored resolution, so-called PCL bitmapped
fonts. These are backwards compatible with earlier PCL versions. They
are not recommended for LaserJet 4 printers and later models.
7.4.5.1 Transparent PNG in PCL renderer
PCL does not fully support transparent images. The PCL renderer flattens transparent images.
In these cases, the PCL renderer displays an existing background color. Support for image
reduction only applies to M/TEXT TONIC documents.
PLEASE NOTE: Compatibility violation:
Transparency flattening occurs automatically. Existing graphics that are to be displayed
in PCL output without transparency must no longer contain any transparency.
M/Workbench for M/TEXT 6.26 164

The M/TEXT Configuration File
7.4.5.2 Paper sizes
The PCL renderer supports the following paper sizes: letter, legal, executive, ledger, A5, A4, A3.
The Legal paper size will automatically be set if you state a paper size that is not supported.
You will find more information under Section 7.2.3, “The Destination Defaults”.
7.4.5.3 Scalable Font Unit Converter
It may be the case that character positioning is shifted horizontally when printing documents
to certain PCL printers (this may result in too much space between characters or text that is
crowded together). To solve this problem, select a scalable font unit converter. Scalable font unit
converters calculate scalable TTF font metrics based on a special algorithm.
1. Select Renderer: PCL
2. Context menu, option Font metric calculation method
There are two classes available:
1. TFM to PCL Unit Converter: The algorithm converts the TTF font's TFM values to PCL
measurement units. (For more information please consult the HP PCL 5 Developer's Guide.)
2. TTF to PDF Unit Converter (Default): This converter uses an algorithm that adapts true
type units into PDF units. (This is the same procedure used in the previous M/TEXT release).
7.4.5.4 Adding a macro range (PCL)
You can configure a macro level using a renderer for a PCL type destination. This allows for
graphics that are used several times in a data stream to be written to the data stream once only.
Assigning a defined macro level is necessary, for example, if there are already macros in the
persistent cache of the printer unit.
Dynamically optimized macros are created from the document's graphics as they are output to
the destination. These macros are placed at the beginning of the data stream and provided with
consecutive numbers from the assigned number group. The numbers are then used to output
the macros in the appropriate position within the data stream.
For more information about PCL Graphics see Section 7.4.5.9.1, “Examples for Mapping
images onto PCL macros”).
1. Open a PCL Destination
2. Choose Add Renderer in the context menu
M/Workbench for M/TEXT 6.26 165

The M/TEXT Configuration File
3. Choose Add Macro Range in the context menu
The parameters From: and To: which belong to this option provide a value area which assigns a
number to each graphic. At runtime, the number will be used to reference the relevant graphic at
the beginning of the data stream within the documents in question.
The parameter Invocation specifies how the macro should be called. Possible values are call and
execute.
Example:
With a value area of From: 1 and To: 20, a maximum of 20 graphics with the numbers 1
to 20 will be placed at the beginning of the data stream.
7.4.5.5 Adding Paper Sources
Paper trays in the configuration control from which paper tray the paper is to be pulled during
printing. A distinction is made between the general default paper tray (paper trays) of the target
printer and specifically selected paper sources (paper tray).
The number inserted in Default Paper Source (physical) is put into the PCL-paper tray
command Esc&l<x>H instead of the <x>.
7.4.5.5.1 Adding paper sources
Here you can determine the paper source from which the target printer will take paper by
default.
To do this, highlight a Renderer and select the option Add Paper Sources from the context menu.
• Default Paper Source (physical): Insert a standard paper tray of the addressed printer. This will
be used when no tray has been given explicitly for the output. If no standard paper tray is
defined here, the paper tray that is defined as the default in the printer will be used.
Only numerical values can be assigned for trays under PCL.
• Media Type: Some PCL printers support the specification of a medium as paper source. The
paper tray in the printer can be selected using either the Physical Paper Tray Name, the
Medium Type, or a combination of both options.
7.4.5.5.2 Adding a paper source
Here, a concrete physical paper source of the printer or a media type is assigned to a symbolic
paper tray name. The symbolic paper tray name is referenced in the layout of the template used.
Mark Paper sources an choose Add Physical Paper Source Name in the context menu.
• Physical Paper Source Name: Specifies the fixed number of a printer paper tray.
Only numerical values can be assigned for trays under PCL.
M/Workbench for M/TEXT 6.26 166

The M/TEXT Configuration File
The name given here is a symbolic name that is referenced in the document via the parameter
PaperSource of the .SECTION instruction.
Possible values for PCL5 are:
1 - Paper from a printer-specific tray
2 - Paper from a manual feeder
3 - Envelope from a manual feeder
4 - Paper from the lower tray
5 - Paper from an optional paper source
6 - Envelope from an optional envelope source (This option has to be set in connection with
the selection of envelopes in the Page Size command.)
• Media Type: Some PCL printers support the specification of a medium as paper source. The
paper tray in the printer can be selected using either the Physical Paper Tray Name, the Media
Type, or a combination of both options.
• Symbolic Paper Source Name: Specifies for which symbolic paper tray name the paper tray
settings apply. The Symbolic Paper Source Name is referenced in the document via the Paper
sorce parameter of the layout (TONIC) or the .SECTION statement (Classic).
7.4.5.6 Adding Output Trays
Here, determine the paper tray via which the target printer will output paper by default.
Mark the renderer and choose Add Output Trays in the context menu.
• Enter a standard output tray of the addressed printer. This will be used when no tray has been
given explicitly for the output. If no standard output tray is defined here, the output tray that is
defined as the default in the printer will be used.
Only numerical values can be assigned for trays under PCL.
7.4.5.6.1 Adding an output tray
This option defines a concrete output tray in the printer.
Mark Output Trays and choose Add Physical Output Tray Name in the context menu.
The name given here is a symbolic name that is referenced in the document via the Output tray
parameter of the layout (TONIC) or the .SECTION statement (Classic). Here it is assigned the value
of a printer output tray.
Possible values for PCL5 are:
• 1 - Upper output tray
• 2 - Lower output tray
M/Workbench for M/TEXT 6.26 167

The M/TEXT Configuration File
7.4.5.7 Adding metadata
To generate the output-specific metadata, a metadata block must be defined within the renderer
definition in the mtext.conf.xml configuration file.
To do this, select the Renderer node, choose Add Metadata from the context menu and Add Item
from the context menu of the created metadatum.
By default, these metadata apply to the entire document. However, they can also be applied to
pages or jobs (s. Section 7.4.5.7.1, “Define scopes”).
When documents are rendered, neutral metadata is converted to output-specific metadata.
The output-specific metadata has the following format:
Format of output specific Explanation
metadata
PCL PJL or PCL
7.4.5.7.1 Define scopes
The output-specific metadata can be defined for specific scopes:
Scope Explanation
Job The metadatum is valid for a complete job (collect file).
Document The metadatum is valid for a single M/TEXT document (or an entry in the split
list) within a job.
.KEY ValidFor=document Name,Value
Each document contains a metadata value that is set during rendering. If the
metadata value changes, a new job begins.
Page The metadatum is valid only for the page where the metadatum is set.
.KEY ValidFor=page Name,Value
The metadate is generated on the first page of a job. A new job starts whenever
a new metadatum is set.
7.4.5.7.2 Add item
Attribute Explanation
Value Text field for entering the value
Here you can specify, for example, the name of a metadata
key that you have defined in the destination.
If you have defined the following metadata key in the
destination:
M/Workbench for M/TEXT 6.26 168

The M/TEXT Configuration File
Attribute Explanation
<key name="FORM" type="String">${Formular}</key>
...you can access it in the PCL renderer via the metadata
element as follows:
<renderer:metadata type="pjl"
xmlns:metadata="http://www.kwsoft.de/mtext/ext/
renderer/pcl/metadata/pjl"
occurrence="job">
<metadata:item type="COMMENT">${FORM}</
metadata:item>
</renderer:metadata>
In moms.conf.xml you then define passing parameters to the
renderer extension:
<StackExtension:ExtensionConfiguration \
destination="pcl" \
outputFilenamePrefix="pstackcollection"
outputFilenameExtension="pcl" \
outputMode="SINGLE_AND_APPEND_DOCUMENT" \
persistRenderedDocuments="false"
coverpagePosition="NONE" \
persistInterpretedDocument="true" \
renderInput="INTERPRET_GENERATED_MCJ">
<StackExtension:KeyConfiguration>
<StackExtension:JobKeyParameters>
<StackExtension:KeyParameter
parameter-
name="NameDesInOmsGesetztenParameter" parameter-
type="M/OMS-Parameter"
key-name="Formular" />
</StackExtension:JobKeyParameters>
</StackExtension:KeyConfiguration>
</StackExtension:ExtensionConfiguration>
Type Type of the Metadata
Via the format PCL with element type raw it is possible to
write PCL commands into the data stream.
Description Descriptive text
Encoding Name of an available Java character set for which there is an
equivalent in AFP.
Produce if empty This attribute controls whether metadata is created if no value is found
for the corresponding key.
URL An external file or an M/TEXT resource can be entered here instead of a
value.
Name, value, and encoding are useful for TLE because all of these attributes can be
specified in a TLE record.
7.4.5.8 Adding finishing presets
Finishing is the process in which functions such as folding, hole punching or saddle stitching and
other post-processing are carried out so that they take place at the same time as printing. The
Finishing presets can be used, for example, to configure "stapling commands" directly in the
print output stream.
In the Serie M/, finishing settings that should be used in M/OMS during rendering are provided
in file format. These files are format-specific. For the PCL renderer, the finishing settings are
M/Workbench for M/TEXT 6.26 169

The M/TEXT Configuration File
stored in so-called PJL snippets. A PJL snippet is a small section of PJL code that contains specific
instructions for finishing options.
Only one finishing setting can be made per template in the Serie M/. If this is not
sufficient, this must be set up using M/OMS.
The various finishing settings required are each stored in a separate file and registered in the
mtext.conf.xml in the PCL renderer settings.
To do this, select the Renderer node and add an entry for each finishing presets file in the context
menu via the Finishing presets option by assigning a symbolic name.
This symbolic name is then used in the M/OMS stack for the renderer configuration.
Attribute Explanation
Name Specification of a name that can be used to refer to the finishing
presettings, e.g. in the renderer extension within the M/OMS
configuration file moms.conf.xml.
PJL snippet Specification of a resource file that injects the corresponding
commands into the output file.
A PJL snippet for finishing settings could look like this:
7.4.5.9 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
M/Workbench for M/TEXT 6.26 170

The M/TEXT Configuration File
4. Context menu, Add image to image mapping or Add image to macro mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
M/Workbench for M/TEXT 6.26 171

The M/TEXT Configuration File
Image Mapping Explanation
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
Invocation There are three options for calling macros: execute, call and overlay.
• call (Default): The process for calling a macro begins here, too, on the basis
of the current changed output environment. This environment will be saved
before the macro call. Changes that take place during the macro call are
saved in the changed output environment, however they are not saved until
the macro call is finished. Finally, the output environment will be reset to the
status it had before the macro call.
• overlay: If a macro is activated as an automatic overlay, the macro call is the
final operation carried out during the output of every page. Before the macro
call, the current changed output environment is saved and replaced with the
overlay environment. This is a combination of the user's standard settings
and the current changed output environment. Changes to the settings made
during the macro call are not saved in the changed output environment
until after the macro has run. Finally, the previously valid changed output
environment is valid once more.
Base URI Path under which the renderer searches for resources.
Usually this is a M/TEXT project (e.g. mtx://myProject).
M/Workbench for M/TEXT 6.26 172

The M/TEXT Configuration File
Image Mapping Explanation
Extension The file extension for the resource; this is what is searched for - no leading dot.
pcl, if all prepared resources are saved in M/TEXT with the file
extension pcl.
Macro ID Unique macro ID.
7.4.5.9.1 Examples for Mapping images onto PCL macros
Mapping images onto a PCL macro takes place in the mtext.conf.xml.
There are two ways of incorporating it there:
First mapping
This specification states that a .GRF instruction with the image name "dog.jpg" has been found in
a document.
.GRF dog.jpg 20/20/90 A3000 A7000
The PCL-renderer tries to find a "dog.pcl" macro file in "C:/Work/FOP/Macros". If
the macro exists and the .GRF instruction with "dog.jpg" occurs the first time in the
document, the macro will be inserted in an output-PCL file and called up via a suitable
PCL-command. If the request to call up the image occurs another time in the document,
only the PCL-command to call the "dog.pcl" macro will be inserted.
"dog.pcl" has to have the macro-ID as the first PCL-command in the file.
If, in a .GRF instruction, there is an entry for the size of the image (or for the rotation angle) this
setting will be ignored and not taken into consideration in the inserted macro. The macro will be
inserted at the position stated in the .GRF instruction (in the example, 20/20/90 will be ignored
and the macro will be inserted at the position A3000 A7000).
If no macro exists, an error message will be issued.
The "call" value will be used as the default when the "invocation" attribute is not
defined.
For the first mapping things can be simplified by using a "wildcard":
M/Workbench for M/TEXT 6.26 173

The M/TEXT Configuration File
Second mapping
In this case, the PCL renderer always inserts a call of the macro with the ID 40, if it finds a .GRF
instruction with the image name "doc.jpg" in the document. The difference between this and
the previous macro-specification is that this macro is not inserted in the PCL output file when
the .GRF instruction with "doc.jpg" occurs the first time. This means that the printer, which
outputs the PCL output file, has to already have the PCL macro with the ID 40 in its memory.
7.4.6 PDF renderer options
Below you will find detailed explanations of the available options under the corresponding
categories:
M/Workbench for M/TEXT 6.26 174

The M/TEXT Configuration File
M/Workbench for M/TEXT 6.26 175

The M/TEXT Configuration File
When rendering AFP images on-the-fly fonts are created.
PDF Renderer Explanation
General
MIME Type PDF
PDF version Used PDF version (1.4, 1.5, 1.6, 1.7, 2.0)
PDF/VT requires the PDF version 1.6. Under Section 8.2,
“Special Formats” and Section 8.2.3, “Accessible PDF/UA
Documents” you will find information on which functions are
available with which versions.
ZUGFeRD compliance Supports standardized electronic invoices. The format PDF/A-3,
necessary for this procedure, is set automatically. Depending on the
format of the XML attachment, the ZUGFeRD document will be created
in version 1.0, 2.0 or 2.1 (Factur-X). If no ZUGFeRD attachment is found
in the M/TEXT document, the renderer will not create a ZUGFeRD
document.
M/Workbench for M/TEXT 6.26 176

The M/TEXT Configuration File
PDF Renderer Explanation
For more information see Section 8.2.2, “Electronic Invoices
(ZUGFeRD)”.
PDF/UA compliance You need document structure information to create barrier free PDF/
UA documents. If you tick the check box, it will create a structure tree
and transfer the structure information from the commands .FORM and
.FORMFIELD as well as the description of the interactive form fields.
For the time being, hyperlinks in header or footer are not
supported in PDF/UA documents.
You will find more information under Section 8.2.3,
“Accessible PDF/UA Documents”.
PDF/X-Mode The generated output is PDF/X compliant.
You can select from PDF/X-3:2003 [PDF v1.4] and PDF/X-4:2008
[PDF v1.6]. PDF/X-4 is the ISO 15930-7 Standard which allows for
transparency within the PDF. Available are PDF/X-3:2003 [PDF 1.4],
PDF/X-4:2008 [PDF 1.6] and PDF/X-6 [PDF 2.0]. PDF/X-4 conforms to ISO
15930-7. PDF/X-4 conforms to ISO 15930-9.
Default:
PDF/X Disabled
This option can restrict the functionalities of the PDF
renderer.
PDF/A-Mode The generated output is compliant to the following PDF/A modes,
which define additional requirements and restrictions for PDF
documents in order to keep them legible long term.
This option can restrict the functionalities of the PDF
renderer and increase the size of the output.
Default:
PDF/A disabled
Supported versions: PDF/A-1a, PDF/A-1b, PDF/A-2a, PDF/A-2b, PDF/
A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u, PDF/A-4.
• If a PDF attachment is integrated into PDF output, the
Adobe XFA is replaced with Acroforms for interactive forms
in order to prevent errors in the output.
• If desired, you can validate the files at http://www.pdf-
tools.com/pdf/pdfa-online-pruefen.aspx.
You will find detailed information on PDF/A mode, ISO
certification etc. under Section 8.2.2, “Electronic Invoices
(ZUGFeRD)”.
Render hyperlinks as normal text Use this option to render hyperlinks to normal text in the output
document.
Form fields as non-interactive All renderers - except the PDF renderer - automatically replace
graphics interactive fields with simple graphic representations (e.g. a combobox
will be replaced with a frame and no underlying function).
M/Workbench for M/TEXT 6.26 177

The M/TEXT Configuration File
PDF Renderer Explanation
If this check box is activated, interactive form fields will be output as
inactive even when output by PDF renderers which makes sense for
direct printing for example.
This is needed especially if the PDF output is concatenated
into one stream in M/OMS because multiple interactive
forms most usually cannot coexist in a single PDF output
stream (form field names must be unique in PDF).
PDF/VT Check this box if you wish to define a renderer to output the format
PDF/VT.
This will automatically implement the necessary PDF versions and
format settings.
In addition, this check box adds the settings required for PDF/VT to the
bottom area of the dialog.
Remove duplicate fonts from PDF PDF attachments from a system other than M/TEXT may contain the
attachments same font multiple times under different names, or the same font may
be embedded on every page of the PDF. The PDF renderer analyzes
the PDF and the fonts and removes fonts that appear twice from the
attachment. However, this analysis can affect the performance and
should only be activated when you are sure that fonts could be present
more than once in the attachments and when processing large stacks
with documents containing PDF attachments.
Remove navigation objects from If this option is enabled (default), navigation objects (e.g. links to PDF
PDF attachments pages) are removed from attachments. If it is disabled, valid navigation
objects are kept and invalid ones (e.g. those without destination) are
removed.
It makes sense to leave this option active if the PDF is intended
exclusively for printing. Processing is faster this way and the rendered
PDF is smaller.
Disable full font embedding in By default, the renderer fully embeds TTF fonts into interactive form
interactive forms fields to ensure that PDF viewers use the intended font when users
edit text in those fields.
When this option is enabled, the renderer stops fully embedding TTF
fonts for interactive forms. Instead, it only writes the font name from
the TTF file along with other required PDF font properties. If a user
enters new text into the resulting PDF file, the viewer replaces the font
with a built-in or system font to display the edited field and show the
final text after the user confirms the changes.
By default, this option is unchecked.
Exception: This option is ignored if a font's embedding permissions
prohibit full embedding. Some commercial fonts have a flag set in the
TTF metadata to restrict embedding; in that case, the font will not be
embedded in the PDF file even if this option is disabled.
Maximum image resolution (DPI) If you set this parameter, all embedded graphics with a higher
resolution than the one set will be scaled down.
Please note that changing graphic resolution can cause serious
performance issues.
Landscape mode The following options are available for outputting PDF documents in
landscape mode:
Swap page width and height (default): The paper size matches the
dimensions for landscape mode (e.g. requires a sheet with a width of
297mm and a height of 210mm). This method can be used to print in
landscape even if the printer does not technically support this format.
M/Workbench for M/TEXT 6.26 178

The M/TEXT Configuration File
PDF Renderer Explanation
Rotate content clockwise: The size and orientation of the paper
remain in portrait format, but all other objects on the page (text,
image, or vector graphics) are turned clockwise.
Rotate content counterclockwise: The size and orientation of the
paper remain in portrait format, but all other objects on the page (text,
image, or vector graphics) are turned counterclockwise.
PDF attachments form fields Determines how the renderer behaves if the same form fields (filled
merging with the same or different data) appear in several PDF attachments.
• Keep original field names (default): All form fields with the same
name are listed under a joint, superior field.
You should not use this option if the PDF attachment form fields
have the same name, but different field types.
• Generate unique field names: A superior field is created for every
attachment page with form fields. All fields receive a unique name
and have no effect on other fields.
The resulting PDF file is not suitable for additional automatic
processing, as inserting a unique, superior field changes the names
of all fields.
PDF attachments with interactive forms are not saved in the cache, as
doing so always requires processing all page notes. This is the only way
they can be correctly merged with the existing AcroForm in rendered
documents.
Encryption
Encryption Type Possible values:
128-bit RC4 | 40-bit RC4 | 64-bit RC4 | 128-bit AES | 256-bit AES
The encryption procedure AES_128 is available as of PDF
Version 1.6, the encryption procedure AES_256 is available as
of PDF Version 1.7. To use these encryption procedures, the
JCE Unlimited Strength Jurisdiction policy files from Oracle
must be installed.
You can use these parameters to encode the PDF output to protect it
from unauthorised access.
User Password
If a password to open the document (User Password) has been
Owner Password
assigned, the user must enter this password to open the PDF.
No Copy
Using the Owner Password (also Master Password), permission
settings such as printing, editing, and copying content in the PDF can
No Edit
be changed or restricted. Recipients do not need a password to open
the document.
No Print
If a PDF file is provided with both passwords, it can be opened with
No Annotations
any of the passwords. However, to change the restricted functions, the
Owner Password must be used.
Passwords can be set statically as well as dynamically via variables, e.g.
${P}. They are then set via a .KEY statement in a block, e.g.
.KEY VALIDFOR=JOB P,Passwort123
Encrypt Metadata Possible values:
true | false
M/Workbench for M/TEXT 6.26 179

The M/TEXT Configuration File
PDF Renderer Explanation
Color Management
It is necessary to specify a color profile for printing PDF/X and PDF/A.
Color Profile Name of one of the color profile files (ICC) activated on the M/TEXT
Server.
• mtx://Configuration/AdobeRGB1998.icc
• //Configuration/AdobeRGB1998.icc
You can use the button to select a color profile resource from the
workspace.
M/Workbench for M/TEXT 6.26 180

The M/TEXT Configuration File
PDF Renderer Explanation
The entry set here will be added to the PDF output stream as a color
Output Intent, profile identifier.
OutputConditionIdentifier
If you have defined an optional RegistryName, the
OutputConditionIdentifier must include a reference name that is
registered in a color management such as http://www.color.org. This
allows the PDF reader to access a pre-loaded or pre-defined color
profile; it doesn't have to read and interpret the PDF's entire profile
stream.
Disable sRGB colorspace Here you determine whether the sRGB color space is saved in the PDF.
Default: False
You will find more information on the standard definition of
the color space under http://www.w3.org/Graphics/Color/
sRGB.html.
If you set this option at True, the PDF will be considerably
smaller.
Output Intent, RegistryName Optional entry of the registry name for the color profile.
If you have entered a registry name, the OutputConditionIdentifier
must be identified as a reference name. If this is the case, the PDF
reader no longer needs to read the PDF's profile stream, as the color
profile is already loaded or installed.
• http://www.color.org: When this value is entered, color.org
manages the color. The OutputConditionIdentifier is entered
into the relevant spreadsheets under http://www.color.org/
registry/index.xalter and http://www.color.org/chardata/
drsection1.xalter.
• <empty value>: The color profile selection takes place via the
selection of the color profile resource in the workspace or neither
PDF/X or PDF/A can be printed.
Blank Page Creation
Insert empty pages to match page Within the relevant document page side constraints, you can use
side constraints this option to print a document front page defined as a document
front page and/or a back page defined as a document back page. If
necessary, this will be done by inserting an empty page.
…. also after the last output page By using the "insert-last-page-blank-page" option, it is ensured that the
last page of the PDF file is a even page (back page).
This option is useful when multiple PDF output files need to be
correctly merged in a parallel M/OMS stack (with empty back pages).
Insert empty back pages in As a default, no empty page will be printed in simplex mode. If you tick
simplex mode this option, empty back pages will be printed in simplex mode.
M/Workbench for M/TEXT 6.26 181

The M/TEXT Configuration File
PDF Renderer Explanation
PDF/VT
You will find general information on PDF/VT and concrete examples of metadata integration
under Section 8.2.1.3, “PDF/VT Document Structure in the Serie M/”.
Job DPart metadata (xml XML template for integrating PDF metadata into Job DParts for M/TEXT
template) and M/OMS. This is typically information on the sender.
Document group DPart metadata M/TEXT uses template files that describe the metadata for every
(xml template) DPart hierarchy level. Generally, this is information on the document's
recipient.
Here, you can use the icons to to select and sort metadata templates
for individual DPart hierarchy levels.
M/TEXT requires template files in XML format that describe the
metadata structure that is to be created by the relevant DPart node.
Document DPart metadata (xml M/TEXT uses an XML template file to create the correct DParts for
template) the document elements. The document DPart metadata controls, for
example, the sheet orientation and the color mode.
This allows customer implementation behavior to be
overwritten.
Paper Source Mapping To support PDF/VT, a paper tray mapping for the PDF renderer can be
defined in an XML file. This file is specified here.
Further information on the PDF/VT metadata can be found
in the Section 8.2.1.4, “Creating PDF/VT Documents using
M/TEXT and M/OMS”.
Signature
Sign document true/false
sign-document="true"
Visualise signature true/false (default)
Specifies whether a visualisation text is output in the signature field.
M/Workbench for M/TEXT 6.26 182

The M/TEXT Configuration File
PDF Renderer Explanation
Visualisation text Text that will be output in the signature field. The $DATE and $TIME
placeholders can be used, which will be replaced by the current date
and time when rendering the PDF file. It is also possible to define
date/time formatting strings which contain the sample letters from
java.text.SimpleDateFormat.
$DATE(dd.MM.yyyy)
Visualisation fiel ID Field ID of the signature field in which the visualisation text is to be
output. If the ID is specified but no corresponding signature field is
found, a visualisation error is triggered. If the ID is not specified, the
first signature field in the document is used.
Keystore location Location of the key store file from a URI file
keystore-location="D:\tmp\pdfsign\keystorex.ks"
keystore-location="mtx://Configuration/keystore.ks"
Keystore password Password for the stated key store file
keystore-password="heslo6"
7.4.6.1 Color Profiles
The PDF renderer uses the standard color profile. This color profile is set to sRGB.
M/TEXT colors (font colors and graphic object colors from M/GRAF commands) do not have a
specific color profile, and if these colors are used, they are interpreted according to the standard
color profile.
If an 'output profile' has been entered into the renderer configuration, the profile will be added
to the PDF as 'output intent' but the (sRGB) colors in this color profile will not be converted.
PDF/X
M/TEXT currently supports PDF/X level PDF/X-3:2003. PDF/X-3:2003 allows both the
use of standard color profiles as well as RGB colors. This is in contrast to PDF/X-1. You
cannot use standard color profiles in PDF/X-1, only CMYK colors are allowed. A PDF/
X-3:2003 document created using M/TEXT has been proofed by Adobe Preflight. In this
document, the CMYK profile is used as an output-intent. That means that the difference
between the output-intent color profile (CMYK) and the colors used internally (sRGB)
does not damage the PDF/X-3:2003 specifications.
7.4.6.2 Rendering interactive PDF forms
Interactive PDF forms are supported. This is achieved by the PDF renderer implementing the
interactive form fields in PDF documents.
In M/TEXT TONIC you can define PDF field events for interactive form fields (e.g. for the actions
OnChange, OnClick) as JavaScript, which will be executed on the corresponding action.
Also, the formatting and validation rules of the data model node are partially, depending on the
data type, applied to the PDF if the style property ProduceValidationInPdf is set on the input field.
M/Workbench for M/TEXT 6.26 183

The M/TEXT Configuration File
Assigning JavaScript code to field events is part of the PDF specification, but the
specification does not specify which APIs should be available to the actual script. For
this reason, the support for formatting and validation features differs between PDF
viewers. For example, Foxit Reader shows a calendar selection for date fields, while
Acrobat and Chrome show a plain text field.
For more information about PDF field events, see the manual 'M/TEXT TONIC - Text
administration'.
7.4.6.3 Embedding attachments
Different attachments in a PDF can be defined in mtext.conf.xml. These resources are embedded
directly into the output PDF without any additional processing.
1. Open the configuration file mtext.conf.xml.
2. In the structure tree, focus on Renderer – Renderer: PDF and select Add Resources from the
context menu.
3. Focus on Resources and select Add Attachment in the context menu.
4. Focus on Attachment.
5. You can now define the attachment in the view on the right.
Attribute Description
Name, match Name of the attachment. You can also enter a wild-
card '*' for no or multiple forward slash characters
or '?' for precisely one character that is not a forward
slash.
You can use '(' and ')' to define groups in order to
reference from other attributes (filename, subtype,
description). If you need to enter a bracket, you can
do so using \(
Name (reg. expression), match-regular Can be used in place of Name or match in order to
directly specify a regular Java expression.
File name, filename Enter a file specification in the form of a string.
Subtype (MIME), subtype The embedded file's subtype. The value of this
attribute must conform with MIME.
Description, description Descriptive text belonging to the file specification.
M/Workbench for M/TEXT 6.26 184

The M/TEXT Configuration File
Attribute Description
AF Relationship, relationship A value that describes the relationship between the
PDF document components that relate to the file
specification and the associated file.
The following values can be used:
• Source is used in the event that the file
specification is the original source material for the
related content.
• Data is used in the event that the file specification
represents information that is used to create a
visual presentation - e.g. a table or an image.
• Alternative is used in the event that the file
specification is alternative content, e.g. audio.
• Supplement is used in the event that the file
specification is an additional representation of the
original source or represents data that is easier to
process, e.g. the MathML version of an equation.
• EncryptedPayload is used in the event that the file
specification is an encrypted document that is to
be shown to the user in the event that the PDF
processor is able to decrypt it.
• FormData is used in the event that the file
specification is data belonging to AcroForm.
• Schema is used in the event that the file
specification is a schema definition for an
associated object, e.g. an XML schema with an
associated metadata stream.
• Unspecified is used in the event that the
relationship is unknown or cannot be described
with the values named above.
<renderer:resources><renderer:attachment
match="invoice.xml" filename="invoice.xml" subtype="text#2fxml"
description="Invoice order" relationship="Alternative"/>
</renderer:resources>
You can find detailed information in ISO 32000-2.
7.4.6.4 Adding metadata
To generate the output-specific metadata, a metadata block must be defined within the renderer
definition in the mtext.conf.xml configuration file.
To do this, select the Renderer node, choose Add Metadata from the context menu and Add Item
from the context menu of the created metadatum.
M/Workbench for M/TEXT 6.26 185

The M/TEXT Configuration File
By default, these metadata apply to the entire document. However, they can also be applied to
pages or jobs (s. Section 7.4.6.4.1, “Define scopes”).
When documents are rendered, neutral metadata is converted to output-specific metadata.
The output-specific metadata has the following format:
Format of output specific Explanation
metadata
PDF XMP
7.4.6.4.1 Define scopes
The output-specific metadata can be defined for specific scopes:
Scope Explanation
Job The metadatum is valid for a complete job (collect file).
Document The metadatum is valid for a single M/TEXT document (or an entry in the split
list) within a job.
.KEY ValidFor=document Name,Value
Each document contains a metadata value that is set during rendering. If the
metadata value changes, a new job begins.
Page The metadatum is valid only for the page where the metadatum is set.
.KEY ValidFor=page Name,Value
The metadate is generated on the first page of a job. A new job starts whenever
a new metadatum is set.
7.4.6.4.2 Add item
M/Workbench for M/TEXT 6.26 186

The M/TEXT Configuration File
Attribute Explanation
Value Text field for entering the value
If the metadata definition is outsourced to an external
resource, entries in the Value field are meaningless. In this
case, the placeholders for the values are also defined in the
external resource.
Description Descriptive text
Encoding Name of an available Java character set for which there is an
equivalent in AFP.
Produce if empty This attribute controls whether metadata is created if no value is found
for the corresponding key.
URL An external file or an M/TEXT resource can be entered here instead of a
value.
This is normally only used when XMP metadata is to be
written to PDF files. For AFP it makes little sense to write the
contents of an XML file to an AFP NOP or TLE.
7.4.6.5 Adding Finishing Presets
Finishing is the process in which functions such as folding, punching, or even saddle stitching and
other post-processing tasks are performed simultaneously with printing. The Finishing Presets
allow configuring "stapling commands" directly into the print output stream.
In the Serie M/, finishing settings that should be used in M/OMS during rendering are provided in
file format. These files are format-specific. For the PDF renderer, the finishing settings are stored
in XML files that contain the corresponding section from the DPart metadata of the resulting PDF
file.
In the Serie M/, only one finishing setting can be made per template. If this is not
sufficient, it must be set up using M/OMS means.
The different required finishing settings are stored in separate files and registered in the
mtext.conf.xml file under the settings of the PDF renderer.
To do this, select the Renderer node and add an entry for each finishing preset file in the context
menu using the Finishing Presets option, assigning a symbolic name.
This symbolic name is then used in the M/OMS stack for the renderer configuration.
Attribute Explanation
Name Specifies a name that can be used to refer to the finishing presets,
e.g., in the Renderer Extension within the M/OMS configuration file
moms.conf.xml.
Finishing DPart Metadata Specifies a resource file that injects the corresponding commands into
the output file.
Snippet from mtext.conf.xml:
M/Workbench for M/TEXT 6.26 187

The M/TEXT Configuration File
finishing-sidestitch.xml:
<DPM>
<CIP4_Root>
<CIP4_Intent>
<CIP4_BindingIntent>
<CIP4_BindingType value="SideStitch"/>
<CIP4_BindingSide value="Left"/>
<CIP4_SideStitching>
<CIP4_StitchNumber value="2" type="Number"/>
</CIP4_SideStitching>
</CIP4_BindingIntent>
</CIP4_Intent>
</CIP4_Root>
</DPM>
Applies only in conjunction with the PDF format PDF-VT.
7.4.6.6 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• If you are rendering in AFP or PostScript, the graphics can be loaded to the printer
in advance and then referenced from the print files. During this process, graphic
mapping supports mapping from the original graphics to the resource names on the
printer.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF). If you are rendering in AFP,
graphics can be prepared in advance as AFP page segments or overlays.
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
M/Workbench for M/TEXT 6.26 188

The M/TEXT Configuration File
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
M/Workbench for M/TEXT 6.26 189

The M/TEXT Configuration File
Image Mapping Explanation
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
7.4.6.7 Add PDF/VT Hints
The basics of PDF/VT with M/TEXT are described in the ???.
Each graphic (xObject) can have a hint that helps the PDF/VT document file processor cache
these images.
Standard Java expressions and image URIs are used.
M/Workbench for M/TEXT 6.26 190

The M/TEXT Configuration File
Option Explanation
GTS_ENV Any string that describes the environment
GTS_SCOPE Permitted values: SingleUse, Record, File, Stream, Global, Unknown
7.4.7 PNG Renderer Options
Below you will find detailed explanations of the available options under the corresponding
categories:
PNG Renderer Explanation
General
MIME Typ PNG
Rendering quality You have the choice between Quality and Speed.
Select Speed to improve the rendering's speed a bit at the loss of some image
quality. If this setting has an actual effect depends on the JVM's Java2D backend.
Color Mode Defines the color mode of the PNG file.
Default:
rgba (or binary for CCITT T.4 and CCITT T.6 compressions)
Possible values:
• rgba: An image with 8-bit RGBA (red, green, blue, alpha) color components.
• rgb: An image with 8-bit RGB (red, green, blue) color components.
• gray: A gray shade image
• binary: a monochrome (black-white) image
The color mode is implemented in the syntax using <renderer:color-
mode>.
Background Page Color Background color with PNG output.
Default: java.awt.Color.WHITE
Possible values:
• #RGB (hex 0..f)
• #RGBA (hex 0..f)
M/Workbench for M/TEXT 6.26 191

The M/TEXT Configuration File
PNG Renderer Explanation
• #RRGGBB (hex 00..ff)
• #RRGGBBAA (hex 00..ff)
• rgb(r,g,b) (0..255 or 0%..100%)
• yesva.awt.Color[r=r,g=g,b=b] (0..255)
• system-color(colorname)
• fop-rgb-icc(r,g,b,cs,cs-src,[num]+) (r/g/b: 0..1, num: 0..1)
• cmyk(c,m,y,k) (0..1)
The background color cannot be set at a certain value if a transparent
page background has been defined.
Antialiasing By default, the renderer tries to smooth the edges and corners of geometric
objects and text.
Default: true
Dithering When printing a document in black and white (color mode=binary), you can
stipulate gray scale dithering.
• Bitmaps only: Only the document bitmaps will be converted using a
dithering algorithm.
• Full page: With this option, the entire page is rendered in gray scale bitmap
and then converted to black and white using a dithering algorithm.
• Off: Dithering is turned off by default.
Dithering is implemented in the syntax using
<renderer:dithering>.
Dithering leads to loss of performance. It should therefore only be
used if the document has colored text, colored vector graphics or
colored spreadsheet borders or backgrounds.
Render hyperlinks as Use this option to render hyperlinks to normal text in the output document.
normal text
Transparent Page The value True leads to a transparent background.
Background
Default: false
For more information see also Section 7.4.1.6, “Transparent PNG
in the AFP renderer” and Section 7.4.5.1, “Transparent PNG in PCL
renderer”.
7.4.7.1 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
M/Workbench for M/TEXT 6.26 192

The M/TEXT Configuration File
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
M/Workbench for M/TEXT 6.26 193

The M/TEXT Configuration File
Image Mapping Explanation
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
M/Workbench for M/TEXT 6.26 194

The M/TEXT Configuration File
7.4.8 PostScript renderer options
Below you will find detailed explanations of the available options under the corresponding
categories:
PostScript Renderer Explanation
MIME Type PostScript ("application/X-kw-postscript")
Safe Set Page Device Determine whether the PostScript Document Structuring Conventions
(DSC) have to be followed.
Recommendation:
Setting the page device can lead to problems on some
printers (e.g. undesired output of empty sheets). If this is the
case, select the False option here to minimise the number of
SetPageDevice calls in the PostScript document output.
Default: False
Language Level The PostScript language level to be used.
Possible values are 2 and 3.
Default: 3
PPD file States the URI of the PostScript Printer Description (PPD) file that
should be used. The URI can refer to a directory system on the server
or - better still - to an M/TEXT project.
mtx://<ProjectName>/<SubFolder>/ppdfile.ppd
In general, the printer manufacturer will provide the PPD file, and
information about the features and capacities of the output printer.
If several PostScript printers are used you can define one ppd file (with
papersource and output tray) for each printer. In the printerInfo.xml of
the PrinterInfoProvider interface the ppdfile property controls which
ppd file is referenced for the current print process.
Extract (printerInfo.xml)
<printer>
<name>Printer1</name>
<properties>
<property name="ppdfile"
value="data\ppd\Oki\Ok9650b3.ppd"/>
</properties>
<trays>
....
</trays>
M/Workbench for M/TEXT 6.26 195

The M/TEXT Configuration File
PostScript Renderer Explanation
</printer>
For more information please consult the manual "M/TEXT
Interfaces", chapter "Printer Specific Metadata in Output
Media".
The PostScript renderer uses Media Selection Keywords to create the
correct PostScript code when several paper sources and/or output
trays are addressed.
You will find more information under http://
partners.adobe.com/public/developer/en/
ps/5003.PPD_Spec_v4.3.pdf.
Auto Rotate Landscape With this option, the landscape pages are automatically rotated.
Default: False
Render hyperlinks as normal text Use this option to render hyperlinks to normal text in the output
document.
DSC compliant Determines whether the renderer should create a PostScript output
that is DSC (Document Structuring Conventions) compliant.
More information under http://www.adobe.com/devnet/
postscript/pdfs/5001.DSC_Spec.pdf.
This makes it easier for certain printers and viewers to deal with the
generated output.
Default: True
Use the context menu to insert output trays and paper trays in the PostScript renderer. If you set
no values, the output device will decide which tray is to be used.
7.4.8.1 Adding Paper Sources
Paper trays in the configuration control from which paper tray the paper is to be pulled during
printing. A distinction is made between the general default paper tray (paper trays) of the target
printer and specifically selected paper sources (paper tray).
7.4.8.1.1 Adding paper sources
Here you can determine the paper source from which the target printer will take paper by
default.
To do this, highlight a Renderer and select the option Add Paper Sources from the context menu.
• Default Paper Source (physical): Insert a standard paper tray of the addressed printer. This will
be used when no tray has been given explicitly for the output. If no standard paper tray is
defined here, the paper tray that is defined as the default in the printer will be used.
7.4.8.1.2 Adding a paper source
Here, a concrete physical paper source of the printer or a media type is assigned to a symbolic
paper tray name. The symbolic paper tray name is referenced in the layout of the template used.
M/Workbench for M/TEXT 6.26 196

The M/TEXT Configuration File
Mark Paper sources an choose Add Physical Paper Source Name in the context menu.
• Physical Paper Source Name: Specifies the fixed number of a printer paper tray.
• Symbolic Paper Source Name: Specifies for which symbolic paper tray name the paper tray
settings apply. The Symbolic Paper Source Name is referenced in the document via the Paper
sorce parameter of the layout (TONIC) or the .SECTION statement (Classic).
7.4.8.2 Insert PostScript snippets
Customized PostScript snippets can be added to pass commands.
For example, you can implement jogging in the printer's output tray:
Add the following to the renderer configuration in mtext.conf.xml:
<renderer:finishing-preset name="finishing-preset-jogging">
<renderer:ps-snippet-invocation>
<renderer:ps-snippet-start>//Configuration/ps/jogging-start.ps</renderer:ps-snippet-
start>
<renderer:ps-snippet-end>//Configuration/ps/jogging-end.ps</renderer:ps-snippet-end>
</renderer:ps-snippet-invocation>
</renderer:finishing-preset>
Create the file //Configuration/ps/jogging-start.ps with the following content:
<< /Jog 3 >> setpagedevice
Create the file //Configuration/ps/jogging-end.ps with the following content:
<< /Jog 0 >> setpagedevice
7.4.8.3 Adding Output Trays
Here, determine the paper tray via which the target printer will output paper by default.
Mark the renderer and choose Add Output Trays in the context menu.
• Enter a standard output tray of the addressed printer. This will be used when no tray has been
given explicitly for the output. If no standard output tray is defined here, the output tray that is
defined as the default in the printer will be used.
7.4.8.3.1 Adding an output tray
This option defines a concrete output tray in the printer.
Mark Output Trays and choose Add Physical Output Tray Name in the context menu.
The name given here is a symbolic name that is referenced in the document via the Output tray
parameter of the layout (TONIC) or the .SECTION statement (Classic). Here it is assigned the value
of a printer output tray.
M/Workbench for M/TEXT 6.26 197

The M/TEXT Configuration File
7.4.8.4 Adding Finishing Presets
Finishing involves performing functions such as folding, punching, and saddle stitching
simultaneously with printing. With finishing presets, "stapling commands" can be configured
directly in the print output stream.
In the Serie M/ , finishing settings that are to be used in M/OMS during rendering are provided in
file form. These files are format-specific. PostScript itself does not store any persistent finishing
presets. These are located outside in PPD/CFG/job ticket files of the Postscript renderer and are
only converted into PS commands at runtime.
To configure this, select the Renderer node, then add an entry for each finishing preset file in the
context menu using the Finishing Presets option and assign a symbolic name. This name is then
used in the M/OMS batch during renderer configuration.
attribute Explanation
name A name must be specified that can be used to refer to the finishing
presets. This can be done, for example, in the renderer extension
within the M/OMS configuration file moms.conf.xml.
e.g. finishing-A
attribute Explanation
feature Function category or settings group in the printer (e.g., paper feed,
duplex, stapling, folding, etc.).
feature option at start: Specific selection within a feature (e.g., “Duplex Long Edge,” “Paper Tray
2,” “No Stapling,” “DualPortraitStaple”).
feature option at end: Specific selection within a feature (e.g. "None" or "Off")
*% === Feature: Lochen (Punch) ===
*OpenUI *Punch: PickOne
*DefaultPunch: None
*Punch None: "<</Punch 0>> setpagedevice"
*Punch Left: "<</Punch 1>> setpagedevice"
*Punch Right: "<</Punch 2>> setpagedevice"
*Punch Top: "<</Punch 3>> setpagedevice"
*Punch DualLeft: "<</Punch 4>> setpagedevice"
*Punch DualTop: "<</Punch 5>> setpagedevice"
*Punch Triple: "<</Punch 6>> setpagedevice"
*CloseUI: *Punch
OpenUI *Punch/Punching: PickOne Defines the “Punch” feature with a selection menu
(‘PickOne’)
DefaultPunch: None Default option is “No punching”
Each line *Punch describes an option:
None = No punching Left = One hole on the left Triple =
Three holes, etc.
The display name in the printer driver
is located after the slashes /Left, /
Right.
The PostScript code <</Punch X>>
setpagedevice is the command that
the renderer sends to the printer.
CloseUI: *Punch → Closes the
definition for this feature.
M/Workbench for M/TEXT 6.26 198

The M/TEXT Configuration File
7.4.8.5 Adding metadata
To generate the output-specific metadata, a metadata block must be defined within the renderer
definition in the mtext.conf.xml configuration file.
To do this, select the Renderer node, choose Add Metadata from the context menu and Add Item
from the context menu of the created metadatum.
By default, these metadata apply to the entire document. However, they can also be applied to
pages or jobs (s. Section 7.4.8.5.1, “Define scopes”).
When documents are rendered, neutral metadata is converted to output-specific metadata.
The output-specific metadata has the following format:
Format of output specific Explanation
metadata
PostScript XMP
7.4.8.5.1 Define scopes
The output-specific metadata can be defined for specific scopes:
Scope Explanation
Job The metadatum is valid for a complete job (collect file).
Document The metadatum is valid for a single M/TEXT document (or an entry in the split
list) within a job.
.KEY ValidFor=document Name,Value
Each document contains a metadata value that is set during rendering. If the
metadata value changes, a new job begins.
Page The metadatum is valid only for the page where the metadatum is set.
.KEY ValidFor=page Name,Value
The metadate is generated on the first page of a job. A new job starts whenever
a new metadatum is set.
7.4.8.5.2 Add item
Attribute Explanation
Value Text field for entering the value
M/Workbench for M/TEXT 6.26 199

The M/TEXT Configuration File
Attribute Explanation
If the metadata definition is outsourced to an external
resource, entries in the Value field are meaningless. In this
case, the placeholders for the values are also defined in the
external resource.
Description Descriptive text
Produce if empty This attribute controls whether metadata is created if no value is found
for the corresponding key.
URL An external file or an M/TEXT resource can be entered here instead of a
value.
This is normally only used when XMP metadata is to be
written to PDF files. For AFP it makes little sense to write the
contents of an XML file to an AFP NOP or TLE.
7.4.8.6 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• If you are rendering in AFP or PostScript, the graphics can be loaded to the printer
in advance and then referenced from the print files. During this process, graphic
mapping supports mapping from the original graphics to the resource names on the
printer.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
M/Workbench for M/TEXT 6.26 200

The M/TEXT Configuration File
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
The exact regular expression that should be used to search for replacement
Name (reg. expression) images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
M/Workbench for M/TEXT 6.26 201

The M/TEXT Configuration File
Image Mapping Explanation
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
Name of the AFP resource that is to be used in place of the original image.
Alias
References to groups previously defined in a search expression can be used
with the usual $ notation.
The name of the AFP resource must have exactly 8 characters. If the
resulting alias is longer, it will be cropped.
Type • Image: Starts image to image mapping.
• resource
7.4.9 SVG Renderer Options
In some use cases it makes sense to use SVG vector graphics for they are scalable.
SVG Renderer Explanation
General
MIME Type SVG
M/Workbench for M/TEXT 6.26 202

The M/TEXT Configuration File
SVG Renderer Explanation
Base dir (url) for SVG The SVG renderer font configuration is a bit special for it needs two font files for
fonts each font: A true type or open type font for formatting and a web font (*.woff) to
be embedded into the SVG file.
• The SVG font file name corresponds to the true type file name, just with the
extension .woff (e.g. arial.woff is being searched and embedded in the result
if you configure arial.ttf in a font). This allows to use the standard ttf fontset
also for the SVG renderer. Just set the SVG font base and make sure that the
corresponding .woff files are stored in this location.
• It is possible to use a fully qualified path in the SVG font entry. (File names
starting with a protocol name like mtx://, or double backslash, or \library
\ are treated as a fully qualified path.) This allows to leave the SVG base entry
empty and to use a full path in each font entry instead.
We recommend to use the first approach. In the SVG destination, just
set the SVG base, use a ttf font set and make sure that for each ttf font
file you have a corresponding .woff file stored in the base location.
Generate single page Use this option to split the document pagewise in single SVG files.
SVG
If the flag is set to true the document will be splitted single TIFF files with one
page each. Otherwise it will be created as one single SCG file.
The value of the checkbox will be set as <renderer:split-output> in the
code.
7.4.9.1 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• If you are rendering in AFP or PostScript, the graphics can be loaded to the printer
in advance and then referenced from the print files. During this process, graphic
mapping supports mapping from the original graphics to the resource names on the
printer.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF). If you are rendering in AFP,
graphics can be prepared in advance as AFP page segments or overlays.
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
M/Workbench for M/TEXT 6.26 203

The M/TEXT Configuration File
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
M/Workbench for M/TEXT 6.26 204

The M/TEXT Configuration File
Image Mapping Explanation
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
7.4.10 TIFF renderer options
Below you will find detailed explanations of the available options under the corresponding
categories:
M/Workbench for M/TEXT 6.26 205

The M/TEXT Configuration File
TIFF-Renderer Explanation
General
MIME Type TIFF
Color Mode Defines the color mode of the Tiff file.
Default:
rgba (or binary for CCITT T.4 and CCITT T.6 compressions)
Possible values:
• RGBS: An image with 8-bit RGBA (red, green, blue, alpha) color components.
• RGB: An image with 8-bit RGB (red, green, blue) color components.
• Grayscale: A gray shade image
• Black and white: a monochrome (black-white) image
The color mode is implemented in the syntax using <renderer:color-
mode>.
Generate single page TIFF Use this option to split the document pagewise in single TIFF files.
If the flag is set to true the document will be splitted single TIFF files with one
page each. Otherwise it will be created as one single TIFF file.
The value of the checkbox will be set as <renderer:split-output> in the
code.
Background Page Color Background color with TIFF output.
Default: java.awt.Color.WHITE
Possible values:
• #RGB (hex 0..f)
• #RGBA (hex 0..f)
• #RRGGBB (hex 00..ff)
• #RRGGBBAA (hex 00..ff)
• rgb(r,g,b) (0..255 or 0%..100%)
M/Workbench for M/TEXT 6.26 206

The M/TEXT Configuration File
TIFF-Renderer Explanation
• yesva.awt.Color[r=r,g=g,b=b] (0..255)
• system-color(colorname)
• fop-rgb-icc(r,g,b,cs,cs-src,[num]+) (r/g/b: 0..1, num: 0..1)
• cmyk(c,m,y,k) (0..1)
The background color cannot be set at a certain value if a transparent
page background has been defined.
Antialiasing By default, the renderer tries to smooth the edges and corners of geometric
objects and text.
Default: true
Render hyperlinks as Use this option to render hyperlinks to normal text in the output document.
normal text
Compression Compressing is, by default, via PackBits, a common RLE-compressing schema
for TIFF.
Default: PackBits
Possible values (in accordance with the set of Image I/O API):
• NONE (no compression)
• PackBits
• JPEG
• Deflate
• LZW
• Zlib
• CCITT T.4 (Fax Group 3)
• CCITT T.6 (Fax Group 4)
• If you wish to use the CCITT-compression, you will need J2SE 1.4
and Yesva Advanced Imaging I/O Tools in your class path. For Sun
JRE, you have to insert a TIFF-Codec separately. The internal TIFF
Codec of XML Graphics Commons only supports PackBits, Deflate
and JPEG-compression to write only.
• A TIFF using JPEG compression is recognised as such. The JPEG
data is extracted and used "as is" in target formats which support
it (PDF and PostScript). This reduces the output size as the JPEG
compression is much more effective than the standard image data
lossless compression that would be used otherwise.
Rendering quality You have the choice between Quality and Speed.
Select Speed to improve the rendering's speed a bit at the loss of some image
quality. If this setting has an actual effect depends on the JVM's Java2D backend.
Transparent Page True defines a transparent background.
Background
Default: false
Dithering When printing a document in black and white (color mode=binary), you can
stipulate gray scale dithering.
• Bitmaps only: Only the document bitmaps will be converted using a
dithering algorithm.
M/Workbench for M/TEXT 6.26 207

The M/TEXT Configuration File
TIFF-Renderer Explanation
• Full page: With this option, the entire page is rendered in gray scale bitmap
and then converted to black and white using a dithering algorithm.
• Off: Dithering is turned off by default.
Dithering is implemented in the syntax using
<renderer:dithering>.
Dithering leads to loss of performance. It should therefore only be
used if the document has colored text, colored vector graphics or
colored spreadsheet borders or backgrounds.
7.4.10.1 Add graphic mapping for resources
In M/TEXT, graphic mapping is used to replace graphics referenced in a document with a different
image - dependent on which location they are to be output to.
Use cases:
• There may be graphics with low resolution within the project that are assigned to the
document. Graphics with a higher resolution are saved in another project and not
used until the document is created for the final destination.
• Signatures and other graphics with sensitive contents are saved in a separate project
and not used until the document is rendered to its destination. Dummy images can
be used for local output and in the editor in the mean time.
• The type of graphic used in the editor can be changed using mapping to output a
more suitable type of graphic (e.g. from JPG to TIFF).
To define graphic mappings for resources, proceed as follows:
1. Select renderer
2. Context menu, Add resources option
3. Select resources
4. Context menu, Add image mapping option.
Mapping configuration takes place via regular expressions that are used to search for the images
to be replaced. The search will take place for either a simple file name or the exact regular
expression.
The regular expression approach uses numbered groups so that parts of the original string can
be used in the string that is replacing it. You can highlight a character group in the search string
using simple brackets and then reference it in the replacement string by setting the $ character
followed by the group number. Groups are numbered from left to right, beginning with 1.
Image Mapping Explanation
Name Field for the mapping variant of a simple file name.
You can use wildcards in this expression - asterisk (*) for an arbitrary number of
characters and question mark (?) for a single character. As a standard, a search
group will be created in the expression for every wildcard character. You can
use brackets to manually set search groups.
M/Workbench for M/TEXT 6.26 208

The M/TEXT Configuration File
Image Mapping Explanation
If a page number is not available, the page number search will use a
replacement group to search surrounding page numbers and infer the correct
result.
(*).jpg: This name is equivalent to all graphics with the file extension jpg and
creates a group of file names without extensions, so that you can enter $1
under Replace by.
(*).pdf : This name is also equivalent to all graphics with the file extension pdf
and creates a group of file names without extensions, so that you can enter $1
under Replace by. As PDF is a multipage format, pagination is also available:
Use $2 under Substitute to determine the current number of pages.
The entry Replacement: $1_$2.tif will replace the pages of an
attachment Policy.pdf with Policy_1.tif, Policy_2.tif and so on, for
the number of pages in the document Policy.pdf.
*.pdf: This name is equivalent to the previous name, as a search group will be
implicitly created around the asterisk.
mtx:/library/Policy/(*/*).pdf: This name indicates all PDF attachments located
in subfolders within the policy project (but not in the Policy folder itself, as the
expression '/' implies).
You can use mtx:/library/Tiffs/$1_$2.tif to specify that the
attachment pages will be replaced by TIFFs from the Tiffs project.
Each TIFF is located in the same subfolder as the original and has the
original PDF name with an underline and page number added.
Name (reg. expression) The exact regular expression that should be used to search for replacement
images.
If this value is set, the entry Name is ignored.
The image URI is structured as follows:
/library/<Projectname>[/<folder>]*/<filename>
[#page=<pagenumber>]
#page is optional. You do not need to use it with single page image formats.
mtx:/library/[^/]*/(.*).pdf#page=(\d*): This expression, together
with the replacement string mtx:/library/Tiffs/$1_$2.tif, allows a
single page TIFF to be used as a replacement for every page of any
given PDF attachment. The TIFFs are saved in a separate Tiffs project,
regardless of which project was saved in the original document.
For example, the pages of Policy.pdf in the folder Attachments
belonging to the Examples project would be replaced by TIFF images
with the names Policy_1.tif, Policy_2.tif. However, the TIFFs would
be located in the Attachment folder of the Tiffs project (mtx:/library/
Examples/Attachments/policy.pdf#page=1 is mapped to mtx:/library/
Tiffs/Attachments/policy_1.tif).
Here is the individual syntax meaning:
• mtx:/library/ : mtx:/library/ omit the part at the beginning
• [^/]* : omit any number of characters before a forward slash
character
• / : omit the slash
• (.*) : Create a group from the following characters
M/Workbench for M/TEXT 6.26 209

The M/TEXT Configuration File
Image Mapping Explanation
• .pdf#page= : complete the preceding group with .pdf#page= and
omit this part
• (\d*) : create a group from the number of pages, \d* represents any
number of numerals
Replace by Name of the image to replace the original.
Groups can be defined within a search expression. The expression
"$<Groupnumber>" can be used to copy the value found for a group.
This option is only available for the mapping type Image.
Replacement is a single You can use this check box to specify that no page number will be printed for
page format single page replacements. In the code, you have to set the optional attribute
"remove-page-number".
Name (regular expression): mtx:/library/(.*)/(.*)
\.pdf#page=(\d*)
Replace with: mtx:/library/$1_Tiffs/$2-$3.tif
It is clear how mapping produces a one page TIFF from a multi-page
PDF. The option REPLACEMENT IS A SINGLE PAGE FORMAT must be
checked as true or the pages will be numbered.
Define CSS classes for Determines which values are generated in the class attribute of HTML
elements elements. Possible values:
All: The "class" attribute of HTML elements first contains the value of the style
property Additional CSS classes (AdditionalCssClasses), followed by the style
names generated by the renderer (named styles and inline styles)
User-defined only: Only the value of the parameter Additional CSS classes
(AdditionalCssClasses) is used. Please note: As the names of the generated
styles are missing in the class attributes, they are ignored by the browser.
This option is therefore most useful in conjunction with the option CSS style
production = Do not generate CSS styles.
7.4.11 TONIC HTML renderer options
The TONIC HTML renderer creates HTML output from M/TEXT TONIC documents. To do so, it
uses information from the "frozen document object model (DOM)" in MFD (M/TEXT Finalisable
Document) and the .responsiveLayout layout type. The usage of this layout type enables the
creation of Responsive HTML.
The frozen DOM is the tree structure (without logic) 'frozen' during document
formatting with resolved and adopted models. The availability of the frozen DOM gives
renderers, for example, access to definitions of styles and data models in the underlying
TONIC documents.
M/Workbench for M/TEXT 6.26 210

The M/TEXT Configuration File
TONIC-HTML-Renderer Explanation
Produce CSS Styles Determines whether and how the renderer converts styles found in the TONIC
document into CSS styles in the HTML output.
Possible values are:
• Embed in HTML header and reference from content (PRODUCE_EMBEDDED)
TONIC named styles found in the document are converted to CSS and added
to the HTML header.
Whenever a document element references a named style, the style name is
added to the class attribute of the corresponding HTML element.
If an element has additional style attributes either from its inline style or
from an anonymous style configured for an element class on its parent, such
attributes are converted to a CSS style with an automatically generated name
and the style is referenced through the class attribute again.
Responsive layouts configured in the document will be converted to CSS
grid layout styles and stored in the document header. Grid area names
correspond to region names in TONIC. Also, a display:none CSS property will
be generated for regions which are used in the document, but not configured
in a responsive layout.
Each container which references a region will be emitted as a div element with
the corresponding id attribute to be placed in its grid area.
• Inline styles on HTML elements (PRODUCE_INLINE)
TONIC style properties used in the document are converted to CSS style
attributes inlined directly in the HTML elements. This option is most useful
when producing e-mails because e-mail clients are not able to resolve
referenced styles.
Responsive layouts are ignored in this mode because the inline attributes
cannot be dynamic; an attribute cannot have a different value depending e.g.
on screen resolution as required by a responsive layout.
• Do not generate CSS styles (IGNORE)
The renderer will produce a pure HTML without any CSS properties. Styling
has to be done using a referenced CSS resource, in a postprocess or by other
similar means.
Default: Embed in HTML header and reference from content
Default image handling Determines how images will be handled by default. The default can be changed
using an "URI specific image handling" configuration (see later).
• Embed in HTML document using a data URI (DATA_URI)
M/Workbench for M/TEXT 6.26 211

The M/TEXT Configuration File
TONIC-HTML-Renderer Explanation
Images which are in a format other than PNG, JPEG or SVG are converted into
the PNG format first. The image is then encoded using Base64 and stored as a
"data:" URI into the uri attribute of the corresponding image element in HTML.
• Produce a MIME part and reference it (MIME_PART) This option is useful
when producing e-mails. If turned on, the output of the renderer will be a ZIP
containing the actual HTML with the images next to it. Images are referenced
using the "cid:" URI syntax. The ZIP can be used to produce a multi-part MIME
message. Images which are in a format other than PNG, JPEG or SVG are
converted into the PNG format first.
• Ignore images (IGNORE) Images are completely ignored by default and not
written to the output.
Default: Embed in HTML document using a data URI
Default Attachment Determines how the renderer handles attachment sections by default. The
Handling default behaviour can be changed using an "URI Specific Attachment Handling"
configuration (see later).
• Produce images of pages (PAGE_IMAGES)
Each page of an attachment will be converted to a PNG and inserted as an
image element into the HTML. Handling of the PNG data depends on the
"Default image handling" configuration.
• Ignore (IGNORE) Attachments will be completely ignored.
Default: Produces images of pages
FreeMarker Template Enter the path to the FreeMarker template to be used to generate the output
URL document here.
The parameters for this template are described in Section 7.4.11.2,
“FreeMarker Template parameters”
Newline Characters in Determines the style of the newline character.
Output
• Operating System Default
Uses the operating system default, that is CR LF on Windows and LF on Unix/
Linux.
• Windows Style (CR LF)
Uses the CR LF sequence.
• Unix Style (LF)
Uses just LF.
7.4.11.1 Possible Settings for the TONIC HTML Renderer
The following settings can be specified for this renderer:
M/Workbench for M/TEXT 6.26 212

The M/TEXT Configuration File
Settings in the context Explanation
menu
Attribute injections
This option allows you to add HTML attributes to selected elements.
In the following example, all <a> elements with an href that does not begin with http are found.
The attributes target="_blank" and rel="noopener noreferrer" are appended to each such
occurrence.
injection CSS selector query: Query used to search for elements. The selector query
follows the syntax described here: https://jsoup.org/cookbook/
extracting-data/selector-syntax
= Attributes and type of insertion
Existing attribute: Type of replacement of possible existing attributes of the
same name. The following are possible: Replace value, Append value, Prepend
value
Attribute name: Name of the attribute
Attribute value: Value of the attribute
Custom HTML Headers
This option allows to insert additional HTML header tags into the output.
HTML Tag The HTML tag to be inserted - the value is one of title, style, base, meta, link,
script, noscript.
Value The content to be inserted into the given tag.
Attribute HTML attributes to set on the header tag
Name: Name of the attribute
Value: Value of the attribute
CSS Fonts
This option allows the fonts used in TONIC to be mapped to a CSS attribute font family value.
M/Workbench for M/TEXT 6.26 213

The M/TEXT Configuration File
Settings in the context Explanation
menu
In addition, you can set a reference to a font resource available on a website that HTML document users
can access.
Font reference base URL The value is a prefix used to create the font resource URL for fonts that have a
configured resource reference (e.g. https:/mysite.de/fonts/).
@font-face {
font-family: DejaVu Sans Condensed;
font-weight: normal;
font-style: normal;
src: url(https://mysite.de/fonts/DejaVuSansCondensed.ttf);
}
Name The attribute Name determines when this font is used. It should be the same
as a font name used in TONIC or the destination name of a font alias in the
renderer configuration.
Plain, Bold, Italics, Bold In addition to the Name attribute, the configuration editor provides resource
Italics names that are to be used when adding external font resource references to
the CSS. These entries are optional. The font resource reference will not be
inserted if the values are not set. If they are set, the value will be concatenated
with the prefix configured in Font reference base URL. Different resources can be
configured for the font options Plain, Bold, Italics, and Bold Italics.
CSS-Name The names of the CSS font families are configured in the subordinate CSS font
family (css-name) elements of the font. There must be at least one CSS font
family element. The first font family in the list will also be used in the font family
attribute during creation of the resource reference.
Configuration example for assigning the SANS font to the CSS attribute:
font-family: "DejaVu Sans Condensed", Arial, Helvetica, sans;
Inserting the font resource reference CSS listed above:
<renderer:css-fonts
embed-base="https://mysite.de/fonts/">
<renderer:font
name="SANS"
resource-plain="DejaVuSansCondensed.ttf"
resource-bold="DejaVuSansCondensed-Bold.ttf"
resource-italics="DejaVuSansCondensed-BoldOblique.ttf"
resource-bold-italics="DejaVuSansCondensed-Oblique.ttf">
<renderer:css-name>DejaVu Sans Condensed</renderer:css-name>
<renderer:css-name>Arial</renderer:css-name>
<renderer:css-name>Helvetica</renderer:css-name>
<renderer:css-name>sans</renderer:css-name>
</renderer:font>
</renderer:css-fonts>
URI-Specific Attachment Handling
Similarly to the images it is possible to specify a specific handling for attachments, based on their URI.
Attachment URI Regular A regular expression matching the URI of attachments that should be affected by
Expression (from) this configuration. For example mtx:.*/Attachments/(.*\.pdf) will find all PDF
attachments from subfolder Attachments in any project.
Handling • Produce images of pages (PAGE_IMAGES) - see explanation in Default
Attachment Handling
• Ignore (IGNORE) - see explanation in Default Attachment Handling
• Produce a download hyperlink (LINK)
The original attachment URI will be replaced and the result will be available as
a link in the HTML.
Hyperlink The hyperlink value to be used in case the option "Produce download hyperlink"
has been selected.
M/Workbench for M/TEXT 6.26 214

The M/TEXT Configuration File
Settings in the context Explanation
menu
The value can use references to the regular expression groups defined
in the "Attachment URI Regular Expression" entry, for example https://
www.myweb.com/download/$1.
Using the regular search expression from above, this would replace mtx://
myproject/Attachments/ProductInfo.pdf by https://www.myweb.com/
download/ProductInfo.pdf .
URI-Specific Image Handling
Adding an URI-specific image handling configuration, it is possible to override the default image handling
for some images based on their name or URI. The configuration has these elements:
Image URI regular A regular expression matching the URI of images that should be affected by this
expression (from)* configuration. For example mtx:.*/logo_(.*) to find all images who's file name
starts with logo.
Handling (handling) Determines how matching images should be handled.
• Embed in HTML document using a data URI (DATA_URI) - see explanation in
Default Image Handling
• Produce a MIME part and reference it (MIME_PART) - see explanation in
Default Image Handling
• Ignore images (IGNORE) - see explanation in Default Image Handling
• Produce an external image reference (REFERENCE)
The original image URI will be replaced by a value of your choice and put into
the src attribute of the img tag produced in the HTML. The value is configured
using the additional configuration entry.
Reference as to The new URI to be used. In the value, it is possible to reference parts of the
original value found by groups in the regular expression using $n. For example
http://www.myweb.com/Resources/Public/Images/$1. Using the regular
search expression from above, this would replace mtx://myproject/images/
logo_company.jpg by http://www.myweb.com/Resources/Public/Images/
company.jpg.
Additional CSS Styles
This configuration option allows to specify CSS style resources that should be embedded or referenced
from the HTML produced by the renderer.
Include If • Always (USE_ALWAYS)
Include the configured CSS in each HTML produce
• Expression matches document name (DOCUMENT_NAME)
Include only if the given regular expression matches the M/TEXT name of the
document being produced.
• Expression matches template ID (TEMPLATE_ID)
Include only if the given regular expression matches the ID of the document
template as entered in the properties of the Document node in the Content
Designer document structure view.
• Expression matches template name (TEMPLATE_NAME)
Include only if the given regular expression matches the name of the
document template. The name is fully qualified, in the form \library\<project
name>\<folder name>\<template name>.template
• Expression matches template title (TEMPLATE_TITLE)
M/Workbench for M/TEXT 6.26 215

The M/TEXT Configuration File
Settings in the context Explanation
menu
Include only if the given regular expression matches the title of the document
template.
Regular expression The regular expression to be used if one of the conditional selectors has been
selected.
Handling Determines how the given CSS resource will be used in the HTML output
• Embed CSS into HTML document
The content of the CSS file will be inserted into the HTML Style header.
• Reference CSS using the provided URI
The renderer will not attempt to read the CSS file. Instead, it will just put
the provided URI as a style link into the output, e.g. <link rel="stylesheet"
href="https://myweb.com/app/coolstyle.css">.
• Apply CSS as inline styles on HTML elements
The renderer will read and interpret the CSS file. Then it will match the styles
against the HTML produced and insert style attributes on matching elements
as appropriate.
URI • The location of the CSS. Depending on the previous option, this is either a
path to a workspace resource or an http link pointing to a location valid when
viewing the HTML. The workspace path can be both absolute or relative. In the
later case, the resource will be searched in the project of the template and its
referenced projects.
7.4.11.2 FreeMarker Template parameters
A general FreeMarker documentation can be found at https://freemarker.apache.org/
docs/.
When processing a FreeMarker template in the HTML renderer, three model trees are given to it
as parameters
• data - containing the document data model,
• document - contains the TONIC-DOM,
• html - containing the HTML DOM produced by the renderer and
• annotations - contains the document annotations left by users.
The template author can use this information to modify the HTML originally produced by the
renderer or to create a completely different one.
Template parameters Explanation
Parameter data The data parameter contains a list of data model nodes which are available at
the section level of the document. The reason why the data parameter presents
a section view of the data is that, depending on the output settings target,
only some of the original document sections might be processed by the HTML
renderer.
Take, for example, a document with multiple recipients available
in its Correspondence parameter as a multiple instance data node
Correspondence.Recipient. In the document, there is a DocumentPart with a
foreach loop iterating through the recipients. Each DocumentPart produced
M/Workbench for M/TEXT 6.26 216

The M/TEXT Configuration File
Template parameters Explanation
by the loop contains a Section configured for a different OMS target to
generate an e-mail to one of the recipients. In the FreeMarker template, the
Data node is available, allowing to access data of all of the recipients using
data.Correspondence.Recipient. In addition, a concrete recipient of the current
document part is available as data.Recipient (the foreach loop variable name).
The data parameter implements a FreeMarker Hash
and Sequence (see https://freemarker.apache.org/docs/
dgui_datamodel_types.html#dgui_datamodel_container )
The Hash implementation supports the following special node names:
@@text - Prints an empty string.
@@local_name - Prints data.
@@markup - Formats all data nodes as an XML markup and wraps them into
a <data> </data> markup. Data node names are used as XML tag names. Data
node values formatted according to the node output format settings are used as
XML tag content.
@@nested_markup - Formats all data nodes as an XML markup.
@@start_tag - Prints <data>.
@@end_tag - Prints </data>.
@@qname - Prints data.
@@value - Prints an empty string.
By default, virtual data model nodes are available in the renderer
only if they are used in the document and thus computed. To have
all virtual data model nodes defined on the document available, use
the output target property Pass all document data (computeAllData).
For more information on how to use this property, see the manual
'M/TEXT TONIC - Text administration'.
You can retrieve metadata from the data parameter using
data.Metadata.
Parameter html The type of the html parameter is HTML Node (see Section 7.4.11.5,
“Freemarker: Data type HTML Node”). It contains the root of the HTML DOM tree
that was produced by the renderer.
Parameter document The document parameter is of type TONIC DOM (see Section 7.4.11.10,
“Freemarker: Data type TONIC DOM Node”).
Parameter annotations The TONIC annotation structure visible for a Freemarker template is a simplified
representation of the annotations in the document and only contains annotation
elements in this tree structure:
Annotations
AnnotationStart
Message
Replies
The Message element directly contains text. When rendering via M/OMS, only
the annotations from sections that have been assigned to the corresponding
output target are visible in the Annotations element. For more information, see
Section 7.4.11.12, “Freemarker: Data type TONIC Annotation Node”.
M/Workbench for M/TEXT 6.26 217

The M/TEXT Configuration File
7.4.11.3 Freemarker: Data type Data Node
Examples in this chapter refer to a document with the following simple data structure.
The template has two parameters Recipient and Account with the structure:
Recipient
- FirstName (Type Text)
- LastName (Type Text)
- Titles (Type Text, multiple node)
Account
- Balance (Type Number, output format Currency)
- Transaction (Type Text, multiple node)
- Date (Type Date/Time, output format Date)
- Amount (Type Number, output format Currency)
A Data Node implements the FreeMarker Hash, Sequence, XML Node (see https://
freemarker.apache.org/docs/dgui_datamodel_types.html#dgui_datamodel_container)
and String Scalar data types (https://freemarker.apache.org/docs/
dgui_datamodel_types.html#dgui_datamodel_scalar).
The Hash implementation allows to access children of a given data node by their name.
Depending on the number of children found, the result is either a Data Node again or a Data
Node List. For example ${data.Recipient.FirstName} prints the recipient first name. The result of
$data.Recipient.Titles depends on number of Titles of the concrete recipient. If there is just one
instance of that node, the expression will print its value. If there are multiple, the expression
result will be a Data Node List which will produce a comma-separated list of Titles in the
output. If the actual Recipient has zero Titles, an attempt to directly access them will result in a
FreeMarker template error. To avoid that, you must check the node for existence using the #if
directive and the ? built-in function first: <#if data.Recipient.Titles??>${data.Recipient.Titles}</#if>.
Alternative: To avoid a FreeMarker template error due to an uninitialized DOM variable,
a default value can be specified for the variable by specifying the variable followed by
an exclamation mark and the default value: ${data.Recipient.Titles!""} uses an empty
string as the value if the recipient has zero titles.
The Hash implementation also supports accessing the node children using the FreeMarker <#list
k,v> directive (https://freemarker.apache.org/docs/ref_directive_list.html#ref.directive.list). For
example <#list data.Recipient as k,v><#if k?ends_with("Name")>${v} </#if></#list> will list all child
nodes of Recipient and print the value of those who's name ends with "Name" (value of the
FirstName and LastName nodes in our example).
The Hash implementation supports the following special node names:
• @@text - produces the node text formatted using the data node output format.
In most situations, this is the same as using the data node directly, for example
${data.Recipient.FirstName} prints the same as ${data.Recipient.FirstName.@@text}. However, in
some situations you will need @@text to explicitly cast the data node to a string, for example if
you want to concatenate two nodes and put the result into a FreeMarker variable: <#assign a =
data.Recipient.FirstName.@@text + data.Recipient.LastName.@@text>
• @@local_name - retrieves the non-qualified data node name, for example
${data.Recipient.FirstName.@@local_name}
prints
FirstName
• @@markup - formats the data node and its children as an XML markup. Data node names
are used as XML tag names, data node values formatted according to the node output format
settings are used as XML tag content. For example
M/Workbench for M/TEXT 6.26 218

The M/TEXT Configuration File
${data.Recipient.LastName.@@markup}
prints
<LastName>Doofenschmirz</LastName>
• @@nested_markup - formats the children of this node as an XML markup. For example
${data.Recipient.@@nested_markup}
prints <FirstName>Heinz</FirstName><LastName>Doofenschmirz</LastName><Titles>Prof.</
Titles><Titles>Dr.</Titles>
• start_tag - start tag of the XML markup of this node. For example
${data.Recipient.@@start_tag}
prints
<Recipient>
• end_tag - closing tag of the XML markup of this node. For example
${data.Recipient.@@end_tag}
prints
</Recipient>
• @@qname - produces a fully qualified name of the data node, using periods as separators. For
example
${data.Recipient.FirstName.@@qname}
prints
Recipient.FirstName
• @@value - returns the original non-formatted value of the data node. The FreeMarker type of
the returned value corresponds to the type of the data node, for example a numeric data node
will return a FreeMarker number, allowing to use it in calculations in the template.
For example, if you want to multiply a numeric data node value by 1.2 and then print it using
the FreeMarker currency format: ${(data.Account.Balance.@@value * 1.2)?string.currency}
A Data Node also implements a Sequence containing exactly one element - the node itself. This
is a convenience allowing you to access the data nodes independently from the "multiple" flag
in the data node definition. For example ${data.Recipient[0].LastName} will print the first name of
the first and only recipient in our example. <#list data.Recipient.Titles as t>${t} </#list> will print a
list of titles independent from whether it contains one or more values.
The XML Node implementation allows to use build-ins for XML nodes listed at https://
freemarker.apache.org/docs/ref_builtins_node.html:
• ancestors - list all ancestors of a node, for example
<#list data.Account.Transaction.Amount[0]?ancestors as a>${a.@@local_name} </#list>
prints
Transaction Account
M/Workbench for M/TEXT 6.26 219

The M/TEXT Configuration File
• children - list of immediate children of a node, for example
<#list data.Account?children as c><#if c?node_name=='Transaction'>${c.Amount} </#if></#list>
prints
1.500,00 EUR 3.333,50 EUR
• node_name - name of a node, the value is the same as in @@local_name, see the usage of c?
node_name in previous example
• next_sibling - following sibling of a node, for example
${data.Account.Transaction[0]?next_sibling.Amount}
prints
3.333,50 EUR
• node_namespace - always returns urn:kwsoft:mtext:tonic:data
in data nodes, for example
${data.Account.Transaction[0]?node_namespace}
prints
urn:kwsoft:mtext:tonic:data
• node_type - always returns data in data nodes, for example
${data.Account.Transaction[0]?node_type}
prints
data
• parent - returns an immediate parent of a current node, for example
${data.Account.Transaction[0]?parent?node_name}
prints
Account
• previous_sibling - previous sibling of a node, for example
${data.Account.Transaction[1]?previous_sibling.Amount}
prints
1.500,00 EUR
• root - root node of the tree, for example
${data.Account.Transaction[0]?root?node_name}
prints
Account
The String Scalar data type implementation means that you can directly use a data node
expression to print its value, for example ${data.Recipient.FirstName} prints the recipient first
name.
M/Workbench for M/TEXT 6.26 220

The M/TEXT Configuration File
7.4.11.4 Freemarker: Data type Data Node List
Examples in this chapter refer to a document with the following simple data structure.
The template has two parameters Recipient and Account with the structure:
Recipient
- FirstName (Type Text)
- LastName (Type Text)
- Titles (Type Text, multiple node)
Account
- Balance (Type Number, output format Currency)
- Transaction (Type Text, multiple node)
- Date (Type Date/Time, output format Date)
- Amount (Type Number, output format Currency)
A data node list implements the FreeMarker Hash, Sequence (see https://freemarker.apache.org/
docs/dgui_datamodel_types.html#dgui_datamodel_container) and String Scalar data types
(https://freemarker.apache.org/docs/dgui_datamodel_types.html#dgui_datamodel_scalar).
You will get a Data Node List as a result of a data node expression if the result contains
more than one node. E.g. data.Account.Transaction will retrieve a list of transactions. Most
usually, you will want to iterate over that list, i.e. use it as a FreeMarker Sequence: <#list
data.Account.Transaction as t>${t.Date} ... ${t.Amount}; </#list> loops over the transactions and
prints the Date and Amount of each of them.
For convenience, the list also implements a FreeMarker Hash, allowing to directly access its
children. The result is a Data Node List if there are multiple nodes in the list with the given name.
The result is a Data Node if the list contains just a single node with the given name. An attempt
to access a non-existing node produces an error when executing the FreeMarker template. You
can for example ask the Transaction list node for a list of its Amount descendants to compute
and print a sum of all amounts: <#assign sum=0><#list data.Account.Transaction.Amount as
t><#assign sum=sum + t.@@value></#list>${sum?string.currency}
In addition, Data Node List Hash implements:
@@text - prints node values separated by a comma. The data node values themselves are
converted using the configured data node format and document language.
@@markup - prints a concatenated markup of the nodes contained in the list. See the @markup
description in Data Node for details on how the markup is formatted.
The String Scalar implementation returns the values of the nodes separated by a comma.
7.4.11.5 Freemarker: Data type HTML Node
Code examples in this chapter refer to this HTML structure:
<html>
<head>
<title>TONIC Document</title>
</head>
<body id="b1">
<section id="m1">
<div id="d1">
<p id="p1" class="heading"><a href="https://www.kwsoft.de">
<span id="s1">Hello, kwsoft World!</span></a></p>
<p id="p2" class="text"><span id="s2">TONIC here...</span>
</p>
</div>
</main>
</body>
M/Workbench for M/TEXT 6.26 221

The M/TEXT Configuration File
</html>
Similarly to a data node, a HTML Node implements FreeMarker Hash, Sequence, XML Node
and String Scalar.
The Hash implementation allows to access children of a given node using a name or a search
expression. If a single node is found, the result is a HTML Node again. If multiple results are
found, the result is a HTML Node List. A FreeMarker template processing fails if there are no
results.
For simplicity, the results of the examples described here assume they are executed in
TONIC Scriptable Renderer with the output format set to "Plain Text". When rendering
HTML, the @@markup selector would be needed to avoid automatic escaping of the
values. See the @@markup description later on in this entry.
In the simplest case, you can access the nodes by their name, for example ${html.head.title}
prints <title>TONIC Document</title>.
You can also use a CSS-selector query syntax to search for nodes. For example to find a span
having the attribute id='s1' you could use ${html.body["[id='s1']"]}. This prints <span id="s1">Hello,
kwsoft World!</span>. In this example, the outer [] bracket is a FreeMarker subnode expression
(see https://freemarker.apache.org/docs/dgui_template_exp.html#dgui_template_exp_var_hash).
In the bracket, there is a double-quote denoted string with the search expression. The part
[id='s1'] is the actual CSS selector. A full documentation of the CSS query syntax can be found
here: https://jsoup.org/apidocs/org/jsoup/select/Selector.html. Some more examples:
• All paragraphs with the class "heading":
${html.body.section["p.heading"]}
prints
<p id="p1" class="heading"><a href="https://www.kwsoft.de"><span id="s1">Hello, kwsoft World!</
span></a></p>
• Elements with the id #s2:
${html.body.section["#s2]"}
prints
<span id="s2">TONIC here...</span>
• Spans within a hyperlink:
${html.body.section["a span"]}
prints
<span id="s1">Hello, kwsoft World!</span>
FreeMarker does not internally distinguish between the node selection syntax
node1.node2 and node1["node2"]. Because of that, the expression in the brackets
must be something else than a simple tag name to be interpreted as a CSS selector.
E.g. ${html.body[p]} is the same as ${html.body.p}. It will search for p elements which
are a direct child of the body element rather than searching for all p elements at any
nesting level underneath the body element - which is what the CSS selector would do.
Because of that, this expression will not find anything in our example HTML. To enforce
the usage of a CSS selector, you need to add a blank to the expression so that it does
not denote a simple element name any more - ${html.body.section[" p"]}
M/Workbench for M/TEXT 6.26 222

The M/TEXT Configuration File
In addition to the navigation through the HTML DOM nodes, the implementation supports these
special names:
• @@text - concatenated text of this element and all its children. Whitespace is normalized and
trimmed, a blank is added between block-level tags like <div>. for example
${html.body.section.@@text}
prints
Hello, kwsoft World! TONIC here...
• @@own_text returns text owned just by this element. Whitespace is normalized and trimmed,
a blank is added between block-level tags like <div>.
• @@value - concatenated text of this element and all its children. The text is concatenated "as
is", whithout any modification. For example
${html.body.section.@@value}
prints
Hello, kwsoft World!TONIC here...
• @@local_name - element name, for example
${html.body.section ["#s2"].@@local_name}
prints
span
• @@markup - HTML markup, including the selected element and its children - for example
${html.body.section["p.heading"].@@markup}
prints
<p id="p1" class="heading"><a href="https://www.kwsoft.de"><span id="s1">Hello, kwsoft World!</
span></a></p>
The difference between using just the node selector and attaching .@@markup to it is that, in
the later case, we inform FreeMarker that we actually want to produce a markup. Without this
information, FreeMarker will interpret the value as a plain string and escape it according to the
rules for plain strings in the given output format. In the HTML renderer, this means that e.g. a
<p> will be actually printed as <p> if we ommit the .@@markup annotation.
• @@nested_markup - HTML markup of the child elements only - for example
${html.body.section[" a"].@@nested_markup}
prints
<span id="s1">Hello, kwsoft World!</span>
• @@start_tag - opening HTML tag of the element, including its attributes - for example
${html.body.section["p#p1"].@@start_tag}
prints
<p id="p1" class="heading">
M/Workbench for M/TEXT 6.26 223

The M/TEXT Configuration File
• @@end_tag - closing HTML tag of the element - for example
${html.body.section["p#p1"].@@end_tag}
prints
</p>
• @@attributes_markup - HTML markup of the element attributes - for example
${html.body.section["p#p1"].@@attributes_markup}
prints
id="p1" class="heading"
• @<attribute> - value of a given attribute - for example
${html.body.section["p#p1"].@class}
prints
heading (the value of the attribute class)
• @* or @@ - list of all attributes of an element, the type of the result is HTML Attribute List (see
Section 7.4.11.8, “Freemarker: HTML Attribute List”) - for example
<#list html.body.main["p#p1"]["@*"] as a>${a.name}='${a.value}' </#list>
prints
id='p1' class='heading'
The Sequence implementation is just a convenience, allowing to treat a single node in the same
way as a list of nodes. For example <#list html.body.main["p.heading"] as l>${l.@@text}</#list> finds
a single p element, uses it as a Sequence and prints Hello, kwsoft World!
The XML Node implementation allows to use build-ins for XML nodes listed at https://
freemarker.apache.org/docs/ref_builtins_node.html
• ancestors - list all ancestors of a node, for example
<#list html.body.main["p#p1"]?ancestors as a>${a.@@local_name} </#list>
prints
div main body html
• children - list of immediate children of a node, for example
<#list html.body.main["#d1"]?children as c>${c.@@nested_markup}</#list>
prints
<a href="https://www.kwsoft.de"><span id="s1">Hello, kwsoft World!</span></a><span
id="s2">TONIC here...</span>
• node_name - name of a node, the value is the same as in @@local_name, for example
${html.body.section["#p1"]?node_name}
prints
M/Workbench for M/TEXT 6.26 224

The M/TEXT Configuration File
p
• next_sibling - following sibling of a node,for example
${html.body.section["#p1"]?next_sibling}
prints
<p id="p2" class="text"><span id="s2">TONIC here...</span></p>
• node_namespace - always returns urn:kwsoft:mtext:tonic:html in HTML nodes, for example
${html.body.section?node_namespace}
prints
urn:kwsoft:mtext:tonic:html
• node_type - always returns html in HTML nodes, for example
${html.body.section?node_type}
prints
html
• parent - returns an immediate parent of a current node, for example
${html.body["#s1"]?parent?node_name}
prints
a
• previous_sibling - previous sibling of a node,for example
${html.body.section["#p2"]?previous_sibling}
prints
<p id="p1" class="heading"><a href="https://www.kwsoft.de"><span id="s1">Hello, kwsoft
World!</span></a></p>
• root - root node of the tree, for example
${html.body?root?node_name}
prints
html
The String Scalar implementation produces the HTML markup of the element. As mentioned
earlier, FreeMarker escapes Scalar String values according to the rules of the output format. For
example ${html.head.title} produces &lt;title&gt;TONIC Document&lt;/title&gt; when producing an
HTML output. To avoid this, you can either switch the FreeMarker output to the plain text format
using the directive <#ftl output_format="plainText">, or you can use the ?no_esc FreeMarker
built-in function - for example ${html.head.title?no_esc} or you can use the special key @@markup
described above.
M/Workbench for M/TEXT 6.26 225

The M/TEXT Configuration File
7.4.11.6 Freemarker: HTML Node List
Code examples in this chapter refer to this HTML structure:
<html>
<head>
<title>TONIC Document</title>
</head>
<body id="b1">
<section id="m1">
<div id="d1">
<p id="p1" class="heading"><a href="https://www.kwsoft.de">
<span id="s1">Hello, kwsoft World!</span></a></p>
<p id="p2" class="text"><span id="s2">TONIC here...</span>
</p>
</div>
</main>
</body>
</html>
A HTML Node List is returned from the HTML Node queries if the result contains more than one
node. The list implements FreeMarker Sequence, Hash and String Scalar.
The Sequence implementation allows to iterate through the nodes using the <#list> directive. For
example
<#list html.body.main[" p"] as l>${l.@@text}<#if l?has_next> </#if></#list>
prints
Hello, kwsoft World! TONIC here...
The Hash implementation allows to access children of the elements in the list by their name or
using a search expression. If a single node is found, the result is a HTML Node again. If multiple
results are found, the result is a HTML Node List. A FreeMarker template processing fails if there
are no results.
For example ${html.body.section[" p"].span.@@markup} finds a list of two p elements and then
searches for a span element in the immediate children. It finds a single one and prints <span
id="s2">TONIC here...</span>.
In addition, the HTML Node List supports these special names:
• @@text - concatenated text of all elements in the list and their children. Whitespace is
normalized and trimmed, a blank is added between block-level tags like <div>. For example
${html.body.section[" p"].@@text}
prints
Hello, kwsoft World! TONIC here...
• @@own_text - returns concatenated text off all elements in the list, not considering their
children. Whitespace is normalized and trimmed, a blank is added between block-level tags like
<div>.
• @@value - concatenated text of all elements in the list and their children. The text is
concatenated "as is", whithout any modification. For example
${html.body.section[" p"].@@value}
prints
M/Workbench for M/TEXT 6.26 226

The M/TEXT Configuration File
Hello, kwsoft World!TONIC here...
• @@markup - concatenated markup of all elements in the list. For example
${html.body.section[" span"].@@markup}
prints
<span id="s1">Hello, kwsoft World!</span><span id="s2">TONIC here...</span>
• @@nested_markup - concatenated markup of all children of the elements in the list. For
example
${html.body.section[" p"].@@nested_markup}
prints
<a href="https://www.kwsoft.de"><span id="s1">Hello, kwsoft World!</span></a><span
id="s2">TONIC here...</span>
The Hash implementation also allows to iterate through all the child nodes using the FreeMarker
key-value pair iterator. For example <#list html.body.main[" p"] as k,v>${k}=${v.@@text} </#list>
prints a=Hello, kwsoft World! span=TONIC here...
7.4.11.7 Freemarker: HTML Attribute
Code examples in this chapter refer to this HTML structure:
<html>
<head>
<title>TONIC Document</title>
</head>
<body id="b1">
<section id="m1">
<div id="d1">
<p id="p1" class="heading"><a href="https://www.kwsoft.de">
<span id="s1">Hello, kwsoft World!</span></a></p>
<p id="p2" class="text"><span id="s2">TONIC here...</span>
</p>
</div>
</main>
</body>
</html>
An HTML Attribute implements a Hash and a String Scalar. The Hash implementation allows to
retrieve the attribute name, value and markup:
• name - attribute name, for example
${html.body.section["p#p1"].@class.name}
prints
class
• value - attribute value, for example
${html.body.section["p#p1"].@class.value}
prints
M/Workbench for M/TEXT 6.26 227

The M/TEXT Configuration File
heading
• @@markup - attribute markup, for example
${html.body.section["p#p1"].@class.@@markup}
prints
class="heading"
7.4.11.8 Freemarker: HTML Attribute List
Code examples in this chapter refer to this HTML structure:
<html>
<head>
<title>TONIC Document</title>
</head>
<body id="b1">
<section id="m1">
<div id="d1">
<p id="p1" class="heading"><a href="https://www.kwsoft.de">
<span id="s1">Hello, kwsoft World!</span></a></p>
<p id="p2" class="text"><span id="s2">TONIC here...</span>
</p>
</div>
</main>
</body>
</html>
An attribute list can be retrieved from an HTML Node using @*. It is implements FreeMarker
{Sequence}}, Hash and String Scalar.
The Sequence implementation allows to access HTML Attribute values from the list. For
example<#list html.body.main["p#p1"]["@*"] as a>${a.name}=${a.value} </#list> iterates throug the
element attributes and prints their name - id class
The Hash implementation allows to access HTML Attributes by name, for example
${html.body.section["p#p1"]["@*"].class} prints heading.
In addition, the Hash supports:
• @@markup - prints the formatted markup of the attributes. For example
${html.body.section["p#p1"]["@*"].@@markup}
prints
id="p1" class="heading"
7.4.11.9 TONIC DOM in the Freemarker template
The TONIC DOM structure visible to a FreeMarker template is simplified to only contain content
elements, i.e. a tree of Document, Section, AttachmentSection, Container, StaticContainer, Table,
Row, Cell, Par and Span. Span items like Text or Data are resolved and the Span element directly
contains a text. All visibleIf conditions and foreach loops on parts are executed first, then the
parts are resolved and removed from the tree.
M/Workbench for M/TEXT 6.26 228

The M/TEXT Configuration File
To support querying of content origin in the template (e.g. to find text which has been inserted
by a user into an insertion point), the ID attribute of a part is propagated to its children as a
"partId" attribute.
Similarly, regions are not contained in the DOM visible to the FreeMarker template, but the name
of the target region can be queried on any element using the "region" attribute.
Styles are not directly accessible, but, similarly to the HTML output, style names are stored in the
"class" attribute of the elements.
When rendering via M/OMS, only sections that were assigned to the corresponding target are
visible in the DOM.
Code examples in the following chapter refer to a document created from this simple template:
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
<DataDefinition>
<DataNodeDef name="Name" data-type="text"/>
<DataNodeDef name="Price" data-type="number"/>
</DataDefinition>
<Document>
<Section>
<Container id="c1">
<Par id="p1">
<Span id="s1">
<Style parentName="Important"/>
<Text>Hello, kwsoft World!</Text>
</Span>
</Par>
<ContainerPart id="SecondPart">
<DataDefinition>
<DataNodeDef name="Computed" data-type="number">
<Script><![CDATA[3*$Price]]></Script>
</DataNodeDef>
</DataDefinition>
<Par id="p2">
<Span id="s2">
<Text>TONIC here...</Text>
</Span>
</Par>
</ContainerPart>
</Container>
<StaticContainer id="Footer">
<Style>
<RegionRef>Footer</RegionRef>
</Style>
<Par>
<Span>
<Text>Page Footer</Text>
</Span>
</Par>
</StaticContainer>
</Section>
</Document>
</RootPart>
M/Workbench for M/TEXT 6.26 229

The M/TEXT Configuration File
In the FreeMarker template, the DOM of the resulting document is seen as:
<Document>
<Section>
<Container id="c1" region="Body">
<Par id="p1" region="Body">
<Span id="s1" region="Body">Hello, kwsoft World!</Span>
</Par>
<Par id="p2" partid="SecondPart" region="Body">
<Span id="s2" partid="SecondPart" region="Body">
TONIC here...</Span>
</Par>
</Container>
<StaticContainer id="Footer" region="Footer">
<Par region="Footer">
<Span region="Footer">Page Footer</Span>
</Par>
</StaticContainer>
</Section>
</Document>
7.4.11.10 Freemarker: Data type TONIC DOM Node
The code examples in this chapter refer to this structure, which represents a view of the
Freemarker template on a document reduced to the DOM:
<Document>
<Section>
<Container id="c1" region="Body">
<Par id="p1" region="Body">
<Span id="s1" region="Body">Hello, kwsoft World!</Span>
</Par>
<Par id="p2" partid="SecondPart" region="Body">
<Span id="s2" partid="SecondPart" region="Body">
TONIC here...</Span>
</Par>
</Container>
<StaticContainer id="Footer" region="Footer">
<Par region="Footer">
<Span region="Footer">Page Footer</Span>
</Par>
</StaticContainer>
</Section>
</Document>
Each node in the tree implements a FreeMarker Hash, Sequence, XML Node and a String
Scalar. The Hash implementation allows to directly traverse the tree using node names. E.g.
${Document.Section.Container.Par[0].Span} prints Hello, kwsoft World!.
It is also possible to use a CSS Selector query syntax to search for nodes. A full documentation
of the CSS query syntax can be found here: https://jsoup.org/apidocs/org/jsoup/select/
Selector.html.
Some examples:
• Find an element by its id: ${Document.Section["Par#p1"].Span} - searches all elements in the
tree underneath Section and finds Par (paragraph) elements with the id "p1"; traverses into the
Span child then. The expression prints Hello, kwsoft World! in our example.
• Find elements of a region: ${Document.Section["Par[region='Body']"].Span} finds all
Par elements of the Body region and prints the concatenated content of their Span
children - Hello, kwsoft World!TONIC here.... Instead of printing the concatenated Span
content, you might iterate through the spans to put a blank in between them - <#list
M/Workbench for M/TEXT 6.26 230

The M/TEXT Configuration File
Document.Section["Par[region='Body']"].Span as s>${s}<#if s?has_next> </#if></#list> prints Hello,
kwsoft World! TONIC here...
• Find all Spans with the style
Important: ${Document.Section["Span.Important"]}
prints
Hello, kwsoft World!
• Find odd Pars:
${Document.Section.Container["Par:nth-of-type(even)"].Span}
prints second paragraph.
The Hash also implements these special keys:
• @@local_name - name of current node, for example
${Document.Section.Container.@@local_name}
prints
Container
• @@text - concatenated text of this node and its subnodes. Block elements like Par add a blank
between the texts if necessary. For example
${Document.Section.Container.@@text}
prints
Hello, kwsoft World! TONIC here...
• @@own_text - returns text of this node only, i.e. if called on a Span node, it will return its text
content, if called on any other node, it will return an empty string.
• @@value - concatenated text of this node and its subnodes. The text is returned "as is",
without any normalization of blanks. For example
${Document.Section.Container.@@value}
prints
Hello, kwsoft World!TONIC here...
• @@markup - XML markup of current node and its children. You can use this for "debugging"
purposes to see the structure of the DOM tree processed in FreeMarker. For example
${document.@@markup}
prints the XML shown at the beginning of this chapter.
• @@nested_markup - XML markup of children of current node. For example
${Document.Section.StaticContainer.@@nested_markup}
prints
<Par region="Footer"><Span region="Footer">Page Footer</Span></Par>
• @@start_tag - XML markup opening tag of current node, for example
M/Workbench for M/TEXT 6.26 231

The M/TEXT Configuration File
${Document.Section.Container.@@start_tag}
prints
<Container id="c1" region="Body">"
• @@end_tag - XML markup closing tag of current node, for example
${Document.Section.Container.@@end_tag}
prints
</Container>
• @<attibute> - an attribute value, for example
${Document.Section.Container.Par[0].@region}
prints
Body
7.4.11.11 Freemarker: TONIC DOM Node List
The code examples in this chapter refer to this structure, which represents a view of the
Freemarker template on a document reduced to the DOM:
<Document>
<Section>
<Container id="c1" region="Body">
<Par id="p1" region="Body">
<Span id="s1" region="Body">Hello, kwsoft World!</Span>
</Par>
<Par id="p2" partid="SecondPart" region="Body">
<Span id="s2" partid="SecondPart" region="Body">
TONIC here...</Span>
</Par>
</Container>
<StaticContainer id="Footer" region="Footer">
<Par region="Footer">
<Span region="Footer">Page Footer</Span>
</Par>
</StaticContainer>
</Section>
</Document>
A DOM Node List is returned from selections which find multiple DOM nodes, e.g.
${Document.Section.Container.Par} finds two Par elements and returns them in a list.
A DOM Node List implements a FreeMarker Sequence, Hash and String Scalar.
The Sequence implementation allows to iterate through the list. E.g. <#list
Document.Section.Container.Par.Span as s>${s.@@text} </#list> iterates through the spans
and prints Hello, kwsoft World! TONIC here... .Sequence built-in functions listed at https://
freemarker.apache.org/docs/ref_builtins_sequence.html are also supported, e.g. ${Document["
Span"]?size} produces a list of all spans in the document and prints the size of the list, which is 3.
See the FreeMarker documentation for other Sequence built-ins.
The Hash implementation allows to access children of the elements in the list by their name or
using a search expression. If a single node is found, the result is a DOM Node. If multiple results
are found, the result is a DOM Node List. A FreeMarker template processing fails if there are no
M/Workbench for M/TEXT 6.26 232

The M/TEXT Configuration File
results. E.g. ${Document.Section.Container.Par["Span#s2"].@@text} searches the list of Par nodes
for spans with the ID s2 and prints TONIC here....
The Hash also implements these special keys:
• @@text - concatenated text of all nodes in the list and their subnodes. Block elements like Par
add a blank between the texts if necessary. For example
${Document.Section.Container.Par.Span.@@text}
prints
Hello, kwsoft World!TONIC here...
without an additional blank as the list only contains spans. In contrast,
${Document.Section.Container.Par.@@text}
prints
Hello, kwsoft World! TONIC here...
with a blank added between the paragraphs.
• @@own_text - returns a concatenated text of all nodes in the list, not considering their
children. Since only Span nodes contain text, the result will be an empty string if called on a list
of other elements.
• @@value - concatenated text of all nodes in the list and their subnodes. The text is returned
"as is", without any normalization of blanks. For example
${Document.Section.Container.Par.@@value}
prints
Hello, kwsoft World!TONIC here....
• @@markup - XML markup of all nodes in the list and their children. For example
${Document.Section.Container.Par.@@markup}
prints
<Par id="p1" region="Body"><Span id="s1" region="Body">Hello, kwsoft World!</Span></
Par><Par id="p2" partid="SecondPart" region="Body"><Span id="s2" partid="SecondPart"
region="Body">TONIC here...</Span></Par>
• @@nested_markup - XML markup of children of the nodes in the list. For example
${Document.Section.Container.Par.@@nested_markup}
prints
<Span id="s1" region="Body">Hello, kwsoft World!</Span><Span id="s2" partid="SecondPart"
region="Body">TONIC here...</Span>
• @<attribute> - list of values of the given attribute of all nodes in the list. For example
<#list Document.Section.Container.Par.@id as i>${i} </#list>
prints
p1 p2
M/Workbench for M/TEXT 6.26 233

The M/TEXT Configuration File
• @@data - data nodes available at a current node. The value returned is of the type Data Node
List, i.e. you can use the functions and expression described in the corresponding chapter.
The rules for data node availability are the same as when using JavaScript expressions in a
template or model. Our sample template has two simple parameters - Name and Price and a
part local data node which multiplies the Price by 3.
${Document.@@data.@@markup} - retrieves top level document data and uses the special node
name @@markup on the retrieved value - prints <Price>42</Price><Name>Lucky Luke</Name>
${Document.Section.Container.@@data.@@markup} - retrieves data at the Container level.
The result is the same as there are no additional data definitions between Document and
Container
${Document.Section.Container["Par[partId='SecondPart']"].@@data.@@markup} - retrieves the
data from the paragraph within the part with ID SecondPart. This prints <Computed>126</
Computed><Price>42</Price><Name>Lucky Luke</Name>
The XML Node implementation allows to use build-ins for XML nodes listed at https://
freemarker.apache.org/docs/ref_builtins_node.html
• ancestors - list all ancestors of a node,for example
<#list Document.Section.Container.Par[0]?ancestors as a>${a.@@local_name} </#list>
prints
Container Section Document
• children - list of immediate children of a node, for example
<#list Document.Section.Container?children as c>${c.Span} </#list>
prints
Hello, kwsoft World! TONIC here...
• node_name - name of a node, the value is the same as in @@local_name, for example
${Document.Section.Container?node_name}
prints
Container
• next_sibling - following sibling of a node, for example
${Document.Section.Container.Par[0]?next_sibling.Span}
prints
TONIC here...
• node_namespace - XML namespace of a node as used in TONIC DOM serialization, for
example
${Document.Section.Container?node_namespace}
prints
urn:kwsoft:mtext:tonic:dom
• node_type - returns dom on all TONIC DOM nodes, for example
M/Workbench for M/TEXT 6.26 234

The M/TEXT Configuration File
${Document.Section.Container?node_type}
prints
dom
• parent - returns immediate parent of current node, for example ${Document["Span#s1"]?
parent.@id} finds the Span with ID s1 first, navigates to its parent and prints its id atribute. The
result is p1
• previous_sibling - previous sibling of a node, for example
${Document.Section.Container.Par[1]?previous_sibling.Span}
prints
Hello, kwsoft World!
• root - root node of the tree, i.e. the Document node, for example
${Document.Section.Container?root?node_name}
prints
Document
7.4.11.12 Freemarker: Data type TONIC Annotation Node
The following example shows the structure in which the Freemarker template sees the
annotations from a sample document. The code examples in this section refer to the
following structure.
<Annotations>
<AnnotationStart id="1" type="document">
<Message authorId="peter" authorName="Peter" date="Jun 10, 2025,
10:23:41 AM">This is not OK.
<Replies>
<Message authorId="mary" authorName="Mary" date="Jun 11, 2025,
1:30:33 PM">Sure, this is actually fine.
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 11, 2025,
3:29:33 PM">It is actually very fine.
</Message>
</Replies>
</Message>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 12, 2025,
1:02:03 AM">Should be checked one more time.
<Replies>
<Message authorId="paul" authorName="Paul" date="Jun 12, 2025,
7:00:55 AM">I have checked it, it is really ok.
</Message>
</Replies>
</Message>
</AnnotationStart>
<AnnotationStart id="2" type="document">
<Message authorId="peter" authorName="Peter" date="Jun 10, 2025,
11:03:00 AM">This image not OK.
<Replies>
<Message authorId="mary" authorName="Mary" date="Jun 11, 2025,
1:30:33 PM">Sure, this image is actually fine.
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 11, 2025,
3:29:33 PM">Image is actually very fine.
M/Workbench for M/TEXT 6.26 235

The M/TEXT Configuration File
<Replies>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 11, 2025,
4:20:01 PM">Image has very low resolution, is it really ok?
<Replies>
<Message authorId="nathalie" authorName="Nathalie" date="Jun 11, 2025,
5:48:00 PM">The resolution is really low.
<Replies>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 11, 2025,
6:33:52 PM">Thanks for the confirmation.
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 12, 2025,
8:02:14 AM">Resolution is low but it is enough.
</Message>
</Replies>
</Message>
</Replies>
</Message>
</Replies>
</Message>
</Replies>
</Message>
</AnnotationStart>
</Annotations>
Each node in the tree implements a Freemarker Hash, Sequence, XML Node and a String
Scalar.
The Hash implementation makes it possible to traverse the tree directly using node names. For
example, ${Annotations.AnnotationStart.Message.Replies[0]} outputs the content of the first reply to
a comment, i.e.: Sure, this is actually fine.
It is also possible to use CSS selector query syntax to search for nodes. Full documentation of
CSS query syntax can be found here: https://jsoup.org/apidocs/org/jsoup/select/Selector.html.
Examples:
• Find a note based on its ID:
${Annotations["AnnotationStart#1"].Message[1]}
searches all elements in the tree below Annotations and finds the element AnnotationStart with
the ID 1, then traverses the second child element Message. The expression outputs the texts of
the second message concatenated: Should be checked one more time. I have checked it, it is really
ok.
• Search for messages based on their authorId:
${Annotations.AnnotationStart.Message["[authorId=nathalie]"]}
Finds all message elements with the authorId nathalie in AnnotationStart and outputs the
content of the message and the content of all child elements of the message:
The resolution is really low. Thanks for the confirmation. Resolution is low but it is enough.
• Find the odd answer:
${Annotations.AnnotationStart[0].Message[0]["Replies:nth-of-type(even)"]}
prints:
It is actually very fine.
The Hash also implements these special keys:
• @@text
M/Workbench for M/TEXT 6.26 236

The M/TEXT Configuration File
Outputs the concatenated text of this node and its subnodes, inserting a space between the
texts if necessary. ${Annotations.AnnotationStart[0].Message["[authorId='peter']"].@@text}
prints:
This is not OK. Sure, this is actually fine. It is actually very fine.
• @@value
Concatenated text of this node and its subnodes. The text is returned "as is" without
normalization of spaces.${Annotations.AnnotationStart[0].Message["[authorId='peter']"].@@value}
prints:
This is not OK.Sure, this is actually fine.It is actually very fine.
• @@markupXML markup of the current node and its child elements. You can use this for
debugging purposes to display the structure of the annotation tree processed in Freemarker.
${Annotations.@@markup}
prints the XML shown at the beginning of this chapter.
• @@no_replies
don’t process the replies of the message
• @<attribute>
an attribute value ${Annotations.AnnotationStart[0].Message[0].@date}
prints:
Jun 10, 2025, 10:23:41 AM
The XML node implementation enables the use of built-in functions for XML nodes, which are
listed under https://freemarker.apache.org/docs/ref_builtins_node.html.
• children
List of direct children of a node${Annotations.AnnotationStart[0].Message[0]?children}
prints:
Sure, this is actually fine.It is actually very fine.
• node_name
Name of a node.
${Annotations.AnnotationStart[0]?node_name}
prints:
AnnotationStart
• next_sibling
next sibling element of a node
${Annotations.AnnotationStart[0].Message[0]?next_sibling}
prints:
M/Workbench for M/TEXT 6.26 237

The M/TEXT Configuration File
Should be checked one more time. I have checked it, it is really ok.
• node_namespace
XML namespace of a node as used in TONIC annotation
serialization${Annotations.AnnotationStart[0]?node_namespace}
prints:
urn:kwsoft:mtext:tonic:annotation
• node_type
returns the value annotation for all TONIC annotation nodes ${Annotations.AnnotationStart[0]?
node_type}
prints:
annotation
• parent
Returns the immediate parent node of the current node.
${Annotations.AnnotationStart.Message.Replies["[authorId='nathalie']"]?parent.@authorid}
First searches for the reply message with the authorId nathalie, navigates to its parent element,
and outputs its authorId. The result is:
sebastian
• previous_sibling
previous sibling element of a node${Annotations.AnnotationStart[0].Message[1]?previous_sibling}
prints:
This is not OK. Sure, this is actually fine. It is actually very fine.
• root
Root node of the tree, i.e., the node Annotations.${Annotations.AnnotationStart.Message[0]?root?
node_name}
prints:
Annotations
7.4.11.13 Freemarker: Datentyp TONIC Annotation-Knotenliste
The following example shows the structure in which the Freemarker template sees the
annotations from a sample document. The code examples in this section refer to the
following structure.
<Annotations>
<AnnotationStart id="1" type="document">
<Message authorId="peter" authorName="Peter" date="Jun 10, 2025,
10:23:41 AM">This is not OK.
<Replies>
<Message authorId="mary" authorName="Mary" date="Jun 11, 2025,
1:30:33 PM">Sure, this is actually fine.
M/Workbench for M/TEXT 6.26 238

The M/TEXT Configuration File
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 11, 2025,
3:29:33 PM">It is actually very fine.
</Message>
</Replies>
</Message>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 12, 2025,
1:02:03 AM">Should be checked one more time.
<Replies>
<Message authorId="paul" authorName="Paul" date="Jun 12, 2025,
7:00:55 AM">I have checked it, it is really ok.
</Message>
</Replies>
</Message>
</AnnotationStart>
<AnnotationStart id="2" type="document">
<Message authorId="peter" authorName="Peter" date="Jun 10, 2025,
11:03:00 AM">This image not OK.
<Replies>
<Message authorId="mary" authorName="Mary" date="Jun 11, 2025,
1:30:33 PM">Sure, this image is actually fine.
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 11, 2025,
3:29:33 PM">Image is actually very fine.
<Replies>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 11, 2025,
4:20:01 PM">Image has very low resolution, is it really ok?
<Replies>
<Message authorId="nathalie" authorName="Nathalie" date="Jun 11, 2025,
5:48:00 PM">The resolution is really low.
<Replies>
<Message authorId="sebastian" authorName="Sebastian" date="Jun 11, 2025,
6:33:52 PM">Thanks for the confirmation.
</Message>
<Message authorId="paul" authorName="Paul" date="Jun 12, 2025,
8:02:14 AM">Resolution is low but it is enough.
</Message>
</Replies>
</Message>
</Replies>
</Message>
</Replies>
</Message>
</Replies>
</Message>
</AnnotationStart>
</Annotations>
An annotation node list is returned from selections that find multiple annotation nodes. For
example, ${Annotations.AnnotationStart.Message[0].Replies} finds two message elements and
returns them in a list.
An annotation node list implements a Freemarker Sequence, Hash and String Scalar.
The sequence implementation allows you to iterate through the list. For example, <#list
Annotations.AnnotationStart.Message[0].Replies as r>${r.@@text} </#list> iterates through the
Replies elements and outputs them: Sure, this is actually fine. It is actually very fine.
Built-in functions for sequences, which are listed below https://freemarker.apache.org/docs/
ref_builtins_sequence.html, are also supported. For example, ${Annotations["AnnotationStart"]?
size} generates a list of all AnnotationStart elements in the annotations and outputs the size of
the list, which is 2 in this case. For more information on other built-in sequence functions, see
the Freemarker documentation.
The Hash implementation allows access to child elements of the list by name or using a search
expression. If a single node is found, the result is an annotation node. If multiple results are
found, the result is an annotation node list. Processing a Freemarker template fails if no results
are found.
M/Workbench for M/TEXT 6.26 239

The M/TEXT Configuration File
The hash also implements these special keys:
• @@text
Concatenates the text of all nodes in the list and their subnodes, inserting a space between the
texts if necessary.
${Annotations.AnnotationStart.Message[0].Replies.@@text}
prints:
Sure, this is actually fine. It is actually very fine.
• @@value
Concatenated text of all nodes in the list and their subnodes. The text is returned "as is"
without normalization of spaces.
${Annotations.AnnotationStart.Message[0].Replies.@@value}
prints:
Sure, this is actually fine.It is actually very fine.
• @@markup
XML markup of all nodes in the list and their child elements.
${Annotations.AnnotationStart.Message[0].Replies.@@markup}
prints:
<Message authorId="mary" authorName="Mary" date="Jun 11, 2025, 1:30:33 PM">Sure, this is
actually fine.</Message><Message authorId="paul" authorName="Paul" date="Jun 11, 2025, 3:29:33
PM">It is actually very fine.</Message>
• @<attribute>
List of values for the specified attribute of all nodes in the list.
<#list Annotations.AnnotationStart.Message.@authorid as i>${i} </#list>
prints:
peter sebastian peter
7.4.12 TONIC Scriptable renderer options
The TONIC scriptable renderer supports use cases that create data based output (e.g. xml, csv,
etc.) instead of the more typical content based output (e.g. afp, pcl, etc.).
The renderer uses the FreeMarker engine and works based on configured FreeMarker templates
(saved in M/TEXT projects) and has access to the document data models contained in the frozen
DOM. It can be used to create any desired text output such as xml, plain text, or csv files.
For details on how to create a FreeMarker template, please refer to chapter
Section 7.4.11.2, “FreeMarker Template parameters”. Please note that the HTML
parameters described there do not apply to the TONIC Scriptable renderer. For more
information on the frozen DOM, please refer to the table section Include TONIC DOM.
M/Workbench for M/TEXT 6.26 240

The M/TEXT Configuration File
TONIC-Scriptable- Explanation
Renderer
FreeMarker Template Enter the path to the FreeMarker template to be used to generate the output
URL document here.
When processing a FreeMarker template in the TONIC Scriptable Renderer, two
tree structures are transferred as parameters:
• data - contains the document data model,
• document - contains the TONIC-DOM and
• annotations - contains the document annotations left by users.
Output format Enter the output format here. Possible values: HTML, Text, Undefined, and XML.
Default: Plain text
Newline Characters in Determines the style of the newline character.
Output
• Operating System Default
Uses the operating system default, that is CR LF on Windows and LF on Unix/
Linux.
• Windows Style (CR LF)
Uses the CR LF sequence.
• Unix Style (LF)
Uses just LF.
7.4.12.1 Using language-specific FreeMarker templates
To use language-specific FreeMarker templates with the TONIC Scriptable renderer, a language
abbreviation must be included in the file name of the FreeMarker template. FreeMarker uses
templates in the following search order (in the example for French):
# Example for French FreeMarker-Templates using the language code fr_FR resp. fr
\\Configuration\templates\xy_fr_FR.ftl
\\Configuraion\templates\xy_fr.ftl
\\Configuration\templates\xy.ftl
To use language-specific FreeMarker templates, at least the file names of the language variants
other than the primary language must be created.
7.4.12.2 Using template-specific FreeMarker templates
To use TONIC-specific FreeMarker templates with the TONIC Scriptable Renderer M/TEXT TONIC,
the placeholder $templatename can be used in the FreeMarker template path. During rendering,
M/Workbench for M/TEXT 6.26 241

The M/TEXT Configuration File
this is replaced by the file name (without the file extension) of the M/TEXT TONIC template used
to create the document.
\\Configuration\FreemarkerTemplates\$templatename.ftl
All FreeMarker templates can be stored with the same file names as the M/TEXT TONIC
templates in \\Configuration\FreemarkerTemplates\.
7.4.13 TXT Renderer Options
The TXT renderer produces a continuous data stream. The corresponding MFD file contains
some corresponding structural information like begin and end of a paragraph. Furthermore, it is
possible to insert empty lines and to replace soft hyphens by minus characters.
TXT Renderer Explanation
General
MIME Typ TXT
Convert to plain ASCII Umlauts are converted to two characters (e.g. ä -> ae), other diacritical
characters characters are removed (e.g. Š -> S). Eszett (ß) is converted to "ss", € to EUR,
all typographic hyphens to the minus sign (-). Typographic quotation marks
are converted to simplified characters (e.g. U+2E0D (RIGHT RAISED OMISSION
BRACKET) and also U+2E1C (LEFT LOW PARAPHRASE BRACKET) -> ' (apostrophe)).
Insert empty line If you activate this option, a blank line will be inserted between the paragraphs.
between paragraphs
It is possible to define the number of lines that will be inserted depending on the
paragraph style.
To do this, you define a list of paragraph styles in the CODE tab, to which the
amount of following blank lines is assigned respectively.
If a paragraph has a style that is not defined in the mtext.conf.xml file,
the default of the list is used - if available. If this is also not available,
the value 0 is set.
(For more information, see the #DOCUMENT_DEFAULTS and
#SGNEND sections of the manual 'M/TEXT Classic - Text administration'
and Section 3.2.1, “The 'Styles and Layouts' View”.)
The search in this list is from right to left.
The names of paragraph styles in mtext.conf.xml are not case sensitive.
This is useful, for example, for the clear output of an e-mail message.
Replace soft hyphen by For quite often errors occur with soft hyphens in email messages edited by mail
minus character clients the renderer can be configured in a way that soft hyphens at the end of a
line are replaced by 'normal' hyphens (minus characters).
M/Workbench for M/TEXT 6.26 242

The M/TEXT Configuration File
TXT Renderer Explanation
Activate the option to replace soft hyphens at the end of a line by 'normal'
hyphens (minus character) (default: inactive).
Concatenate paragraph Paragraph lines are concatenated into one line without breaks. Hyphens are
lines removed.
The renderer option "Insert empty line between paragraphs" has a
higher priority than this option.
<renderer mime-type="application/X-kw-txt"
xmlns:renderer="http://www.kwsoft.de/mtext/ext/renderer/txt">
<renderer:insert-paragraph-blank-line>true
</renderer:insert-paragraph-blank-line>
<renderer:disable-soft-hyphen>true</renderer:disable-soft-hyphen>
<renderer:paragraph-styles>
<renderer:style name="NormalWithColor" blank-line-number="2" />
<renderer:style name="Normal" blank-line-number="3"/>
<renderer:style name="Default" blank-line-number="4"/>
</renderer:paragraph-styles>
</renderer>
7.4.14 Persistent Image Cache
A persistent image cache can be set up to speed up document creation. In this cache, graphics
converted once to the target format are saved temporarily for reuse within the file system.
Writing to the cache is carried out in the background via a queue which is worked on by a
number of worker threads.
In addition, a smaller portion of the cache can be kept in the main memory, in order to speed up
the process even further. Both caches work on the Least Recently Used (LRU) strategy.
The configuration is carried out in the Ini on the server in the [MText|Renderers|ImageCache]
section.
RootDir=tmp/baked_image_cache
MaxHeapNumEntries=4
MaxDiskNumEntries=16384
MaxDiskDataSizeMB=256
MaxQueueLength=4
NumBackgroundThreads=2
You can find an explanation of the configurable values for the persistent image cache in
the Serie M/ Reference in the section [MText|Renderers|ImageCache].
7.4.15 Replace images (AFP, PCL, PDF, PostScript)
If desired, graphic data can be replaced in a document during the rendering process. As always,
it is possible to define this as a comprehensive setting within a renderer, or simply define it in a
renderer that is assigned to a direct destination.
A possible scenario: A document with a color image is displayed in the client as a PDF. You
wish to archive the document, however you would prefer to replace the image during rendering
with an image that does not require as much memory (e.g. black/white).
To do this, you define a destination (e.g. PDF-GRAY) in the file mtext.conf.xml. You then add this
destination to a renderer with mapping.
M/Workbench for M/TEXT 6.26 243

The M/TEXT Configuration File
1. Select renderer
2. Context menu,Add resources option
3. Select resource
4. Context menu, Add image mapping option
Within the graphic mapping, you can replace one resource with another::
<destination name="PDF-GREY">
<renderer mime-type="application/X-kw-pdf"
xmlns:renderer="http://www.kwsoft.de/mtext/ext/renderer/pdf">
<renderer:resources>
<renderer:image match="coloured.jpg" substitute="grey.jpg" />
</renderer:resources>
</renderer>
</destination>
In this example, the destination PDF-GRAY has a PDF renderer which replaces the image
coloured.jpg with grey.jpg.
You can also use regular expressions to replace several image files at once:
<renderer:resources>
<renderer:image match="bac?.jpg" substitute="back_grey.jpg"/>
<renderer:image match="A_*.jpg" substitute="A_Klasse_grey.jpg" />
</renderer:resources>
7.5 Adding Regression tests
The option "Regression tests" allows the configuration of destinations, file name patterns
and other settings, for the automatic generation of regression test reference documents in
M/Workbench.
In the chapter "Testing templates and other resources" in the manualM/TEXT TONIC
- Text administrationis described how reference documents for regression tests are
generated. The call of the regression test tool is described in the manual Serie M/ Toolsin
the chapter "The Regression test tool".
The following options are available:
Option Description
Output/result file name The path pattern specified here is used by the regression test tool to
form the file paths of the comparison documents generated during the
test.
M/Workbench for M/TEXT 6.26 244

The M/TEXT Configuration File
Option Description
Reference file names The path pattern specified here is used by the various functions in
M/Workbench to form the file paths of the reference documents
generated. The path pattern must form a relative path that is applied
to the root of the workspace.
Note that the path is evaluated as a resource path in
M/Workbench, i.e. the first path segment (up to the
first '/') must name the name of a project contained
in M/Workbench. Relevant is the name displayed in
M/Workbench and not directory name and storage location
of the project in the file system, which may differ.
With the default value ${project}/ReferenceDocuments/
${destination}/${templatefolder}/${template}_${testCase}
.${extension}the reference documents are generated in a
corresponding folder in the same project as the templates.
Current date Specifies the date used as the current date when creating the
reference output.
Furthermore, you must specify at least one destination via the context menu, which should be
used to render the reference and test documents. Only destinations with the prefix export- will
be considered.
7.6 Autocompletion
Autocompletion is primarily designed to speed up text entry and minimize typos. It is triggered
when the string to be replaced and a space are entered in the user editor or template designer.
Autocompletion settings are configured on a per-language basis. This includes selecting the
languages and defining language-specific autocompletion suggestions.
• Autocomplete for strings is defined explicitly for each string, although each string may be
made of several words contained within double quotation marks.
Capitalization is taken into account when substituting.
• Autocompletion also includes language-specific use of quotation marks.
Example:
<auto_correction>
<language locale="ENG">
<typographical_quote start= "„" end= "“" />
<single_quote start= "´" end= "`" />
M/Workbench for M/TEXT 6.26 245

The M/TEXT Configuration File
<string_replace in= "asap" out= "as soon as possible" />
<string_replace in= "Kühn &amp; Weyh" out= "kühn &amp; weyh" />
<string_replace in="at" out="@" />
</language>
</auto_correction>
7.6.1 Define autocompletion
Configuring autocomplete includes selection of the language and definition of the language
specific autocorrect feature.
1. Defining the language: Context menu: ADD LANGUAGE
At runtime, the language for the current paragraph is used as a default - if this
language cannot be found, the language found underDocumentLanguage in the
metadata will be used.
2. Defining replacements: Language context menu: ADD REPLACE
Here you can specify the string to be replaced, the replacement text, and, optionally, a
hyperlink and alternate text.
If you have provided a hyperlink or alternate text, the following applies: After
the text has been replaced, a new span element is created around the defined
elements. Autocompletion does not take the formatting of the new span element
into account, but simply attempts to retain the existing formatting. To display
the hyperlink in a different colour and/or underline it, configure the hyperlink
properties in a standard span style in the Default,styleCollection or in the template.
3. Defining quotation marks: Language context menu: ADD SINGLE QUOTE or ADD DOUBLE
QUOTE
M/Workbench for M/TEXT 6.26 246

The M/TEXT Configuration File
You can find more information on dealing with autocomplete at runtime in the manual
"M/TEXT User Interface".
7.7 Defining an Eraser
The M/TEXT eraser service is available for deleting documents. This allows you to select and
delete M/TEXT document instances on the basis of metadata in a time-controlled manner.
There are also erasers for deleting working copies of M/TEXT TONIC documents and for deleting
favorite entries that are no longer needed. The erasers are defined and configured in the
framework of mtext.conf.xml.
This service replaces the batch delete tool with a component in the M/TEXT application
server. The tool, however, continues to be supported (see manual "Serie M/ Tools").
You can define several erasers. The erasers become active after they have been defined and
as soon as the mtext.conf.xml has been synchronized. However, data from any already existing
erasers will not be changed.
There is a view Eraser in to the M/TXT Server Perspective. Here you can view the eraser time
stamps and manually start the eraser. (see also Section 7.7.3, “Functions in the Eraser view”)
In addition, in the event of an error, there is also the EJB timer Eraser Monitor, which checks the
eraser spreadsheets in the data base at regular intervals. If it finds an eraser with the status 'in
M/Workbench for M/TEXT 6.26 247

The M/TEXT Configuration File
progress', whose 'alive timestamp' has not changed in over an hour, it will mark the eraser with
the note 'last execution failed' and, based on the eraser definition, restart the process.
In a Kubernetes environment, it is possible that the EJB timers are not set after
starting a new container from the original image (without EJB timers). The
UpdateErasersAtStartup ini parameter can be used to configure that they are recreated
at server startup. (See also the corresponding entry in the Serie M/ reference. "Serie M/
Configuration Files".
7.7.1 Types of Erasers
Erasers ensure that data that is no longer needed is deleted. This saves storage space and
creates clarity. In M/TEXT, there are the following three types of erasers, each of which performs
specific tasks:
7.7.1.1 Eraser
The standard Eraser deletes M/TEXT document instances from the database that no longer need
to be retained. The Eraser can be configured in terms of the time of deletion and the type of
documents, and multiple Erasers can be created.
7.7.1.2 Eraser: TONIC Working Copy Documents
When working with M/TEXT TONIC, working copies of the documents are stored in the database
table MXCSDOCUMENT. If editing is canceled by closing the browser window, these working
copies remain in the database.
Working copies of M/TEXT TONIC documents are not deleted by common erasers. It is therefore
recommended to set up the eraser TONIC Working Copy Documents to delete these working copies
on a regular basis. By default, all working copies of M/TEXT TONIC documents older than two
days are deleted daily.
The options correspond to those of a common eraser.
7.7.1.3 Favorites Eraser
The Favorites eraser deletes favorites from users who are no longer active and from groups
(roles) that no longer exist.
Only the timing for deletion can be configured.
7.7.2 To add an Eraser:
To add an Eraser, proceed as follows:
1. Select the Configuration node.
M/Workbench for M/TEXT 6.26 248

The M/TEXT Configuration File
2. Select Erasers and choose the desired option from the context menu: Add Eraser, Add
Favorite eraser, or Create TONIC Working Copy Document Eraser.
3. You can define the erase on the right-hand dialog page:
Option Explanation
Name Unique name for identifying the eraser in the data base.
Description Optional description of the eraser.
Cron pattern The Cron pattern defines scheduling for run throughs of this eraser.
The pattern is evaluated internally with help from the cron4j library.
Examples:
• 5 * * * *
M/Workbench for M/TEXT 6.26 249

The M/TEXT Configuration File
Option Explanation
This pattern means on the hour, at the beginning of every
5th minute (00:05, 01:05, 02:05 etc.).
• * * * * *
This pattern means every minute.
• * 12 * * * Mon
This pattern means every minute within the 12th hour of
every Monday.
• * 12 16 * * Mon
This pattern means every minute within the 12th hour of
every Monday, if said Monday is the 16th of the month.
Document Folder Path specification for a folder (e.g. home\folder) in which to delete.
Subdirectories are not cleaned. Without this specification, the
document selection filter is applied to all documents in the database.
Document filter The document filter is used to define which document instances will be
selected and deleted during the eraser run through. The filter can, for
example, relate to the creation date ("created more than n days ago"),
the last edited date ("last edited more than n days ago") or it can relate
to metadata filters.
Example filter expressions:
• Name = "Test" [CS, EM]
• (Name like "test*") and (DateCreated older than 45)
• Property1 in ("one", "two", "three")
Filter expression for document selection (see also dialog hint):
• <expr> ::= <term> <expr1>
• <expr1> ::= "or" <term> <expr1> | empty ; empty = end
of filter string
• <term> ::= <factor> <term1>
• <term1> ::= "and" <factor> <term1> | empty
• <factor> ::= "(" <expr> ")" | <filter-boolean> |
<filter-string> | <filter-date> | <filter-property>
• <filter-boolean> ::= <field-boolean> "is" <value-
boolean>
• <filter-string> ::= <field-string> <comparison-like>
<value-string> | <field-string> <comparison-null>
• <filter-date> ::= <field-date> <comparison> <value-
date> | <field-date> <comparison-null> | <field-
date> <comparison-older> <value-int>
• <filter-property> ::= property <comparison-like>
<value-string> | property "in" "(" <value-string> [,
<value- string>]* ")"
• <field-boolean> ::= "IsLocked"
• <field-string> ::= "Name" | "Description"
M/Workbench for M/TEXT 6.26 250

The M/TEXT Configuration File
Option Explanation
• <field-date> ::= "DateCreated" | "DateModified" |
"DatePrinted" | "DateLocked"
• <value-boolean> ::= "true" | "false"
• <value-string> ::= text <string-option> ; text =
unicode string in quotes ("), double quotes ("") to
use " character
• <string-option> ::= "[" ["CS"] [", EM"] "]" | empty ;
CS = case sensitive, EM = exact match
• <value-date> ::= "dd.MM.yyyy" ["HH:mm" [":ss"]] ;
date literal in quotes ("), format string as defined
in java.text.SimpleDateFormat
• <value-int> ::= integer
• <comparison> ::= "=" | "!=" | "<" | "<=" | ">" | ">="
• <comparison-like> ::= <comparison> | "like" | "not
like"
• <comparison-older> ::= "older than"
• <comparison-null> ::= "is null" | "is not null"
The filter expressions are described in the Backus Naur
notation. The Backus Naur form (BNF for short) is a
syntax description language. This form consists of a
few simple rules. Details can be found on the internet,
e.g. at https://en.wikipedia.org/wiki/Backus
%E2%80%93Naur_form
Notes on searching for document names:
• Without the "Exact match [EM]" option, the "*" character is used as a wildcard in the
expression. A search with the expression "like" is automatically supplemented with the
wildcards at the beginning and at the end if the expression does not contain wildcards.
Thus (Name like "test*") searches for document names starting with test, (Name like "*test")
searches for document names ending with test, and Name like "test") searches for document
names containing test.
• The Exact match [EM] option passes the SQL query value "as is". It means that you can use
SQL language placeholders here - percent for any number of characters, underscore for a
single character. E.g. (Name like "test%" [EM}) for document names starting with test or (Name
like "test__" [EM]) for document names consisting of exactly 6 characters, starting with test
followed by any two other characters.
• By default, the search is not case-sensitive, i.e. in the examples above, document names are
found that start or end with or contain test or TEST or tEst. To distinguish between upper and
lower case, use the CS option, e.g. Name like "test*". [CS] or (Name like "test%" [EM, CS})
7.7.3 Functions in the Eraser view
As soon as an eraser definition is activated, the Erasers view (Window – Show view) will be available
in the M/TEXT servers perspective.
M/Workbench for M/TEXT 6.26 251

The M/TEXT Configuration File
Here you will find a list of all defined erasers including the Last run stateand the advised Next
scheduled at.
You can use Start eraser in the context menu to start a desired eraser.
7.8 Configure translation services
In M/TEXT TONIC, paragraphs and UI texts can be automatically translated by an AI-based
service. DeepL and other AI systems supported by the LangChain4j library (e.g., OpenAI) are
available as services.
For translations supported by LangChain4j, there is an entry in the M/TEXT configuration file
(Translation Service – LangChain4j Configuration – Translation Prompt). In this field, you can control
the prompt used for translation. It is recommended that you only add additional rules to the
existing prompt, as it has already been optimized to ensure that the translation produces the
desired results. This configuration entry is optional. If it is missing, the default prompt is used.
It is recommended that you do not write a completely new prompt. However, if you wish to do
so, the only requirement is that the prompt must contain three variables:
{{sourceLanguageISOCode}}, {{targetLanguageISOCode}} and {{texts}}
The default prompt has been primarily tested for use with gpt-4.1-mini, as this model
has proven to be an ideal compromise between speed and translation quality.
M/Workbench for M/TEXT 6.26 252

The M/TEXT Configuration File
7.9 Define resources access policies
In graphics, attachments, and other document elements, a URL is specified that indicates the
location of the resource. Protocols such as http:, https:, data:, and file: can be used to reference
a resource located outside the Serie M/ resource repository. To prevent misuse, you can restrict
access to external resources. To do this, use the Resources access policies, White List, and Black List
elements in the M/TEXT configuration file.
Searches in the whitelist and blacklist are performed by simply matching the beginning of the
string. For example, the whitelist must contain file:/c/SerieM/ to allow access to files in that
directory (and its subdirectories); no other files would be permitted.
7.9.1 Processing Rules
The resources access policies are processed as follows:
• If neither a whitelist nor a blacklist is in place, access to all URLs is permitted.
• If a whitelist has been defined and a URL is included in it, access to that URL is granted. If a URL
is not included in the whitelist, access is denied.
• If only a blacklist is available, access to all URLs defined in it is prohibited. Access to other URLs
is permitted.
• If access to the URL is permitted via the whitelist but prohibited via the blacklist, access will be
denied.
This also applies if the URL in the whitelist is more specific than the URL in the
blacklist.
Example: If the blacklist prohibits the insertion of https: URLs, but access to a specific
URL (https://kwsoft.de) is allowed in the whitelist, the following applies: The prohibition
"takes precedence," and access to the specific URL (https://kwsoft.de) is prohibited,
even though it is on the whitelist.
• Access to resources from the Serie M /resource pool is always permitted. Any corresponding
blacklist entry (mtx:) is ignored.
7.9.2 Add resources access policies
1. In the mtext.conf.xml file, go to the Configuration section.
2. In the context menu, select Add Resources access policies.
3. In the context menu for Resources access policies, select Add Blacklist or Add Whitelist.
4. In the context menu for Blacklist or Whitelist, select Add Access Rule.
5. Select the Access rule and enter the URL for which you want to grant or deny access in the
URL prefix field.
M/Workbench for M/TEXT 6.26 253

The M/TEXT Configuration File
7.9.3 Example of Resources access policies
In the following example, access to resources from the URL https://resources.my-company.de is
permitted. However, access to resources on the subpage https://resources.my-company.de/internal
is prohibited by the blacklist entry.
M/Workbench for M/TEXT 6.26 254

8. Supported Formats and Special
Output Formats
The Serie M/ supports various input and output formats. These are described below.
8.1 Supported Formats
The supported formats are divided into Input formats and Output formats.
8.1.1 Supported Input Formats
In the serie M/ there is the possibility to import, use and process external data at different places.
In the following you will find all possible input formats listed and divided into areas.
Format Versions / Comments
Data Formats
CSV
JSON
SVG
Graphic Formats
AFP
BMP .bmp, .wbmp
GIF
JPG .jpg, .jpeg, .jpeg2000
PNG
PNM
SVG
TIF .tif, .tiff
M/TEXT Editor: import of
external formats
AFP format *.afp
Microsoft Word Open XML Datei *.docx
M/TEXT Editor: import of
attachments in external
formats
AFP format *.afp
PDF format *.pdf
M/TEXT Editor: import of
graphics
Images *.jpg, *.jpeg, *.png, *.gif, *.bmp, *.tif, *.tiff
SVG (import allowed from the database)
M/OMS Input X (all formats that are supported by Compart DocBridge Mill)
M/Workbench for M/TEXT 6.26 255

Supported Formats and Special Output Formats
Format Versions / Comments
AFP
PDF
PCL
RTF
PostScript
SAP ALF+OTF
Raster formats .bmp, .gif, .ioca, .jpeg, .pcx., .pvg, .tga, .tif
Office formats (via PDF)
8.1.2 Supported Output Formats
Format Versions / Special Formats Comments
AFP
HTML
PCL
PDF 1.4, 1.5, 1.6, 1.7 and 2.0
PDF/VT Special format for mass mailings (via
paper tray control in coordination with
supports features of PDF 1.6 and PDF 2.0 Canon) (see Section 8.2.1.3, “PDF/VT
Document Structure in the Serie M/”)
by default is based on PDF/X-4, PDF/X-5
and PDF/X-6
PDF/UA and PDF/UA-2 Special format for accessible documents
(see Section 8.2.3, “Accessible PDF/UA
Documents”)
PDF/A A-1a, A-1b, A-2a, A-2b, A-2u, A-3a, A-4
PDF/A-3 PDF/A-3 is a variant of PDF/A that allows
embedded attachments within the PDF. It
must be used when creating a ZUGFeRD-
PDF.
For more information on ZUGFeRD,
see Section 8.2.2, “Electronic Invoices
(ZUGFeRD)”.
PDF/X X-3, X-4, X-6
PNG
Postscript
SVG
TIFF
8.2 Special Formats
In this chapter we offer a short introduction to the construction of special output formats and
their creation using the Serie M/. You will find detailed information on the formats themselves in
the appropriate documentation.
M/Workbench for M/TEXT 6.26 256

Supported Formats and Special Output Formats
8.2.1 VDP and Transaction Printing with PDF/VT
PDF/VT is an international standard that was published in August of 2010 as ISO 16612-2 It
defines the use of PDF as an exchange format optimized for both variable document printing
(VDP) and transactional printing. The standard PDF/VT is based on PDF/X-4 and PDF/X-5, and
supports features from PDF 1.6, including transparency, layers, and ICC based color management
using ICC output intents. PDF/VT also makes it possible to declare nested groups of graphic
objects in order to support efficient processing of recurring content (text, graphic or image). With
the introduction of the Document Part Metadata concept (DPM), the standard supports reliable
and dynamic page management for high volume transactional printing print files, for example
metadata based selection of database entries or postage optimization. PDF/VT combines the
basics of variable document printing and transactional printing.
Variable Document Printing (VDP) - also known as personalized printing or direct marketing
- generates individual pages. Individual pages, or the entire print run, are different from each
other. Variable content is extracted from databases and used to personalize each document.
VDP is mainly used for marketing, as personalized documents attract more attention from the
recipient than unpersonalized mass mailings.
Transactional Printing creates data records of transactions such as shopping and banking, or
others such as invoices, account statements or insurance terms and conditions. If promotional
or marketing messages are included with transaction documents, the combination is known as
transactional-promotional or transpromo.
ISO 16612-2 specifies three PDF/VT conformity levels. The first three are based on PDF 1.6. PDF/
VT-3 is based on PDF 2.0:
• PDF/VT-1 is designed for individual file exchanges and is based on PDF/X-4. All resources
required for rendering the PDF document are included in the 'self-contained' PDF/VT-1 file.
External output intents from PDF/X-4p are therefore not allowed.
• PDF/VT-2 is designed for multiple file exchanges and is based on one of the following
standards: PDF/X-4p, PDF/X-5g, or PDF/X-5pg. PDF/VT-2 documents can reference external
output intents, external page contents or both. A PDF/VT document including all its referenced
PDF files and output intents is called a PDF/VT-2 file set.
• PDF/VT-2s is designed for streamed deliveries, in which document creation and rendering can
take place simultaneously. A PDF/VT-2s stream is a MIME packet that contains one or more
PDF/VT-1 files or PDF/VT-3 file sets (or both) and all referenced files.
• PDF/VT-3 is designed for advanced, cross-workflow applications and builds conceptually
on PDF/VT-2. It enables the integration of additional metadata and processing information
to support complex production and automation processes. Both internal and external
resources can be integrated to ensure flexible and scalable processing in networked system
environments.
8.2.1.1 Document structure (DPart hierarchy)
PDF file contents are organized by pages. Individual page sections in a PDF file each describe the
contents of a PDF page.
M/Workbench for M/TEXT 6.26 257

Supported Formats and Special Output Formats
Figure 8.1. Classic PDF file without structural information
The Document Part Metadata (DPM) within PDF/VT files serves to further structure the contents:
Figure 8.2. DPart structure of a PDF/VT file
This type of document organization creates a tree-like structure containing all pages within the
PDF document. The elements of this tree are known as DPart nodes. Each DPart node contains
either other DPart nodes or one or more pages for a recipient.
The hierarchy of DParts determines the sequence and relationship of documents or parts of
documents within a PDF/VT file.
8.2.1.2 DPart Metadata
Each node in the Document Part Hierarchy, from the root node to the sheets in the structure
tree of a PDF/VT file, can contain Document Part Metadata (or DPart metadata, DPM). This can
be used to transport information via the relevant structure section. For example, the DPart
level containing recipient pages can transport information on the recipient. In particular, DPart
metadata can be used to transport properties required for printing in the actual print path, e.g.
the number of copies for a document part, or information on each recipient e.g. their customer
number. DPart metadata represent the TLE and NOP commands in the AFP environment, but
allow for more extensive options, such as standardization of values.
The PDF/VT standard specifies the technical opportunities for saving DPart metadata. It allows
for filing of any number of standardized key-value pairs. However, the standard does not
specify which concrete metadata keys are to be included, or how they are to be coded. Thus,
the metadata schema can be chosen freely and adjusted to match the use case in question.
For example, printing services can list as prerequisites the DPart structures and metadata they
require as input.
Even though the PDF/VT standard does not require a specific metadata schema, the metadata
schema recommended for use in PDF/VT is ISO 21812-1 Graphic technology — Print product
metadata for PDF files.
The standard mechanism in M/TEXT for creating DPart structures is based on the metadata
schema. In the context of the joint project of kühn & weyh Software GmbH and Océ Printing
M/Workbench for M/TEXT 6.26 258

Supported Formats and Special Output Formats
Systems GmbH & Co. KG an implementation based on the „CIP4 JDF Interoperability
Conformance Specification (ICS) Common Document Metadata for PDF 1.5“ specification has
been created. This implementation is compatible with the Océ PRISMA®production system
("Joint project of kühn & weyh Software GmbH and Oce Printing Systems GmbH & Co. KG.
Compatible with Océ PRISMA®production"). In 2019, the CIP4 JDF Interoperability Conformance
Specification (ICS) has become an ISO Standard 21812-1. The current M/TEXT PDF Renderer
mechanism for controlling a PDF printer is based on this standard.
Figure 8.3. DPart structure with assigned metadata
Example:
A common scenario is that a PDF/VT file contains sub documents for many different
recipients, and each document part contains the pages for each individual recipient.
However, the document part hierarchy can also create more complex structures. For
example, document pages for a recipient might be grouped according to their insurance
number, the insurance numbers grouped according to postal code for the recipients'
addresses and the postal codes grouped according to leading region.
Document Parts are machine readable objects that transport important information for post
processing systems.
The metadata that can be assigned to individual DPart nodes also have an inner hierarchical
structure:
/Type /DPart
/DPM <<
/CIP4_Root <<
/CIP4_Metadata <<
/CIP4_Conformance (Meta-L1)
/CIP4_Sender <<
/CIP4_Address <<
/CIP4_City (Freiburg)
/CIP4_Country (Germany)
/CIP4_StreetName (Linnéstraße)
>>
/CIP4_Person <<
/CIP4_FirstName (Hans)
/CIP4_LastName (Mustermann)
>>
>>
>>
>>
>>
M/Workbench for M/TEXT 6.26 259

Supported Formats and Special Output Formats
8.2.1.3 PDF/VT Document Structure in the Serie M/
When used in M/OMS, the M/TEXT PDF/VT renderer can create the DPart hierarchical structure
based on the job/group/document/page structure in M/OMS.
• The root DPart represents the entire M/OMS job and groups together all documents within a
stack processing batch.
• DParts on the next levels each represent a M/OMS document group. In this stage, nested
M/OMS document groups can be compiled as nested DPart structures.
• DParts on the next level each represent a M/TEXT document and group the contents of a
document.
• DParts on the lowest level (sheets) each represent a document page.
Figure 8.4. PDF/VT document structure in the Serie M/
8.2.1.4 Creating PDF/VT Documents using M/TEXT and M/OMS
PDF/VT documents are created in M/OMS, as PDF/VT is designed as a transactional format for
mass printing. There are several components involved in producing PDF/VT documents:
• A configured M/TEXT Destination with a PDF renderer configured for outputting PDF/VT
documents.
• A 'construction manual' that describes the DPart metadata to be created. This is done by
configuring a DPart Builder within the PDF/VT renderer, which is called when the document is
to be rendered and transfers the metadata to be saved for the relevant and current structural
section.
• A M/OMS stack that addresses the PDF/VT renderer with help from the renderer extension and
supplies it with structural data.
PDF/VT renderers and M/OMS stacks are configured via mtext.conf.xml and/or moms.conf.xml. The
algorithm integrated into M/TEXT to create DParts is announced via the configuration of the PDF/
VT renderer template used to create metadata for the structure level in question.
8.2.1.4.1 PDF/VT renderer configuration
The PDF/VT renderer must be set to output PDF/VT documents. This is done by checking the PDF/
VT checkbox. This will automatically implement the necessary PDF versions and format settings.
M/Workbench for M/TEXT 6.26 260

Supported Formats and Special Output Formats
8.2.1.4.1.1 Configuring DPart metadata templates
You can enter metadata templates for individual DPart hierarchy levels in the PDF/VT section of
the PDF renderer configuration.
For more information on configuration, see Section 7.4.6, “PDF renderer options”.
M/TEXT requires template files in XML format that describe the metadata structure that is to be
created by the relevant DPart node.
<DPM>
<CIP4_Root>
<CIP4_Metadata>
<CIP4_Conformance value="Meta-L1" />
<CIP4_Sender>
<CIP4_Address>
<CIP4_City value="Freiburg" />
<CIP4_Country value="Germany" />
<CIP4_StreetName value="Linnéstraße" />
</CIP4_Address>
<CIP4_Person>
<CIP4_FirstName value="Hans" />
<CIP4_LastName value="Mustermann" />
</CIP4_Person>
</CIP4_Sender>
</CIP4_Metadata>
</CIP4_Root>
</DPM>
The template file's root XML element must be DPM. The metadata structure is copied exactly
from the template XML structure.
DPart structure:
/Type /DPart
/DPM <<
/CIP4_Root <<
/CIP4_Metadata <<
/CIP4_Conformance (Meta-L1)
/CIP4_Sender <<
/CIP4_Address <<
/CIP4_City (Freiburg)
/CIP4_Country (Germany)
/CIP4_StreetName (Linnéstraße)
>>
/CIP4_Person <<
/CIP4_FirstName (Hans)
/CIP4_LastName (Mustermann)
>>
>>
>>
>>
>>
This example uses structural elements from CIP4 (see Section 8.2.1.2, “DPart Metadata”).
CIP4_Root, CIP4_Metadata, CIP4_Sender, CIP4_Address and CIP4_Person are internal nodes, and the
other nodes are key value pairs subordinate to their respective parent node.
At least a template for the Job level has to be defined with the following content:
<DPM>
<CIP4_Root>
<CIP4_Intent>
<CIP4_LayoutIntent>
<CIP4_Sides value="TwoSidedHeadToHead" type="CIP4_Sides" />
</CIP4_LayoutIntent>
M/Workbench for M/TEXT 6.26 261

Supported Formats and Special Output Formats
<CIP4_MediaIntent>
<CIP4_MediaQuality value="Plain" type="CIP4_MediaQuality" />
</CIP4_MediaIntent>
</CIP4_Intent>
</CIP4_Root>
</DPM>
8.2.1.4.1.2 Page control via metadata
A support on page level has been implemented in the PDF/VT renderer. With this metadata and
a printer that supports it it is possible to e.g. select paper sources or enforce a switch to a front
page.
Any of the CIP4 page level metadata tags or data types in the job, group or document level
metadata configuration can be used to trigger the page level metadata creation. Currently, the
following metadata are recognized:
Keyword Values Description
CIP4_Sides OneSided, OneSidedBack, Duplex mode, used also to enforce
TwoSidedHeadToHead, front or backpage
TwoSidedHeadToFoot
CIP4_MediaQuality Any string Media quality corresponds to the
paper source in M/TEXT. It is a
symbolic name of the paper type to
print on
CIP4_MediaDetail
Any string e.g. CIP4_MediaColor
- String
Any number e.g. CIP4_Weight
- Number
The keyword can be specified in the type attribute of any node in the metadata configuration
XML. CIP4_Sides and CIP4_MediaQuality are also automatically assumed for nodes having
exactly this name.
The metadata values configured in this way on job, group or document level are considered to
be defaults for the given level. The renderer makes sure that separate metadata with the same
structure are produced for pages that need a different value. The value required for each page
is computed from the duplex mode and page side parameters in the case of CIP4_Sides and from
paper source in the case of all the media quality attributes.
A separate resource defines a mapping from the M/TEXT paper source to the requested media
quality attributes. The name of the paper source mapping resource is configured in the PDF
renderer as renderer:pdf-vt-paper-sources. The format of the configuration file is XML
with node paper-sources. For each paper source, there is a node paper-source with attribute
name denoting the M/TEXT paper source name to which the given configuration matches. An
optional attribute {{default="true"} marks the default mapping which should be used if the
M/TEXT document does not specify a paper source.
Inside each paper-source node, there are entry nodes with name and value attributes. These
specify that a concrete value should be used for the given node name if found in the job, group
or document level metadata configuration.
M/Workbench for M/TEXT 6.26 262

Supported Formats and Special Output Formats
The job level metadata contains the following node:
...
<CIP4_MediaQuality value="Plain" type="CIP4_MediaQuality" />
...
In the paper source mapping, there is:
<paper-sources>
<paper-source name="Plain" default="true">
<entry name="CIP4_MediaQuality" value="Plain" />
</paper-source>
<paper-source name="Plain Heavy">
<entry name="CIP4_MediaQuality" value="Canon Heavy Gloss" />
</paper-source>
</paper-sources/>
The renderer will make sure, that the metadata CIP4_MediaQuality="Canon Heavy Gloss"
will be produced for each page having the M/TEXT paper source "Plain Heavy".
Example: Paper source mapping
<?xml version="1.0" encoding="UTF-8"?>
<paper-sources>
<paper-source name="Plain" default="true">
<entry name="CIP4_MediaQuality" value="Plain" />
<entry name="CIP4_Grade" value="4" />
<entry name="CIP4_ISOPaperSubstrate" value="PS2"/>
<entry name="CIP4_Weight" value="80"/>
<entry name="CIP4_MediaColor" value="White"/>
<entry name="CIP4_MediaColorDetails" value="Plain White"/>
<entry name="CIP4_FrontCoatings" value="None"/>
<entry name="CIP4_BackCoatings" value="None"/>
<entry name="CIP4_MediaTypeDetails" value="Stationery"/>
</paper-source>
<paper-source name="Plain Heavy">
<entry name="CIP4_MediaQuality" value="PlainHeavy" />
<entry name="CIP4_Grade" value="4" />
<entry name="CIP4_ISOPaperSubstrate" value="PS2"/>
<entry name="CIP4_Weight" value="120"/>
<entry name="CIP4_MediaColor" value="White"/>
<entry name="CIP4_MediaColorDetails" value="Plain White"/>
<entry name="CIP4_FrontCoatings" value="None"/>
<entry name="CIP4_BackCoatings" value="None"/>
<entry name="CIP4_MediaTypeDetails" value="Stationery"/>
</paper-source>
<paper-source name="Logo Paper">
<entry name="CIP4_MediaQuality" value="LogoPaper" />
<entry name="CIP4_Grade" value="3" />
<entry name="CIP4_ISOPaperSubstrate" value="PS1"/>
<entry name="CIP4_Weight" value="80"/>
<entry name="CIP4_MediaColor" value="white"/>
<entry name="CIP4_MediaColorDetails" value="White Glossy Paper"/>
<entry name="CIP4_FrontCoatings" value="Glossy"/>
<entry name="CIP4_BackCoatings" value="Glossy"/>
<entry name="CIP4_MediaTypeDetails" value="Letterhead"/>
</paper-source>
</paper-sources>
8.2.1.4.1.3 Replacing values in metadata values
Metadata values can contain variables that are replaced by current values from M/OMS during
the rendering process. The syntax is as follows:
• Variable names start with the character $
M/Workbench for M/TEXT 6.26 263

Supported Formats and Special Output Formats
• Variable names may contain the letters (a-z, A-Z), numbers (0-9), and the characters ., _ and -.
German umlauts are not permitted.
• Any other character ends the variable name and will be transferred to the metadata value.
• A backslash (\) ends the variable name, the following character will be transferred to the
metadata value.
If the variable value is $a.b Hans:
Expression Value created
$a.b Hans
$a.b. Empty value ($a.b. variable is not defined)
$a.b\. Hans.
Hello, \$$a.b! Hello, $Hans!
The value substitutions of the variables are declared in M/OMS in the configuration of
the renderer extension (see manual 'Configuring and Administrating of M/OMS').
8.2.1.4.1.4 Predefined variables
The renderer itself has variable values that can be used in metadata expressions. The predefined
variables are:
Variable Meaning
$renderer.summary.pagecount Number of pages in the current group e.g. total
number of pages if the variable is used on the job
level or number of pages in the group if the variable
is used on the group level.
$renderer.summary.uniform.pagesize Boolean value that determines whether or not
all pages in the current group are the same size.
Pages that are the same size but have a portrait or
landscape layout are measured as being the same
size.
$renderer.summary.uniform.orientation Boolean value that determines whether or not all
pages in the current group have the same layout
(portrait or landscape).
$renderer.summary.timestamp Current time in ISO 8601:2004 (the format is
yyyyMMdd'T'HHmmssZ).
$renderer.summary.version M/TEXT version information, e.g. M/TEXT v. 6.12.0.x
$renderer.summary.groupcount Number of subgroups in the current group
8.2.1.4.2 Configuring the renderer extension in M/OMS stacks
Variables used in the DPart builder templates are declared and filled with values in the M/OMS
stack configuration.
M/Workbench for M/TEXT 6.26 264

Supported Formats and Special Output Formats
You will find more information on configuring renderer extensions in the M/OMS
manual "Configuring and Administrating of M/OMS".
8.2.2 Electronic Invoices (ZUGFeRD)
In 2010, the Forum elektronische Rechnung Deutschland (FeRD), or forum for electronic
invoices in Germany was founded. The goal was to create a format for quick, simple, and easy
electronic exchange of invoices from company to company and between companies and public
administration.
The resulting format, ZUGFeRD (central user guide for electronic invoices in Germany, Release
Version 1.0: 25 June 2014) represents universal and efficient electronic processes. Invoice
information is displayed in a standard PDF format which can be used to display and transport
the invoice, and which is machine readable. Costs for creating invoices, including material and
postage costs, are avoided completely or significantly reduced.
Version 2.0 was released in 2019, incorporating the requirements of EU Directive 2014/55/EU
and the EN 16931 standard for electronic invoicing. In 2020, version 2.1 was released, which
combined ZUGFeRD with the French format Factur X.
ZUGFeRD dictates that the invoice XML file is added to the PDF document as an attachment. The
PDF document must conform with the PDF/A 3 standard. There is exactly one PDF per invoice.
8.2.2.1 Creating ZUGFeRD invoices using the Serie M/
ZUGFeRD invoices are PDF/A3 documents which, in addition to the visual representation of the
invoice, also contain the underlying invoice data in the form of an XML document that conforms
with ZUGFeRD (zugferd-invoice.xml).
M/Workbench for M/TEXT 6.26 265

Supported Formats and Special Output Formats
Because properly creating this XML document requires detailed knowledge on the structure and
semantic meaning of the invoice data, the task of creating this document falls to the invoice-
creation specialist system.
ZUGFeRD invoices are created within the Serie M/ by adding the Invoice data-XML as
attachment to the M/TEXT document. The XML document is transported in the M/TEXT
document through the system and delivered with it to the PDF/A3 rendering process. If the
option ZUGFeRD-Conformity is turned on in the PDF renderer configuration, the renderer will
create a PDF/A3 document in which the XML invoice data is embedded into the document in
accordance with ZUGFeRD specifications. Depending on the format of the attachment, either a
ZUGFeRD document of version 1.0, version 2.0 or version 2.1 is created.
The attachment can be added
• via the API function "TextDocument.addEmbeddedObject" in the Java API,
• via the function "addEmbeddedObjects" in the integration adapter webservice,
• via the function "IdocumentContext.setEmbeddedObject" from Java classes called from .PGM
JAVA models,
• via the function "addDocumentAttachment" from virtual data model nodes.
The attachment must have the name "ZUGFeRD-invoice.xml" (version 1.0), „zugferd-
invoice.xml“ (Version 2.0) or „factur-x.xml“ (Version 2.1) and must be added to the
"targetFormatAttachments" attachment folder.
You can find comprehensive information on ZUGFeRD at http://www.ferd-net.de/.
8.2.3 Accessible PDF/UA Documents
PDF/UA documents are an extension of the PDF standard. They fulfill criteria that enable visually
impaired people to (better) grasp the content of the documents. Among other aspects, the
tagging of structural elements in the PDF plays a crucial role here. This is a prerequisite for PDF/
UA documents to be read aloud by a screen reader.
8.2.3.1 Design guidelines for accessible documents
The criteria for barrier-free access to digital documents and web applications via user interfaces
are defined in the German BITV (Barrier-free Information Technology Guidelines) and, at the
global level, in the WCAG (Web Content Accessibility Guidelines) supported by the World Wide
Web Consortium (W3C). These include requirements such as:
• Well-structured texts that promote an overview with bulleted and numbered lists, etc.
• Formal text markup such as headings, paragraphs, footnotes, columns, tables, etc.
• Easier navigation through the table of contents with direct navigation to topics
• Description of the document contents
• Use of easily legible fonts and (scalable) font sizes
M/Workbench for M/TEXT 6.26 266

Supported Formats and Special Output Formats
• Description of audiovisual elements, images and graphics using alternative texts
• Colors are not used to convey meaning; the content should also be understandable in black
and white.
• Labeling or translation of foreign-language words
• Labeling non-semantic elements as artifacts – these are not read out by a screen reader
The Matterhorn protocol offers 31 test points with 136 error conditions for PDF/UA documents
to ensure concrete implementation. These include formal aspects that can be easily mapped
by software, such as the marking up of text structures such as headings, columns, and the
labeling of abbreviations, etc. For content-related, semantic aspects such as alternative texts or
summaries, human intelligence is still needed today.
Tools such as the PDF Accessibility Checker (PAC) from the “Access for All” foundation can check
the created document for technical conformity with the PDF/UA standard and create a detailed
test report on this basis.
8.2.3.2 Accessible documents with the Serie M/
The Serie M/ can be used to create accessible documents. To fulfill the requirements of the
document structure, adjustments must be made in the following places:
• Selecting the renderer in the mtext.conf.xml file.
Use the PDF renderer with the PDF/UA compliance option.
For output via M/OMS (Destination OMS, which uses the MFD renderer), the Include Document
Structure Information option must be set in the MFD renderer.
• Layout definition: Optionally, M/TEXT TONIC regions can be marked up as artifacts when the
layout is created. This designation is inherited by all content in these regions. It cannot be
overwritten by assigning other roles to the content.
• Style definition: Document elements are tagged with structural information using styles. In
M/TEXT TONIC, default values are set up for this. These should be customized in a central
location so that accessibility is automatically taken into account when creating templates with
prepared styles (see Section 8.2.3.3, “Style definition for PDF/UA tagging with M/TEXT TONIC” or
Section 8.2.3.6, “PDF/UA tagging with M/TEXT Classic”).
• Template: Specification of alternative texts for graphics and abbreviations (see Section 8.2.3.4,
“Alternative text for span elements and graphics defined with M/TEXT TONIC”)
8.2.3.3 Style definition for PDF/UA tagging with M/TEXT TONIC
The structure information required for PDF/UA is stored in M/TEXT TONIC in the style property
Role in output structure (role). Each element of a TONIC document is automatically assigned
a default value if no value is set for role. This default value often reflects the correct value.
However, there is a fundamental need for adjustment, as the following examples show:
• A paragraph is identified as P in M/TEXT TONIC, which corresponds to a standard paragraph.
However, it should also be possible to recognize which paragraphs are headings in the
M/Workbench for M/TEXT 6.26 267

Supported Formats and Special Output Formats
structure of a document. These should therefore be assigned the corresponding values for the
role.
• Graphics are labeled as such by default. However, there are cases in which graphics should be
labeled as artifacts, e.g. when it comes to a logo.
• Recurring headers and footers can often be marked as artifacts.
The style attribute Role in output structure (role) should already be attached to all styles in the
Default.styleCollection when defining global styles. This makes it easier to create templates.
8.2.3.4 Alternative text for span elements and graphics defined
with M/TEXT TONIC
Span elements can be given an alternative text in the document template. Instead of the original
text, the screen reader reads the alternative text. This is particularly helpful for abbreviations. For
example, a screen reader would read “for example” instead of “e.g.”.
A span element selected in the structure tree can be assigned an alternative text in the Properties
view on the Advanced tab.
In the code, the original and alternative text are each enclosed in an element. The value of the Alt
element is JavaScript, which outputs a string:
<Span>
<Alt><![CDATA['for example']]></Alt>
<Text>e.g.</Text>
</Span>
Multilingualism does not have to be taken into account, since the span element is part of a
paragraph that can already be multilingual.
M/Workbench for M/TEXT 6.26 268

Supported Formats and Special Output Formats
The following script can be used to create alternative texts for the screen reader, e.g. for logos:
<Alt><![CDATA[switch ($Metadata.BranchOfBusiness.toString()) {
case 'AOK':
if ($Metadata.DocumentLanguage.toString()=='GER') {
"Logo der AOK";
} else {
if ($Metadata.DocumentLanguage.toString()=='CEZ') {
"Logo AOK";
}
else {
"Logo of AOK";
}
};
break;
case 'KwBank':
if ($Metadata.DocumentLanguage.toString()=='GER') {
"Logo der Bank k&w Financy";
} else {
if ($Metadata.DocumentLanguage.toString()=='CEZ') {
"Logo banky k&w Financy";
}
else {
"Logo of the bank k&w Financy";
}
};
break;
case 'KwInsurance':
if ($Metadata.DocumentLanguage.toString()=='GER') {
"Logo der k&w Versicherung";
} else {
if ($Metadata.DocumentLanguage.toString()=='CEZ') {
"Logo společnosti k&w Insurance";
}
else {
"Logo of k&w Insurance";
}
};
break;
case 'KwLandscaping':
if ($Metadata.DocumentLanguage.toString()=='GER') {
"Logo der k&w Garten- und Landschaftsbau";
} else {
if ($Metadata.DocumentLanguage.toString()=='CEZ') {
"Logo společnosti k&w landscaping";
}
else {
"Logo of k&w Landscaping";
}
};
break;
default:
"Logo k&w";
break;
};]]></Alt>
8.2.3.5 Document design with M/TEXT
For PDF/UA support of M/TEXT documents, there are some specifics in the structure of the
documents and the configuration to be considered. These are listed below.
• To ensure that text fields or graphics appear in the structure in the desired (reading) order,
they must also follow on from one another in this order in the document source code.
In M/TEXT TONIC, the order of the regions is also based on their order in the layout.
M/Workbench for M/TEXT 6.26 269

Supported Formats and Special Output Formats
• Forms must be created with interactive form fields. Input fields, combo boxes, radio buttons,
buttons, checkboxes and signature fields are available for this purpose. The Description
property must be set for all form fields used so that it can be read out in the PDF/UA
document when the focus is placed on such a field.
• In PDF/UA output, PostScript Type 1 fonts must not be used.
• Tables with headers are supported in PDF 1.5 onwards.
• Users who add their own XMP metadata must include the version specification and document
title.
<rdf:Description xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/" rdf:about="">
<pdfuaid:part>1</pdfuaid:part>
</rdf:Description>
<rdf:Description xmlns:dc="http://purl.org/dc/elements/1.1/" rdf:about="">
<dc:title>
<rdf:Alt>
<rdf:li xml:lang="x-default">A document title</rdf:li>
</rdf:Alt>
</dc:title>
</rdf:Description>
• M/TEXT TONIC tables without a header or footer are treated as layout tables in accessible
formats. This means that they do not have any structural information that can be interpreted
by a screen reader, but the content is read out based on the order in the source code.
8.2.3.6 PDF/UA tagging with M/TEXT Classic
To create PDF/UA documents with M/TEXT, additional structural information must be included in
the M/TEXT document in addition to the document content. For this purpose, elements such as
paragraphs, tables, etc. in M/TEXT resources have an attribute that assigns them a specific role in
the document structure. The role of a text element assigns it a specific function in the document.
For example, a section can be treated as plain text, as a paragraph that represents an
entry in a table of contents, or as a heading.
To create PDF/UA, the role attribute or style property must be set for all elements to
be transferred to the structure tree when designing text resources in M/TEXT during
document design. In detail, in M/TEXT Classic these are the elements that are defined via the
commands .SECTION, .PAR, .IMAGE, .TABLE, .ROW and .CELL.
This additional structure information is automatically converted by the PDF/UA renderer into
role attributes in the output PDF if the PDF/UA option is selected.
The renderers for non-interactive formats replace interactive fields with simple
graphical representations, e.g. a combo box is replaced by a frame (without underlying
functions).
For more information, see the “Commands” chapter in the reference M/TEXT Classic
Commands' and under Section 7.4, “Defining a Renderer”.
Depending on the respective M/TEXT element (.SECTION, .PAR, ...), the role attribute can be
assigned different values that correspond to a selection of the standard PDF structure types.
The possible values are displayed in the Properties view in a selection box and offered via code
completion.
Of central importance here is the transport of document information, including structure
information, via the M/TEXT intermediate format (MFD format). The transfer of structure
M/Workbench for M/TEXT 6.26 270

Supported Formats and Special Output Formats
information from the formatter to the MFD file can be configured in the MFD renderer. This
ensures that the relevant information is ultimately available in the final output format (e.g. in
M/OMS) during rendering. The following applies: If the renderer of the output format (e.g. PDF,
HTML) requires structure information, this must also be contained in the MFD file. For renderers
that do not (cannot) process structure information, it is irrelevant whether structure information
is contained in the MFD input data stream.
The inclusion of structure information in the MFD output stream can be configured for
both the MFD and PDF renderers. The generation of structure information requires
additional processing steps and produces larger MFD data streams and should
therefore be disabled if structure information is not required by any of the output
formats.
You will find more information under Section 7.4.4, “M/TEXT intermediate format
renderer options (MFD)” and under Section 7.4.6, “PDF renderer options”.
8.2.4 Generating HTML with M/TEXT
The Serie M/ offers three different renderers to generate HTML from M/TEXT documents; the
TONIC HTML Renderer for M/TEXT TONIC documents, the Paged HTML Renderer and the
HTML Renderer for M/TEXT Classic documents.
Detailed information about the HTML renderers can be found in Section 7.4.11,
“TONIC HTML renderer options”, Section 7.4.3, “Paged HTML renderer options” and
Section 7.4.2, “HTML renderer” and in the following sections.
8.2.4.1 Paged HTML Renderer
This renderer generates HTML pages that can be immediately displayed with a fixed layout/page
structure. The content of the generated HTML is formatted in the same way as it would appear
on the printed page. So, for example, individual pages are produced with a fixed breadth and
height, and with blank sections between the pages. All the diagrams have a fixed position on a
page. Every single line is contained in the HTML as an absolutely positioned div block with fixed
word distances.
The HTML produced by the paged HTML renderer cannot adjust to the window size of a browser
and, thus, does not correspond to the original HTML idea.
When displaying a document that has been rendered in this way, it is possible that
the HTML page will be represented incorrectly. For example, it is possible that a text
that has been formatted in full justification will appear with a "wobbly" right margin.
The causes for this are different font metrics at the time of formatting and at the time
of display: when the HTML pages are generated in the system, the document is first
formatted in order to calculate the size of the text, insert breaks and make corrections
to the metrics. The font metrics are drawn from the destination(s) which lie(s) in a
direction opposite to that of the formatting.
However, since a browser might use other fonts to display the HTML page, the
displayed page may be shown slightly incorrectly. For example, the word spacing may
not be uniform or a text, which was actually formatted in full justification, may appear
with wobbly margins.
To avoid this, the Serie M/ renderers embed fonts, by default, in the output file - if this
is not hindered by the configuration. (You will find more information under Section 7.3,
M/Workbench for M/TEXT 6.26 271

Supported Formats and Special Output Formats
“Setting up Fonts”, which explains how to set fonts so that they are referenced (and not
embedded), and under destinations in the Section 7.2.3, “The Destination Defaults”.)
Please also note the USE FONT METRIC CORRECTION, IF AVAILABLE setting under
Section 7.2.3.1, “The Standard Values in Detail” and the SPECIFY ALTERNATIVE FONT
setting in the renderer definition.
8.2.4.2 HTML Renderer
This renderer generates an HTML output in which the content structure of the document (titles,
paragraphs, tables, ...) is retained. No style or layout information is embedded in the generated
HTML pages. Instead, idand class attributes are generated for the output HTML elements to
which the CSS style information can refer to via CSS selectors. In this way, it is possible to make
generated HTML pages available (e.g. in a Content Management System (CMS) and adjust the
display of the HTML content.
Special attention has to be paid to graphics with this kind of generated HTML. Here, the
graphics causing problems are the ones that are positioned absolutely on a page, and
the ones that are to be shown as background to text. Such graphics are taken on in the
HTML output by the HTML renderer but correct representation has to be ensured using
CSS styles. Graphics, such as a page logo or a watermark, can either be completely
hidden or positioned appropriately on the HTML page using CSS means.
PLEASE NOTE incompatibility to earlier versions!
Watermarks are output in HTML. If watermarks are not to be shown, they must be
hidden using an appropriate CSS configuration.
In order for CSS to influence the appearance of the generated page, the stylesheet has to be able
to refer to the elements to be modified. The id and class attributes are usually used for this in
the HTML. M/TEXT CS provides these attributes in the following way:
• Some elements in text resources (e.g. .SECTION or .PAR) can be assigned an ID via the Id
attribute which will then be taken on in the generated HTML elements by the HTML renderer.
• The names of the employed paragraph styles in the M/TEXT CS text resources will be taken on
in the class attribute of the generated HTML elements.
• M/TEXT objects that have been assigned the artifact role (role=Artifact), will be ignored by the
HTML renderer and not included in the HTML output.
In addition, tabulators in paragraphs can be inserted, for example to position the date within a
letter. This is done by separating the paragraph into chunks, each of which is added to a <span>
tag in HTML. Tabulators are also implemented in special <span> tags. The instruction p span:nth-
child in the stylesheet can be used to call and position individual chunks.
M/Workbench for M/TEXT 6.26 272

Supported Formats and Special Output Formats
M/TEXT Code:
.PAR tabs=(L 7cm, L 10cm)
This is the paragraph text before the tabulators.;tabulator1;tabulator2;
This is the paragraph text after the tabulators.
Conversion to HTML:
<p>
<span>This is the paragraph text before the tabulators. </span>
<span>tabulator1</span>
<span>tabulator2</span>
<span>This is the paragraph text after the tabulators.</span>
</p>
You will find more information about the mentioned commands in the reference "M/
TEXT Classic Commands".
8.2.4.2.1 Watermarks in the HTML renderers
Watermarks can be generated in a variety of ways in the HTML output.
1. .SECTION watermark = xxx
2. .WATERMARK
3. M/OMS or
4. from the renderer extension
In each case, a <div> is created in HTML that contains an <img> with the watermark. The
watermark is only created once at the beginning of each section. The surrounding div-tag has
the ID watermark, so that it is easy to react to in CSS.
In a document with two sections, this could look as follows:
<html>
<head>
...
</head>
<body>
<div id="my section"> <-------- Section start
<div id= "watermark"> <-------- Watermark start
<img src= "data:image/png;base64.." width="512" alt="" height="413"/>
</div> <-------- Watermark end
... <-------- Section content
</div>
<div id= "nextSection">
<div id= "watermark">
<img src= "data:image/png;base64.." width="512" alt="" height="413"/>
</div>
....
</div>
</body>
</html>
If a watermark has been defined both via .SECTION and the renderer configuration, the
watermark defined using .SECTION is the one that is used.
M/Workbench for M/TEXT 6.26 273