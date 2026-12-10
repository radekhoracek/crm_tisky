Serie M/ 6.26
Text administration
M/TEXT Classic
This manual was released at 27.04.2026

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
2. The workspace ...................................................................................................................... 2
3. Resources in M/TEXT Classic .................................................................................................. 3
3.1. The Serie M/ resource store ........................................................................................ 3
3.2. Documents and document formats ............................................................................ 3
3.2.1. Creating a document ....................................................................................... 4
3.2.2. Fill document with models ............................................................................... 4
3.2.3. Insert text ........................................................................................................ 6
3.2.4. Import document ............................................................................................. 6
3.2.5. Document properties ....................................................................................... 6
3.2.6. Document editor functions .............................................................................. 7
4. Template and model technique at a glance ........................................................................... 9
4.1. Data bindings, templates and models ......................................................................... 9
4.2. The internal processing model .................................................................................. 10
4.3. Preliminary remarks on the model technique ........................................................... 11
4.3.1. Variables in models ........................................................................................ 11
4.3.2. General data models ...................................................................................... 12
4.3.3. Variable names in the text ............................................................................. 13
4.3.4. What happens with Explain/Rebuild/Resolve? ................................................. 14
5. Models in M/TEXT................................................................................................................ 16
5.1. The model definition ................................................................................................. 16
5.1.1. Creating a model ........................................................................................... 16
5.1.2. Plain text models (model type PLAIN) ............................................................. 18
5.1.3. Inline plain text models .................................................................................. 21
5.1.4. Hyperlinks and internal links .......................................................................... 22
5.1.5. Support of inline images ................................................................................ 22
5.1.6. Inline barcode support. .................................................................................. 23
5.2. Define model dialog .................................................................................................. 24
5.2.1. Tips for creating the model dialog .................................................................. 24
5.2.2. Model properties ............................................................................................ 24
5.2.3. Insert components ......................................................................................... 29
5.2.4. Inserting model dialog elements into model .................................................. 33
5.2.5. The properties of the dialog boxes ................................................................. 34
5.2.6. Localization of the model dialogs ................................................................... 43
5.3. Generate model code ............................................................................................... 46
5.3.1. Inserting any resources into the model .......................................................... 46
5.3.2. Inserting a model into a module .................................................................... 47
5.3.3. Adding code statements via properties .......................................................... 48
5.3.4. The syntax tree to the code ........................................................................... 48
5.3.5. Code completion during input ....................................................................... 48
5.3.6. General functions in the model code editor ................................................... 52
5.3.7. Further support for code input ...................................................................... 55
5.3.8. General settings for the source code editor ................................................... 56
5.4. Model overview......................................................................................................... 60
5.4.1. Explanation of the model overview ................................................................ 61
5.4.2. Special views related to the model definition ................................................. 64
5.5. Test document and live update function ................................................................... 64
5.5.1. Prepare live update ........................................................................................ 64
5.5.2. Perform live update ....................................................................................... 66
5.6. Static models ............................................................................................................ 66
5.7. System models ......................................................................................................... 70
5.7.1. #DOCUMENT_DEFAULTS and #SGNEND ......................................................... 70
5.7.2. #done - Done models .................................................................................... 71
5.8. The model search tree .............................................................................................. 75
5.8.1. Define model search tree ............................................................................... 75
M/TEXT Classic 6.26 iii

Table of Contents
5.8.2. The model search tree editor......................................................................... 76
5.8.3. Definition of the folders ................................................................................. 76
5.8.4. Assignment of models to folders ................................................................... 77
6. Integrating data (data models, data mapping) ..................................................................... 79
6.1. Overview................................................................................................................... 79
6.2. The individual components ....................................................................................... 79
6.2.1. The data ......................................................................................................... 80
6.2.2. The data model .............................................................................................. 80
6.2.3. Mapping ......................................................................................................... 80
6.2.4. Integration into text models ........................................................................... 81
6.2.5. Integration in document templates ................................................................ 81
6.2.6. Data Binding .................................................................................................. 81
6.3. Data mapping: development and runtime ................................................................ 82
6.4. Data sources ............................................................................................................. 82
6.4.1. Defining external data sources ....................................................................... 83
6.5. Definition of data models ......................................................................................... 83
6.5.1. Create a data model ...................................................................................... 84
6.5.2. Designing a data model ................................................................................. 85
6.5.3. Arrangements for the folders of the data model ............................................ 89
6.5.4. Define nodes of the data model .................................................................... 90
6.5.5. Calculated data model nodes ....................................................................... 104
6.5.6. The view of the data models ........................................................................ 108
6.6. Definition of mappings ........................................................................................... 109
6.6.1. Simple and complex mapping ...................................................................... 110
6.6.2. Define partial mappings ............................................................................... 110
6.6.3. Creating a mapping ...................................................................................... 111
6.6.4. Designing data mapping .............................................................................. 113
6.6.5. Mappings between data source, submapping and data model ..................... 114
6.6.6. Further tabs for the definition of a data mapping ......................................... 115
6.6.7. Mapping variables in data model nodes ....................................................... 117
6.7. The data binding ..................................................................................................... 118
6.7.1. Creating a data binding ................................................................................ 119
6.7.2. The Data Binding Editor ............................................................................... 121
6.8. Overview of files of a finished data mapping .......................................................... 122
6.9. Data splitting ........................................................................................................... 123
6.9.1. Define rules for data splitting ....................................................................... 123
7. document templates .......................................................................................................... 126
7.1. Preliminary remarks ................................................................................................ 126
7.1.1. Dynamic modification of the document template ......................................... 126
7.1.2. Notes on documents in the M/TEXT user interface ....................................... 127
7.2. Creating a document template ............................................................................... 128
7.2.1. Copy existing data binding ........................................................................... 129
7.2.2. Add data models .......................................................................................... 129
7.2.3. Edit / delete document template data model ............................................... 132
7.2.4. The document template editor ..................................................................... 132
7.2.5. Designing the document template ............................................................... 133
7.2.6. Document template metadata ..................................................................... 137
7.2.7. Overview of the document template ............................................................ 138
7.2.8. Designing a document template for a serial letter........................................ 142
7.3. Insertion points ....................................................................................................... 143
7.3.1. Creating an insertion point rule file .............................................................. 143
7.3.2. Define insertion point rules .......................................................................... 144
7.4. The template search tree ........................................................................................ 146
7.4.1. Create template search tree ......................................................................... 146
7.4.2. The folder tree ............................................................................................. 147
7.4.3. The folder content ....................................................................................... 148
8. Mapping of document languages and clients ..................................................................... 153
8.1. Document languages via project fragments ............................................................ 153
M/TEXT Classic 6.26 iv

Table of Contents
8.2. Document languages and clients via project fragments ........................................... 154
9. Integrating external data sources ...................................................................................... 156
9.1. The M/USER data provider ...................................................................................... 156
9.1.1. Data provider for user data .......................................................................... 156
9.1.2. Available M/USER data ................................................................................. 157
9.1.3. Example model for inserting user data ........................................................ 157
9.1.4. Example model to retrieve user's role memberships .................................... 158
9.1.5. Data provider for role data .......................................................................... 159
9.1.6. Data providers in .FOREACH loops ................................................................ 159
10. Variables in M/Workbench ............................................................................................... 160
10.1. Variable in M/TEXT Classic ..................................................................................... 160
10.1.1. The variable editor ..................................................................................... 160
10.1.2. Variable definition ...................................................................................... 160
10.1.3. System variables ........................................................................................ 165
10.1.4. Variables in the context of M/Workbench ................................................... 167
11. Metadata......................................................................................................................... 169
11.1. General information about metadata .................................................................... 169
11.1.1. Creating project metadata .......................................................................... 170
11.1.2. Metadata structure ..................................................................................... 170
11.2. The default metadata ............................................................................................ 171
11.2.1. DocumentLanguage ................................................................................... 171
11.2.2. State ........................................................................................................... 172
11.2.3. Assignee ..................................................................................................... 173
11.2.4. GroupAssignee........................................................................................... 173
11.2.5. TemplateRoles ............................................................................................ 173
11.2.6. Deprecation ................................................................................................ 173
11.2.7. ModelRoles ................................................................................................. 174
11.2.8. Versioning.................................................................................................. 174
11.2.9. DefaultDocumentName .............................................................................. 175
11.2.10. DefaultDocumentDescription.................................................................... 175
11.2.11. InitialDataBinding ..................................................................................... 175
11.2.12. ValidationState.......................................................................................... 175
11.2.13. BlacklistViolation....................................................................................... 175
11.3. Custom metadata ................................................................................................. 176
11.4. Application examples for metadata ....................................................................... 178
11.4.1. Example 1: General template definition ...................................................... 178
11.4.2. Example 2: Template definition with output channels ................................. 183
11.4.3. Example 3: Structured search tree (hierarchical metadata) .......................... 187
12. The form designer ........................................................................................................... 190
12.1. Create form ........................................................................................................... 190
12.2. Design form .......................................................................................................... 190
12.2.1. The general form properties ...................................................................... 191
12.2.2. Graphic elements of the form .................................................................... 193
12.2.3. Interactive PDF form elements ................................................................... 208
12.2.4. Inserting module form elements ................................................................ 218
12.3. The Graphic Objects view ...................................................................................... 219
12.3.1. Container properties .................................................................................. 220
12.4. Data models and variables in the form ................................................................. 222
12.4.1. Insert data model ....................................................................................... 222
12.4.2. Inserting variables ...................................................................................... 222
12.4.3. The properties of data model and variable in the form ............................... 222
12.5. Watermark ............................................................................................................ 223
12.5.1. Creating a new watermark ......................................................................... 223
12.6. Arrange elements of the form ............................................................................... 224
12.6.1. Positioning elements .................................................................................. 224
12.6.2. Aids for aligning the elements .................................................................... 225
12.6.3. Moving and zooming in/out elements using buttons .................................. 227
12.6.4. Grouping of elements ................................................................................ 228
M/TEXT Classic 6.26 v

Table of Contents
12.7. Organize form elements and interactive fields ...................................................... 228
12.8. The form code ...................................................................................................... 229
12.8.1. The size ratio of pasted graphics ................................................................ 229
12.9. Import PDF documents into M/TEXT forms ........................................................... 229
12.9.1. Start PDF import ........................................................................................ 230
13. Dealing with errors .......................................................................................................... 232
13.1. Debugging ............................................................................................................. 232
13.1.1. An application example .............................................................................. 232
13.2. Error handling in M/TEXT ...................................................................................... 234
13.2.1. General procedure ..................................................................................... 234
13.2.2. The procedure in detail .............................................................................. 234
13.2.3. Error handling model (example) ................................................................. 236
13.3. The view Errors ..................................................................................................... 237
13.3.1. Configure error view ................................................................................... 237
13.3.2. Correcting errors / warnings ....................................................................... 238
13.3.3. Clean up project ......................................................................................... 238
13.4. Further notes and views for error handling ........................................................... 239
13.4.1. The view Interruption points ...................................................................... 239
13.4.2. The Expressions view ................................................................................. 240
13.4.3. The view Console ....................................................................................... 240
13.4.4. Debugging virtual data model nodes .......................................................... 240
13.4.5. Debugging document templates ................................................................. 241
13.4.6. For analysis of log files ............................................................................... 241
14. Spell check and hyphenation ........................................................................................... 242
14.1. About the spell checker ........................................................................................ 242
14.2. About hyphenation ............................................................................................... 242
14.3. Checking in the source text ................................................................................... 242
14.3.1. Checking options ........................................................................................ 243
14.4. Prerequisites for the spell check ........................................................................... 244
15. Workflow in M/TEXT Classic ............................................................................................. 245
15.1. Implementation ..................................................................................................... 245
15.2. Application examples ............................................................................................ 245
15.2.1. Example 1: Document requiring approval ................................................... 245
15.2.2. Example 2: Four-eyes principle ................................................................... 247
16. The user interface (developer view) ................................................................................. 249
16.1. The manual program call ...................................................................................... 249
16.1.1. Settings when starting the program via the M/TEXT API .............................. 249
16.2. General configuration of the user interface ........................................................... 250
16.2.1. Which setting options are available? ........................................................... 250
16.2.2. Alternative icon sets ................................................................................... 257
16.2.3. Setting the available fonts .......................................................................... 258
16.2.4. Localization of the M/TEXT user interface ................................................... 258
16.2.5. To support multilingual labels and descriptions in the user interface. ......... 264
16.2.6. Local printing via M/OMS ........................................................................... 264
16.2.7. Configure document list ............................................................................. 265
16.3. The document search tree .................................................................................... 267
16.3.1. Create document search tree ..................................................................... 267
16.3.2. Document selection .................................................................................... 268
16.4. Configuration of user interface via header command 'set cua ............................... 270
16.4.1. Overview of the Procedures (Menu Bar) ..................................................... 272
16.4.2. The labels in the document list .................................................................. 274
16.4.3. The labels in the document ........................................................................ 279
16.4.4. The labels in the page view ........................................................................ 291
16.4.5. Configuration of the toolbars ..................................................................... 293
16.4.6. Labels within dialogs .................................................................................. 294
16.4.7. The assignment of function keys ................................................................ 295
16.4.8. Overview of all user interface functions ...................................................... 296
16.5. Color settings ........................................................................................................ 300
M/TEXT Classic 6.26 vi

Table of Contents
16.5.1. Default color names ................................................................................... 301
16.5.2. System names ............................................................................................ 301
M/TEXT Classic 6.26 vii

1. Introduction
This manual describes the text administration with M/TEXT Classic. It is intended for text
administrators who work individually or in groups or who are located in different organizationally
delimited departments. This manual covers technical-administrative topics such as the creation
of data models, data mappings, building blocks, templates, but also highlights topics such as the
connection of the text application to the surrounding specialist applications, data retrieval and
output management. Section 3.2.6.1, “The document structure”
The following additional manuals are helpful:
• Serie M/ - Overview
• Ressource management in Serie M/
• M/TEXT Classic Commands
M/TEXT Classic 6.26 1

2. The workspace
All resources that are processed during text administration are stored underneath a root
directory called the workspace. The workspace contains all configuration files, fonts, images,
templates, models and other resources and is checked in as a whole in the version control
system and deployed in the Serie M/ Server.
The structure of the workspace and the technical properties of projects are described in
the manual ' Ressource management in Serie M/ ' manual.
By default, the workspace also contains a .metadata directory where M/Workbench
stores all settings, etc. This directory is usually NOT checked into the version control
system, but put on the "ignore list", e.g. the .gitignore file.
When M/Workbench is started, you will be asked for the workspace directory that M/Workbench
should open.
The workspace can range in size from a few MB to hundreds of MB, depending on its
size. Select a directory as workspace that you can easily find again, such as D:\SerieM
\Workspaces\master. In the day-to-day work with a version control system in Serie M/,
resource states are often edited in different states, such as for standard text work and
for improvement/fixing missions. Therefore, the workspace is often checked out in
different versions on the development computer. You can store these workspaces side
by side, e.g. below D:\SerieM\Workspaces.
M/TEXT Classic 6.26 2

3. Resources in M/TEXT Classic
By resources in the context of text administration we mostly mean files that are managed in the
Serie M/ Workspace.
From the view of the text administrator the files/resources in the workspace are the basis of the
whole text application. M/TEXT Classic resource types are:
• Graphics
• Fonts
• Configuration files
• Data models and data mappings
• Templates and models
• Metadata
• Test XML data
• Template and model search trees
• Insertion point rules
• Spellchecking and hyphenation resources
3.1 The Serie M/ resource store
Resources edited on the text administrator's computer are checked into the version control
system ( VCS for short) when a consistent resource state exists in the workspace. In the
enterprise, versions are organizationally selected in the VCS, and their resource state is deployed
to the Serie M/ server resource store via repository synchronization.
The Serie M/ resource store contains all (development) resources that have been synchronized
with repository synchronization. They are kept there ready for use by the clients. The resource
store keeps its own internal versioning of the individual resources independently of an upstream
VCS in order to have access to older resource statuses at runtime. Furthermore, the resource
store holds runtime resources of the end users: documents that are currently being processed.
3.2 Documents and document formats
A document (or document instance) is a resource that represents a processing state of a document
in the system. A document can exist in M/TEXT in the resource memory (database), in the
memory of the end user editor, in the memory of M/Workbench or as a resource (file) in the file
system.
Depending on the area (business system / M/TEXT / M/OMS), however, the term has different
meanings in detail and represents different processing states.
M/TEXT Classic 6.26 3

Resources in M/TEXT Classic
In the area of text administration, a document is understood to be an instance of a template,
where a template is applied to a specific data situation. The resulting document or document
instance as well as the underlying data situation can be modified and the document can be
formatted in its current state at any time and, if necessary, exported to an output format.
Based on historical development, there are two types of documents in M/TEXT:
• In the early versions of M/TEXT, files with the .mtx file extension were used to store documents.
This document format contains friendly code and text, but is not able to hold data model
instances and can only work with the older M/TEXT variables. This file format is still supported
by M/Workbench, but is considered obsolete.
• Files with the .mtxz file extension carry document instances along with a current data
model assignment. This format is created when you select Save As... from the File menu in
M/Workbench on the test view of a template. from the File menu. M/TEXT TONIC also uses this
document format.
Within M/Workbench documents are used as test documents for models and for data mapping.
Test documents can be displayed during model development, for example, to match the model
to the rest of the document. They are not included in repository synchronization.
Documents are created using a Wizard and edited in a separate editor, which offers a number of
common formatting options as well as the predefined paragraph styles.
3.2.1 Creating a document
There are two ways to create a document:
1. Select directory in the project explorer, context menu - New- Document. For this version you
must be in the M/Text Classic perspective perspective. The perspective is displayed in the
upper right corner of M/Workbench.
2. File - New - Other - M/TEXT document design - Document - Directory selection.
Recommendations:
• Give the document a descriptive name to make the selection as easy as possible
when assigning it. The document name may contain up to 128 characters.
• If you want to use the document as a test document, you can create a Test Documents
directory for each project for a better overview. Similarly, you can create a template
directory for all document templates in the project (context menu - New - Folder).
3.2.2 Fill document with models
1. Enter a model character # in the document.
The model search dialog opens:
M/TEXT Classic 6.26 4

Resources in M/TEXT Classic
All the models that are in the same project as the test document, or that are in referenced
projects, are displayed in the Available Models list.
2. Select the model that you want to test using this test document.
You can also select several models that build on each other.
3. Move them to the Selected models list by clicking Add.
In the preview on the right, you can see the description under .DSC at the top
(here: closing letter) and in the text field the text that you have agreed on via
the .DSC TEXT BEGIN/END instructions (here: greeting formula attachments). The
preview is displayed by clicking the Preview button at the bottom of the window.
4. Confirm with OK.
The model dialogs are opened for value input in the order in which the models were
inserted.
In front of some input fields, after clicking into the field, a yellow lamp is displayed.
This symbol is an indication that Code Completion is available in the input field via
the <Ctrl + Space> shortcut.
5. Confirm the model dialogs with OK in each case.
6. You will see the result displayed in the document.
If a separate write screenis opened for text input in a model, the Save button is
inactive. The write screen can be closed using the Close option in the menu.
M/TEXT Classic 6.26 5

Resources in M/TEXT Classic
3.2.3 Insert text
Formatted or unformatted text can be inserted into a document. The options for this are
controlled by the user interface configuration and the Client.ini file:
• The available options of the M/TEXT user interface can be configured within M/Workbench via
specific labels (see Section 16.4.3, “The labels in the document” ).
• The parameter PasteOnlyMTextFormated of the client configuration file defines whether
unformatted or formatted text can be pasted from external applications.
For more information, see the reference "Serie M/ Configuration Files".
3.2.4 Import document
Documents can be imported from the file system into M/Workbench (File - Import...).
You can also select several files at once for import and decide whether images will be inserted
directly into the MTXZ document or saved in a subfolder of the selected project.
Some hints:
• RTF resources: to import RTF resources, first convert them to .docx format and
then import it as such. The resulting .MTXZ document can be edited as usual in
M/Workbench.
• Unknown fonts: If the Word document you import contains a font that is not defined
in the M/TEXT configuration, the default font is used. However, the information about
the source font remains in the Word document, so that if you define the font later in
mtext.conf.xml, the source font can be implemented in the Word document.
• Documents in Microsoft Word Open XML format (docx) can be imported(File - Import
- Microsoft Word Documents).
3.2.5 Document properties
From the WYSIWYG document editor, the document properties dialog can be displayed, which is
also available in the M/TEXT user interface.
To do this, open a document and select New - Properties from the menu or use the <Alt + Enter>
shortcut.
M/TEXT Classic 6.26 6

Resources in M/TEXT Classic
This dialog allows you to retrieve information about the document.
• The metadata, description and signatures are always available.
• For a document on the server, only information about the creation date and
modification dates, output information and information about the document versions
can be given.
• For a document opened from a Workbench file, there is only the timestamp of the last
modification.
3.2.6 Document editor functions
This chapter describes the document structure and available functions.
3.2.6.1 The document structure
Within the document structure, the content of the .DSC DPY line is displayed for models after an
explain. Before the explain or without a .DSC DPY line, the model title is displayed. If there is no
model title, the name of the model including path and variables is displayed.
In addition, some functions are available via the context menu.
M/TEXT Classic 6.26 7

Resources in M/TEXT Classic
The functions Open block and Edit block text are similar, but not the same. Edit block text
tries to open the code exactly at the position that produced the document output at
the current cursor position. Open model opens the model selected in the document
structure.
For more information about the document structure, see the user manual "M/TEXT User
Interface".
3.2.6.2 Tips for handling documents
• Using the shortcut of <Alt> and an ASCII number combination in the number block, you can
enter special characters in the editor.
• Via the menu item View - Variable Namesyou can arrange that variables are displayed in the
editor in addition to the variable value and highlighted in color.
*MT-DOCUMENT='document'
M/TEXT Classic 6.26 8

4. Template and model technique at
a glance
4.1 Data bindings, templates and models
The creation of an M/TEXT document (e.g. in the user editor) is always based on a template
together with a data binding.
• The data binding is like a frame for the template and defines the rules for the data supply.
Thus, the data binding provides the data model instances for the document at document
creation time.
• The template contains the commands and textual content needed to produce the document.
Theoretically, a template can run without models if it contains all the necessary code. From a
purely technical point of view, a template can contain (almost) all commands of the command
language. In the code view in the template editor this code can be viewed.
However, since in the text domain most templates are similar, for example because they use
the same formats, styles, headers and footers, the template's document code is swapped out
into models that are included in the template and reused in other templates.
• A model has several functions in M/TEXT Classic. Basically, a model contains command code
and/or text to be output that has been swapped out for reuse by different templates. Modules
can in turn include models.
Data required in the module is provided to it by the including template (or module), either via
the older variable technique or via parameters formally declared in the module. This allows the
model to be used in different template data situations if only its required (partial) data models
are passed to it.
However, models in M/TEXT Classic can also produce model dialogs that request data from the
end user for further processing.
A very simple template could look like this:
.BASE Projekt1
Text am Anfang der Vorlage
#Bausteine\Baustein1;
Text am Ende der Vorlage
This template outputs text, includes a model, and then outputs more text.
The corresponding model Baustein1.mtxm in the Bausteine folder could look like this:
Text im Baustein
Template and model usually contain some more instructions, these have been omitted here for
clarity.
The document created from this template would output this text when formatting:
Text am Anfang der Vorlage
Text im Baustein
Text am Ende der Vorlage
Template and model code consists of a sequence of commands, called commands, and
text output. These elements cause the output of text, formatting and layout, setting
M/TEXT Classic 6.26 9

Template and model technique at a glance
and reading variables, changing control flow, and more. This technique of processing
command sequences from top to bottom is called imperative programming, and is
similar to the technique used in programming in scripting languages.
Therefore, when including models, it is also called model call.
In contrast to M/TEXT Classic, in M/TEXT TONIC templates and models are constructed
declaratively. The technique described here is therefore not transferable to M/TEXT
TONIC, although basic elements such as the data supply function similarly.
Since a template is later used in the user editor to create a document for a specific data situation,
the term " document " is often used synonymously with " template " when developing templates,
although it would be more appropriate to refer to a document class.
However, the term document is also often used when referring to the entirety of module code,
regardless of whether a piece of code is located in the calling template or in a module.
4.2 The internal processing model
When M/TEXT displays a template (with or without building blocks) in the M/Workbench editor
using the Test Data Binding function, the template is internally instantiated, i.e., concrete data
for the assignment of data model instances is determined (from the provided test data), the
template code is loaded into a temporary document in memory, and the determined data model
instances are provided to it.
Thus, both the end-user editor and M/Workbench display documents. Technically, a document
consists of:
• A representation of a concrete assignment of the declared data models.
• The code and text lines copied from the template
• If necessary, further objects such as attachments, etc.
In the (preview) display of a document we speak of formatting, the formatter in M/TEXT
processes all commands and text outputs of a document and builds up the visual representation
in the process.
Although the editors included in M/Workbench largely provide a graphical user interface in
1
which models can be created using WYSIWYG can be edited, it often makes sense in model and
template development to think of the document as a sequence of commands and outputable
text.
The M/TEXT formatter interprets the contents of an M/TEXT document ("source text") at
runtime. The language is very flexible and allows a wide range of uses and constructs
- even those that have no place in a document. For example, it is possible to write
M/TEXT code that modifies itself. But please keep the structure of your documents
simple, this improves maintainability.
1WYSIWYG is short for "What You See Is What You Get"; in a WYSIWYG editor, a document is displayed during editing
exactly as it looks when it is output.
M/TEXT Classic 6.26 10

Template and model technique at a glance
4.3 Preliminary remarks on the model
technique
Basically, a model is a fragment that contributes a part of the command sequence to a
document. It can, for example, produce a 'portion' of text or simply contain invisible instructions
such as specifying colors, indents or variable contents. In M/TEXT, however, models can also
contain dialogs, logic and data access.
M/TEXT has the ability to integrate variable input data and their processing results into
documents. This is done with the help of the flexible model technique.
It is able to
• control the formatting of documents and the text layout,
• call programs,
• capture variable content,
• process logical and/or mathematical content
• and prepare the output control of documents.
To make this possible, the definition of M/TEXT building blocks can include text and graphics, it
can include a dialog for querying variable values and a graphically formatted form, and it can
be given an internal logic via a simple but powerful scripting language.
M/TEXT Classic models are files with the extension .mtxm. They can also be recognized by the
model character with which each model name begins. The default for this is '#'. The model
character is followed by at least one character.
M/TEXT TONIC blocks are files with the extension .model. They can, but do not have to, start with
the model character #.
Nesting of models
In the development environment it is possible to nest models, i.e. to insert models
within models.
• The paragraph formatting via .PAR attributes in M/TEXT Classic is transferred to the
subordinate models.
• Only the executable dialogs for the top-level model are opened (see also
Section 5.3.2, “Inserting a model into a module”).
• The nesting of models plays a role in connection with the resolution (see
Section 4.3.4.3, “Resolving a model (Resolve)”.
4.3.1 Variables in models
You can use variables in M/TEXT Classic to place data such as company address, invoice amount
or current date in the document output.
Depending on the concrete variable contents and processing results, selected texts and data can
be integrated into the document via logical queries, branches and assignments.
M/TEXT Classic 6.26 11

Template and model technique at a glance
As a rule, variables are
• are entered for the first time via the model dialogs of corresponding models,
• If necessary, they are continued processing in the models with control instructions and then
• then placed in the document at the desired position.
For more information about variables, see Section 10.1.1, “The variable editor” and
Section 4.3.1.1, “Global and local variables”.
4.3.1.1 Global and local variables
A distinction is made between global and local variables.
• Local variables and their values are only valid in the respective model and are saved with the
document. It is therefore imperative to redefine those local variables that are to be passed on
to a subsequent module, for example, as global variables. The name of local variables starts
with an asterisk (*), followed by a value between 0 and 89 (e.g. *14).
• The values of global variables are valid throughout the document. The name of global
variables starts with an asterisk (*), followed by any string that must not contain a space.
Global variables are displayed in the variable list during model definition.
An overview of the protected control characters in M/TEXT can be found in the manuals
"M/TEXT Classic Commands" and "M/TEXT User Interface".
4.3.2 General data models
The data model functions can be used to insert information into an M/TEXT model.
$dataprovider.function()
The result of this function is again a data model, so it can be used in the .FOREACH and in
the .WITH command.
The expression can also be continued with a different node selection.
Syntax example:
$a.b.function().c
M/TEXT Classic 6.26 12

Template and model technique at a glance
4.3.2.1 Data model functions
The functions are shown using the following example data model:
<authors>
<author>
<name>
<firstname>Franz</firstname>
<lastname>Kafka</lastname>
</name>
</author>
<author>
<name>
<firstname>Raymond</firstname>
<lastname>Chandler</lastname>
</name>
</author>
</authors>
• name()
Returns a data model with a single value - the name of the current node (e.g.
$authors.author.name() prints the author).
• get(<index>)
If <index> is an integer, returns the child node of the current node that has the
specified zero-based index (e.g., $authors.author.get(1).lastname prints
Chandler).
• count()
Data model with a value: number of children of the current node (e.g.
$authors.count() returns 2).
• instance(<index>)
The <index> is an integer that numbers all child nodes of the parent node that
have the same name as the current node and makes a selection according to the
index number (e.g. $authors.author.instance(0).name.firstname and
$authors.author.instance(0).name.lastname outputs Franz Kafka).
An empty string is output if the root node of an expression exists but not the requested
child node. This way, the models do not have to search for missing data in the data
model tree.
4.3.3 Variable names in the text
Variables which are not parameters of a command in the block text but stand for themselves
(e.g. in a text line to be output) are output with their current value during formatting. A variable
name is often followed by a space or a punctuation mark (e.g. "Dear Ms. *Name,"). Sometimes,
however, the value of a variable must be directly enclosed with further text without outputting a
space. This case often occurs when calculated text fragments are stored in variables. In this case
the end of the variable name must be made recognizable for the formatter (e.g. "*Part1.*Part2").
The different variable types require different end symbols for this purpose:
• The name of a data provider is ended with two dots.
• The name of a system variable (*MT-xxx) is ended with two dots.
M/TEXT Classic 6.26 13

Template and model technique at a glance
• A named variable is terminated with a single dot.
• Numeric variables have no explicit separator, they are expressed as two digits.
• Indexed variables have no explicit separator, they are terminated by the round closing
parenthesis of the index specification
• Variables that are only filled during formatting have no explicit separator, the closing is the
curly bracket of the default value.
Data provider and data provider, data provider and variable, variable and data provider are
separated from each other by the listed separator. Variable and variable are separated by a dot.
A dot after a variable name is printed if it is placed before a space or at the end of a line.
(For an overview of the protected control characters in M/TEXT, see the manuals "M/TEXT
Classic Commands" and "M/TEXT User Interface".)
4.3.4 What happens with Explain/Rebuild/Resolve?
This chapter describes Explain, Rebuild and Resolve of a model.
4.3.4.1 Explain a selected model and all models.
Explain a selected model:
1. An Explain is triggered e.g. by a double click on a model.
• Explain goes through the entire document and executes all models found in it.
The blocks before the currentmodel are run through up to the command .ECK, dialog
statements (.IMG, .MSG, .CHK) are ignored.
• In the model in which the explain was triggered, the model dialog is first set up.
Meanwhile, the model is executed up to .ETX. .ECK and .EOJ in the model are ignored at
this time (normally they are after .ETX).
2. The model dialog is displayed, the user fills it in and clicks OK.
• First, the validity checks are performed in the data models of the model dialog. If a
problem occurs, a corresponding message is displayed and the program waits until the
user has corrected the error and pressed OK again.
• Afterwards all instructions of the current model are executed again from the beginning.
Another error message is issued if the run encounters an .MSG or a .CHK. This step is
repeated until the pass does not encounter either an .MSG or a .CHK.
• If no more .MSG or .CHK is found, the model is run to .ECK and closed.
• The program runs through the document to the end and executes all the models -
without displaying the associated dialogs. The execution of the models ends with .ECK.
However, internal models (models that are called from other models) are always
executed in their entirety (.ECK is ignored in them).
All global variables and data models (.SET *MT-Metadata.xxx) are adapted by all blocks,
i.e. not only by the currently executed block.
M/TEXT Classic 6.26 14

Template and model technique at a glance
Explain to all models: An explain to all models (e.g. via the toolbar) runs accordingly - except
that all model dialogs are displayed. After the explain, the editor recreates the document content
from the original source code. In this way, all conditions and loops are run through again, taking
into account the input values in the dialogs, and the document is rebuilt.
4.3.4.2 Rebuild of a document
A rebuild of the document from the source code is performed in the following situations:
• following the explain on a model (also for #done models)
• directly after a new model has been inserted into a document.
So the changes caused by the new model in the document are already displayed when the
dialog of the new model is opened.
• after inserting a favorite, if it contains a model
• after drag&drop of a model
• after inserting an attachment
• after inserting a signature (either via the document properties or via a procedure)
• after a refresh
4.3.4.3 Resolving a model (Resolve)
The content of the module to be resolved is permanently inserted into the document with
the current values, which means that the module becomes editable in the document (i.e. it is
unprotected). When saving the document, the resolved model is saved as a command sequence
(with text if necessary) and not as a model reference.
If only the top-levelmodel is resolved, the internal models become first-level models. This
ensures that the content produced by the model is not editable and that only the model name
and model parameters are stored in the output.
If the internal models are also resolved, a check is made for each model to see if it contains
an .NGT. If this is the case, the model is not resolved.
M/TEXT Classic 6.26 15

5. Models in M/TEXT
5.1 The model definition
In the course of the model definition, a model is first created - and the model type is decided (see
Section 5.1.2, “Plain text models (model type PLAIN)” and Section 5.1.3, “Inline plain text models”).
5.1.1 Creating a model
To create a model, select the project and choose New - Model in the context menu.
1. To select a container (project), click Browse to display a list of folders to which the model can
be assigned.
2. Agree on the name of the new model.
• By default, the model name starts with the model character '#', but this is
set automatically during attachment. This is followed by at least one other
character. Special characters like /, \, ?, * and % are allowed in model names.
(An overview of the protected control characters in M/TEXT can be found in the
manuals "M/TEXT Classic Commands" and "M/TEXT User Interface".)
• The model name can be localized at a later stage via the Overview tab (see
Section 5.4, “Model overview”).
3. Parallel to the creation of a new general model, it is possible to create the standard models
#DOCUMENT_DEFAULTS and #SGNEND as well as the Done models at this point using the
arrow on the right in the model name field.
• If you select the #DOCUMENT_DEFAULTS module, they will be automatically run when
opening all documents in this project, so that the predefined templates and font
definitions are available within the document (see Section 5.7.1, “#DOCUMENT_DEFAULTS
and #SGNEND”).
• If you select the #SGNEND model, the final model will be run when closing the document,
e.g. to set a signature (see Section 5.7.1, “#DOCUMENT_DEFAULTS and #SGNEND”).
• If you select one of the #Done models, the "Workflow" function will be agreed (see
Section 5.7.2, “#done - Done models”).
4. Click on Finish.
The new model file .mtxm is created and subordinated to the selected project/container:
M/TEXT Classic 6.26 16

Models in M/TEXT
The model editor is divided into six tabs:
• Code: Display of the model code. (For more information, see Section 5.3, “Generate model
code”.)
• Dialog: Definition of the model dialog that is displayed to the user when the model is inserted
into the document. Variable values can be requested from the user in the dialog. (For more
information, see Section 5.2, “Define model dialog”.)
• Editor: In this WYSIWYG editor, canned text and inline text can be edited and formatted in
building blocks, with the text being taken directly from the code (For more information, see
Section 5.1.3, “Inline plain text models”).
• Form: One form for each M/TEXT graphic.
• Metadata: The metadata used for this model is listed and can be customized if desired. (For
more information, see Chapter 11, Metadata.)
• Overview: The Overview tab contains information about the test document used, global
variables and references of the model, and the model description. (For more information, see
Section 5.4, “Model overview”.)
M/TEXT Classic 6.26 17

Models in M/TEXT
5.1.1.1 Standard information in the model
When you create a new model, it already contains some default information.
If you wish, you can customize this automatically set information for models, plain text models,
and the #DOCUMENT_DEFAULTS and #SIGNEND models.
You can find the settings under Window - User defaults - M/TEXT - Model designer, Presets new
objects.
As default the content of the template variable ${template_modeldsc} is set.
Additionally the template variables ${date}, ${time}, ${user}, ${year}, ${path} and ${project} are
available here.
5.1.2 Plain text models (model type PLAIN)
In M/Workbench, models can be created that serve as plain text models. They contain only text
and no logical commands. It is also possible to include plain text models directly in a model as
so-called inline plain text models (see Section 5.1.3, “Inline plain text models”).
Canned text is edited in a special plain text model editor similar to the runtime environment
editor, so that simple formatting can also be performed, e.g. selecting a specific font or
paragraph style sheet.
Basically, all commands within the plain text model are valid only within the plain text model. For
example, if a certain font is defined, it will only be effective until the end of the plain text model.
The following text in the document is therefore formatted in the same way as the text before the
plain text model.
• If logical commands (e.g. .IF) are inserted into a plain text model (model type PLAIN),
the model is automatically converted into a 'normal' model (model type NORMAL).
If you open the plain text model now, it will be opened with the model designer by
default.
• Within headers and footers, plain text models are not editable in the user interface.
For a list of commands that are not allowed in plain text models, see the reference "M/
TEXT Classic Commands".
M/TEXT Classic 6.26 18

Models in M/TEXT
5.1.2.1 Creating a plain text model
1. To create a plain text model, select the project and choose New - Plain text model from the
context menu.
2. Enter the file name of the new plain text model and press Next.
3. In the following dialog, use Browse to select a document or a data binding as a test
document for the plain text model.
M/TEXT Classic 6.26 19

Models in M/TEXT
4. After selecting, press Next and then Finish.
The selected data binding with the assigned data is opened in the editor.
5. You will be prompted to enter text.
All common formatter and management options are available here.
5.1.2.2 The source text of the plain text model
• The .MODEL type=PLAIN statement, which is automatically inserted into the source text
when the plain text model is generated, identifies the model as a plain text model. If a
logical command is inserted into the source code, this statement is automatically converted
to .MODEL type=NORMAL in the canned text, so that the canned text becomes an ordinary
block.
• The .DSC line at the beginning of the source text corresponds to the description you enter on
the Overview tab of the plain text model.
• The text enclosed in the .DSC TEXT BEGIN and .DSC TEXT END statements is displayed in the
module search dialog at runtime.
Note on inserting empty paragraphs
If the line spacing in the default font F0 differs from the style used in the model, two
lines of .OCL DBL nnn are inserted in the code when empty paragraphs are entered
in the WYSIWYG editor. The first .OCL DBL nnn line before and the second one after
the empty paragraph. Here, nnn before the empty paragraph corresponds to the line
spacing from .STYLE as determined by the Font parameter (default for e.g. Arial size 12
is 120); nnn after the empty paragraph corresponds to the line spacing as determined
by .FON F0 (by default .FON COURIERNEW,12,ON,0,100). This ensures that a blank
paragraph is output/displayed at the correct height (according to active style).
For more information, see the "M/TEXT Classic Commands" reference.
M/TEXT Classic 6.26 20

Models in M/TEXT
5.1.2.3 The OVERVIEW of the plain text model
The functions of the Overview tab correspond to the overview of a normal model.
For more information, see Section 5.4, “Model overview”.
5.1.2.4 Editing plain text models in the document editor
Within a document editor it is possible to edit plain text models.
1. To do this, open a document with a plain text model and position the cursor within the text
inserted by the plain text model.
2. Select the Edit model option.
3. The plain text model editor opens and you can edit the text.
Editing is possible only if the cursor is between the .PLAINTEXT [START]/END statements
and if there is a .PAR statement after the .PLAINTEXT.
5.1.3 Inline plain text models
A variant of the plain text model is the inline plain text model, which is embedded in a 'normal'
model. The inline plain text model also has no logical commands, but consists of plain text that
can be formatted in code or in the editor.
5.1.3.1 Inserting an inline plain text model
To insert an inline plain text model into a model, position the cursor in the model code and select
the option Plain text model (section) under Definition. Then, in the code, enter the text between
the .PLAINTEXT and .PLAINTEXT END lines.
Alternatively, you can enter the lines PLAINTEXT [START] and .PLAINTEXT END directly in the code.
5.1.3.2 Formatting the text of the inline plain text model
There are several ways to format inline plain text model text:
• Position the cursor in the inline plain text model and select the desired instructions in the
palette (Typography or Definition) of the Code tab. Then type text between the statement
elements that appear.
• Alternatively, in the editor tab of the model definition, you can edit and format the texts using
the toolbar. The changes will also be applied to the model code.
The .PAR statement can be used to set the formatting of the inline plain text model
apart from the surrounding formatting. Following the plain text model, the formatting
that was previously in effect becomes valid again.
M/TEXT Classic 6.26 21

Models in M/TEXT
For more information, see the reference "M/TEXT Classic Commands."
5.1.4 Hyperlinks and internal links
M/TEXT supports the definition of internal links and external hyperlinks via the markup of text
and graphics with URL mapping.
• In models and plain text models, hyperlinks can be inserted into the code using the <link> tag:
.PAR
This is a <link "http://www.kwsoft.de">Homepage<link>.
• A link can be defined using the functionality of the named bookmarkin the current document.
The code then reads, for example:
.PAR
This is <I 'bookmark1'>my bookmark<L>.
.PAR
<link '#bookmark1'>JumpToBookmark<link>
In the output format, the link is clicked to jump to the desired position.
The jump target of an internal bookmark must start with a # character (e.g. #start), the one to
an external bookmark with a valid URI identifier (e.g. www.).
• In the form, images can be hyperlinked.
.IMAGE url="logo.jpg" link="http://www.kwsoft.de"
In the Form Designer, this corresponds to the Hyperlink property of the image. For more
information, see Section 12.2.2.2, “The properties of the graphic elements”.
• In the editor, images can be hyperlinked using the image settings. Hyperlinks can be inserted
and edited.
For more information, see the "M/TEXT User Interface" user guide, and for the
associated labels, see Section 16.4.3, “The labels in the document”.
• PDF and HTML renderers support hyperlinks, so they are implemented accordingly during
output (see section "Defining renderers" in the user manual 'M/Workbench for M/TEXT -
Administration and Configuration').
HTML example:
<p><a name="start">Beginn</a> einer langen Seite</p>
<p>To jump to start, click <a href= "#start">here</a>.</p>
In the context of hyperlinks, text localization must be done manually. Alternatively,
fragment projects or models with conditions can be used.
5.1.5 Support of inline images
Inline images are treated as single text characters. The image is inserted into the current text line
and the next character is positioned after it as usual.
M/TEXT Classic 6.26 22

Models in M/TEXT
Hier kommt die Grafik <img url=Grafiken\harley-davidson.png height=10pt>
und hier geht der Text einfach wie gewohnt weiter
The following attributes can be added to the image:
5.1.6 Inline barcode support.
Inline barcodes are inserted by first defining a barcode that has an identifier (ID). This barcode
can then be output in the text via an inline image object whose URL refers to the ID of the
barcode. In order for the barcode to be output at the referencing position, the following
statement must be specified for this purpose:
.OCL BAR POSITION=INLINE
Barcodes with this position specification are ignored by the Form Designer. Therefore, they can
only be created and modified in the CODE view.
.OCL BAR BEGIN id=Barcode1
.OCL BAR POSITION=INLINE
.OCL BAR CODE=QR
.OCL BAR INPUT=123456789
.OCL BAR END
Hier ist der Barcode <img url=barcode://Barcode1> und
hier geht der Text weiter.
If the same properties (e.g. width or height) are defined in the barcode and inline image
respectively, the properties defined in the inline image are implemented.
If variables are included in the definition of a barcode, they will be resolved during formatting
at the point where the definition of the barcode takes place, i.e. when processing the .OCL
commands, not at the point where the inline barcode is output in the text.
For more information on how to define a barcode, see the chapter "M/TEXT commands
for generating barcode" in the reference "M/TEXT Classic Commands".
M/TEXT Classic 6.26 23

Models in M/TEXT
5.2 Define model dialog
For the use case, the variable query is organized and designed using a dialog. The model dialog is
defined using the dialog view of the module. The results and user inputs are stored as variables.
• Only the executable dialogs of the first level models are opened.
• Models can also contain global variables that are stored at the document level. Before
continuing with the model definition, these variables should have been defined in the
variable editor.
The model dialog is based on .IMG statements. These are explained in detail reference
"M/TEXT Classic Commands".
5.2.1 Tips for creating the model dialog
A context menu with the following functions is available:
For more information on changing dialog boxes(converting to), see Section 5.2.3.14,
“Convert dialog box”. Localizations are explained at Section 5.2.6, “Localization of the
model dialogs”.
To zoom in or out of the dialog view, use the <Ctrl + +> or <Ctrl + -> shortcuts.
5.2.2 Model properties
The values of the model definition across all tabs are displayed in the Properties view and can
also be edited there. For better clarity, the properties are sorted by different categories.
• For this purpose, use the Propertiesview below the model definition.
M/TEXT Classic 6.26 24

Models in M/TEXT
Some general block properties are available for all block types. These can be defined
not only in the properties view, but also in the model overview (see Section 5.4, “Model
overview”).
Localization of models
In the model development area it is possible to add localization for individual elements
via to add a localization for individual elements:
• Notification
• Description
• Title
• Display in the document structure
For general information about localization in M/Workbench, see Section 16.2.4,
“Localization of the M/TEXT user interface”.
M/TEXT Classic 6.26 25

Models in M/TEXT
In detail, the properties have the following meaning:
Properties Explanation
General
Notification When you enter a notification, the .IMG MSG statement is generated with
the text and at runtime this notification is displayed in the status line of
the model dialog.
Via localizable.
Description This text is displayed under .DSC as the first line of the model code
describing the model.
The description is limited to 254 bytes. It is localizable via
localizable.
Cursor position Dialog box where the cursor is positioned when the model dialog is
opened.
*02 or in code .IMG CUR *02.
May be resolved With NO the model cannot be expanded in the document. The .NGT
statement is set in the model.
Default: No
May be deleted from document NO means that the model may not be deleted from the document.
The .NDL statement is set in the code.
Dialog abort processing If a model dialog is aborted at runtime, you can define with YES that the
model is nevertheless continued. In addition, you can agree on a further
procedure in the model code for this case (e.g. insert a DRAFT watermark
in the document).
Default:NO
Example with local variables
.MODEL type=NORMAL title='Wasserzeichen einfügen
bei Abbruch des Dialogs - Verwendung von
Variable'
.MAX *01
.IMG ProcessCancel=True
.IMG 02 0px S7 'Wasserzeichen abhängig von
gedrückter Taste'
.IMG *01 03 01 A7 38 MAXLENGTH=0
.ETX
.SET *01,*MT-PFKEY
.IF *MT-PFKEY=CANCEL
.SET *02,#Wasserzeichen
.END
.IF *MT-PFKEY=EN and *MT-MODE=E
.SET *02,.DSC
.END
.ECK
.PAR
Bausteintext
.PAR
*02
.EOJ
M/TEXT Classic 6.26 26

Models in M/TEXT
Properties Explanation
Example with user-defined metadata
.MODEL type=NORMAL title='Wasserzeichen einfügen
bei Abbruch des Dialogs - Verwendung von
Metadatum'
.MAX *01
.IMG ProcessCancel=True
.IMG 02 0px S7 'Wasserzeichen abhängig von
gedrückter Taste'
.IMG *01 03 01 A7 38 MAXLENGTH=0
.ETX
.SET *01,*MT-PFKEY
.IF *MT-PFKEY=CANCEL
.SET *MT-Metadata.Wasserzeichen,#Wasserzeichen
.END
.IF *MT-PFKEY=EN and *MT-MODE=E
.SET *MT-Metadata.Wasserzeichen,.DSC
.END
.ECK
.PAR
Bausteintext
.PAR
*MT-Metadata.Wasserzeichen
.EOJ
Decisive in both variants is that the mode is queried via *MT-MODE=E
(for Explain).
The dialog displays in the examples exemplary the last pressed key in the
input field
.
Field type You can define different field types and assign them to individual or all
fields of the dialog if desired. At runtime, the field types organize read or
write access to the dialog fields for selected roles.
You can rename the field type via <F2> or a mouse click on the
field type name.
The attribute "Deny read" has the effect that the user will no
longer be able to display the field defined for him in this way.
Component order You can use a dialog to specify the order in which the dialog boxes are
tabbed to at runtime.
M/TEXT Classic 6.26 27

Models in M/TEXT
Properties Explanation
The sorting of the list is done by Drag&Drop or by Up and Down.
With Show all you can display / hide all fields of the dialog (e.g. also
labels).
The order can also be changed via Drag&Drop in the model
source text.
See also the entries Default order and Cursor position.
Maximum number of variables Maximum number of local variables in the model (.MAX).
Standard order Sequence in which the input fields are run through.
• YES: The dialog fields are traversed from top to bottom and from left to
right in the dialog (.IMG DEFAULTORDER).
• NO: The fields are traversed in the order in which the fields were
inserted (corresponds to the .IMG statements and variable numbers in
the code).
The Cursor Positionproperty allows you to preset the dialog box
where the cursor will be located when the dialog is opened.
Title To support multilingualism in the API and in the user interface, the block
title can be localized. If a title is defined, it is always used in the user
interface where the model name is displayed.
Alternatively, the title can also be defined and localized in the
model overview (see Section 5.4, “Model overview”).
For more information on the title, see the chapter "The block
title" in the reference "M/TEXT Classic Commands". The title can
be localized.
Document structure
Display in the document Here you enter the description of the model, which is displayed in the
structure code under .DSC DPY. In the M/TEXT Editor, this description of the model
is displayed in the document structure.
Via localizable.
M/TEXT Classic 6.26 28

Models in M/TEXT
Properties Explanation
Display in the document Here you define whether the description and the icon are displayed in
structure the document structure.
Info color Here you use the Select Color dialog to specify the font color for
the description of the model in the document structure (.DSC GUI
MODELINFO Color).
Info Icon Use the File Selection dialog to specify the graphic to be displayed before
the description of the model in the document structure (.DSC GUI
MODELINFO ICON).
Background
Background image Here you can specify the graphic for the background of the model dialog
(.IMG BACKGROUND) in the File Selection dialog.
Background color Use the Select Color dialog to specify the background color for the model
dialog (.IMG BACKGROUND COLOR).
To undo accepted values, i.e. to set a default value, select the value of the property and
press the <Del> key.
5.2.3 Insert components
The individual components are
• either via the variable definition
• or via the view Palette of the model editor.
5.2.3.1 ... Via the variable
In the course of the variable definition, both a dialog box and variable values can be defined for
the variable.
• Open the Variables view to drag and drop the variable and, with it, the dialog box and values
into the model dialog.
Alternatively, you can also drag variables directly from the Project Explorer onto the
dialog box.
5.2.3.2 ... Via the palette
1. Open the views palette of the model editor and
2. drag and drop the desired dialog box into the model dialog.
M/TEXT Classic 6.26 29

Models in M/TEXT
In this procedure, the variables and values of the dialog fields are inserted into the definition of
the model dialog via the Properties view. The localization of the individual fields is also done via
the properties (see Section 5.2.6, “Localization of the model dialogs”).
5.2.3.3 Label
Labeling of a dialog field in the model dialog.
Using the label it is possible to define a mnemonic for quick access to the associated
dialog box.
5.2.3.4 Input field
All inputs are stored in local variables. The user of the model can or must enter values into these
fields.
• By default, there is no limit to the value in an input field. However, it is possible to
limit the value via a parameter or via a property for the input field in the dialog (see
also reference "M/TEXT Classic Commands", .IMG statement.
• A maximum of 89 local variables can be processed per model. By default, the dialog
fields are numbered in the order in which they are inserted. The variable number is
displayed in the field.
M/TEXT Classic 6.26 30

Models in M/TEXT
5.2.3.5 Button
Pressing a button in the model dialog initiates a specific function. In the Properties view, you
define the function, name and size of the button.
5.2.3.6 Frame (Bevel)
A frame can be used to create separated areas and thus provide more clarity in a model dialog. If
desired, the framed fields can be highlighted or deepened (3D effect).
5.2.3.7 Memo field
A memo field is an input field in which the user of the model can enter one or more values,
which can extend over several lines.
In the dialog Properties you define how many lines the memo field should include. You can define
in how many local variables the content will be stored. By default it is stored in only one variable.
5.2.3.8 Checkbox
A checkbox defines whether a function is executed or not. The values are Yes|No or True|False.
5.2.3.9 List box
In the model dialog all entries of the list box are displayed or you can view the entries via a scroll
bar. The user clicks on the entry whose value is passed to the variable.
List boxes cannot be edited, but their selection can be localized (Section 5.2.6, “Localization of the
model dialogs”).
M/TEXT Classic 6.26 31

Models in M/TEXT
5.2.3.10 Combo box
A combo box initially displays only the first entry of the stored value list. An arrow to the right of
the entry field lists the other fields for selection.
In addition, it is possible to define the combo box in such a way that a manual value can
be entered, i.e., in contrast to the list box, it is editable and can be localized (Section 5.2.6,
“Localization of the model dialogs”).
When entering a value manually, there is no limit to the value by default. However,
it is possible to limit the value via a parameter (see also reference "M/TEXT Classic
Commands", .IMG statement.
5.2.3.11 Radio button (Radiogroup)
A radio button is used to select one value from several mutually exclusive values. Only one value
may be selected at a time.
5.2.3.12 Date field
Using the model dialog designer, it is possible to enter any date/time formats for date fields.
Under Properties these formats are displayed according to the definition in the IMG DATE control
instruction. The width of the date field can be adjusted as well.
A .IMG DATE control statement is generated for all date/time field types (date, time, date+time).
They differ only by the "format string". If configured, the format string is taken from the input
format of the data node, otherwise from the output format. If the format of the data node is set to
Use current area settings, a fixed format string is generated which uses the area language settings
of the Workbench.
When inserting a new local variable date field, the .CHK *nn,F,format control instruction is
generated and the format string is kept in sync with the value in .IMG DATE as entered under
Properties. Data nodes are validated via their own settings, so the .CHK command is cleared when
the edit field is appended to a data node.
A calendar is available to select the dates.
M/TEXT Classic 6.26 32

Models in M/TEXT
5.2.3.13 Image
You can insert an image from a file that you have previously imported into the project.
The following formats can be displayed: .jpeg, . jpeg 2000, . gif, . bmp, . wbmp, . png, . pnm and
.tiff. (For the currently supported formats, visit http://download.java.net/media/jai-imageio/
javadoc/1.1/index.html.)
You can also insert a graphic via drag&drop from the project explorer into the model
dialog.
To display the images, the Sun components Java Advanced Imaging and Java
Advanced Imaging I/O Tools are used, which also allow the images to be displayed in
their original resolution. For more information, see the Serie M/ Installation Guide.
5.2.3.14 Convert dialog box
You can change the type of the dialog box afterwards. To do this, select the dialog box and
choose Convert to in the context menu.
You can choose from all dialog box types that expect input at runtime - except the current one:
5.2.4 Inserting model dialog elements into model
Via Drag&Drop it is possible to transfer models from the project explorer into the current model,
so that recurring model sections can be predefined.
M/TEXT Classic 6.26 33

Models in M/TEXT
In this way, the model dialog elements of the model are copied into the dialog of the current
model.
• If translation files exist for the inserted model dialog elements, they are automatically
created for the current model.
• If the inserted model contains DataProviders, the corresponding .USES statements
are copied to the current model.
5.2.5 The properties of the dialog boxes
Localization of block dialog boxes
When developing model dialogs, it is possible to add localization for properties of
individual field types via to add a localization:
• Label (for the dialog boxes Label, Button, Checkbox, Radio button).
• Set values (for check boxes)
• Entries (list box)
• List of values (combo box, radio button)
For localization of model dialogs, see Section 16.2.4.4, “How are the localization
texts translated?”and Section 5.2.6, “Localization of the model dialogs”. For
general information about localization, see M/Workbench Section 16.2.4,
“Localization of the M/TEXT user interface”.
Dialog box Options
Label • Label: Field label in the model dialog. This field is also used for localization of the
dialogs.
If you set an ampersand in the label (&, e.g. &Name), the shortcut <Alt
+ xx> can be used at runtime to jump to the dialog field assigned to the
label (see also the Assigned field property (for mnemonic focus). (For radio
button, check box and button, fast access is configured via the fields
themselves.)
If you want to include an '&' in the label text, enter the character twice so
that it is not interpreted as a symbol to shortcut a command.
• Rotation: Rotation of the field in the dialog
• Color: Selection of the font color from a subsequent dialog (system color or user-
defined)
• Field type: selection of a predefined set of rights (see Section 5.2.2, “Model
properties”)
• Font: selection of font type, size and style. Available are all fonts defined in
mtext.conf.xml as Fonts available in editor.
• Assigned field (focus for mnemonics): Select the variable of the dialog box
associated with the caption to allow the use of a shortcut. (For more information,
see Label option.)
• Column: Distance from the left edge of the dialog (in pixels)
M/TEXT Classic 6.26 34

Models in M/TEXT
Dialog box Options
• Row: Distance from the top edge of the dialog (in pixels)
Input field • Description: Internal description in the model editor.
• Input format: Here you can define further specifications for the field and its value
via a dialog (see Section 5.2.5.3, “Define format”).
• Field type: Selection of a predefined set of rights (s. Section 5.2.2, “Model
properties”)
• Format: In the Attributes dialog you can define further concrete properties of the
field. These are listed in detail at Section 5.2.5.3, “Define format”.
• Global variable: Assignment of a predefined variable for which a value is set
(.SET) (see Section 4.3.1.1, “Global and local variables” and Section 10.1.2, “Variable
definition”).
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
'bookmarkname'>....<L>. In this way, the user sees directly the context of the
input field to be filled in.
• Max. Length: maximum length of the variable value.
• Default value: Text that is passed as value by default (see Section 5.2.5.1, “Define
default text”).
• Variable: Local variable and DataProvider of the model definition.
• Variable check: Different checks can be agreed for the field, which are checked at
runtime (see Section 5.2.5.6, “Check variable during application”).
• Width: Field width in the dialog (number of characters).
• Column: Distance from the left edge of the dialog (in pixels)
• Row: Distance from the top edge of the dialog (in pixels)
Button • Label: Localizable field label in the model dialog
You can use an '&' in front of a character in the label to indicate which
abbreviation (e.g. <Alt + N> for '&Name') is used to focus the button.
If you want to include an '&' in the designation text, enter the character
twice so that it is not interpreted as a symbol for short-cutting a
command.
• Field type: Selection of a predefined set of rights (see Section 5.2.2, “Model
properties”).
• Function key: You can assign the predefined function of a function key to the
button (statement .IMG PUSHBUTTON). (This does not apply to the M/TEXT WebUI,
because the function keys are occupied by the browser.)
• Position and size: column and row define the position from the dialog border
(in pixels). Width and height define the size of the button (in pixels or in rows/
columns).
Frame • Field type: selection of a predefined set of rights (see Section 5.2.2, “Model
properties”)
• Type: 3D effect of the display(deepened/raised).
• Position and size: column and row define the position from the dialog border
(in pixels). Width and height define the size of the frame (in pixels or in rows/
columns).
M/TEXT Classic 6.26 35

Models in M/TEXT
Dialog box Options
Memo field • Description: Internal description in the model editor.
• Single variable per line: By default, the entire content of a memo field is set in
one variable. Here you can decide to set a separate variable for each line of the
field.
• Field type: Selection of a predefined set of rights (see Section 5.2.2, “Model
properties”).
• Format: In the attributes dialog stored here you can define whether the field
should be 'read-only' and/or 'invisible' in the editor (see also Section 5.2.5.3,
“Define format”).
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
'bookmarkname'>....<L>. In this way, the user sees directly the context of the
input field to be filled in.
• Max. Number of lines: By default the content of the memo field is set in one
variable. If the setting Single variable per line is changed to Yes, each line of the
field will be set as one variable. With this property you then define the maximum
number of variables.
If the number of variables is greater than the height of the field, a slider
will be added to the right, allowing you to view all variables or the entire
memo text.
• Default value: Text that is passed as value by default (see Section 5.2.5.1, “Define
default text”).
• Variable: Local variable or DataProvider of the model definition.
• Variable check: Different checks can be agreed for the field, which are checked at
runtime (see Section 5.2.5.6, “Check variable during application”).
• Position and size: Column and row define the position from the dialog border (in
pixels). Width and height define the size of the field (in pixels or in rows/columns).
Checkbox • Description: Internal description in the model editor.
• Description: Localizable field label in the model dialog. Via a '&' in front of a
character of the description, you can indicate via which abbreviation (e.g. <Alt + N>
at '&Name') the checkbox gets the focus in the model dialog.
• Color: Via a dialog you can select a color for the label and for the entries.
• Field type: Selection of a predefined set of rights (see Section 5.2.2, “Model
properties”).
• Set value (for "False"): Value from the variable definition that will be passed if
the field is not checked. The return value can now be localized and is based on the
document language at runtime.
• Set value (if true): Value from the variable definition that is passed if the field has
a checkmark. The return value can now be localized and is based on the document
language at runtime.
• Global variable: assignment of a predefined variable for which a value is set
(.SET) (see Section 4.3.1.1, “Global and local variables” and Section 10.1.2, “Variable
definition”).
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
M/TEXT Classic 6.26 36

Models in M/TEXT
Dialog box Options
'bookmarkname'>....<L>. This way the user sees directly the context of the
input field to be filled in.
• Font: selection of font, font size and font style. Available are all fonts defined in
mtext.conf.xml as Fonts available in editor.
• Default value: Text that is passed as value by default (see Section 5.2.5.1, “Define
default text”).
• Variable: Local variable or DataProvider of the model definition.
• Column: Distance from the left edge of the dialog (in pixels).
• Row: Distance from the upper dialog border (in pixels)
List field • Description: Internal description in the model editor
• Entries: The values in a combo box can be defined as a constant list of values,
pulled from a database, or pulled from a data model.
Database: Selection from a list of all databases or files defined in the configuration
file.
Data model: selection of available data model nodes (value list and description).
Value list: Values can be predefined and localized individually, using the document
language at runtime (see Section 5.2.5.4, “Define value list (list field, combo box,
radio button)”).
We recommend selecting the entries via the data model with JavaScript
definition (see Section 6.5.4.2, “Format of the nodes”).
• FieldType: selection of a predefined set of permissions (s. Section 5.2.2, “Model
properties”).
• GlobalVariable: assignment of a predefined variable for which a value is
set (.SET), where the selected language is based on the document language
(see Section 4.3.1.1, “Global and local variables” and Section 10.1.2, “Variable
definition”).
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
'bookmarkname'>....<L>. This way the user sees directly the context of the
input field to be filled in.
• Sorted ( Yes/No): Entries can be sorted alphanumerically or alphabetically.
• Default value: Text that is passed as a value by default (see Section 5.2.5.1,
“Define default text”).
• Variable: Local variable or DataProvider of the model definition.
• Position and size: Column and row define the position from the dialog border (in
pixels). Width and height define the size of the field (in pixels or in rows/columns).
Combo box • Description: Internal description in the model editor.
• Entries: The values in a combo box can be defined as a constant list of values,
pulled from a database, or from a data model.
Database: Selection from a list of all databases or files defined in the configuration
file.
Data model: selection of available data model nodes (value list and description).
M/TEXT Classic 6.26 37

Models in M/TEXT
Dialog box Options
Value list: Values can be predefined and localized individually, using the document
language at runtime (see Section 5.2.5.4, “Define value list (list field, combo box,
radio button)”).
We recommend selecting the entries via the data model with JavaScript
definition (see Section 6.5.4.2, “Format of the nodes”).
• Field type: selection of a predefined set of permissions (see Section 5.2.2, “Model
properties”).
• Global variable: assignment of a predefined variable for which a value is set
(.SET), where the language is based on the document language at runtime
(see Section 4.3.1.1, “Global and local variables” and Section 10.1.2, “Variable
definition”).
• Size expanded list: Enter a number for how many lines of the field to display
directly. If the list is longer, you can scroll to the other values. Default value is 4.
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
'bookmarkname'>....<L>. This way the user sees directly the context of the
input field to be filled in.
• Max.length: Maximum length of the variable value.
• Sorted (Yes/No): Entries can be sorted alphanumerically or alphabetically.
• Default value: Text that is passed as value by default (see Section 5.2.5.1, “Define
default text”).
• Type: Choose between List (concrete values are given) and Editable (values can be
added manually when using the model dialog).
• Variable: Local variable or DataProvider of the model definition.
• Variable check: Different checks can be agreed for the field, which are checked at
runtime (see Section 5.2.5.6, “Check variable during application”).
• Width: Field width in the dialog (number of characters).
• Column: Distance from the left edge of the dialog (in pixels)
• Row: Distance from the top edge of the dialog (in pixels)
Option field • Description: Internal description in the model editor.
• Label: Localizable field label in the dialog.
If you want to include an '&' in the label text, enter the character twice so
that it is not interpreted as a symbol for the short entry of a command.
• Entries (value list): Over a separate input window the values of the option field
can be predefined and localized (see Section 5.2.5.4, “Define value list (list field,
combo box, radio button)”). In addition you can mark for each value over a '&'
before a character, over which abbreviation (e.g. <Alt + N> with '&Name') the value
in the model dialog gets the focus.
• Color: Via a dialog you can select a color for the label and the entries of the option
field.
• Field type: Selection of a predefined set of permissions (see Section 5.2.2, “Model
properties”).
M/TEXT Classic 6.26 38

Models in M/TEXT
Dialog box Options
• Bookmark: Name of a bookmark in the text. As soon as the input field in the
model dialog gets focus at runtime, the document editor jumps to the position of
the bookmark in the text bracketed by <I 'bookmarkname'>....<L>. This way
the user sees directly the context of the input field to be filled in.
• Return value: value returned to the variable. Index: the sequence number of the
entry (counted from top to bottom and from left to right). Text: The value defined
over the entries is passed. Columns: The field can have multiple columns.
• Font: Selection of font, font size and font style. Available are all fonts defined in
mtext.conf.xml as Fonts available in editor.
• Columns: Number of columns for positioning the list entries in the dialog.
• Default value: Text that is passed as a value by default (see Section 5.2.5.1,
“Define default text”).
• Variable: Local variable or DataProvider of the model definition.
• Position and size: Column and row define the position from the dialog border (in
pixels). Width and height define the size of the field (in pixels or in rows/columns).
Date field • Description: Internal description in the model editor.
• Date format: Selection between two- and four-digit year number
• Field type: Selection of a predefined set of rights (see Section 5.2.2, “Model
properties”)
• Format: In the attributes dialog you can define if the field should be 'read-only'
and/or 'invisible' in the editor (see Section 5.2.5.3, “Define format”).
• Global variable: Assignment of a predefined variable for which a value is set
(.SET) (see Section 4.3.1.1, “Global and local variables” and Section 10.1.2, “Variable
definition”).
• Bookmark: Name of a bookmark in the text. As soon as the input field in
the model dialog gets the focus at runtime, the document editor jumps
to the position of the bookmark in the text, which is bracketed with <I
'bookmarkname'>....<L>. This way the user sees directly the context of the
input field to be filled in.
• Max.length: Maximum length of the variable value.
• Default value: Date, which is passed as value by default (see Section 5.2.5.2,
“Define default value for date fields”).
• Variable: Local variable or DataProvider of the model definition.
• Variable check : Different checks can be agreed for the field, which are checked
at runtime (see Section 5.2.5.6, “Check variable during application”). Allowed
characters are D(day), M(month) and Y(year). The property editor translates the
characters DMY (e.g. TMJ for German). Allowed separators are . / -
• column: Distance from the left edge of the dialog (in pixels)
• row: Distance from the top edge of the dialog (in pixels)
Image • File: Selection of an image from the file system.
• Field Type: Selection of a predefined set of permissions (see Section 5.2.2, “Model
properties”).
• Stretched: The size of the image may be changed (Yes/No).
• Position and size: column and row define the position from the dialog border (in
pixels). Width and height define the size of the image (in pixels).
M/TEXT Classic 6.26 39

Models in M/TEXT
5.2.5.1 Define default text
Under the Default Value property, fields can be preset with a value. When the model dialog is
opened, this is automatically displayed.
Option Explanation
Text Default value of the variable - either entered manually or as selection
from system variables *MT_ or data providers via .
Use text excerpt If you want to use only a part of the specified text, activate this
checkbox.
Start at The desired text excerpt starts at the characters entered here.
Length The desired text excerpt ends after the number of characters entered
here from Start at.
5.2.5.2 Define default value for date fields
A date value can be predefined for a date field under the Default value property. You can use the
Variable check property to define which date format the value should correspond to.
When the model dialog is opened, the value agreed here is automatically displayed.
Option Explanation
Via the checkbox the current date can be assigned
as default value. Via the adjacent input field a
constant value can be entered manually or via
a system variable *MT_ or a data provider as default
value.
Use text excerpt If you want to use only a part of the specified date,
activate this checkbox.
Start at The desired date excerpt starts at the character
entered here.
Length The desired date excerpt ends after the number of
characters entered here from Start at.
M/TEXT Classic 6.26 40

Models in M/TEXT
5.2.5.3 Define format
Input formats can be defined for different variables. This is done via the following dialog:
For the input field all attributes are available, for date field and memo field Read only
and Invisible.
Option Explanation
Text field Alphanumeric field (text only).
Numeric field Only numeric values can be entered.
Always changed The logic of the model is always run through even if no actual changes
have been made in the model dialog. It is sufficient if only one field of
the dialog is provided with this attribute for the block logic to be run
through to the .ECK.
For more information, see the reference "M/TEXT Classic
Commands" in connection with the .ECK control statement.
Read only Nothing may be entered in the input field because it is already
preassigned or the value may be taken from a previous model. In this
case, the value is displayed but cannot be edited or modified. To make
this clear, the mouse pointer changes over the field.
Configurable via the entry IMGHideProtFields=, section
[M/TEXT], see the reference "Serie M/ Configuration Files".
Password field When entered, only one '*' is displayed per character entered.
The input in the field is not checked.
Invisible The field can be made invisible. This functionality can be used in
combination with user rights.
Display in output format This option is only available if the Read only attribute is active
for the input field.
For these input fields it can be agreed here that in the editor the value
of the data model node is displayed in the defined output format (see
Section 6.5.4.2, “Format of the nodes”).
5.2.5.4 Define value list (list field, combo box, radio button)
The values for list fields and combo boxes can be drawn either from a database, from a data
model, or from a fixed localizable value list.
M/TEXT Classic 6.26 41

Models in M/TEXT
The static value list is defined in this dialog:
Option Explanation
Add new value.
Delete value from the list.
Localize value The value lists of the fields can be localized if desired (see
Section 5.2.6.2, “How are value lists localized in model dialogs?”).
Display text Activate the checkbox to be able to enter a display text. This text will
be displayed at runtime. Internally, however, the variable is managed
under the name of the value itself.
This option should not be used in connection with the field
type Editable, because manually set values do not allow a
reference back to the actual variable value.
By default, the display text is shown in the
document language. The display text can be
switched to the user language via the ini entry
UseUserLanguageInModelDialogs=true.
Default language The default language here is the interface language of M/Workbench.
The list also includes all languages for which a localization file has been
created (see Section 5.2.6.1, “Creating localization files”).
The option is only available if language files are defined.
The values for option fields appear directly in the model dialog and have no separate display text.
The values are entered manually via a dialog.
For each value, you can use an '&' in front of a character to indicate which abbreviation (e.g. <Alt
+ N> for '&Name') is used to give the value focus in the model dialog.
5.2.5.5 Insert global variable
The simplest method to insert global variables into a module dialog is to drag and drop them
from the variable view onto the dialog. In doing so, all settings of the variable definition are taken
over and can be adjusted via the properties.
Alternatively, global variables can also be inserted via a dialog.
M/TEXT Classic 6.26 42

Models in M/TEXT
1. To do this, click on .
The Global Variables dialog opens.
2. Select the variable for the dialog box you are currently editing and
3. confirm with OK.
If you check the question"Should the current input settings be adapted to the standard of
the global variable?", the variable check and description will be adapted according to the
variable definition (e.g. mandatory field and variable type).
5.2.5.6 Check variable during application
Variables can be checked during the application by the user under different aspects:
Option Explanation
Mandatory field The input field must be filled in.
Variable types Only the format corresponding to the selected variable type is allowed.
Only the following values allowed You specify certain values from which to choose.
For more information on check options, refer to the .CHK control instruction in the "M/
TEXT Classic Commands" reference.
5.2.6 Localization of the model dialogs
It is possible to localize the names and the value lists of the model dialogs. Normally, the
selection of the language displayed in the model dialog is done via the DocumentLanguage
metadatum and the definition and management of the language files for the resources is done
via project languages.
For more information, see Section 16.2.4.3, “Define and manage project languages”.
M/TEXT Classic 6.26 43

Models in M/TEXT
5.2.6.1 Creating localization files
Model dialogs can also be localized separately. Again, this means selecting the languages and
thus creating the corresponding translation files. These are then filled with the names and value
lists of the dialog in the further localization process.
1. Position the cursor on a model dialog or on an object that can be localized.
2. Select the menu command Edit - Add or Change Localization.
Alternatively, you can use the context menu in the dialog.
The Select localization dialog opens.
3.
Select a language via to select a language.
4. Confirm the selection with OK.
5. Repeat this process for each desired language.
A property file with the name <#model name>_<language abbreviation>_<country
abbreviation>.translation is then created for the selected language, which is filled with all the
names and values of the individual languages in the course of the module dialog definition.
The translation files for localization are stored in the file system under the corresponding
project, so they are not visible in the M/Workbench interface.
For further processing of the translation files see. Section 16.2.4.4, “How are the
localization texts translated?”
5.2.6.2 How are value lists localized in model dialogs?
Value lists can be defined for the objects list field, combo box and radio button. These value
lists can be localized. The option field is a special case in that the agreed values, like the labels,
also appear directly in the dialog, so that there is no separate display text.
M/TEXT Classic 6.26 44

Models in M/TEXT
1. Select property entries (value list) of the dialog object
2. click on it.
The dialog Entries (value list) is opened.
The following dialog is displayed for the option field:
3. Activate Localize value for list field and combo box.
4. To enter the translation texts, select one of the previously agreed languages in each case
and overwrite the previously entered values directly in the table.
5. The values entered here are saved in the translation files.
M/TEXT Classic 6.26 45

Models in M/TEXT
5.3 Generate model code
The model code editor displays all logical and formatting control statements as well as the
document text.
In general, the code of a model consists of the following three areas:
• Dialog definition: the definition is processed during the explain up to the .ETX statement to
build the dialog.
• Input checks: The area between .ETX and .ECK is processed following the OK in the dialog.
• Text formatting: This area is used for formatting the document (e.g. also executeFormatting
with .PGM Java).
• Long lines of code are not automatically wrapped.
• With automatic indentation of the code, there is greater clarity and errors are
avoided. (e.g. .IF text is something different than .IF text).
The creation of a new model implies the automatic creation of several .DSC lines. One
of these lines specifies the name of the current user. If you want to change this default
for privacy reasons, adjust it accordingly using the Window - User Defaults - M/TEXT Model
Designer, Defaults New Objects - New Model dialog.
5.3.1 Inserting any resources into the model
To insert resources into the model, select the resource in the Project Explorer and drag and drop
it into the model code.
M/TEXT Classic 6.26 46

Models in M/TEXT
In this way, for example, a reference to building blocks or graphics can be inserted into the
building block.
If the resource is located in another project, a project reference to the corresponding
project must be set via the properties. To do this, you can use the Search references
option in the context menu of the Project Explorer, where all references to the
resources in the model are displayed as a list in the Search view. Via Open reference
hierarchy you can see the referenced resources with all referenced subcomponents in
the view Reference hierarchy.
5.3.2 Inserting a model into a module
In the code editor, you can insert blocks into the model. To do this, select the Insert model option
in the context menu or use the <Ctrl + Alt + M> shortcut.
A dialog for model selection opens:
1. Select the desired model and confirm with the
2. confirm with the OK button.
3. If the model has forms, these are opened for parameter input before the model with the
parameters is inserted into the model code of the parent model.
• The Open model option in the context menu allows you to view and edit the code of
the referenced model.
• Via Window - User Defaults you can set how an error message about a model that
cannot be found is classified.
The values of the model must be specified in the code.
M/TEXT Classic 6.26 47

Models in M/TEXT
5.3.3 Adding code statements via properties
For command lines, information is displayed in the properties view. You can also edit and delete
the values of these command lines via the properties.
The display of command properties is only available if the command does not contain a
variable.
5.3.4 The syntax tree to the code
In the view Syntax tree (Window - Display view...) you get an overview of the model code.
Double-clicking on one of the elements in the tree highlights the corresponding area in the code
window of the model.
5.3.5 Code completion during input
In code and source code, a code completion is available for completing the code, which
adapts itself in each case to the code already entered in the line. For example, when specifying
data models under .USES, the individual nodes of the data model are also offered via code
completion.
In the following the most important functions of the Code Completion are listed individually.
5.3.5.1 Code Completion for statements
• Press <Ctrl + Space> to complete the instructions.
If you type '.E' in the code and then press <Ctrl + Space>, the following popup window
will open with all instructions starting with '.E'.
M/TEXT Classic 6.26 48

Models in M/TEXT
You can use the user preferences to set whether obsolete statements from earlier
M/TEXT versions should also be displayed and whether unique suggestions should be
inserted automatically(Window - User preferences - M/TEXT - Source editor - Input help).
5.3.5.2 Code completion for variables
For display of global variables, press <Ctrl + Space> twice within the model code to get a
suggestion list of global variables.
For the display of all variables, type an asterisk and press <Ctrl + Space> once.
You get a selection list with
• local variables incl. description of the block dialog box,
• local variables that have already been used in the model,
• global variables that have already been used in the test document,
• global variables, which are defined for the current and all dependent projects in the data
dictionary and
• system variables.
5.3.5.3 Code completion for accessing data
To display the data available in "embedded objects", type $ and press <Ctrl + Space> once.
You will get a selection list with
• the data of the user logged in at runtime and
• the data fields of the data models available in the model.
Data fields and models can also be transferred from the Data Models view to the code
via drag and drop.
For more information, see Section 6.3, “Data mapping: development and runtime”,
Section 6.2.2, “The data model” and the reference "M/TEXT Classic Commands" under
the .USES statement.
M/TEXT Classic 6.26 49

Models in M/TEXT
5.3.5.4 Code completion for standard statements and
formatting templates
The templates for default instructions and formatting templates can insert a predefined code
sequence or perform formatting of a selected text.
The templates listed here correspond to the default. You can use the user defaults to
customize the list for your own needs (see Section 5.3.8.1, “Source code editor: Define
code templates”).
• Press <Ctrl + Space> three times to get a suggestion list of all defined templates.
Instruction Explanation
Module description A .DSC line with current values is inserted into the model.
.DSC
.DSC Created on: 02.08.2011 13:31:50
.DSC Created by: Hare
.DSC Project: Documentation
.DSC Path: Models#Concept.mtxm
.DSC..........
Function key The following lines are inserted to check the function key.
IF *MT-PFKEY='button'
.END
In the blank line you define the key assignment of the specified function key or
ENTER (OK) or ESC (CANCEL).
Inline plain text model The markers for plain text models are inserted. You insert the text between
them.
.PLAINTEXT
.PLAINTEXT END
For more information, see Section 5.1.2, “Plain text models (model
type PLAIN)”.
Variable check An .IF statement for checking a dialog box is inserted.
M/TEXT Classic 6.26 50

Models in M/TEXT
Instruction Explanation
Enter the variable name and value and agree on the text to be output if the
value does not match the one specified here, i.e. the condition is not met.
.IF *01=
.MSG *01,Please enter a value.
.END
If the input field for *01 is empty, a message will prompt the user to enter a
value. Without specifying another variable, the cursor remains in the input field
for *01.
Table A .TABLE definition is inserted.
The cursor is positioned in the definition of the first cell.
Bookmark Select a word or text passage in the code and choose the bookmark from the
list of code templates.
<I>Bookmark<L>
Bold / Underlined / Italic / Select a word or text passage in the code which will be output and choose the
Inverse / Strikethrough / desired formatting. Appropriate formatting instructions will be inserted before
Subscript / Superscript. and after the selected text.
<F>Letter date<N>
Graphics A .GRF output statement is inserted. At the same time, the Form tab is displayed
for defining a form.
5.3.5.5 Code Completion for model name.
1. Enter the beginning of the model name, but at least the model character (#).
2. Press <Ctrl + Space>.
3. A suggestion list of all model names in the current project and in dependent projects
opens.
M/TEXT Classic 6.26 51

Models in M/TEXT
5.3.6 General functions in the model code editor
In the model code editor, general functions are available via the context menu, shortcuts and, to
some extent, the toolbar.
Some less common functions are explained in the following subsections.
5.3.6.1 Commenting out lines of code
It is possible to comment out selected lines using a shortcut - and also to undo this action.
<Ctrl + 7> The selected lines are commented out. To do this, a .DSC is placed in front of the
lines.
<Ctrl + /> The .DSC statement in front of the selected lines is deleted.
5.3.6.2 Navigating in the model code
There are several ways to navigate within the model code.
Function call Explanation
Navigate - Last machining <Ctrl + Q>
position
Navigate - Start of block <Alt + Image ↑> This statement includes the following
functions:
Navigate - end of block <Alt + Image ↓>
• For .IF, .WHILE, .FOREACH, .WITH, it
jumps to the corresponding .END - and
vice versa.
• In tables, it jumps
from .TABLE, .TABLEHEADER, .ROW,
and .CELL to the associated end or
beginning of the element.
• For .STK n, it jumps to .STK END or to
the following .STK statement.
In all other cases, the
algorithm tries to find the next
open .IF, .WHILE, .FOREACH, .WITH,
or .END - so it jumps from the middle of
the current block to the beginning or end.
Navigate - Go to line <Ctrl + L> You can enter the desired line number in
the subsequent dialog.
5.3.6.3 Bracketing of related statements
For greater clarity, statements that belong together are grouped together within the code.
This applies, for example, to .IMG statements of a model dialog, .GRF statements of a
form, .IF- ... .END conditions.
M/TEXT Classic 6.26 52

Models in M/TEXT
By default, a block of graphic statements is displayed as follows:
You can see from the plus symbol before and the dialog symbol after the instruction that a code
section is collapsed here.
If you move the mouse over the instruction, the beginning of the bracketed text is displayed in a
box:
You can see from the line numbering how many lines there are in the bracketed text.
If you click on the plus symbol, the entire code text is displayed:
The plus symbol is converted into a minus symbol, which you can use to collapse the code area
again.
5.3.6.4 Open declaration
The Open declaration option in the context menu or <F3> opens or displays referenced resources
or definitions.
The affects the following declarations:
M/TEXT Classic 6.26 53

Models in M/TEXT
• Modelnames and their occurrence in the .ALI, .BOT, .BSM, .INC, .NEW, .TOP, .SECTION header,
footer, watermark, LAYOUT watermark commands.
• data models and their occurrence in the
commands: .USES, .WITH, .FOREACH, .IF, .WHILE, .SERIAL
• resource names in the commands: .IMAGE, .GRF Image, .SECTION attachmentUrl
• paragraph styledefinition: .PAR style, .STYLE layout, .TABLE, .CELL parStyle
• fonts from mtext.conf.xml: .FON, .PAR font
• labels: .GOT
Examples
1. Position the cursor on the style parameter of the .PAR command.
<F3> or Open declaration display the properties of the paragraph style definition:
2. Position the cursor on the SERIF parameter of the .FON command.
<F3> or Open declaration open the mtext.conf.xml and jump to the font
definition:
M/TEXT Classic 6.26 54

Models in M/TEXT
5.3.7 Further support for code input
There are different forms of support for entering model code, e.g. configuration of text editors,
specific error hints, color highlighting, etc.
5.3.7.1 Configuration of text editors
Many text editor settings for code entry are configurable. To open the User Def aults dialog, select
User Defaults from the Window - User Defaults - General - Editors - Text Ed itors menu or from the
context menu of the model code.
The most important functions are listed below.
5.3.7.2 Error messages in the code
Already during the code input an automatic syntax check takes place in the background.
If it finds an error, you can recognize the position of the error by the red 'x' to the left of the
incorrect statement, which is also underlined in red.
The Quick Correction option in the context menu of the code editor provides you with
suitable correction suggestions.
Within the user preferences(Window - User preferences - General - Editors - Text editors -
Annotations) you can specify the type of the hint.
5.3.7.3 Highlight occurrences in the code
In the model code you can highlight all occurrences of the terms on which the cursor is currently
positioned. To do this, select Highlight occurrences in the context menu or the icon in the toolbar.
The function remains active until you close the code or deactivate it by clicking the icon again.
• The characters '$' and '*' at the beginning of words are allowed.
• The characters '-' and '.' are allowed at the beginning of the word and also within the
word.
This way variable names and data model expressions are recognized as 'word', so the function
can be used for example to get a quick overview of all occurrences of variables in the model.
The way words are highlighted can be configured in the user preferences(Window - User
preferences - General - Editors - Text editors - Occurrences).
5.3.7.4 Inserting a line tab
A line tab is inserted into the model code as follows: <nn>.
M/TEXT Classic 6.26 55

Models in M/TEXT
Use nn to enter the position of the tab.
For compatibility reasons, the line tab can also be entered in the form '<nn'.
5.3.7.5 Display line numbers
Using the Window - Preferences - General - Editors - Text Ed itors command, you can set whether
line numbers are displayed in the model code.
5.3.7.6 Marking of changes
Changes in the code are marked with a pink bar on the left margin. Additionally inserted lines are
marked with a gray bar on the left margin.
The marking disappears as soon as the code is saved.
5.3.7.7 Entering special characters (Unicode and ASCII)
Unicode and ASCII characters can be entered according to the pattern <Annnn>, which M/TEXT
converts in the editor.
Characters Coding for print output
Semicolon ( ; ) <A003B>
Number sign / hash sign ( # ) <A0023> (only required at the beginning of a line)
underscore ( _) <A005F>
Circumflex accent / roof hook ( ^ ) <A005E>
5.3.7.8 Tooltip to referenced models.
If you hold down the <Ctrl> key and hover over the name of a referenced model, the description
(that is, the first .DSC line) of the model is displayed.
5.3.8 General settings for the source code editor
In the user preferences area(Window - User preferences - M/TEXT - Source editor) you can define
settings for the source editor on four tabs.
M/TEXT Classic 6.26 56

Models in M/TEXT
• Code templates: Templates for small code units, e.g. for formatting or checking text units.
• Input help: In which cases should an input help (code completion) be offered?
• Colored syntax display: Individual design of the various syntax elements.
• Markers: Marking of obsolete or incorrect statements.
5.3.8.1 Source code editor: Define code templates
Some predefined templates are displayed in the table. The dialog can be used to create, edit,
delete and restore templates. To open it, select(Window - User defaults - M/TEXT - Source editor -
Code templates).
Restore refers to the default value of the currently selected template. The Restore default
value refers to restoring all user defaults to the default value as it is in the default-
templates.xml, reactivating e.g. also deleted templates.
Creating a new template via the Newbutton includes the name of the code template, the
description as well as the syntax that will be inserted into the code via this template:
M/TEXT Classic 6.26 57

Models in M/TEXT
Various system variables are available via the Insert Variable button:
In code templates, data providers cannot be used. Newly created code templates that include
data providers will not be saved. If a data provider is added to an existing code template, the
code template will be deleted.
5.3.8.2 Source code editor: Arrange input help
When entering source code, suggestions for instructions are made in the editor. You can use the
user defaults to agree whether previously valid instructions should also be suggested here.
To open the input help, select Window - User defaults - M/TEXT - Source text editor - Input help from
the menu.
Option Explanation
Display obsolete instructions If desired, the
instructions .COL, .STR, .STF, .EST, .OR, .ORN, .NOT, .IFN, .AND, .ANN that
are not further recommended are also displayed in the instruction list
of the code input.
Automatically insert unique Once a statement is unique, it is automatically inserted completely into
suggestions the code (Code Completion).
For more information, see Section 5.3.5.1, “Code Completion for statements” and
Section 5.3.8.4, “Source code editor: Markers”.
M/TEXT Classic 6.26 58

Models in M/TEXT
5.3.8.3 Source code editor: colored syntax display
By default, the individual syntax elements are set off from each other in color:
Lines of code Color
.DSC lines (descriptions) light gray (and italic)
Statements and their parameters Blue
Texts and variables in the text Black
In addition, when you place the cursor over variables, they are highlighted in color for this and all
other occurrences of the same variable in the document. They are then displayed in a bar on the
right edge of the editor as small colored strokes that act as links to the corresponding places in
the source text.
These settings can be changed and also refined via the user preferences by selecting Window -
User preferences - M/TEXT - Source text editor - Colored syntax display.
5.3.8.4 Source code editor: Markers
Certain discrepancies in the source code are marked in the left frame of the source code window
and listed in the view Errors.
These include:
• obsolete or no longer supported statements (see also Section 5.3.8.2, “Source code editor:
Arrange input help”),
• data models not declared in .USES,
M/TEXT Classic 6.26 59

Models in M/TEXT
• individual statements that are deliberately or accidentally not terminated with <statement>
END.
These include the following
statements: .TEXTFRAME, .TABLE, .TABLEHEADER, .ROW, .CELL.
• as well as the use of resources with deprecated markings.
In each case it is configurable whether these events should be marked as error warning
or simply information or listed in the error list.
5.4 Model overview
The definition of the models is summarized in a separate overview.
Click on the Overview tab below the model definition to open it.
M/TEXT Classic 6.26 60

Models in M/TEXT
Localization of models
In the overview, it is possible to add a localization for individual elements via to add a
localization:
• in the Display area: designation in the user view, description in the user view
• in the Document structure area: designation (if different), icon in front of the
designation (icon and color)
• in the Module insertion dialog area: Short note and preview text
General information about localization in M/Workbench can be found at
Section 16.2.4, “Localization of the M/TEXT user interface”.
5.4.1 Explanation of the model overview
Option Explanation
Display
Name in user view Model name as it is displayed in the block search dialog at runtime.
M/TEXT Classic 6.26 61

Models in M/TEXT
Option Explanation
The title can be localizable.
Description in user view Block description as it is displayed in the block search dialog at
runtime.
The description can be localized via localizable.
Document structure
Displayed In the M/TEXT Editor, the description and icon of the model are
displayed in the document structure.
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
Description (if different) Here you enter the description of the model that is displayed in the
code under .DSC DPY. In the M/TEXT Editor, this description of the
model is displayed in the document structure.
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
The description can be localized via can be localized.
Icon in front of the description Here you can use the Select Icon dialog to select the graphic to be
displayed before the model name in the document structure (.DSC GUI
MODELINFO icon).
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
Text color Use the Select Color dialog to specify the font color for the model name
in the document structure (.DSC GUI MODELINFO Color).
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
Use in document
Restricted insertion It is possible to restrict the use of models so that they occur only
once at most in the logical or physical document. At runtime, the
model insertion dialog of the M/TEXT Editor adjusts the list of available
models accordingly.
• None: By default, the model can be inserted into a document any
number of times.
• Once in document: The model may only be inserted once in a
physical M/TEXT document.
• Once in logical document: The model may be inserted only once in
a logical M/TEXT document (In a physical M/TEXT document a new
logical M/TEXT document is started by setting the pageNumberStart
parameter for .SECTION to 1 ).
The selection is stored in the code.
Example:
.MODEL type=NORMAL singleton=physicalDocument
title='Data change address'.
M/TEXT Classic 6.26 62

Models in M/TEXT
Option Explanation
This property only influences how often a user can set a
model in a document via the model insertion dialog. If the
model is also used as a sub-module in other models or is
additionally set in the document by resolving such a model,
this is not taken into account. The check only takes place
during insertion via the model insertion dialog, but not
during formatting (see Section 7.2.5.2, “Define details of
document template elements”).
May be resolved If you select No (empty checkbox), the model cannot be resolved in the
document. The .NGT statement is set in the model code.
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
May be deleted If No is selected (empty checkbox), the model may not be deleted from
the document. The .NDL statement is set in the model code.
This setting can also be made in the general block properties
(see Section 5.2.2, “Model properties”).
Block insertion dialog
Short note
Via localizable text to be entered manually for information about
the model content.
In the M/TEXT Editor the text is displayed in the Insert model dialog of
the M/TEXT Editor.
Preview text Preview of the block text that is displayed in the block insert dialog at
runtime. The preview reflects the text entered here, so formatting is
not taken into account.
Tips:
• If you want the same font to be displayed in the preview
as in the model, specify this in the serie_m.ini under
theModelPreviewFont entry.
• The preview for the module insert dialog can be localized
via localizable.
Test settings
Test document
Here you can specify via which data binding is used as test
document for the live update and for debugging during the model
development (see Section 5.5.1.1, “Assign test document”).
Test case A data binding can be combined with different test cases.
Debug ... You can start a debug run - either in explain mode or in page view. The
debug process is followed in the Console view.
Global variables used
List with description and path of global variables used in the model
from the data dictionary.
Resources used
All the blocks that are inserted in the model - as well as the blocks that
are included in these blocks.
Dependent resources
Resources in which the current model is included.
M/TEXT Classic 6.26 63

Models in M/TEXT
5.4.2 Special views related to the model definition
• In the Syntax Tree view(Window - Display View - Syntax Tree), the individual elements of the model
are displayed in a tree view. Double-clicking on one of the elements selects the corresponding
position in the model in the code and in the dialog view.
• Errors in the model definition are listed in the Errors view(Window - Display view - Errors).
• Eclipse's Tasks view lists tasks to be completed or code to be corrected. These are previously
defined in a model using the .TODO <text> or .FIXME <text> control statements. You open this
view via the menuFFenster - Display view - General - Tasks.
5.5 Test document and live update function
To facilitate model development, you can use a test document with the model. This is displayed
during development in an editor identical to that of the runtime environment (M/TEXT editor).
The Synchronize button in the test document immediately shows the effect of changes to
resources in the document.
5.5.1 Prepare live update
The test document for the live update function can be created separately (see Section 3.2.1,
“Creating a document”) or from the overview of the model (see Section 5.5.1.2, “Creating a test
document from the overview”). When creating a test document from the overview, the model
is automatically added to the document; when creating the document separately, you must
explicitly add the model.
If you do not create or agree on a test document for testing the model, the default test
document for the project is used - if defined. This is defined in the project properties.
5.5.1.1 Assign test document
After defining the document, it is assigned to the model in the model overview as a test
document (see Section 5.4, “Model overview”).
1. Open the model and the
2. the Overview tab.
3. Select the desired test document from the current project or a referenced project in Test
document via Browse.
5.5.1.2 Creating a test document from the overview
You can also create the test document from the overview of the model.
M/TEXT Classic 6.26 64

Models in M/TEXT
• To do this, click on the Test document link.
The Wizard for creating a new document is started and the document is opened for editing in the
editor. The model to be tested is inserted directly into the document.
For more information on creating a (test) document, see Section 3.2.1, “Creating a
document”.
5.5.1.3 Use standard test document
For each project, a default test document can be defined in the project properties. This
document is used if no separate test document has been assigned to a model, a form module or
a plain text model.
This test document is used for explain, preview and print - each in test or debug mode.
The model overview looks as follows:
5.5.1.4 Output test document via OMS destination
To test documents that are to be processed in an M/OMS stack, the document can be sent
directly from the editor to an OMS destination. For this purpose, the Send to M/OMS (server:
"servername") option is offered via the icon in the toolbar.
The following requirements must be met:
1. An OMS destination must be defined in the M/TEXT configuration file mtext.conf.xml,
which uses the M/OMS postprocessor (see section "Destination OMS" in the manual 'M/
Workbench for M/TEXT - Administration and Configuration').
2. A server descriptor for connecting to the M/OMS server must be available.
By default, the same connection settings are used as for the M/TEXT client.
Alternatively, other settings for a separate test environment can be made via
the connection settings (see section "The *.serverconfig file" in the manual"M/
Workbench for M/TEXT - Administration and Configuration").
3. The M/OMS client plugin for this feature must be installed (\workbench\features\de
.kwsoft.moms.client.feature).
The procedure for this is described in the section "Configuring software updates"
in the manual "M/Workbench for M/TEXT - Administration and Configuration". Select
M/OMS client support in the Workbench-UpdateSite under Workbench.
M/TEXT Classic 6.26 65

Models in M/TEXT
4. The server connection must be established (view Server: select server and connect via
double click or context menu).
Output of serial letters via OMS
Here only the first document is output.
5.5.2 Perform live update
The live update is used to create or edit models. The juxtaposition of the model code and the test
document makes it possible to track the changes in the code directly in the document.
1. Open the model and the associated test document.
2. Drag the window and the document window with the model code side by side.
3. Following a change in the code, activate the document view and
4.
click on the live update icon .
In this way, you can, for example, design documents in detail using building blocks without any
detours, and you can coordinate the formatting of the building blocks used directly.
5.6 Static models
Blocks with constant content can be defined as static blocks in the .MODEL statement with the
static parameter.
.MODEL type=NORMAL|FORM|PLAIN static=true
Static blocks are stored in the resource cache during the first formatting run and this "Initializer
Document" is referenced when the block is used again, so it does not have to be formatted
again.
In the MFD (M/TEXT Finalisable Document) file, this "Initializer Document" is linked like an image.
For the AFP output format, an overlay is created from it, and for the PCL output format, a macro
is created and embedded once as a resource in the print data stream.
M/TEXT Classic 6.26 66

Models in M/TEXT
This means that there is a significant performance gain for both formatting and rendering.
• Static models must always start on a new page, but may cover several pages.
• The formatting of the static model is independent of the actual document. This
means, for example, that consecutive page numbering over the entire document
is not possible. Also the fonts and style definitions used in a static module must be
defined in the module itself or in the #DOCUMENT_DEFAULTS used. The static model
cannot use definitions from predecessor models.
• The last page of an output from a static model can additionally be printed from the
document. This means that individual document text can follow, for example, or a
(otherwise static) form can be filled out individually using graphical instructions.
A complete document consists of
• an individual cover letter
• a return form and
• general terms and conditions of business of several pages
M/TEXT Classic 6.26 67

Models in M/TEXT
For the preparation of the return form for the direct debit mandate, two modules are
combined in the direct debit model:
• The first model generates the static form and is defined with static=true.
• the following module, which starts on the same page, inserts the individual insurance
number of the current policyholder via graphical statements.
M/TEXT Classic 6.26 68

Models in M/TEXT
The styles used are defined in the #DOCUMENT_DEFAULTS of the project, so that the
form can be formatted independently of the definitions for the overall document.
• The formatting of the general terms and conditions is done completely by a model
AGB defined as static, which has its own layout with its own page count.
M/TEXT Classic 6.26 69

Models in M/TEXT
This model can also be formatted independently, since the styles used are defined
directly in the model.
5.7 System models
This chapter describes the system models #DOCUMENT_DEFAULTS, #SGNEND and #done.
5.7.1 #DOCUMENT_DEFAULTS and #SGNEND
The #DOCUMENT_DEFAULTS and #SGNEND are system models that are automatically executed
at the beginning and end of each document if they are available at the top project level.
The #DOCUMENT_DEFAULTS model is therefore suitable for layout and style definitions, for
example, which are then available in every document of the project.
M/TEXT Classic 6.26 70

Models in M/TEXT
The #SGNEND model is usually used for end-of-document checks or for attaching enclosures.
Both models are attracted by the system and are not entered during template creation or in the
editor. Therefore they are not visible in the code completion or in a model search tree.
The #SGNEND model is only run in format mode, not in explain mode. Therefore no
metadata can be set in #SGNEND.
5.7.2 #done - Done models
The done models available in the document are all models whose naming convention matches
the #done.STATUS.Suffixscheme and where the STATUS part of the name matches the current
document state ( State metadata value). For example, in a document with New status, all
done models defined in the current or a referenced project and whose name is #done.New.01,
#done.New.End, #done.New. anySuffix... are available.
The execution of these models is triggered by the user via buttons in the editor, which are
automatically created by the system. Done models with the onclose suffix are automatically
executed when the document is closed, so the execution of these models is not triggered by a
button.
M/TEXT Classic 6.26 71

Models in M/TEXT
The execution of done modules puts the document into explain mode, i.e. when these modules
are executed (regardless of whether the modules have dialogs or not) metadata can be set or
changed on the document. Based on this metadata, the further processing of the document can
then be controlled, e.g. an assignment to certain users, release, determination of the print path,
selection of enclosures, etc.
For more information, see Section 15.1, “Implementation”.
After execution of a done module, the document remains open if a) an assignee is set on the
document and this does not change with execution of the done module or b) if the close=false
parameter is set via the .DONEMODELOPTIONS command in the module. In all other cases the
document is automatically saved and closed.
A shortcut can be defined to execute a done model. See section ".DSC GUI MODELINFO"
in the manual 'M/TEXT Classic Commands'. There you will also find a list of the shortcuts
that are not available.
5.7.2.1 Application examples
This chapter contains application examples for system models.
5.7.2.1.1 Example 1: Flow control
A document may only be printed if it has been approved by the supervisor.
This example can be found at Section 15.2.1, “Example 1: Document requiring
approval”.
5.7.2.1.2 Example 2: Final processing
The output channels of a document are to be predefined on a template-specific basis. The user
should be able to change the output channels in the document.
This example can be found at Section 11.4.2, “Example 2: Template definition with
output channels”.
5.7.2.1.3 Example 3: Enclosures
The requirement
Predefined enclosures are to be printed with the documents created on the basis of a specific
template. The user should be able to deselect these enclosures or select other enclosures
additionally.
The implementation
The following elements are prepared:
M/TEXT Classic 6.26 72

Models in M/TEXT
• In the file project.metadata there is a user-defined folder enclosures as multiple nodes with
the metadata name(text), model (text) and print (Boolean), which are taken over into the
document.
• There is a model #SGNEND which includes the print modules for the enclosures at the end of
the document.
1. In the template
• the Status metadate is set to Created and
• the enclosures available for the template are defined.
M/TEXT Classic 6.26 73

Models in M/TEXT
2. A #done module is created for the Created status, which displays the name of the enclosure
and the associated Print metadate in the Changeable dialog.
The #done .Created.Enclosures model is created with the icon icon in the editor toolbar.
When the model is called, a dialog with the available enclosures is opened. The user can directly
change the Print metadate, which decides print/not print in the #SGNEND model, by setting/
unsetting the option.
After closing the dialog, the document remains open due to the DONEMODELOPTIONS set in the
model.
M/TEXT Classic 6.26 74

Models in M/TEXT
5.7.2.1.4 Example 4: Check for not allowed content
The request
The document should only be closed if it does not contain any of the words defined as not
allowed in the mspell.exception file.
The implementation
The following elements are prepared:
1. In the template, the Status metadate is set to Created.
2. A model #done.Created.oncloseis created, which checks the input in the editor via the
BlacklistViolationmetadatum.
By setting DONEMODELOPTIONS save=false and close=false, the document is not automatically
saved by the system and remains open for the necessary changes.
5.8 The model search tree
In model search trees, models are compiled for concrete work situations so that they are offered
to the users in the document for selection in a context-related and structured manner. The
provision can take place both statically and dynamically via the metadata assigned to the models.
In a project, exactly one model search tree modelsearchtree.mst can be defined, which is not
combined (merged) by the system with the search trees from referenced projects. However, in
order to offer the users in the current search tree also blocks from search trees from referenced
projects, these search trees can be included as reference in the current search tree.
5.8.1 Define model search tree
1. Select a project in the project explorer and choose in the menu and context menu: New -
Other...- M/TEXT application design - model search tree.
The Wizard for creating a model search tree opens.
All projects of the workspace are listed for which no model search tree has been defined
yet. If you have previously selected a project without a model search tree, it is preselected.
If it already has a model search tree, you will be prompted to select another project.
M/TEXT Classic 6.26 75

Models in M/TEXT
2. Click Finish.
The model search tree editor opens.
5.8.2 The model search tree editor
The model search tree editor is used to define folders and assign models to the folders.
On the left, you define the folders of the model search tree. The root folder always takes
precedence.
On the right, you select the models for the individual folders of the model search tree either
dynamically or via specific selection.
5.8.3 Definition of the folders
The folder structure can be freely defined according to the requirements.
To do this, select the folder and click in the Description column next to the folder name. An input
field opens and you enter the description.
Localization of folders in the model search tree
The title and description of the folders can be localized.
• The localization of the title is done either in the dialog when creating the new folder
or via <F2> and .
•
For localization of the description click into the description field and select .
M/TEXT Classic 6.26 76

Models in M/TEXT
5.8.4 Assignment of models to folders
The assignment of models to the individual folders of the model search tree is done either
dynamically via metadata or via the direct assignment of concrete models.
5.8.4.1 Dynamic model selection via metadata
If the option Generate subfolders and model list automatically is set, model metadata defined as
searchable can be specified, via which the models are dynamically compiled.
The sequence in the Metadata Hierarchywindow results in the folder structure generated by
the system in the current folder for the search tree. The names of the folders in the search tree
are formed from the respective values of the metadata in the building blocks.
For more information on the structure of a hierarchical search tree and the
prerequisites, see Section 11.4.3, “Example 3: Structured search tree (hierarchical
metadata)”.
The option Leave folder empty (suppress display of contained resources) causes models to be
displayed only within the folders in which they are located during model selection at runtime. By
default, all models located within a folder are displayed at the same level as the folder.
A metadata query can be used to restrict the display to specific metadata values.
M/TEXT Classic 6.26 77

Models in M/TEXT
5.8.4.2 Adding models directly
If the option Assign blocks manually (statically)is activated, the blocks included in the
Blockswindow section are permanently assigned to the defined folders.
If one of these models is deleted in the system, it will still be listed in the model search
tree editor with the Not available flag and may have to be deleted manually.
M/TEXT Classic 6.26 78

6. Integrating data (data models,
data mapping)
6.1 Overview
Data mapping organizes the integration of data from specialist applications into M/TEXT
documents. Any data is taken from specialist applications, integrated into the text service
via predefined mappings and data models, inserted into documents via modules, document
templates or directly and output on freely selectable media.
Since the integration into specialist applications takes place in the sense of service-oriented
architectures, the specialist application does not receive any knowledge about the internals of
the text service. When communicating with the text service, the information exchanged is limited
to the underlying data (usually XML data streams), the desired document type, and the desired
operation. The knowledge of how the document is created from the data, which templates and
text models are used in it, and how these access the data is managed exclusively by the text
service and is not transported into the specialist application.
Today, the provision or transfer of data from the specialist application to the text service takes
place primarily in the form of XML data streams. In terms of decoupling, the specialist application
does not provide the actual data sources (databases). Rather, the required data is offered in a
neutral, independent form. This applies to many of the standard specialist application systems
offered on the market as well as to customer-specific in-house developments. Ultimately, the
data supplied by Web services also represents XML data streams.
It is possible to split extensive XML data streams. For more information, see Section 6.9,
“Data splitting”.
Within the framework of M/Workbench, the necessary design tools are available for recording
and suitable processing of the data.
6.2 The individual components
The following individual components enable comprehensive data mapping:
• Data
• Data model
• Mapping
• Integration in text models
• Integration in document templates
• Data bindings
Data models, mappings and data bindings are managed in M/Workbench projects and are
therefore transferred to the server via repository synchronization like other resources.
M/TEXT Classic 6.26 79

Integrating data (data models, data mapping)
6.2.1 The data
Normally, customer data is transferred to the M/TEXT Java API in the form of XML data streams
- regardless of the data source in the specialist application or WebService from which the data
originates.
As input for the development of the data models in M/Workbench, an XSD file is
sufficient, from which the structure of the XML files that are passed at runtime can be
read. For test purposes, however, XML files filled with data are more appropriate.
The XML data stream for data mapping includes the actual data, the document type (data
binding) and, if desired, parameters for targeted mapping.
6.2.2 The data model
Data models represent an abstract view of the data, independent of the data sources,
that defines the structure and fields of a particular set of data. A designer is available in
M/Workbench for the development of data models.
In the data model, hierarchical models with single assignments (e.g. invoice number), repeating
structures (e.g. invoice items) and nesting (e.g. invoice texts per invoice item) can be mapped and
processed. The granularity and number of data models can be freely defined.
Data models are subject to activation, but do not have to be referenced from projects; they can
be used in all projects of the workspace.
Data models are used in document templates, text models, etc. At runtime, they are filled with
the concrete data from the data source via mappings and stored as a data model instance in the
document. Since the data model instance is stored under a unique name, the same data model
can be used multiple times in the document (e.g. one data model address for customer and
supplier).
Because data models can be combined, it is recommended to work with several small
models rather than a few large ones for greater flexibility.
For more information, visit Section 6.7, “The data binding” and Section 6.5, “Definition of
data models”.
6.2.3 Mapping
Mapping assigns selected data from the data source to specific data fields in the data model, so
that mapping the data ensures that the data models are independent of the structure of the data
in the data source.
Data sources, mappings and data models can be freely combined.
Two forms of mapping are available, simple mapping and complex mapping. Which variant is
used depends on the complexity of the data structure in the data source and the requirements
for the mapping rules. The simple mapping is done in M/Workbench using a corresponding
editor. However, if the mapping rules are complex, XSL stylesheets can also be used as mapping.
These can be created in M/Workbench with stylesheet editors available on the market and
managed in projects just like the simple mappings.
M/TEXT Classic 6.26 80

Integrating data (data models, data mapping)
For more information, see Section 6.6, “Definition of mappings”.
6.2.3.1 Parameters for data selection
In addition to the data, the calling application can also provide parameters that can be used in
the mappings to select the correct data elements.
Parameters are used when a data source contains several elements of the same type, but only
one is to be considered in the current context (e.g., to select from many customer addresses
contained in a data source the one of the customer currently to be processed).
For more information, see Section 6.6.6, “Further tabs for the definition of a data
mapping”.
6.2.4 Integration into text models
Text models access data via mappings and data model instances.
The interposition of mapping and data model ensures that the models are independent of the
structure of the data sources. Thus, they do not have to be adapted if the structure of the XML
data streams changes or new ones are added.
Thus, the models can be reused in different data contexts.
For more information, see Section 5.3.5.3, “Code completion for accessing data”.
6.2.5 Integration in document templates
Document templates serve as the basis for creating documents. They contain the models that
are to be included in the new document.
If documents are created in the context of data mapping on the basis of transferred data, it may
be necessary for document templates to be subject to a certain dynamic, i.e. the inclusion of
modules in the document depends on the current data situation. This is the case, for example, if
modules are only to be included if data fields have certain values or if modules occur more than
once.
For more information, see Chapter 7, document templates.
6.2.6 Data Binding
A data binding is defined for each dynamic document template.
This binds the document template to data sources by specifying for each document template
which data sources and which mappings are used and how the resulting data model instances
are named.
M/TEXT Classic 6.26 81

Integrating data (data models, data mapping)
An editor is available in M/Workbench for creating data bindings.
For more information, see Section 6.7.1, “Creating a data binding”.
6.3 Data mapping: development and
runtime
Development of the components for data mapping:
At runtime, the data models used by text models or document templates to access data are first
provided with the current data via mapping (instantiation) and then inserted into the document
as a data model instance (embedding).
Data model instances can also be subsequently assigned to existing documents.
6.4 Data sources
Data sources are the input XML files used in the data bindings. Usually, internal data source
objects are used when creating a data binding.
An external or standalone data source object is only needed if the data source is to have its
own metadata associated with it. Using this metadata, the customer application can analyze the
M/TEXT Classic 6.26 82

Integrating data (data models, data mapping)
data sources defined and required for a data binding via the API. In addition to the data source
name, further information can thus be returned that enables the calling application to obtain the
correct data. External data source objects are used primarily in the development of generic data
retrieval modules.
6.4.1 Defining external data sources
A Wizard is provided to define an external data source. Proceed as follows:
1. Select a project.
2. From the menu, select File - New - Other... - M/TEXT Data modeling - Data source or in the
context menu New - Other... - M/TEXT Data modeling - Data source.
3. Enter a container name or select it via Browse.
4. Enter the name of a new data source and confirm with Finish.
The data source editor opens.
Under Metadata, all metadata of the current project or linked projects are displayed for which the
use Data source was selected when defining the metadatum.
For more information on the metadata definition, see Section 11.3, “Custom metadata”.
Use VALUE here to adjust the metadata so that the information required for data selection is
returned to the application.
6.5 Definition of data models
Data models are defined in M/Workbench using a designer.
M/TEXT Classic 6.26 83

Integrating data (data models, data mapping)
Here, the structure and the fields of a certain group of data are defined. You can freely define
which structure the data model assumes and what the field names are called, completely
detached from the structures in the real data sources (XML input files).
A data model to hold data of a policyholder should consist of address data and a list of
contact data. When defining the data model, the contact element that occurs multiple
times is included only once and given the Multiple property. When using the data model
later, it is possible to iterate over all elements of the contact list.
6.5.1 Create a data model
1. Select the project.
2. Select New - Data model in the context menu or File - New - Other... in the menu. - M/TEXT
Data modeling - Data model.
The Data Model Wizard opens:
The previously selected project is suggested as the container.
3. Define the name of the data model.
M/TEXT Classic 6.26 84

Integrating data (data models, data mapping)
4. Click Finish to open the data model editor for defining the data model.
6.5.2 Designing a data model
The individual elements of the data model are called nodes.
The root node of the data model carries the name of the data model itself. All other nodes and
structures are subordinated to it.
The data model nodes can be expanded and collapsed using the corresponding options
in the context menu. Via the symbol you open a search dialog to search specifically
for individual nodes.
The data model can be composed of the following elements:
• Newly created node
• Data models inserted as nodes from referenced projects
• Subtrees from an imported data structure (XML data source)
In detail, the following functions are available:
Function Explanation
Add node Function call:
1. Select node
2. PLUS sign or context menu Add node or the <Ins> key
3. Enter name in dialog
4. Confirm with OK
Please note when assigning names:
1. The following characters are not allowed:
,*.<>(){[]}!?\'+-:,/%=3D^'`&,\t, space and tab key.
They will be replaced by an underscore.
2. The term "default" is a JavaScript reserved
word and should not be used as a node name,
otherwise the CodeCompletion in the scripts for
computed nodes will stop working.
Data model nodes can also be inserted via Copy&Paste.
However, this is only possible if the data model is not
referenced from another project.
M/TEXT Classic 6.26 85

Integrating data (data models, data mapping)
Function Explanation
If you subordinate further elements to a node, the parent node
is automatically provided with the folder symbol. At the same
time, only the detailed information Multiple, Description as
well as Calculated subelements are available (see Section 6.5.3,
“Arrangements for the folders of the data model”).
Inserting different nodes You can insert different nodes using the arrow next to the plus
sign.
Further information can be found in the following lines.
Add reference nodes Insert a complete data model from a referenced project.
Function call:
1. Select node
2. Arrow next to plus sign
3. Option Add reference node
4. Select the desired data model from the list of data models
of all referenced projects and confirm the selection.
5. Under Details you agree whether the node is used more
than once in the data model, and you can include a
description.
• Nodes inserted in this way cannot be edited at this
point. However, changes made in the original data
model are automatically applied to the current
data model. In this way, adjustments can be
distributed quickly and clearly to all application
areas.
• The reference nodes must be saved in order to be
inserted.
Insert structure from data source A test XML or an XSD file can be specified here. The structure
of the data can be taken over directly into a data model. You
can also transfer only part of the data and choose whether you
want to include the root node (Do not include selected root node
into data model).
Remove node Function call:
1. Select node
2.
or context menu, remove node
Individual elements from reference nodes cannot be
deleted at this point.
Rename node Function call:
1. Select node
2.
or context menu, Rename
M/TEXT Classic 6.26 86

Integrating data (data models, data mapping)
Function Explanation
3. Enter new name
Insert format Function call:
1. Select node
2. Context menu, Paste format
The format settings of a previously copied data node are
transferred to a selected other node.
The option is only available if the data types match.
Extract subtree You can extract a part of the data model as a new data model
and save it in any project.
Function call:
1. Select node
2.
or context menu, Extract subtree
3. Select project
4. Agree name of the new data model
The selected nodes and subnodes of the data model are now
transferred to the new data model. You can add them back to
the current data model via Add reference nodes, but at the same
time the new data model is available for other data models.
Open referenced data model Function call:
1. Select referenced data model
2.
or context menu Open referenced data model
This option opens the data model in the reference project and
allows you to edit it. The changes are applied to the current
data model as soon as they are saved.
Function call:
Relink reference nodes
1. Select referenced data model
2.
or context menu, Relink reference node
3. Select new reference node
Move node down Function call:
1. Select node
2.
or context menu, Move Down
Move node up Function call:
1. Select node
2.
or context menu, Move up
Release nodes for multiple use Function call:
M/TEXT Classic 6.26 87

Integrating data (data models, data mapping)
Function Explanation
1. Select node
2. Check Multiple option
For nodes in the data structure that may be used multiple
times at runtime, the Multiple flag must be set active in the data
model. This allows them to be assigned values any number of
times.
6.5.2.1 Data model symbols
Symbol Explanation
Symbol for data model in project explorer
Symbol for data type editor in project explorer
Node with subordinate elements
Node to which no other elements are subordinated.
Computed node (JavaScript).
Node that has further elements subordinated to it.
Node with child elements from a referenced project.
Nodes with an appended asterisk can be set multiple times depending on the
data source at runtime.
6.5.2.2 Example of a complete data model
M/TEXT Classic 6.26 88

Integrating data (data models, data mapping)
In this data model all data fields relevant for a calculation are listed. Some of the data fields
originate from referenced data models, several data fields appear more than once, but can be
specifically assigned special values at runtime via corresponding mapping parameters.
6.5.3 Arrangements for the folders of the data
model
The following details can be specified for the folders of the data model.
Option Explanation
Details for subfolders
Multiple Use this checkbox to specify that the elements of this folder can be used
multiple times in the model, template, etc.
Elements that can be used multiple times are marked with an asterisk
in the data model editor (e.g. ).
Description This description is used for explanation within this data model.
Deprecated A value in this field marks a data model as deprecated and gives the template
creator a hint to avoid using the data model. The string specified here also
describes the reason for the flag and is displayed in the Metadata tab of the
module or template designer (e.g. "This data model is deprecated. Use data
model XY instead.").
If a data model is specified as a reference node that has a deprecated marker,
the reference node inherits this marker. On the other hand, a data model
without a deprecated marker can be specified as a reference node and this data
model reference can be provided with a deprecated marker.
Deprecated marking of data models has the following effects:
• References to a data model with a deprecated mark are displayed in the code
of the template or module. The type of marking (None, Warning, Error) can
be set under Window - Preferences - M/TEXT - Source Editor - Markings. With the
default setting, a warning is issued.
• By default, errors or warnings resulting from deprecated markers are not
displayed in templates and models that themselves have a deprecated
marker. This default can be changed under Window - Preferences - M/TEXT
- Source Editor - Markers by checking the Check resources with deprecated
markers for referenced resources with de precated markers checkbox.
• Data models with deprecated markings can be searched in the workspace by
using the < Ctrl + H > shortcut and selecting DEPRECATION as the metadatum
under M/TEXT - Search by Metadata and comparing it by the operation greater
than with a space in the Value field.
• The defined deprecated markers of data models can be read via the Java
API (interface de.kwsoft.mtext.api.databinding.DataModelNode). The
documentation for this is available as a javadoc in the API/mtext-api/javadoc
directory or on kwconnect.
Calculated subelements This list displays the elements computed via JavaScript in the folder.
M/TEXT Classic 6.26 89

Integrating data (data models, data mapping)
Option Explanation
Details for subfolders
The attribute name is composed as follows: subdirectory_attributesname.
Rights_Mtext_DocumentAdmin
6.5.4 Define nodes of the data model
In the data model editor, a number of agreements can be made for the individual nodes. These
are made on separate tabs in the DETAILS area and in the Calculated Value area:
• General
• Format
• Validation
• Calculated value
For more information about data models and their DataProvider functions, see the
"Variables" chapter of the M/TEXT Command Reference (M/TEXT Classic Commands).
6.5.4.1 General node definition
Details about nodes: General
Type Depending on the type of the node, different details can be defined. A
distinction is made between the following four types:
Detailed, type-specific agreements can be made for all types via the Format
tab, and you can define value lists via the Validation tab.
Subtype Here a subtype can be selected, which is defined in the file data-node-
subtypes.conf.xml. The specific definitions of the subtype are adopted for the
data model node. It is only possible to select a subtype that matches the type.
M/TEXT Classic 6.26 90

Integrating data (data models, data mapping)
Details about nodes: General
Multiple In the Details area, you can use a checkbox to determine whether an element
in the model, template, etc. can be used multiple times.
Elements that can be used multiple times are marked with an asterisk
in the data model editor (e.g. ).
Searchable metadatum The Searchable metadatum checkbox will add a corresponding flag to the
node, which can be searched for when searching for document instances via
the API.
Mark only those nodes as searchable where it is necessary. The set of
searchable metadata nodes affects the performance.
Hidden If the Hidden attribute is checked when defining a data model node, the node
will not be displayed in the Insert Variable dialog of the M/TEXT Editor.
If the root node of a data model is marked as Hidden, all nodes of the data
model in this dialog are hidden. This setting can be changed for selected
child nodes, which will display the attribute for the root node as follows:
.
The Hidden attribute is not available for referenced nodes.
Deprecated A value in this field marks a data model node as deprecated and gives the
template creator a hint to avoid using the data model node. The string
specified here also describes the reason for the marking and is displayed in the
Metadata tab of the model or template designer (e.g. "This data model node is
deprecated. Use data model node XY instead.").
Deprecated marking of data model nodes has the following effects:
• References to a data model that contains a node with a deprecated mark
are displayed in the template or model code. The type of marking (None,
Warning, Error) can be specified under Window - User defaults - M/TEXT - Source
editor - Markings. With the default setting, a warning is issued.
• By default, errors or warnings resulting from deprecated markers are not
displayed in templates and models that themselves have a deprecated
marker. This default can be changed under Window - Preferences - M/TEXT
- Source Editor - Markers by checking the Check resources with deprecated
markers for referenced resources with deprecated markers checkbox.
• Data models with deprecated markers can be searched in the workspace.
To do this, use the shortcut < Ctrl + H > and select DEPRECATION as the
metadatum under M/TEXT - Searchby Metadataand compare it by the operation
greater than with a space (in the Value field).
• The defined deprecated markers of data models can be read via the Java
API (interface de.kwsoft.mtext.api.databinding.DataModelNode). The
documentation for this is available as a javadoc in the API/mtext-api/javadoc
directory or on kwconnect.
For calculated nodes that refer to data model or metadata nodes with
deprecated markers in the JavaScript code, the display of this is only
possible to a limited extent.
Description This description is displayed ...
M/TEXT Classic 6.26 91

Integrating data (data models, data mapping)
Details about nodes: General
• if DataProviders are inserted into the model via code completion
• or if you open the dialog Insert Variable/Data Models in the WYSIWYG editor.
6.5.4.2 Format of the nodes
Basically, the Format tab is used to adapt the input format from the data source to a desired
output format. Which options are available depends on the type selected under General.
An overview of the protected control characters in M/TEXT can be found in the manuals
"M/TEXT User Interface" and "M/TEXT Classic Commands".
In the following, the options that apply to all types are explained first. Then, the options that
apply specifically to each type are explained.
Details about nodes for all types
Copy from data type subtype This option appears only if a subtype has been specified in the General
tab. If this option is selected, the settings defined in the subtype
cannot be changed in the Format area. Otherwise, the settings defined
in the subtype are preset, but can be changed.
Input format
Use script The input format of the data model node can be specified using
a JavaScript. When the data binding is executed, the script is run
(once) and the result is stored as the value of the data model
node($inputvalue). The returned value must match the data type of the
data model node.
Unlike virtual nodes, there is no access to the context within
the JavaScript code, only the $inputvalue element is available
as the original input string.
Output format
Use script To format the output of a data model node when printing, a JavaScript
function can be used to output a string value. Similar to virtual data
model nodes, the JavaScript code is executed at the time of the
DataBinding or the Explain, with all values of the context available.
If the $inputvalue element is used in the output format script,
an error message is issued.
Dialog input format
Use default dialog input format When a user enters data into a data field in the M/TEXT TONIC user
(only for M/TEXT TONIC) editor, the input must conform to the input format by default.
The format in which the user can fill in the data field is configurable.
For this purpose, the check box must be deactivated. The dialog input
format is described in the following sections depending on the data
type. For the type Text this selection is not available. Here the text is
taken over exactly as the user enters it.
Use M/TEXT control character Protected space (^), conditional hyphen (_), tabulator (;), model
handling from global settings character (#) , statement (. at the beginning), string (') and typography/
unicode (<).
- Interpret the following
characters as M/TEXT control By default, these characters are handled in the node as they are
characters configured in the global settings of mtext.conf.xml(see section "Agree
global settings" in the manual 'M/Workbench for M/TEXT - Administration
and Configuration').
M/TEXT Classic 6.26 92

Integrating data (data models, data mapping)
Details about nodes for all types
Here you can use the check boxes to define individually for the data
model node which characters are processed as M/TEXT control
characters, e.g. output as a protected space character and not as a
character (^).
This way the handling of the characters is compatible with
the previous versions.
Example
Input format Value as it is taken from the data source.
Output format Value as it is transformed (e.g. with agreed prefix and suffix) from
the input format and output in the mapping result and following
formatting in the document.
Dialog input format Value as it can be entered into a data input field in the TONIC user
editor. This is specified only if the dialog input format is different from
the input format.
For the Text type:
More details about nodes: Format (Type Text)
Prefix This character or these characters are placed in front of the data
model node value in the mapping result and in the formatting of the
document.
Suffix This character or characters are placed after the data model node
value in the mapping result and in the formatting of the document.
M/TEXT Classic 6.26 93

Integrating data (data models, data mapping)
For the Numeric type:
More details about nodes: Format (Type Numeric)
Input format
Decimal separator / In these input fields you define how the string of the node value from the data
Thousands separator source should be interpreted.
Output format
Format as: Numeric nodes can be interpreted as a number or as currency:
If you select the Currency format here, the Currency symboland Currency format
fields are also available.
Use current territory The locale settings are based on the language selection of the M/Workbench
settings interface and the format is based on the conditions of the corresponding
countries.
M/TEXT Classic 6.26 94

Integrating data (data models, data mapping)
More details about nodes: Format (Type Numeric)
If you want to adjust the default settings, click the checkbox in front of this
option. Thereupon you can change the following arrangements:
• Decimal separator: character to separate the decimal place
• Thousands separator: characters to separate the thousands digit
• Decimal places: Number of digits after the decimal point
• Leading zeros: Number of zeros before the number
• Currency symbol: e.g. €
• Currency format: e.g. €1.50
Prefix/Suffix For all numeric values of type numberor currency you can additionally define a
prefix and/or suffix.
10 %
Dialog input format
Use standard dialog input If this checkbox is activated, a numeric value is interpreted according to the
format input format. Variants of a number with and without thousand separator are
allowed. Currencies cannot be specified by the user.
If the Use standard dialog input format check box is cleared, a specific format
can be specified for the user's input. Also in this case, variants of a number
with and without thousands separator are allowed and currencies cannot be
specified by the user.
M/TEXT Classic 6.26 95

Integrating data (data models, data mapping)
For the Date and Time type:
More details about nodes: Format (Type Date & Time)
Input format
Date format In this input field you define how the date string of the node value from the
data source should be interpreted.
It is also possible to define the input format without separators and
to insert separators via the output format.
Example:
The date format for the input is ddMMyyy, the date format for the
outputis dd.MM.yyyy. If the user now enters 31102015, the output
date will be 10/31/2015.
Output format
Use current territory The area settings are based on the language selection of the M/Workbench
settings interface and the format is based on the conditions of the corresponding
countries.
Since there are different formats for date and time even within a 'territory' in
each case, you can make the following selections:
M/TEXT Classic 6.26 96

Integrating data (data models, data mapping)
More details about nodes: Format (Type Date & Time)
• Date style:
• Date/Time:
If you deactivate the checkbox of the area settings, you can manually enter the
desired date format for the output.
Dialog input format
Use default dialog input If the checkbox is enabled, an entered value will be interpreted according to the
format short variant of the input format if the user does not use the date selection in
the form of a calendar.
If the Use standard dialog input format checkbox is disabled, a specific format
can be specified for the user's input.
For detailed information on Java date formats, see http://docs.oracle.com/javase/1.5.0/
docs/api/java/text/SimpleDateFormat.html.
M/TEXT Classic 6.26 97

Integrating data (data models, data mapping)
For the Boolean type:
More details about nodes: Format (Boolean type)
Input format
TRUE value/FALSE value The value of these data fields is set as TRUE value or FALSE value.
true or false
Output format
TRUE value/FALSE value The TRUE value of the input format is converted to the value specified here
during output. The same applies to the FALSE value.
Dialog input format
Use standard dialog input By default, a check box is displayed in the user editor for boolean values, so the
format dialog input format has no effect. However, if an input field is configured for the
value, the input true will be interpreted as TRUE. Any other input will result in
the value FALSE.
If the Use default dialog input format checkbox is unchecked, a specific format
can be specified for the user's input.
M/TEXT Classic 6.26 98

Integrating data (data models, data mapping)
6.5.4.3 Node validation
Localization of nodes
In the validation area, nodes can be localized so that they are displayed and used at
runtime in a form appropriate to the document language. For the following options a
localization can be done via localization can be performed for the following options:
• Name
• Error message
• Values and description (for an allowed value value list)
• Regular expression (for a allowed value template)
For general information about localization in M/Workbench, see Section 16.2.4,
“Localization of the M/TEXT user interface”.
Template for an email address:
Node details: Validation
Copy from data type This option appears only if a subtype has been specified in the General tab. If the
subtype option is selected, the settings defined in the subtype cannot be changed in the
Validation section. Otherwise, the settings defined in the subtype are preset, but
can be changed.
Dialog box The node can already be assigned to a dialog box during definition, which is
automatically inserted when dragging and dropping into the model designer.
The following options are available:
• For the types Text and Numeric: Input field, Combination field, Option field.
• For the type Boolean: Check box
Label Localizable field label in the model dialog.
The name of the node is suggested as default.
M/TEXT Classic 6.26 99

Integrating data (data models, data mapping)
Node details: Validation
Error message At runtime, an internal check is performed to determine whether the format
of the field value corresponds to the allowed value. If this is not the case, a
corresponding message is displayed.
If desired, this message can be edited.
For the default value Any text no error message is suggested.
Use script If this setting is active, self-created validation rules from JavaScript expressions
can be used. The script outputs a string. If this is empty, there is no error. If it is
not empty, it will be treated as an error.
validationError(<Hier ist es möglich zu definieren,
bei welchem Knoten der Validierungsfehler ausgelöst wird.
Es muss nicht der aktuelle sein.> , "Fehler Meldung");
This works only in M/TEXT TONIC.
Allowed value The allowed values depend on the node type, as it is agreed under General.
Basically, the way the Allowed Values work is that at runtime, the system checks
whether the values of the data source match the specifications you define here
via the Allowed Values.
If you have defined the value "is less than 5" as the text length for a
text node, you will receive a corresponding error message at runtime
if the value is ≥ 5 characters.
Allowed value for node By default, the value format Arbitrary text is set for the node type TEXT, for
type text which no check is performed at runtime.
In addition, you can agree on the following Allowed values for the TEXT node
type:
• Integer: Here you can choose between the following restrictions:
M/TEXT Classic 6.26 100

Integrating data (data models, data mapping)
Node details: Validation
• Floating point number: Here you can choose between the following
restrictions:
• Date: Here you can choose between the following restrictions:
Allowed value for node • Time: Here you can choose between the following restrictions:
type Text (2)
• Text length This definition of the allowed text length is checked when
you click OK in the model dialog. If the value does not correspond to the
definition agreed here, you will receive an error message. The "Max. length"
option in the properties of the model dialog, on the other hand, refers to
the permitted number of characters in the text field. Here you can choose
between the following restrictions, each of which is based on the specified
value for the text length:
• Value list: Here you can define and sort concrete entries for a list of allowed
values.
M/TEXT Classic 6.26 101

Integrating data (data models, data mapping)
Node details: Validation
• Template: A template for a string, such as an e-mail address: [a-zA-Z[_\-\.]]+@
+[a-zA-Z[_\-\.]]+\.+[a-zA-Z]+$.
For more information on building regular expressions for
templates, see https://docs.oracle.com/javase/7/docs/api/java/util/
regex/Pattern.html.
Allowed value for node • Value list of data model nodes: This value can be used to assign a dynamic
type Text (3) list of allowed values to a data model node. The list then results at runtime
from the validation of the referenced node.
Allowed value for node The allowed values depend on the node type as specified under General. By
type Numeric (1) default, the value format Any number is set for the node type Numeric, for
which no check is performed at runtime.
In addition, you can agree the following Permitted values for the Numeric node
type:
• Integer: Here you can choose between the following restrictions:
• Floating point number: Here you can choose between the following
restrictions:
Allowed value for node • Value list: Here you can define and sort concrete numeric values for a list of
type Numeric (2). allowed values:
M/TEXT Classic 6.26 102

Integrating data (data models, data mapping)
Node details: Validation
• Template: A template for a numerical sequence.
For more information on building regular expressions for
templates, see https://docs.oracle.com/javase/7/docs/api/java/util/
regex/Pattern.html.
• Value list of data model nodes: This value can be used to assign a dynamic
list of allowed values to a data model node or a metadata node. The list then
results at runtime in each case from the validation of the referenced node.
Allowed value for node The allowed values depend on the node type as specified under General. By
type Date & Time default, the value format Any date and time is set for the node type Date and
time, for which no check is performed at runtime.
In addition, you can define the following permitted values for the Date and
time node type:
• Date: Here you can select a date format, which refers to a concrete date
value and can be restricted by the following options:
• Time: Here you can select a time format, which refers to a concrete time and
can be restricted by the following options:
• Template: A template for a sequence of numbers.
• Value list of data model nodes: A dynamic list of allowed values can be
assigned to a data model node or a metadata node via this value. The list
then results at runtime in each case from the validation of the referenced
node.
M/TEXT Classic 6.26 103

Integrating data (data models, data mapping)
Node details: Validation
Allowed value for node The allowed values depend on the node type as specified under General. By
type Boolean value default, the value format for the node type Boolean is Arbitrary Boolean value,
for which no check is performed at runtime.
Value list of data model nodes: This value can be used to assign a dynamic
list of allowed values to a data model node or a metadata node. The list then
results at runtime in each case from the validation of the referenced node.
Allow empty value This checkbox can be used to specify that no value has to be set, i.e. that no
error message is issued if the field is not supplied with a value at runtime.
For more information, see Section 5.2.3, “Insert components”.
6.5.5 Calculated data model nodes
Data models can additionally contain virtual (i.e. calculated) nodes. These are marked in the data
model with a blue dot ( ) in the data model. The values of these nodes can be determined via
JavaScript statements by entering the JavaScript code in the Calculated valueinput field. In M/TEXT,
in addition to the classic JavaScript objects, there is the JavaScript object DataNode for data model
nodes.
For the definition of a calculated value the code completion to all existing nodes in the current
and all referenced data models, to the elements $root, $current and $CurrentUser and to the
JavaScript functions is available.
• A computed node and all its child nodes can have only computed values, because all
values of a computed node or its child nodes are removed before the JavaScript is
executed.
• The result of the script is equal to the value of the last expression. So, for example,
if the last line consists of the expression "car insurance", the computed node will
receive that value. If the last statement does not return a value (e.g. a print statement
like print('xyz')), then the node receives the value null
• To print () output in the console, M/Workbench must be called with the -
consoleLogparameter. This way you can track output in the console instead of in the
log file.
• To detect possible errors in your JavaScript code, such as invisible characters, the
tool https://jshint.com/is a good help for analysis. You just copy your code in and get
helpful feedback.
• You can set the display of line numbers for the Calculated value input field and other
text editors in the user preferences via Window - Preferences - General - Editors - Text
editors. Set a check mark there for Display line numbers.
• To find possible errors in JavaScript expressions, you can debug the expression. For
more information, see Chapter 13, Dealing with errors.
• Recommendation: To check the equality of two DataNode objects, always use
node1 === node2
and to check the equality of the values of DataNode objects the expression
node1.valueOf() == node2.valueOf()
M/TEXT Classic 6.26 104

Integrating data (data models, data mapping)
In the context of the JavaScript, the values from all nodes of the current data model and all
referenced data models can be accessed. The values are accessed using the $ syntax:
Example:
Other data is also available via $ variables such as the current user ($CurrentUser). Variables are
available via code completion (type $ and press <STRG + spacebar>).
The $current object points to the current node of the data model and is a DataNode object.
$root points to the root node of the data model. When a data model is used by referencing in a
larger data model, $root stays on the root node of the referenced data model in which a node
uses $root. Therefore, depending on where $root is used, it may point to different data model
nodes. Therefore, using $root in general functions does not make sense.
The $document variable points to the data model instance of the template at runtime. Therefore,
it can be used to access nodes from other data models and metadata. Use $document.Metadata
to access document metadata and $document.<data_model_instance_name> to access the data
model (e.g. $document.Address.FirstName). If the data model is referenced in different places,
it must be checked if the used node is always available. Please note that no code completion is
available for $documentand that $document is not a DataNode object.
JavaScript in M/TEXT Classic model code:
Example:
$REPLACE.replaceAll(*93,' ','\\')
(*Variables in JavaScript are treated as normal JavaScript identifiers and must not be
enclosed in quotes).
M/TEXT Classic 6.26 105

Integrating data (data models, data mapping)
For the global functions and classes available in the JavaScript context, refer to the online
documentation available at /target/bin/API/mtextJsDoc/mtext in your assembly directory or on
kwconnect.
6.5.5.1 JavaScript resources
If you want JavaScript functions to be available to more than just a single node, they can be
offloaded. This allows JavaScript functions to be made available for the entire data model or for
multiple data models.
To do this, write the JavaScript functions in a JavaScript file. In order to access the outsourced
functions in the "Calculated Value" of the data model node, the JavaScript file must first be
loaded. This is done using the following statement:
load('projekt\\name.js', true);
JavaScripts that are referenced from a data model via the load function are always
searched for in the environment of the data model (e.g., in the project and referenced
projects of the data model resource that loads the script).
Alternatively, you can create a JavaScript file that has the filename of the data model as its name.
So, if the data model is address.datamodel, name the JavaScript file address.datamodel.js. This will
automatically load the JavaScript file without the explicit load statement. To create or open this
JavaScript file, use the button (Create / open JavaScript file (.datamodel.js)) in the toolbar of the
data model editor.
Other JavaScript files can also be included in JavaScript files using the load statement.
JavaScript resources can be displayed in the workspace projects by selecting the
Display Menu button in the Project Explorer toolbar, and then selecting Filter and
Customizations.... Then, in the Content tab, select the JavaScript Elements checkbox,
This will make a folder with JavaScript resources visible in each project. Here you can
see the individual methods and open their documentation.
M/TEXT Classic 6.26 106

Integrating data (data models, data mapping)
You can also find the description of M/TEXT's own JavaScript methods in the /target/bin /
API/mtextJsDoc folder after successful assembly or on kwconnect.
6.5.5.2 Notes on JavaScript engine updates
The JavaScript engine used to execute the JavaScript supports access to Java classes and
methods in addition to the JavaScript programming language. However, the instructions that
must be coded in the JavaScript for this purpose may be different in different JavaScript engines.
Accordingly, the instructions must be adapted when changing the version of the Java runtime
environment if the new runtime environment provides a new JavaScript engine.
Adaptations might be necessary regarding the following points:
• Creating Java objects, i.e. calling the constructors
• Calling static methods
• Creation of arrays
• Use of objects returned by Java methods
• Passing parameters to Java methods
6.5.5.3 Including custom Java libraries in M/Workbench
JavaScript files used in data models can in turn use Java resources.
The assembly process only includes the custom JAR files in thelib directory of the seriem.ear. To
have the resources available in M/Workbench, the Java libraries are usually stored as JAR files
in the respective project in M/Workbench. For this purpose, a directory is created whose name
M/TEXT Classic 6.26 107

Integrating data (data models, data mapping)
is arbitrary (e.g. /Global/lib). When called via a JavaScript engine, the JAR files are then found
automatically.
6.5.6 The view of the data models
In this view data models are displayed, which are either located
• either in the currently selected project or in a referenced project
• or in the currently active object (model, data model, test result (.MTXZ), data mapping or data
binding).
Via the button you can list the metadata in an appropriate way.
In each case you have the possibility to check the availabilities and references. At the same time
data models or excerpts from them as well as metadata can be transferred to resources (forms,
blocks, text fields, plain text models). The values are evaluated at the time corresponding to them
(e.g. when selecting assignees or after supplying data at runtime).
6.5.6.1 Transferring data models to the Form Designer
From the Data Models view, you can drag and drop entire data models, parts of them, or
individual elements into the Form Designer.
A .USES statement with the data model used and the corresponding .GRF .TXL statement with the
data model node are inserted into the code.
.USES \\Abrechnung\Datenmodelle\Personen.datamodel AS $PERSONEN
…
.GRF .TXL $PERSONEN.VersichertePerson.Vorname
In the view Design for each lowest element (Leaf) of the transferred model or model extract
(Subtree) a text field is inserted into the form, which you can edit via the properties of the text
field.
M/TEXT Classic 6.26 108

Integrating data (data models, data mapping)
6.5.6.2 Transferring data models to the model designer
From the Data models view, you can drag and drop entire data models, parts of them or
individual elements into the model designer.
A corresponding statement must be available for insertion in the code, otherwise the program
tries to find a suitable .USES, .WITH or .FOREACH statement where the selected $ expression can
be inserted. If multiple possibilities are found, the shortest expression is selected.
.USES $Address as $Adr
.WITH $Adr.Phones as $P
So, for example, if you drag over the Address.Phones.Mobiledata model node, only $P.Mobile
would be inserted.
6.5.6.3 What data is displayed in the views of the data models?
Selected document Displayed data models
Project Data models or referenced data models in the project
Model with data binding as test Model ← Data Binding ← Template ← Data models.
document
For building blocks with Data Binding as a test document, all data
models defined for a template used in the Data Binding are listed.
Model with test result as test Model ← Test Result (.mtxz) ← .USES Data Binding(s).
document
For models with the test result as the test document, all data models
that are agreed upon via .USES for the model are represented.
In addition, the test document data is displayed - although these are
actual data instances, not models. If you drag and drop them into a
form, the program will try to find a corresponding data model.
Model without test document All data models are displayed which are agreed for the model
via .USES.
Test result (.MTXZ) Data in the model are displayed (they are concrete data instances).
Data model The data model itself and all data models referenced in the data model
are displayed.
Data mapping The data model used by the data mapping is displayed.
Data Binding Data Binding ← Template ← Data model(s).
Data models that use the template used in the data binding are
displayed.
6.6 Definition of mappings
Mappings are used to link data models with the data structures provided by the customer. In
doing so, the data fields from the XML input files are assigned to the corresponding data fields of
the data model. Specific conditions and operations can also be included.
Mappings are not fixed to a data source or a data model. For example, you can retrieve certain
data from one data source and transfer it to data model X - and retrieve other data from the
same data source to transfer it to data model Y.
M/TEXT Classic 6.26 109

Integrating data (data models, data mapping)
Two forms of mapping are available: simple mapping and complex mapping. Which variant is
used depends on the complexity of the data structure in the data source and the requirements
for the mapping rules.
6.6.1 Simple and complex mapping
The simple mapping is used when the data in the data source is clearly and simply structured
and when it can be assigned to data models without any conditions.
Simple mapping is defined using a mapping designer in M/Workbench. Here, the data source
(XML file, represented as a tree) and data model are opened side by side and then elements are
mapped from one to the other via drag and drop, resulting in an XSLT stylesheet, but limited to
the capabilities of the mapping editor.
The complex mapping is used when the data in the data source has a complex structure or
when there are conditions to be evaluated for the mapping.
If the field A has the value 1, then map field B to the target field X, otherwise map field
C.
Complex mapping is also expressed in the form of XSLT stylesheets, but these are created with a
text or stylesheet editor in M/Workbench and managed in projects.
Both forms of mapping are parameterizable. The parameter values can be provided by the
specialist application along with the data sources and used in the mappings to select the correct
data elements.
6.6.2 Define partial mappings
Mappings structures are often similar or even the same. So that these repetitive mappings do
not have to be defined and maintained multiple times, the so-called partial mappings were
developed. A partial mapping is based on a relative root node with all subordinate nodes. It can
be used for all mappings in which the same structure occurs.
A partial mapping customer to a data model customer can be used again in a higher-
level data model offer, which also contains customer data. The Offer data model can
therefore reference partial mappings from simpler data models (e.g. Customer).
M/TEXT Classic 6.26 110

Integrating data (data models, data mapping)
For more information on implementation, see Section 6.6.3, “Creating a mapping”,
Section 6.6.4, “Designing data mapping”, and Section 6.6.5, “Mappings between data
source, submapping and data model”.
6.6.3 Creating a mapping
The data mapping Wizard opens:
The previously selected project is suggested as the container.
1. Select a project.
2. Select in the menu File - New - Other... - M/TEXT Data modeling - Data mapping or in the
context menu New - Data mapping.
The Data Mapping Wizard opens:
The previously selected project is suggested as the container.
3. Specify the name of the data mapping.
4. Click Finish to open the dialog for defining the mapping.
M/TEXT Classic 6.26 111

Integrating data (data models, data mapping)
The data mapping editor for developing simple mappings is divided into four areas:
Areas Explanation
Data source The data source displays the data fields of the selected data source.
If a .CSV file serves as the data source, you can select the delimiter
within the file using a field next to the data source (semicolon
or comma). The selected delimiter is stored in the data binding
properties.
Within this data source a partial mapping root node can be defined. This can be
referenced from other mappings.
For more information, see Section 6.6.2, “Define partial
mappings”and Section 6.6.4, “Designing data mapping”.
Data Model The Data Model area displays the entire selected data model for mapping
individual nodes or subtrees to data fields from the data source.
For more information, see Section 6.6.5, “Mappings between data
source, submapping and data model”.
Mapping rule In the Mapping Rule area, special arrangements are made for data transfer
based on additional data from the data source.
• Using XPath, all used components of the data structure can be uniquely
identified. (Internally, all mapping rules are implemented in XPath. They are
displayed in the generated stylesheet.)
M/TEXT Classic 6.26 112

Integrating data (data models, data mapping)
Areas Explanation
• Use copy-of for subtree: This copies the child nodes into the result. Included
are therefore all element, attribute, comment, PI and text nodes of the
branch with associated namespaces. This corresponds to a "deep" copy.
• With the option Preserve consecutive blanks, all blanks are taken from the XML
input. If the check box is not active, several consecutive blanks in the XML are
combined into one blank.
• Sorting: When defining the mapping for a "multiple data model node", you
can select whether sorting should be performed for it. Multi-level sorting is
also possible.
The criteria for sorting in the generated stylesheet can be selected in a dialog
from the data source.
Filter In the Filter section, the tree of the data structure is reduced to the data of the
currently selected element.
6.6.4 Designing data mapping
The definition of a mapping requires the presence of a data source and a data model in
the workspace.
Function Explanation
Partial mapping root node This is the display of the root node of the mapping that you
defined as a partial mapping via as a partial mapping.
Only one root node per mapping can be defined as a
partial mapping.
Add mapping rule Function call:
1. Select node in data model
2. Select data field in data source
3.
Alternatively, you can also create the link using Drag&Drop.
The two selected elements are linked, i.e. at runtime the value
of the data source is inserted into the node of the data model
instance, with only one element of the data source being assigned
to each node of the data model.
You can recognize the link by the fact that the linked elements
are each printed in bold. In addition, you can see the XPath in the
mapping rules area, as it results from the mapping in the data
structure.
Existing values will be overwritten during the
remapping.
Delete mapping rule Function call:
1. Select data field in data source
M/TEXT Classic 6.26 113

Integrating data (data models, data mapping)
Function Explanation
2.
The link between the data field from the data source and the node
from the data model is deleted.
Optimize and clean mapping Function call:
1. Select mapping
2.
This option traverses the mapping rules and converts them to a
"copy the subtree" whenever a subtree of data source and data
model match.
Define nodes as root nodes for Via drag and drop, the child nodes of a root node are mapped to
submapping the nodes of the data model.
For a partial mapping, the node is also defined as a partial
mapping root node.
Function call:
1. Select node
2.
This has the effect that the mapping rules refer relatively to this
node, so that it is also available in other data model mappings.
6.6.4.1 Data mapping symbols
Symbol Explanation
Symbol for a mapping in the project explorer
Symbol for a tag in the XML data source
Symbol for a tag attribute in the XML data source
6.6.5 Mappings between data source, submapping
and data model
Fields of the data source are mapped to fields of the data model via Drag&Drop.
In the GENERATED STYLESHEET, the mapping of the "Enclosure" field from the data
model to the "/invoice/@enclosure" field looks like this:
<xsl:element name="enclosure">.
<xsl:value-of select="/invoice/@enclosure"/>.
M/TEXT Classic 6.26 114

Integrating data (data models, data mapping)
There are different approaches to assigning partial mappings:
• Either a node from the data source is mapped to a node of the data model via drag&drop
and the subordinate nodes (if any) are automatically assigned by name. In this case the editor
searches in the background for sub-mappings in the current project or in referenced projects
that match the nodes of the data model and inserts the reference (see the field Sub-mapping
reference below the mapping rules).
• or a node is selected and the corresponding submapping is referenced via the Submapping
Reference field below the mapping rules.
6.6.6 Further tabs for the definition of a data
mapping
The tabs Parameters, Generated stylesheet and Mapping result are available.
• In the Parameters tab, you can manually define data mapping parameters that will be
included as additional filter criteria.
M/TEXT Classic 6.26 115

Integrating data (data models, data mapping)
1. Open the Parameters tab
2.
Click
3. Enter parameter name
4. Result:
• Mapping/Filter tab: Under Match, this parameter can now be set as a value. Under User-
defined condition, the parameter can be included in a formula.
• Mapping Result tab: A value can be assigned to the parameter. The result will be filtered
according to this value.
• Tab Overview in data bindings based on the data mapping: The parameters of the
mapping can be integrated into the data connection tests here.
• When documents are passed to the M/TEXT IA extension via the Integration
Adapter, the parameters defined here are also passed on. The parameters can
also be supplied with values when defining the M/TEXT-IA extension. For more
information on the Integration Adapter, see the M/TEXT Programming Manual
M/TEXT Interfaces and on the M/TEXT-IA extension, see the manual "Configuring
and Administrating of M/OMS".
• Mapping parameters that want to be used in the batch processor must contain
a dot.
• Under Generated stylesheet you will find the XML code of the mapping.
• Under the tab Mapping Result the data model is filled with the data from the XML input file to
be able to check the stored mapping rules. As mapping result you see a data model instance
(embedded object). If elements occur more than once, you can use specific parameterization
to assign unique values at runtime.
If you access an empty data schema during the mapping definition, you will receive
the mapping result without concrete data.
At the bottom of the Mapping result tab, you will find the Use M/TEXT Classic JS Engine
compatibility checkbox. You must check the checkbox in order to obtain the same result in the
Mapping Result of the mapping editor as at runtime under M/TEXT Classic.
The background to this lies in the different handling of the == operator in connection
with data model nodes in M/TEXT Classic and M/TEXT TONIC. In M/TEXT Classic,
when two DataNode objects are compared with the == operator, the values of the
DataNodes are compared. In M/TEXT TONIC, the equality of the DataNode objects
is checked in this case. If the checkbox is ticked, the behavior of M/TEXT Classic
is displayed in the mapping result of the mapping editor. If unticked, the TONIC
behaviour is used.
Recommendation: To check the equality of two DataNode objects, always use
node1 === node2
and to check the equality of the values of DataNode objects the expression
node1.valueOf() == node2.valueOf()
These expressions provide the same result under M/TEXT TONIC and M/TEXT Classic.
M/TEXT Classic 6.26 116

Integrating data (data models, data mapping)
6.6.7 Mapping variables in data model nodes
By using an XSLT script, the value of a variable can be mapped into a data model node. The
variable, e.g. $file, cannot be specified directly, because the mapping editor generates the current
path before the name of the variable.
In this case it is possible to apply an XSL function like concat(). If you concatenate the variable
with a non-existing data model node, the content of the variable will be transferred:
M/TEXT Classic 6.26 117

Integrating data (data models, data mapping)
The mapping result now returns the desired result in the data model node filename.
6.7 The data binding
Document templates and the models they contain work on the basis of the abstract, data source-
independent data models. At runtime, the data models are filled with data from the data sources
M/TEXT Classic 6.26 118

Integrating data (data models, data mapping)
according to the defined mapping rules. In different application situations it can happen that
a data model is supplied with data from different data sources, is used several times or is not
needed at all.
• It may be that in one application situation, data model X is filled with data from
one XML with schema A and a second XML with schema B. In another application
situation, the same data model may be populated by only one XML with schema C.
• It is possible that a data model ADDRESS is included twice in the target document,
once with the customer address and once with the supplier address. To distinguish
between these instances, it is necessary to assign names to them during mapping
or instantiation so that one or the other can be specifically accessed in document
templates or text models using this name: $Customer.Name or $Supplier.Name.
To model these document type related data situations, data bindings are available. They connect
a document template with data sources. For each data source, they determine which mappings
to use and how to name the resulting data model instances.
An editor is available in M/Workbench for creating data bindings. Based on the document
template used, the editor knows the assigned data models and requests the assignment of
data sources and mappings for these data models. Further ones can be added optionally. Data
bindings are managed in projects and are subject to activation.
6.7.1 Creating a data binding
Normally, the data binding is automatically generated during the definition of a document
template.
For more information, see Section 7.2, “Creating a document template”.
However, for historical reasons, it can also be generated separately using a Wizard. The following
is the procedure for creating it using the Wizard.
1. Select a project.
M/TEXT Classic 6.26 119

Integrating data (data models, data mapping)
2. Select in the menu File - New - Other... - M/TEXT Document design - Data binding or in the
context menu New - Data binding.
The Data Binding Wizard opens:
3. Specify the name of the new data binding.
• If a document template is predefined, click Next. (The following description
assumes this)
• If no document template is predefined yet, click Finish and create the document
template later.
4. Select the document template to which you want to assign a data source in the new data
binding.
The data models used in the selected template are automatically displayed.
5. Continue
M/TEXT Classic 6.26 120

Integrating data (data models, data mapping)
6. Select the mappings that the selected data model will use to access the data source.
7. Finish
The document template editor opens.
6.7.2 The Data Binding Editor
The Data Binding Editor includes three tabs:
• Design: assign or customize the connection of the data source, mapping, and template.
• Code: XML code of the data binding.
• Metadata: Overview of the metadata available in the project or in referenced projects
• Test: testing of the data binding using test data (cf. Section 6.7.2.2, “Test data binding”)
Data providers in documents and models must be specified using the .USES statement
and must have the structure as specified in the data model. More information can be
found in the M/TEXT command reference (MTextKommandos_En.pdf).
M/TEXT Classic 6.26 121

Integrating data (data models, data mapping)
6.7.2.1 Adjusting data bindings
Running the Wizard will make all the necessary settings for the connection between the data
source and the document template.
In the data binding editor you can also adjust these settings at a later time.
Icon Explanation
Icon for a data binding
Symbol for a data source
Symbol for a mapping
6.7.2.2 Test data binding
1. Open the Test tab
2.
Select data source:
3.
A document is created based on the document template. The data from the agreed data source
is retrieved via data model and mapping and inserted into the test document as a data model
instance. The finished document is opened.
Data bindings can also be tested from the dynamic document template designer.
6.8 Overview of files of a finished data
mapping
This example refers to M/TEXT Classic.
M/TEXT Classic 6.26 122

Integrating data (data models, data mapping)
Example files Explanation
#address label.mtxm Model that uses data models and mappings.
Addresssticker.databinding data binding between data source and document template
Addresssticker.mtxt Dynamic document template in which the model is used depending on
the data structure
Address.datamodel Data model, in which the data of the data source is assigned to an
independent schema (here individual addresses)
Addresslist.xml data source
Addresslist.datamodel Data model in which the data source data is mapped to an
independent schema (here with reference to the Address data model)
Addresslist.mapping data mapping between the data source and a data model
6.9 Data splitting
The so-called data splitting was originally introduced to provide a mechanism to split very large
XML files into individual smaller XML files. Additionally, this has resulted in the possibility to filter
or group individual entries of the XML file.
The Data Splitting object defines the rules that are used to create multiple XML files from large
XML files, each of which is used to create a document.
The rules include the XPaths to the constant header elements contained in each split XML and the
Xpath to the element that marks the boundary of the document data at which the XML file is to
be split.
In addition, the rules for a combination of XML blocks can be defined.
Following the definition, the rules file must be activated on the server.
If you decide to use XPath 2.0 for data splitting, make sure that an XPath processor that
supports XPath 2.0 is available (for example, Saxon processor).
6.9.1 Define rules for data splitting
1. Select a project.
2. From the menu, select File - New - Other... - M/TEXT Data modeling - Data splitting.
The Wizard for defining data splitting opens.
M/TEXT Classic 6.26 123

Integrating data (data models, data mapping)
3. Enter a file name. The data splitting editor opens.
M/TEXT Classic 6.26 124

Integrating data (data models, data mapping)
The following is an explanation of each option in the Data Splitting Editor:
Option Explanation
Data source
Data source
Via you select an XML data source from the file system.
The elements of the selected data source are transferred to the area
below the data source path to define the data split.
Header data Constant element(s) in each split XML file.
Select an element of the data source and click this option in the
context menu .
Multiple elements can also be agreed as header data.
Document data
Document boundary Path of the element in the data source to be used as data boundary for
data splitting.
or context menu, option SET DOCUMENT BORDER
Filter conditions Using Code Completion, you can define filter conditions based on the
elements that are subordinate to the 'Document Boundary'.
Grouping rule Documents can be regrouped according to this rule.
<GroupCondition>self::node()[class='G']/rate/text()</
GroupCondition>
M/TEXT Classic 6.26 125

7. document templates
7.1 Preliminary remarks
Concrete work situations always require the same templates, i.e. documents that already contain
all the necessary components and only need to be provided with concrete values at runtime if
necessary.
The templates for creating new documents in the M/TEXT user interface are created in
M/Workbench. Templates declare all data bindings, models, texts, images, tables, insertion
points, etc. that are to be included in the new document.
Normally, the templates are made available to the user via the template search tree. This is
composed either statically via the data bindings assigned during definition or dynamically via the
selection of metadata values.
For more information, see Section 7.4, “The template search tree”.
Alternatively, you can offer the templates to the user in thematically organized folders that are
agreed upon via the project properties of M/Workbench.
Templates and template search tree are resources provided by M/Workbench. Accordingly, they
are checked in and activated after development, so that they are offered for selection in the
M/TEXT user interface when a new document is created via File - New.
7.1.1 Dynamic modification of the document
template
Depending on the data transferred, it is possible that models in the document template are not
run through at runtime. Therefore, for complex data structures, document templates must be
defined to ensure dynamic response.
Application situations:
• Models should only be included if data fields have specific values.
• Models should be included multiple times, for each occurrence of an element in a
repeating structure, whereby nesting should also be supported.
M/TEXT Classic 6.26 126

document templates
In an invoice document, a header and footer block should always be inserted at the
beginning and at the end. Furthermore, a corresponding position module is to be
included for each invoice position in the input data. Invoice items can have sub-items.
A model should also be included for each sub-item of the line item. If the customer has
not yet issued a direct debit authorization, a BANKEINZUG (direct debit) model should
be included.
#KOPF
#POSITION
#UNTERPOSITION
#UNTERPOSITION
#POSITION
#UNTERPOSITION
#BANKEINZUG
#FUSS
In order to meet such use cases, it is possible when creating document templates in
M/Workbench to provide the modules of the template with conditions, which in turn have access
to data model elements.
For the example above, the result of this template designer might look like this:
#KOPF
.FOREACH $Rechnungspositionen.Position AS $p
#POSITION
.FOREACH $p.Unterposition AS $up
#UNTERPOSITION
.END
.END
.IF $Kunde.Bankeinzug = '0'
#BANKEINZUG
.END
#FUSS
In the models inserted via .FOREACH, the agreed variable ( $p and $up in the example) can be
used to access the current node or loop element.
7.1.2 Notes on documents in the M/TEXT user
interface
At the beginning of each document there is an invisible .BASE statement which defines on which
M/Workbench project the document is based and which resources are available to it. A model in
the document can only be executed when the .BASE statement has been found.
You can insert documents or document excerpts into the current document via
Copy&Paste. In this case, the model name and model content of the source document
are placed in the buffer. If the model is available in the target document, only the model
reference is inserted; if the model is not available, the model content is inserted.
At the beginning of a document, the .OCL PAGE_CONTROL TEXT_OFFSET should be used to
position the text origin and relative graphics on a page. Accordingly, it is recommended to
provide this instruction in generally accessible models (e.g. #DOCUMENT_DEFAULTS). If the
instruction is not available, the currently valid value of the Configuration project is used for
formatting.
M/TEXT Classic 6.26 127

document templates
7.2 Creating a document template
There are several ways to create a new document template:
1. Select the project and choose File - New- Document template from the menu.
2. Select New - Document template in the context menu of the project explorer.
The Wizard for defining a document template opens:
3. Enter the name of the document template and press Next.
In the next step, for a M/TEXT Classic document template, you have the option ...
• access the definition of an existing data binding and thus its contents and the assigned data
models (see also Section 6.7, “The data binding”) and/or
M/TEXT Classic 6.26 128

document templates
• assign specific data models or parts of data models to the document template (see also
Section 6.5, “Definition of data models”).
7.2.1 Copy existing data binding
• Activate the Copy existing data binding option via the checkbox.
• Select the desired data binding via the Copy from: field:
Select the desired data binding in the File selection dialog.
By default, the defined data bindings in the current project and in the referenced projects are
offered. Via the option Display all projects in the workspace you can display all data bindings
defined in the workspace for selection.
Via the data model is copied to the data model list of the document template with
the alias agreed in the data model definition.
• The Copydocument template contents option copies all contents (e.g. the translation files and
the test cases).
• The Copy document template metadata option also copies the metadata.
7.2.2 Add data models
Regardless of whether you have already copied a data model, you can additionally integrate one
or more data models into the document template.
Click on the plus sign to select an additional data model for the document template.
M/TEXT Classic 6.26 129

document templates
A dialog for selecting the data model opens.
Here are some explanatory notes about this dialog:
Selection Explanation
Data model
Enter the complete path of the data model here or use the button.
By default, the defined data models are offered in the current project and in
the referenced projects. Via the option Display all projects in workspace you can
display all data models defined in the workspace for selection.
Via the data model is copied to the data model list of the document
template with the alias agreed in the data model definition. (This combination
of data model and alias also represents the minimum selection for the data
model in the document template).
Data model path If you want to include only a part of a data model in the document template,
you can specify the path of this data model node separately.
Click on Data model path to open the data model selected above.
Select the desired node here.
M/TEXT Classic 6.26 130

document templates
Selection Explanation
Data Binding The use of the document template at runtime requires that a data binding is
assigned to the data model. This consists either of the name of a data source
and a mapping with alias or of the variant to use the corresponding fields of
data model and data source directly.
Data source Name of the XML file containing the source data.
Mapping Here you decide whether the mapping of the data to the data model is done by
a predefined mapping or directly.
Definition
Use the button to select a mapping in the project that is used to assign the
fields from the data source to the selected data model at runtime.
Direct connection As an alternative to selecting a mapping, you can select the direct connection of
data models to data sources.
Alias The alias is included in the document template with a .USES statement and
represents the entire data model.
It is preset with the name of the selected data model. If you use a mapping, this
default is overwritten with the alias definition of the mapping. In each case, you
have the option to manually overwrite the alias at this point.
No alias is used for the direct connection.
Instance This entry is irrelevant at this point.
Nevertheless, it is necessary to include the .USES statement completely in the
template. It refers to the fact that when assigning fields in a model dialog, it
must be decided whether the field is a required field (required) or optional
(optional) at runtime.
With alias Here you can separately assign an alias to one or more subnodes of the data
model.
Click on to open the Provider and Alias table and enter a new provider/alias
pair.
The entry is done either manually or with the Code Completion: By entering
$ all data of the user logged in at runtime as well as all data fields of the data
model are displayed for selection.
The alias abbreviations agreed here are valid for the entire document
at runtime.
For more information on the .USES and .WITH statements, see the "M/
TEXT Classic Commands" reference.
M/TEXT Classic 6.26 131

document templates
7.2.3 Edit / delete document template data model
To edit a data model in the list, click on . The Edit Data Modeldialog opens. Its functions
correspond to the Select data model dialog (see Section 7.2.2, “Add data models”).
To delete a data model from the document template, select it in the list and click on . .
7.2.4 The document template editor
After you have agreed on the data models of the document template, finish the Wizard for
creating a document template by clicking Finish.
The document template editor opens:
The document template editor definition includes the following tabs:
M/TEXT Classic 6.26 132

document templates
• Design: structure of the document template based on the assigned elements (see
Section 7.2.5, “Designing the document template”).
• Code: Code of the document template. (Supplementary functions are available in the Syntax
Tree view, see Section 5.3.4, “The syntax tree to the code”.)
• Metadata: Metadata is composed of general project metadata and user-defined metadata.
They can all be customized on this tab template specific (cf. Chapter 11, Metadata).
• Overview: Overview of the agreements and test of the data binding using test data (see
Section 7.2.7, “Overview of the document template”).
7.2.5 Designing the document template
By running the Wizard, you have made a number of necessary arrangements for embedding the
document template.
The actual design of the document template is done in the Document Template and Details
panes of the Document Template Editor, where the Details pane is used to specify each
selection under DocumentTemplate.
The conditions and case distinctions defined in a template are evaluated at the time of
document creation. The values valid at this time determine the document structure. If
the values change in the document that has already been created, this no longer has
any effect on the document structure.
For information on the document template structure, see Section 7.2.5.1, “Designing the
document template structure” and for detailed information on the document template
elements, see Section 7.2.5.2, “Define details of document template elements”.
7.2.5.1 Designing the document template structure
Function Explanation
Add element
Select in the Design tab or Add in the context menu of
the template (also in the Design tab).
You have the choice between the following elements:
M/TEXT Classic 6.26 133

document templates
Function Explanation
The elements in detail (1) • Model: The model is inserted from the directory tree of the
workspace. On the right you can see all the variables and
data fields it contains. By double-clicking, you can assign
values to the parameters (e.g. variables and data providers).
The code completion function is available (see Section 5.3.5,
“Code completion during input”). If models are renamed
in projects, their names are automatically adjusted in the
template (refactoring).
Notes:
• If you hover over the name of a referenced
model in the template code while holding down
the <Ctrl> key, the description (i.e., the first .DSC
line) of the model is displayed.
• Using the File Selectiondialog, it is also possible to
create a new model that is automatically inserted
into the current document template after the
definition.
• Include subtemplate (.INC): A document or model from
the file system is inserted and resolved when opened in the
editor.
• Loop (.FOREACH): Elements of repeating structures can be
processed in a loop with this statement.
• Assignment (.SET): Assignment of a data field to a variable.
• Block command (.WITH ... AS): Nodes of a data model can
be addressed under a different name with this statement
(Simplification of the notation).
• Insertionpoint (.IP): An insertion point with the associated
rule file (.mipr) is inserted here (see at Section 7.3, “Insertion
points”).
Hints:
• Using the File Selectiondialog, it is also possible to
create a new insertion point that is automatically
inserted into the current document template
after the definition.
• Content can be added within the insertion point
if desired (all listed elements are available again).
• Case distinction (.SWITCH/.CASE): A condition is expressed
that opens several .CASE possibilities from which a unique
selection is made.
• Condition (.IF): Here, selection criteria for certain actions can
be formulated with the help of a designer.
Under Window - User preferences - M/TEXT - Source
editor you can set the maximum number of
repetitions when testing loops. Default is 1000.
Delete element You can delete elements either
•
via the icon ,
• via the context menu Removeor
M/TEXT Classic 6.26 134

document templates
Function Explanation
• You select the element and press the <Del> key.
Move element down You can move elements downwards either
•
via the icon ,
• via the context menu Move downor
• You select the element and press the <Alt + ↓> key.
Move element up You can move elements upwards either
•
via the icon ,
• via the context menu Move upor
• You select the element and press the <Alt + ↑> key.
Large symbols
Select to increase the size of the symbols in the document
template.
7.2.5.2 Define details of document template elements
Details about ... Explanation
... Document template in
general
The document template details allow you to control the document protection
and the mail merge.
The document protection can be differentiated: The content of a document
can be protected via the checkbox. Furthermore, it can be agreed separately
for the document whether changes in the model dialog and the attachment or
editing of attachments are allowed.
The functionality of the mail merge is agreed at this point by clicking the
checkbox and selecting a data model as the start element if desired. For more
information, see Section 7.2.8, “Designing a document template for a serial
letter”.
M/TEXT Classic 6.26 135

document templates
Details about ... Explanation
... Model
Here the selection of a model from the project or workspace takes place. In
addition you can assign concrete values to the parameters in the model already
over the template. For this purpose, it is also possible to open the model dialog
at this point.
• Please note that the singleton flag is not taken into account when
inserting models in a template (see Section 5.4.1, “Explanation of
the model overview”).
• If referenced models are renamed in the workspace, the references
are automatically adjusted (refactoring).
... Include Models or documents can be included in a document template via a selection
dialog of the file system.
This is done internally via an .INC statement with the optional parameter
resolve=true, which ensures that the included document or model is resolved
the first time it is opened in the M/TEXT editor.
M/TEXT Classic 6.26 136

document templates
Details about ... Explanation
... loop and
... Block command
The structure of the data that is read into the template via the loops/block
commands originates from a data model. You can select this in the details
area. All data fields of the current user as well as all data models and data
nodes of the current and referenced projects are available.
The alias agreed here for the selected data model can be used for further
processing of the data, e.g. in modules.
... Assignment
In the Variable field select a model or a metadata from the document template
or from a referenced project Browse.
Via Expression metadata, variables or data model nodes are assigned to the
selected variable.
... Insertion point
Select the rule file (.mipr) for the insertion point in the document template.
... Condition
Via you can define a condition.
7.2.6 Document template metadata
The Metadata tab of the document template lists the standard and user-defined metadata
defined for the project. If you wish, you can customize them for the document template and - if
the metadata is defined accordingly - use them multiple times.
You can read how the customization is done at Section 11.1, “General information about
metadata”.
A special attention deserves the metadata
M/TEXT Classic 6.26 137

document templates
• Versioning, which you use to agree that all documents created based on this document
template will be versioned, and
• Editor/DefaultDocumentName, which allows you to specify a default name for the
documents created based on this document template - but which can be customized at
runtime.
For the user-defined metadata, the descriptions are additionally displayed on the right
for targeted selection.
7.2.7 Overview of the document template
The tab Overview serves
• general settings for the document template,
• lists the agreed modules and data models and
• offers the possibility to define test data bindings and test data sources.
M/TEXT Classic 6.26 138

document templates
Title and description of the document template can be localized in the General area
via localize. For more information, visit Section 5.3.7.7, “Entering special characters
(Unicode and ASCII)”.
7.2.7.1 Test document template
The document template test is based on several defaults:
• Select the data binding on which to base the test. By default, you will be offered the data
bindings from the current project. However, you can also display and select all other data
bindings in the workspace.
• In the Test Cases section, you can predefine different test cases for the data binding. For this
purpose, a separate data source is assigned to each test case under Test Data Sources.
Option Explanation
Add test data source
Rename test case
The selected test case is deleted from the list.
The test is performed with the currently selected test case.
M/TEXT Classic 6.26 139

document templates
• Under Test data sources you can select the master data of the test. All projects with XML, JSON
and CSV files in your workspace are available for selection.
• The test is started via the selection Test data binding. As a result you will see the finished
document filled with data.
• In the Test Cases view(Window - Display View - Other... - M/TEXT - Test Cases) you can activate the
data of a test case with a double click and display the test result.
• Under Objects to be embedded you can define a list of attachments that will be attached to
the target document when a test case is executed from the workspace. This allows you to test
templates to which attachments are added at runtime via the API.
• The parameters you defined in the data mapping are listed under Parameters. They are taken
into account when testing the document template.
7.2.7.2 General agreements
In the General section you can make general agreements for the appearance of the template in
the M/TEXT user interface.
All general definitions for the document template are localizable via so that they are
displayed in the document language at runtime.
Option Explanation
Title This localizable title of the template is displayed for template selection in the M/TEXT
user interface. Therefore it should be as meaningful as possible.
If no title is specified, the name of the template file is displayed during
document creation.
Symbol
Click next to the Symbol field on next to the Icon field to select a graphic in the
workspace that will precede the template title in the template selection list.
• If the project is localized, you can then use the same button to select
additional icons for the different languages.
• If referenced icons are renamed in the workspace, the references are
automatically adjusted here (refactoring).
Preview graphic If you wish, you can assign a preview to the template, which will be displayed in the
M/TEXT user interface during template selection. You can create such a preview, for
example, as a TIF file from a screenshot and store it in the file system. The preview is
displayed in the M/TEXT user interface for the selection of the appropriate template.
M/TEXT Classic 6.26 140

document templates
Option Explanation
•
If the project is localized, you can then use the button button to
select additional preview images for the different languages.
• If referenced images are renamed in the workspace, the references are
automatically adjusted here (refactoring).
Description Localizable description of the template for template selection in the M/TEXT user
interface.
Example of a preview graphic
7.2.7.3 Regression tests
To include test cases in the automatic regression tests, activate the Include test cases in automatic
regression tests checkbox.
Test cases where the documents to be generated contain dialogs or PGM Java cannot be
processed by the regression test tool and should not be activated via the checkbox.
See the M/TEXT manual "Serie M/ Tools" for detailed information on the regression test
tool.
In the code, the system variables *92, *98, *MT-SDATE, *MT-TIME and *MT-TIMEX are set to the
date value of the fixedDate parameter passed when the regression test tool is called.
For own queries within the model the variable *MT-REGRESSIONTEST can be checked:
.IF *MT-REGRESSIONTEST<>true
regression test OFF
.ELS
regression test ON
.END
M/TEXT Classic 6.26 141

document templates
7.2.8 Designing a document template for a serial
letter
The functionality of the document template can be used to create serial letters. Prerequisite for
this is in each case an XML data source, which contains a recurring data structure, with which
several documents can be 'supplied' (e.g. different address data). Using the .SERIAL statement or
in the template editor of M/Workbench, you define which data model node marks the document
change.
The frequency of this data model node determines the number of documents output.
If you create a document based on such a template, an M/TEXT document is created which
contains the data for all documents. If this document is prepared for print, one output document
is produced per document data block (e.g. several documents in M/OMS).
7.2.8.1 Create mail merge template
1. To create the template for a mail merge letter, first proceed as described at Section 7.2,
“Creating a document template”.
2. In the document template editor, activate the Create mail merge option.
3. Then, under Data Model, agree on the node whose data will vary in the mail merge letters.
In the following example, the address data of the $ADR node varies.
If such a document is loaded into the editor, only the first variation of the document is
displayed for performance reasons.
M/TEXT Classic 6.26 142

document templates
7.3 Insertion points
An insertion point defines a specific position in a document template where free text or selected
models can be inserted at runtime in the document according to certain rules. The introduction
of these insertion points guarantees that even protected documents can only be adjusted at
these positions and in the agreed manner.
The insertion rules are stored in a separate file with the extension .mipr. At runtime, the
template accesses this rules file via the insertion point and takes the necessary information for
model selection from it.
The following information can be defined for an insertion point via the insertion point rule file:
• The type of the inserted object (free text, models).
Free text: only text and no models may be inserted
models: only predefined models and no text may be inserted
• which models can be inserted
concrete model list or
flexible metadata query (already within M/Workbench a metadata based query can be used).
Insertion points cannot be nested.
For more information, see " Defining .IP Insertion Point in a Protected Document
Template" (MTextKommandos_En.pdf) in theReference "M/TEXT Classic Commands".
7.3.1 Creating an insertion point rule file
To create an insertion point rule file, select the project and choose New - Other... from the menu
or context menu. - M/TEXT Application Design - Insertion Point Rule
The New Insert ion Point Rule Wizard opens.
• Choose a name for the insertion point rule and close the Wizard with Finish.
The XML editor for defining the insertion point rules opens.
The rules are arranged in a tree, each of which contains
M/TEXT Classic 6.26 143

document templates
• a metadata query for model selection and/or
• a concrete list of models allowed at the insertion point.
7.3.2 Define insertion point rules
On the right side of the insertion point rule editor, depending on the selection on the left ...
• the general definition for the insertion point (allow text and/or blocks to be inserted, display
model search tree and optional input of the (localizable!) description of the insertion point
entered here in the document structure of the user interface),
• the value input for the list of allowed models and
• the definition of the conditions for the metadata query.
Following the definition of the rules, only the allowed models are offered when selecting models
via the model search dialog.
If an insertion point rule file includes both a model list and a metadata query, the resulting
model lists are merged. If neither a list nor a metadata query is stored, all available models are
offered.
A matching of the offered models is only done by these rules in the .mipr file. Neither
in the formatter nor in the API any further check is done.
The following options are available directly or via the context menus:
Option Explanation
in the tree: Insertion point
Allow text insertion The user has the right to enter or delete text in the insertion point.
With this selection it is also allowed to dissolve models.
Allow inserting models The user has the right to insert or delete models in the insertion point.
Display model search Default|Yes|No
tree
Default: If a model search tree is defined for the current or a referenced
project, it will be used and the displayed models will be filtered with the
insertion point rule.
Yes: The model search tree is displayed in the editor for model selection.
M/TEXT Classic 6.26 144

document templates
Option Explanation
No: The model list filtered by the insertion point rule is displayed.
Description in document This text appears next to the insertion point in the document structure.
structure
In the tree: Allowed models
Allowed models (list) The insertion point can be given a list of allowed models via the Details view.
The selection of the models is done via where the models of the current
project and all referenced projects are offered.
In the list of the permitted blocks, the blocks and, for better orientation, also
the projects in which the blocks are located, are subsequently displayed.
The list of the models can be sorted by model name as well as by
project (first click ascending, second click descending, third click back
to the original order).
Allowed models The insertion point can be given exactly one metadata query for allowed
(metadata query) 1. models. Metadata-value pairs are defined in the query, which are used for
dynamic model selection.
The following conditions are available for defining the query:
The conditions can be nested.
Allowed models Notes on the value: In order to adapt the model selection to the data situation
(metadata query) 2. in the document, not only a constant value can be set for the value, but also a
value from a data model node or a variable from a document. For this, either
the data model node ($datamodel.node) or the variable name (*variable) must
be entered in the value field.
The ModelRoles metadata can be used to link the selection of
models offered within an insertion point to a role defined in M/USER.
For further uses of variable name and dataprovider expression, please
refer to the reference ""M/TEXT Classic Commands.
You can use the toolbar of the Details view to remove selected models or conditions
from the list or to change the order of the conditions.
M/TEXT Classic 6.26 145

document templates
7.4 The template search tree
The template search tree is developed within M/Workbench and is used to provide the user at
runtime with exactly the document templates that are appropriate for his current work situation.
In order to implement this task as clearly as possible, the basic conceptual idea is to define a
comprehensive template search tree for the entire workspace, which can be designed using
the metadata of all projects in such a way that the selection of templates offered is dynamically
adapted at runtime and corresponds exactly to the needs of the specific work situation.
• To keep the complexity as low as possible, it is also recommended to manage the
metadata in a superordinate project for all projects and to define only as much
metadata as is necessary for the purposeful organization of the templates and
models.
• When the template search tree is opened on a client that uses a local derby cache, all
projects that contain the definition of a template search tree with localized resources
are automatically transferred to the cache. This can cause a delay. Therefore, we
recommend using only one template search tree in a base project. An option could
also be to pre-install the client cache so that the resources only need to be updated
and not completely re-transferred when the user first opens the dialog in the work
session.
Nevertheless, it is possible to further specify this general template search tree by one search tree
per project. In the M/TEXT user interface, the templates of the individual template search trees
are then displayed in combination.
The template search tree is implemented in such a way that it is based on the selection of
predefined data bindings and accordingly only suggests these when defining.
• To create a template without data, simply use a data binding without data source and
a document template.
• At runtime, the user is given the ability to create personal favorites (templates) in the
template search tree, which are displayed in a folder called Favorites. This behavior
can be disabled. To do so, use the following entry in the client.ini file:
[MTEXT|CS|Datamappingui]
ShowFavourites=true|false
7.4.1 Create template search tree
1. To create a template search tree, select the project and choose New - Other... from the menu
or context menu. - M/TEXT Application design - Template search tree.
The Wizard opens.
2. In the subsequent dialog, select the project to which you want to assign the search tree.
All projects for which no template search tree has yet been defined are suggested. The
previously selected project is preselected.
In the alphabetical list of projects, the lowercase projects follow the uppercase
projects.
3. Click Finish.
M/TEXT Classic 6.26 146

document templates
The template search tree editor opens for further definition. At the same time, the template
search tree is created under the fixed name templatetree.mst in the main directory of the
project.
• The name and description of the folders can be localized in the template search tree.
• For greater clarity, you can see in the title of the template search tree to which project
the current template search tree is assigned.
7.4.2 The folder tree
The folder tree on the left side of the dialog is used to manually compile the folders, just as they
are displayed at runtime when creating new documents. On the right side, the contents of the
folder selected on the left are defined separately.
When dynamically compiling the folder contents via the metadata, it is not necessary to
define the folder tree in detail, especially since the lowest folder level is automatically
built up via the metadata hierarchy.
M/TEXT Classic 6.26 147

document templates
7.4.2.1 Describe folder
To add a description to the folder, simply click in the Description column next to the folder name.
An input field opens and you enter the description.
At runtime, this description provides information about the folder's contents.
7.4.2.2 Manage folders
The following options are available for managing folders:
| Function | Context menu | Explanation                          |
| -------- | ------------ | ------------------------------------ |
|          | Add          | Create folder                        |
|          | Remove       | Delete selected folder               |
|          | Move down    | Move selected folder down            |
|          | Move up      | Move selected folder up              |
|          | Rename       | The selected folder will be renamed. |
7.4.2.3 Localize folder
Both the folder names and their descriptions can be localized:
•
When creating a new folder, you can localize the name of the folder via   localize.
• To localize the folder description, click in the field to the right of the folder name and press
.
7.4.3 The folder content
The folder content with the document templates is either composed statically by selecting the
template list manually, or it is composed dynamically by using metadata.
M/TEXT Classic 6.26 148

document templates
7.4.3.1 Automatically generate subfolders and template list
(metadata-based)
The dynamic composition of the folder contents is done using the metadata, where the
metadata hierarchy is used to automatically create the folder tree with the templates, and the
metadata query restricts the contents of the folders using certain conditions.
This approach has the consequence that it is not necessary to define the folder tree.
You can use the TemplateRoles metadata to link the dynamic selection of templates to
the roles defined in M/USER.
The metadata hierarchy you create here also represents the lowest level of the folder tree at
runtime. The folder names correspond to the names of the selected metadata elements. The
description of the folder is displayed next to the folder name. For more information on building a
hierarchical search tree and the prerequisites, see Section 11.4.3, “Example 3: Structured search
tree (hierarchical metadata)”.
The Leave folder empty (suppress display of contained resources) option causes templates to be
displayed only within the folders in which they reside during template selection at runtime. By
default, all templates located within a folder are also displayed at the same level as the folder.
Function Explanation
The following window opens:
It lists all metadata that are defined as "searchable" in the project metadata and are valid for
the current project.
Select the desired metadata and confirm with .
M/TEXT Classic 6.26 149

document templates
Function Explanation
The selected metadatum is deleted from the list.
The selected metadatum is moved down.
The selected metadatum is moved up.
You can restrict the template selection that is found via the metadata and inserted into the
template list by specifying conditions for the values of the metadata that the found values must
match.
Below the query list you can see the syntax of the currently selected query displayed.
Function Explanation
Use this selection to add a condition for the values.
In detail, there are the following options:
That is, either direct conditions can be defined, or AND- or OR-linked conditions.
For the input of a condition the fields Field, Operator and Value have to be agreed.
Field Under Metadata field you select a metadata field via the icon icon to select a metadata
field:
M/TEXT Classic 6.26 150

document templates
Function Explanation
Operator Via the arrow you get to the dropdown menu with the following options for the operator
between metadata field and value:
Value The agreed value is entered manually.
The selected query is deleted from the list.
The selected query is moved down.
The selected query is moved up.
7.4.3.2 Creating template list manually (statically)
First, select a folder on the left whose contents you want to define here.
The folder contents agreed for the parent folder Templatesare offered for all folders at runtime,
the folder contents agreed for subordinate folders only for the specific folder in each case.
The following options are available for the static selection of templates:
M/TEXT Classic 6.26 151

document templates
Function Context menu Explanation
Add template The File Selection dialog is displayed and you select either a
template (Data Binding) from the current project or, if desired,
from all projects in the workspace. The template (Data Binding) is
added to the list.
Remove The selected template (Data Binding) is deleted from the list.
Down The selected template (Data Binding) is moved down.
Move up The selected template (Data Binding) will be moved up.
Sort alphabetically The templates (Data Bindings) will be sorted alphabetically.
7.4.3.3 Test template search tree
Metadata-based template search trees can be tested using the Template Search Tree view.
To do this, select Window - Display View - Other... from the menu. - M/TEXT - Template search tree.
The Template Search Tree view shows all template search trees defined in the workspace with the
assigned templates as well as an overview of the resulting metadata with their values.
The view takes into account the roles of the currently selected test user. When you
switch between test users and refresh the Template Search Tree view each time, you
can see which templates are available for that user.
M/TEXT Classic 6.26 152

8. Mapping of document languages
and clients
This chapter shows an example how documents can be produced in different languages under
M/TEXT Classic depending on the data situation.
8.1 Document languages via project
fragments
The preferred implementation for supporting different document languages under M/TEXT
Classic is the use of project fragments. Here the fragment technique is used (see the manual
Ressource management in Serie M/).
The basic idea is that all language-dependent parts of all templates and models are swapped
out into separate text models, which are covered by the fragment technique in special language
project fragments.
Example: Language-dependent fragments (M/TEXT Classic only)
There are the projects General and KFZ. The Generalproject contains resources that
are valid throughout the company, such as a model with the board line. The project
KFZ contains templates, models and other resources of the division KFZ. To make this
scenario multilingual, all language-dependent resources (texts, graphics, if applicable)
are outsourced to fragment projects. For this purpose, fragment projects are created for
each project for all languages to be supported.
The model with the German board line from the General project is moved to the
German fragment of the General project, while a model with an English board line is
stored in the English fragment of this project. The same is done with the language-
dependent resources of the KFZ project.
This technique can also be used to map different clients that run on the same text application
but have slightly different resources (logos, layouts, ...). An example of this can be found in the
manual ""Ressource management in Serie M/.
M/TEXT Classic 6.26 153

Mapping of document languages and clients
8.2 Document languages and clients via
project fragments
If both document language and client are to be controlled via project fragments, the document
context is designed in two stages. So project fragments are created
• ... both for different languages
• as well as for different clients (e.g. business lines, business units or similar).
Example:
Documents with the same structure should display different logos depending on the
client/business division. In addition, the documents should display text models in
different languages depending on the recipient.
There are the following cases to consider:
• A resource is exclusively language-dependent. This applies, for example, to a text
module that is to be made available for different languages.
• A resource is exclusively client (or division) dependent. This applies, for example, to
a layout model that contains a division-dependent logo or represents the document
structure for different business divisions in a slightly different form.
• A resource is both language-dependent and client-dependent. This can apply, for
example, to layouts that look different for each business area and contain different
graphics or board lines per document language.
These cases can be mapped as follows:
• Project resources that are both language and client dependent are stored in
combined fragment projects. Within the project General, for example, a German model
#Layout.mtxm, which contains the layout for the health insurance division, is stored
in the fragment project General[DE,Kranken].
• Project resources that are exclusively language-dependent are stored in language
fragment projects. For example, in the General project, a German text model
#Text.mtxm is stored in the General[De] fragment project.
• Project resources that are exclusively client-dependent are stored in client fragment
projects. For example, within the General project, a layout #Layout.mtxm model for
the health insurance line of business is stored in the General[Health] fragment project.
In the document template, the fragment context is declared using the two data model
nodes language and line (for the current output language and the current division) as
follows:
.BASE DokumentProjekt
.USES Document.dataModel AS $DATA
.FRAGMENT $DATA.language,$DATA.line
...
Resources are then searched for in this order:
1. Fragment project [language, division]
2. fragment project [language]
3. Fragment project [division]
M/TEXT Classic 6.26 154

Mapping of document languages and clients
4. Parent project
The search order for (2) and (3) can be reversed by having the fragment declaration
name the division (or client) first and then the language. In this case, however, the
fragment declaration for the combined fragment projects must also name the division
first and then the language.
M/TEXT Classic 6.26 155

9. Integrating external data sources
9.1 The M/USER data provider
Simple M/USER user data and role data are made available via a data provider. Using certain
keywords, which you can recognize by the introductory '$', the data can be included in models,
variables and documents.
The insertion of data into M/TEXT Classic models is supported by the shortcut <Ctrl + Space> with
the code completion function.
A server connection must be available to access the current M/USER data.
9.1.1 Data provider for user data
There are three ways to identify the user within the keyword:
1. via the parameter CurrentUser
2. via the parameter users.<loginId ofa test user>
3. via a variable *var that assigns a unique loginId.
Examples:
• Via the $CurrentUser.firstNamekeyword, the first name of the current user is
inserted directly into the document or a model.
• The $CurrentUser.Role.countkeyword inserts the number of roles assigned to the
current user into the document or a model.
• Via $users.1234.telephone the phone number of the user with login id 1234 is
inserted directly into the document or a model.
• The user is identified by a login id in a variable. The variable is set in the model:
.SET *
LoginId
,anakin
PresentationName: $users.*LoginId.PresentationName
The keyword identifies the user via the *LoginId variable.
M/TEXT Classic 6.26 156

Integrating external data sources
9.1.2 Available M/USER data
The following user data can be retrieved via the keywords:
User data
AbsentFrom Absent from
AbsentReason Reason of absence
AbsentTo Absent until
Attributes Attributes assigned to the user
Email Email address
Fax Fax number
FirstName FirstName
Guid Guid
HomePrinter Default printer
Language Language
LastName Name
Location Place
LoginId LoginId
LoginName Login name
Position Position
PositionNo PositionNumber
PresentationName PresentationName
ReportsTo Reports to
Role Roles assigned to the user
Room Room number
Telephone Telephone number
UserClass User class
Access to role names with special characters
Role names with special characters cannot be accessed using $CurrentUser.Role.xy, the
usual syntax for accessing data models.
Role names with special characters can be accessed via the syntax
$CurrentUser.Role.get("xy"). Only the round bracket on the right is an exception (e.g.
$CurrentUser.Role.get("a)b") does not work).
The $DataModel.get("name") syntax can be used for any data model or metadata (it is
not limited to $CurrentUser.Role ).
9.1.3 Example model for inserting user data
.DSC Bausteinbeschreibung
.MAX *10
.IMG FONT F1 '' 14
.DSC SET *01,$CurrentUser.LoginId
.DSC SET *02,$CurrentUser.PresentationName
.DSC SET *03,$CurrentUser.FirstName
.DSC SET *04,$CurrentUser.LastName
M/TEXT Classic 6.26 157

Integrating external data sources
.IMG *01 03 18 A7 20 MAXLENGTH=0
.IMG *02 04 18 A7 20 MAXLENGTH=0
.IMG *03 05 18 A7 20 MAXLENGTH=0
.IMG *04 06 18 A7 20 MAXLENGTH=0
.IMG 01 04 S7 'M/User data' Font=F1
.IMG 03 02 S7 'LoginId'
.IMG 04 02 S7 'PresentationName'
.IMG 05 02 S7 'FirstName'
.IMG 06 02 S7 'LastName'
.ETX
.ECK
<U>User properties from the model dialog:<G>
LoginId: <30>*01
PresentationName: <30>*02
FirstName: <30>*03
LastName: <30>*04
<U>User properties by login id (docu):<G>
LoginId: <30>$users.docu.LoginId
PresentationName: <30>$users.docu.PresentationName
FirstName: <30>$users.docu.FirstName
LastName: <30>$users.docu.LastName
<U>Login id in a variable:<G>
.SET *LOGINID,docu
LoginId: <30>$users.*LOGINID..LoginId
PresentationName: <30>$users.*LOGINID..PresentationName
FirstName: <30>$users.*LOGINID..FirstName
LastName: <30>$users.*LOGINID..LastName
9.1.4 Example model to retrieve user's role
memberships
.MODEL type=NORMAL
.SET *NEW_VARIABLE,$CurrentUser.LoginId
Login id: *NEW_VARIABLE
.SET *ROLE_CNT,$CurrentUser.Role.count()
RoleCount: *ROLE_CNT
.SET *I,0
Roles:
.DSC dump all user roles
.WHILE *I<*ROLE_CNT
.PAR
$CurrentUser.Role.get(*I)
.ADA *I
.END
.DSC check if user has a role
.IF NOT isEmpty($CurrentUser.Role.folder.test)
The user has the test role from folder.
.ELS
The user does not have a test role from folder.
.END
M/TEXT Classic 6.26 158

Integrating external data sources
9.1.5 Data provider for role data
The data provider $Roles provides a list of functions (like indexOf()) but also of data (like
$Roles..Attribute) for data retrieval from M/USER, which can be further specified using various
keywords.
9.1.6 Data providers in .FOREACH loops
.FOREACH loops can be used to iterate over all elements of $Roles.items(), $Users..Attributes and
$User..Roles.
M/TEXT Classic 6.26 159

10. Variables in M/Workbench
Variables in M/TEXT Classic serve as placeholders for any expressions.
10.1 Variable in M/TEXT Classic
This chapter explains the use of variables in M/TEXT Classic.
10.1.1 The variable editor
The variable editor is part of the comfortable environment for the development of projects,
models, forms, templates, etc. It is used to define and manage variables.
It is used to define and manage variables. They are given a meaningful name and an explanatory
comment so that they can be easily identified in lists.
The number of variables that can be managed is unlimited. They can be managed centrally in a
variable project or assigned to individual projects.
10.1.2 Variable definition
Defining a variable involves not only creating the variable file, but also editing it using the
variable editor.
10.1.2.1 Creating a new variable
To develop a new variable file, a separate Wizard is available to guide you through the necessary
steps.
• Select a project to which the variable is to be subordinated and choose in the menu New -
Other... - M/TEXT Data modeling - Variable.
The Wizard will open.
M/TEXT Classic 6.26 160

Variables in M/Workbench
1. To select a container, click Browse to display a list of projects and containers to which the
variable can be assigned.
2. Agree on the name of the new variable.
The following rules apply to the names of non-numeric variables:
• The name is case-insensitive, since internally all letters are automatically
implemented in upper case.
• The name must start with A...Z or a...z. It can be followed by any characters.
Exceptions:
, * . < > ( ) { [ ] } ! ? \ " + - ; / % = ^ ' ` & ; as well as spaces and tabulator
jumps.
Hyphens may be used for the system variables of M/TEXT ('*MT-') and
M/OMS ('*MOMS-').
3. Describe the variable.
4. Select the type of the new variable: string, value list, boolean value, date, printer name,
integer, real number, or time. This decides what checks are made at runtime.
For more information, see Section 10.1.2.3, “Editing variable definition”.
5. Select the type of dialog box that will be associated with the variable. The values offered
are none, check box, combo box, date field, input field, list field, memo field, and radio
button.
M/TEXT Classic 6.26 161

Variables in M/Workbench
For more details on dialog boxes, see Section 10.1.2.3.6, “Options for the dialog
boxes” and the description of the model designer at Section 5.2.3, “Insert
components”. By default, no dialog box is declared.
6. Click Finish.
The new variable file .var is created and subordinated to the selected project/container:
At the same time, the variable editor is automatically opened with the new variable file .var.
10.1.2.2 The variable editor
The variable editor contains the definition of the variable as it was made in the editor, and
adjustments can be made via it.
• Click on the variable to view the name and description on the right under General.
• Click on the type to get information about the variable type on the right under General.
• Choose the maximum length of the variable field and
M/TEXT Classic 6.26 162

Variables in M/Workbench
• decide whether the field should act as a mandatory field, i.e. must be provided with a value in
the model dialog.
• Click on the dialog box to obtain information about the dialog box agreed during variable
creation under General on the right.
Here you can change the selection of the dialog box, enter a label in the dialog and determine
the length of the field, etc. (see Section 10.1.2.3.6, “Options for the dialog boxes”).
• Finish the variable definition by saving it via File - Save.
• In the code you can agree that the final value of a variable is set only after formatting.
This also applies to indexed variables. For more information on this, see ".SET" in the
"M/TEXT Classic Commands" reference.
• For the options and properties of the variable in the specific context of a model,
see Section 4.3.1, “Variables in models” and at Section 10.1.2.3, “Editing variable
definition”).
10.1.2.2.1 Open XML file of the variable
The variable definitions, consisting of name, variable type and variable value(s), are saved as an
XML file.
To open the XML view of the variable, click on the Code tab below the variable dialog.
Changes to the variable definition can also be made in the XML code.
M/TEXT Classic 6.26 163

Variables in M/Workbench
10.1.2.3 Editing variable definition
While editing variables, all models should be closed for performance reasons.
10.1.2.3.1 Change variable type
Select Variable Editor the type and choose under General as TYPE between the types Boolean,
Date, Printer name, Integer, Real number, Time, Value list and String.
To delete a variable type completely in exceptional cases, open the XML code via the tab
below the variable dialog and delete the corresponding lines.
10.1.2.3.2 Add variable type
Switch to the XML code of the variable and insert the code
<type />
code. Switch back to the variable editor and add the type under General.
10.1.2.3.3 Add variable value
In the Variable Editor, select the type and choose Add Allowed Values in the context menu.
Repeat this process for multiple values.
10.1.2.3.4 Delete variable value
Mark the value in the Variable Editor and press the Delete button or select Delete in the context
menu.
To delete all variable values, select Allowed values and delete them.
10.1.2.3.5 Creating a dialog box
Already during the variable definition it is possible to give variables a dialog box, which is used to
assign values to them in model dialogs. As soon as you insert the variables into a model dialog in
the model designer, this dialog is used.
When the variable is created, the template of a dialog box with the type none is automatically
created. Select the dialog box and choose between none, date field, input field, combo box,
check box, list field, memo field and option group under General.
For more details about the dialog boxes, see the description of the model designer at
Section 5.2.3, “Insert components”.
M/TEXT Classic 6.26 164

Variables in M/Workbench
10.1.2.3.6 Options for the dialog boxes
The label of a field should not be longer than 25 characters to be fully visible in the
dialog.
Dialog box Options
Date field • Label: field label in dialog
• Length: maximum length of the variable value
• Four-digit year: by default, a four-digit year is assumed. Uncheck the box to
switch to a two-digit year.
Input field • Label: field label in the dialog
• Length: maximum length of the variable value
Combo box • Label: Field label in dialog
• Length: maximum length of the variable value
• Size of the drop-down menu: Number of visible lines when opening the
field, you can scroll to more entries.
• Editable: In addition to predefined values, a value can also be entered
manually.
Checkbox • Label: field labeling in dialog
• Value for checked: automatic value that is passed if the field is checked.
• Value for unchecked: automatic value that will be passed if the field is not
checked.
List field • Label: field label in the dialog
• Width: maximum length of the variable value
• Height: number of lines
Memo field • Label: field label in dialog
• Width: maximum length of the variable value
• Height: height of the list field in lines
• Number of lines: Maximum number of lines displayed.
Option group • Label: field label in dialog
• Width: maximum length of the variable value
• Height: height of the option field in lines
To completely delete an assigned dialog box in exceptional cases, open the XML code
via the tab below the variable dialog and delete the corresponding lines.
10.1.3 System variables
System variables are global variables by type, which get their values assigned by the system.
While the values of the system variables *91 to *99 cannot be changed in principle, this is
possible in M/Workbench for the system variables whose name begins with *MT-. For example,
M/TEXT Classic 6.26 165

Variables in M/Workbench
it can be useful to supply the variables *MT-FOLDER, *MT-USERNAME or *MT-DOCUMENT with
simulated values from the runtime environment for test purposes.
System variables can be transferred to another variable (local or global) using the .SET command.
System variables can be used directly in logical queries. Their contents are available document-
wide during formatting. You can display all system variables directly in model dialogs.
The values of the system variables whose name begins with *MT- can be assigned
simulated values from the runtime environment in M/Workbench for test purposes in
the document.
A list of the available system variables with supplementary information on the
individual system variables and their use can be found in the reference "M/TEXT Classic
Commands."
10.1.3.1 Available System Variables
|     | Systemvariable | CS Editor | CS Explain | CS Preview |
| --- | -------------- | --------- | ---------- | ---------- |
*90
|     | Procedure variable e | no  | "jump" | no  |
| --- | -------------------- | --- | ------ | --- |
(false)
|     | Procedure variable v | ja (full) | no  | ja (falsch) |
| --- | -------------------- | --------- | --- | ----------- |
*91
|     | Cursor Position | no  | yes | no  |
| --- | --------------- | --- | --- | --- |
*92
| 01-08 | Username        | LoginID | M/... | M/...       |
| ----- | --------------- | ------- | ----- | ----------- |
| 09-16 | reserved        |         |       |             |
| 17-24 | Time            | yes     | yes   | yes         |
| 25-30 | Operatingsystem | WIN32   | WIN32 | KCC / WIN32 |
| 31-31 | WBatch          | 2       | E     | T           |
| 32-34 | EOJ-Counter     | nnn     | nnn   | nnn         |
| 35-42 | Printername     | no      | no    | WIN         |
| 43-44 | Key Code        | ja      | no    | no          |
| 45-47 | User class      | no      | no    | no          |
| 48-49 | reserved        |         |       |             |
| 50-50 | Label           | W       | W     | W           |
*93
|     | Section/Group | cryptic | cryptic | cryptic |
| --- | ------------- | ------- | ------- | ------- |
*94
|     | Line number | no  | no  | ja  |
| --- | ----------- | --- | --- | --- |
*95
|     | Duplicate label | "Duplicate" | no  | no  |
| --- | --------------- | ----------- | --- | --- |
*96
|     | Paragraph no. | ja  | no  | ja  |
| --- | ------------- | --- | --- | --- |
*97
|     | Document name | cryptic | Name | NAME !!! |
| --- | ------------- | ------- | ---- | -------- |
M/TEXT Classic 6.26 166

Variables in M/Workbench
|     | Systemvariable | CS Editor | CS Explain | CS Preview |
| --- | -------------- | --------- | ---------- | ---------- |
*98
|     | Currente Date (short | dd.mm.yy | dd.mm.yy | dd.mm.yy |
| --- | -------------------- | -------- | -------- | -------- |
form)
*99
|     | Page number | yes | no  | yes |
| --- | ----------- | --- | --- | --- |
*MT
| *MT-BULLETVALUE | Value of last bullet point | yes | yes | yes |
| --------------- | -------------------------- | --- | --- | --- |
or numbering
| *MT-DOCUMENT          | Document name      | yes | yes | yes |
| --------------------- | ------------------ | --- | --- | --- |
| *MT-FOLDER(n)         | Full folder name   | yes | yes | yes |
| *MT-FORMAT-COUNT      | Formatier counter  | yes | yes | yes |
| *MT-LOGINNAME         | Login name of user | yes | yes | yes |
| *MT-Metadata.Assignee | Assigned user      | yes | yes | yes |
(Workflow)
| *MT-                   | Assigned user group(s) | yes | yes | yes |
| ---------------------- | ---------------------- | --- | --- | --- |
| Metadata.GroupAssignee | (Workflow)             |     |     |     |
| *MT-Metadata.State     | Document status        | yes | yes | yes |
(Workflow)
| *MT-MODE | Mode of model | yes | yes | yes |
| -------- | ------------- | --- | --- | --- |
formatting
| *MT-MODELNAME | Current model name      | yes | yes | yes |
| ------------- | ----------------------- | --- | --- | --- |
| *MT-PAGECOUNT | Number of pages         | yes | yes | yes |
| *MT-PAGENUM   | Page number             | yes | yes | yes |
| *MT-PFKEY     | Key code of key pressed | yes | yes | yes |
last
| *MT-PRINTER | Printer name | no (empty) | no  | yes |
| ----------- | ------------ | ---------- | --- | --- |
(Destination)
| *MT-SDATE | current system date | yes | yes | yes |
| --------- | ------------------- | --- | --- | --- |
| *MT-TIME  | current system time | yes |     | yes |
(hh:mm)
| *MT-TIMEX | current system time | yes |     | yes |
| --------- | ------------------- | --- | --- | --- |
(hh:mm:ss)
| *MT-USERNAME | Presentation name of | Login ID | yes | Login ID |
| ------------ | -------------------- | -------- | --- | -------- |
user
10.1.4 Variables in the context of M/Workbench
The general administration of variables is done in the view Variables. A number of functions are
available here via the context menu, relating to the checking of the variable definition, to the use
of the variable in projects and to the different versions of the variable definition.
M/TEXT Classic 6.26 167

Variables in M/Workbench
In the views Variables, only those projects are displayed that are open and contain at
least one variable definition. As soon as variables are created or deleted, projects are
opened or closed, the view is automatically updated.
10.1.4.1 Check variable
Select the variable and choose Evaluate in the context menu.
The variables are saved as an XML file. With this option you set a check program for syntax and
consistency check of the file in motion.
10.1.4.2 Find references
Select the variable and choose Find references in the context menu.
All projects are searched for the variable. The found locations are listed in the search dialog
together with the project and path.
10.1.4.3 Display local log
The variable definition must be saved.
Select the variable and choose Team - Display local log in the context menu.
The versions of the variable are listed with the date and the revision time in the view History of
the variable.
Depending on the version management system, you can compare versions, replace
current versions with previous ones, etc. using the context menu of the History view.
M/TEXT Classic 6.26 168

11. Metadata
11.1 General information about metadata
Metadata is structural, administrative or technical basic information about models, documents
and document templates. They offer high flexibility as well as independence in access and
process control.
They are defined globally in M/Workbench on project level in the resource project.metadata and
inherited from referencing projects. Metadata can be assigned one or more values. Depending
on the definition, this value can be overwritten in subordinate objects and/or transferred to the
generated document instances.
This chapter applies to both M/TEXT TONIC and M/TEXT Classic.
After creating the project.metadata in a project, a set of predefined standard metadata is
available, to which further user-defined metadata can be added on a company-specific basis.
For more information, see Section 11.2, “The default metadata” and Section 11.3,
“Custom metadata”.
The metadata defined in the project.metadata is available in the current as well as in the child
projects.
The values of metadata can be read and changed in models, procedures and via the API.
There are different notations for metadata that are used in different ways:
M/TEXT Classic 6.26 169

Metadata
• $Metadata.xxx can be used to read metadata values and is supported by code
completion.
• *MT-Metadata.xxx is used to set metadata in a .SET statement.
11.1.1 Creating project metadata
To create project metadata, select a project and choose New - Other - M/TEXT - Project Metadata
from the Project Explorer context menu or from the File menu - New - Other - M/TEXT - Project
Metadata.
The editor for defining the metadata will be opened:
The editor is composed of the structure with the default metadata and the user-defined
metadata on the left. The properties of the metadata selected on the left are displayed on the
right.
11.1.2 Metadata structure
The metadata structure is built in the same editor for standard and for user-defined metadata,
with different options offered in each case.
The following table shows the available options for the metadata structure:
Menu Context menu shortcut Explanation
Add node <Ins> A new node is added to the structure.
For standard metadata, all nodes are directly
subordinate to the STANDARD node. The
M/TEXT Classic 6.26 170

Metadata
Menu Context menu shortcut Explanation
custom nodes can be nested across multiple
levels.
Remove node <Del> The node is removed from the list.
Rename node The node will be renamed.
This option is available only for the custom
metadata, the names of the default metadata
are mandatory.
Reset A default metadata is reset to the default. A
custom metadata is reset to the value inherited
from a parent project.metadata.
This operation cannot be undone.
The values are irretrievably deleted.
Move down <Alt + ↓> The node is moved down one position in the
list.
Move up <Alt + ↑> The node is moved up one position in the list.
11.2 The default metadata
A number of standard metadata are available to control and make the document creation and
output process more flexible. With the exception of access rights, these are included in the
document by default when the document is created.
To change the value of a metadata, use the Properties window on the right.
A fixed value can be entered in the Value field. If you want the value to be determined at runtime,
enter the JavaScript code for the calculation in the text field of the Calculated value area.
11.2.1 DocumentLanguage
The $Metadata.DocumentLanguage controls which language is set as the default language in a
document. Hyphenation and spell checking are performed based on this language.
If the models are localized, i.e. defined in different languages, dialogs and model information are
also displayed in the language set here.
Localization of the models based on the $Metadata.DocumentLanguage metadata can be
turned off via client.ini.
The values that the metadata can take correspond in format to the ISO-639 codes. However,
there are locale-specific extensions, such as SWI for Swiss German. The following table lists
the names of the languages supported by M/TEXT and M/USER and their equivalents in the
Language_Regionformat.
In M/TEXT TONIC the value of $Metadata.DocumentLanguage can alternatively be
specified in the format language_territory or language_territory_region.
M/TEXT Classic 6.26 171

Metadata
ISO format Language_territory format ISO format Language_territory format
| GER | en_DE | ISW | it_CH    |
| --- | ----- | --- | -------- |
| ENG | en_UK | FSW | fr_CH    |
| FRA | fr_FR | SWI | en_CH    |
| ITA | it_IT | USA | en_US    |
| NOR | no_NO | NNO | no_NO_NY |
| SWE | sv_SE | UKR | uk_UA    |
| DAN | da_DK | TUR | tr_TR    |
| POR | pt_PT | BRA | pt_BR    |
| CZE | cs_CZ | SLV | sl_SI    |
| SPA | es_ES | SCR | hr_HR    |
| DUT | nl_NL | SCC | sr_CS    |
| SVK | sk_SK | RUS | ru_RU    |
| HUN | hu_HU | RUM | ro_RO    |
| ALB | sq_AL | ROH | rm       |
| BAQ | eu_ES | POL | pl_PL    |
| BEL | be_BY | MOL | ro_MD    |
| BOS | bs_BA | MLT | mt_MT    |
| BUL | bg_BG | MAC | mk_MK    |
| CAT | ca_ES | LTZ | lb_LU    |
| EST | et_EE | LIT | lt_LT    |
| FAO | fo_FO | LAV | lv_LV    |
| FIN | fi_FI | LAT | la       |
| GLE | ga_IE | KAL | kl_GL    |
| GLG | gl    | ICE | is_IS    |
| GRC | el_GR | FBE | fr_BE    |
| DBE | nl_BE | FLX | fr_LU    |
| GLX | de_LU | GAT | en_AT    |
For more information, see the reference "Serie M/ Configuration Files".
11.2.2 State
Depending on the $Metadata.State metadata, custom symbols can be implemented in the
editor toolbar. The actions that are triggered when clicking on these symbols are stored in so-
called Done models.
Which symbols are displayed in the document is determined by the value of the
$Metadata.State metadata, which is part of the component name.
For example, the symbol of a #done.Created.01 model is displayed in the documents
that have the Created state.
For more information about the Done models, see Section 5.7.2, “#done - Done
models”.
M/TEXT Classic 6.26 172

Metadata
11.2.3 Assignee
This metadata stores the GUID of the user to whom the document is assigned. The document is
thus displayed in the user's inbox (virtual user folder).
To be able to enter a value here, M/Workbench must be connected to the server (Server view,
Connect option). The selection is then made by clicking the icon .
To display the document in the mailbox of the user who created the document, select <Current
User>.
11.2.4 GroupAssignee
A user role can be specified in this metadata. The document will then be displayed in the group
mailbox of the users who belong to this role (virtual user folder).
To be able to enter a value here, M/Workbench must be connected to the server (Server view,
Connect option). The selection is then made by clicking the icon .
11.2.5 TemplateRoles
The entry of user roles can be used to determine which users can use a template for document
creation.
The restriction of user roles only affects the template search tree. If a document is
created via the REST API, for example, this restriction does not apply.
To be able to select a role, M/Workbench must be connected to the server (Server view, Connect
option). The selection is then made by clicking the icon .
The metadate is not transferred to the document, so it cannot be queried in the model
code.
11.2.6 Deprecation
This metadatum can be used to indicate that a model or template is deprecated and should not
be used. The deprecation marker is set if a string is specified in the Value field. This string also
describes the reason for the marking and is displayed in the user interface during template
creation (e.g. "This model is deprecated. Use model XY instead.").
During input, all values that are already used in the workspace are displayed.
Deprecation marking of models or templates has the following effects:
• References to a module or template with a deprecated mark are displayed in the code of a
referencing template or module. The type of marking (None, Warning, Error) can be specified
M/TEXT Classic 6.26 173

Metadata
under Window - Preferences - M/TEXT - Source Editor - Markings. With the default setting, a
warning is issued.
• By default, errors or warnings resulting from deprecation marks are not displayed in templates
and models that themselves have a deprecation mark. This default can be changed under
Window - Preferences - M/TEXT - Source Editor - Markersby checking the Check resources with
deprecated markers for referenced resources with deprecated mark ers checkbox.
• Models and templates with deprecation markers can be searched in the workspace by using
the shortcut < Ctrl + H > and selecting DEPRECATION as the metadatum under M/TEXT - Search
by Metadata and comparing it by the operation greater than with a space (in the Value field).
• Models and templates with deprecated markings can be filtered out of a model search tree or
template search tree. To do this, specify the Metadata .Deprecation metadata field and the is
null operator as the metadata query for restricting the folder contents.
For more information about the template search tree, see Section 7.4, “The template
search tree”.
11.2.7 ModelRoles
The entry of user roles can be used to determine which users the models are made available to
during document editing.
To be able to select a role, M/Workbench must be connected to the server (Server view, Connect
option). The selection is then made by clicking the icon .
The metadatum is not transferred to the document, so it cannot be queried in the
model code.
11.2.8 Versioning
If M/TEXT documents are to be stored versioned on the server, the metadatum
$Metadata.Versioning must be set to Yes. The saved versions can then be viewed, printed and
compared in a page view in the M/TEXT Editor via File - Properties - Versions.
M/TEXT Classic 6.26 174

Metadata
The metadata is not transferred to the document, so it cannot be queried in the model
code.
11.2.9 DefaultDocumentName
Via an entry in the metadata $Metadata.DefaultDocumentName this name is suggested to
the user when saving a document. The user can also change this name in the save sub-dialog.
If the $Metadata.DefaultDocumentName is set with one, two or three asterisks at the end
and is not changed when saving, the documents are saved under this name with consecutive
numbering.
In M/TEXT Classic, the expression in the $Metadata.DefaultDocumentName
metadata is not case sensitive. In M/TEXT TONIC, however, it is a case-sensitive
JavaScript expression.
The metadatum is not included in the document, so it cannot be queried in the model
code.
11.2.10 DefaultDocumentDescription
An entry in the metadata $Metadata.DefaultDocumentDescription is used to set a default
description on the document.
The metadata is not copied to the document, so it cannot be queried in the model code.
11.2.11 InitialDataBinding
The metadata $Metadata.InitialDataBinding is only output in documents and not displayed
in the project.metadata file. Its value is the fully qualified name of the DataBinding on the basis of
which the document was created.
11.2.12 ValidationState
The $Metadata.ValidationState met adata is output only in documents and is not displayed
in the project.metadata file. Its value is OK if document validation is successful and Error if data
model node or user input validation failed.
11.2.13 BlacklistViolation
The $Metadata.Editor.BlacklistViolation metadata is only output in documents and is not
displayed in the project.metadata file. Its value is OK if none of the words defined in the blacklist
occur in the document. And its value is Error if such a word is entered in free text.
M/TEXT Classic 6.26 175

Metadata
11.3 Custom metadata
In addition to the default metadata, user-defined metadata can be defined according to
customer-specific requirements.
In the Metadata section, under Properties, the general defaults for the custom metadata selected
on the left are configured.
Option Explanation
Properties
Value The value of the metadata is entered here. As with standard metadata, the
value for this metadata can be fixed in the Value field or calculated using
JavaScript code.
Value description A localizable description of the metadata value that is displayed on the
document template and model metadata page and in the model search tree.
Usage This specifies the resources in which the metadatum will be available:
Template: the metadatum is stored at the template and can be used (if
searchable) to build a template search tree.
Template - Apply to Document: The metadate is stored at the template and
is included in the document when the document is created. This means that it
can be queried and changed in the model code or via the API in the document.
The query is done using the fully qualified name of the metadata with the
$Metdata prefix. Setting in the model code is done using the system variable
*MT-Metadata[.PATH].NAME.
Model: The metadata is stored at the model and can be used (if searchable) to
build a model search tree. The assignment of this metadata can be queried via
the API, but it is not available in the model code.
Data source: If a *.datasourceresource is used for the data source of a data
binding, metadata can be defined at this resource, which can be queried via the
API before/when the document is created. In this metadata, e.g. information
about the required data can then be stored and taken into account when
creating the data source.
Modifiable in inheriting The values of metadata defined in the project.metadata file are inherited by
elements all resources of the current and child projects according to the defined usage.
M/TEXT Classic 6.26 176

Metadata
Option Explanation
Properties
Use this option to specify whether the value may be changed at the respective
resource or in any existing project.metadata files in child projects.
A value list defined in a project.metadatafile for selecting a value
cannot be modified or extended in child resources.
Searchability Searchable metadata is stored at the resource and additionally indexed in the
database. Searchable document metadata can therefore be accessed without a
document being open.
Metadata should only be searchable when necessary, as very large
amounts of searchable metadata can have an unfavorable impact on
performance.
Not searchable: The metadatum is stored at the resource, but the metadatum
cannot be accessed externally. Therefore, the metadatum is not available for
template or model search trees, for example.
Simple search: The metadata is stored as a name-value pair in the database.
Hierarchical search The metadata can be defined in a folder structure over
several levels, i.e. for these metadata values can also be assigned to the defined
folders. In the database, the metadata is stored across levels (fully qualified),
e.g. Metadata.ORDNER{UNTERORDNER.NAME}. The metadata defined with
Hierarchical Search is suitable for building template or model search trees.
Hierarchical and simple search: This option corresponds to the hierarchical
search, but the metadata are additionally stored individually in the database
with name value. The individual values can then be used, for example, to filter
for specific values.
Details
Type Depending on the metadata type, different details can be configured. A
distinction is made between Text, Numeric, Date & Time and Boolean.
For all types, detailed, type-specific agreements can be made via the
Formattab. In the Validation tab you can define value lists.
Deprecated This option can be used to specify in the project.metadata file that the
corresponding metadata is deprecated and should no longer be used. The
string specified here also describes the reason for the flag and is displayed
in the Metadata tab of the model or template designer, as well as when the
metadatum is used (e.g. "This metadatum is deprecated. Use metadatum XY
instead.").
Multiple Use a checkbox to specify that the metadatum can be used multiple times in
the model, template, etc. By default, it can be used only once.
Multiple use metadata with values can be duplicated via Add
multiple element including the values. When deleting a multiple
metadatum, you can choose whether all occurrences of the
metadatum are deleted(Remove node) or only the currently selected
metadatum(Remove current metadatum).
Hidden Metadata defined as Hidden is not displayed in the editor and cannot be
inserted into a document via Insert / Data (M/TEXT TONIC) or Insert / Variable
(MTEXT Classic).
Description The description is used for explanation when selecting or assigning the
metadata and is displayed via Code Completion during model development.
M/TEXT Classic 6.26 177

Metadata
Localization of user-defined metadata
The value description under Properties as well as the name and error message under
Details - Validation can be localized via can be localized. If you click on the value list
as allowed value and enter values, these can also be localized.
11.4 Application examples for metadata
This chapter shows the use of metadata with some examples.
11.4.1 Example 1: General template definition
This example describes the general definition of metadata of a template.
11.4.1.1 The requirements
The documents created from the templates of a project should
• use as document language, the language passed in the data source,
• receive the status Created after the document has been created,
• be displayed in the inbox of the user who created the document,
• be displayed in the group mailbox of the department manager, and
• not be versioned.
The templates should be available only to the members of the role Business User and Department
Manager.
The document type with consecutive numbering should be suggested to the user as the default
name when saving the document.
By default, the document should be provided with the description Document type and First and
last name of the addressee, which is passed in the data source.
11.4.1.2 The implementation
The following elements are prepared:
• a data model defined in the template, into which the data from the data source
is mapped (in the following example, the data model Customer with the nodes
document language, first name and name).
• a data source DataSource with values for the data model Client (documentLanguage,
firstname and name).
M/TEXT Classic 6.26 178

Metadata
• a mapping of the DataSource to the Client data model.
• a user-defined metadata available in the template and in the document, pre-
populated in the templates with a document type name ( DocType in the following
example).
1. The document language is formed by JavaScript from the node documentlanguage in the
data model customer. If the node does not exist or is empty, the default GER is set.
2. For the State metadata, a list of possible values is created and Created is set as the initial
value.
3. As Assignee <Current User> is selected from the list of users defined on the server.
M/TEXT Classic 6.26 179

Metadata
4. The GroupAssignee is set from the list of roles defined on the server.
5. To make the template available only to users with the role of Department Manager and/or
Business User, the TemplateRoles metadatum is assigned the roles of Department Manager
and Business User from the list of roles defined on the server.
M/TEXT Classic 6.26 180

Metadata
6. The default name of the document when saving should be the document type entered at
the template with consecutive numbering. This is defined via JavaScript.
7. The default description consists of the document type entered in the template and the first
and last name of the customer. It is also defined via JavaScript.
8. The metadata defined in the project.metadata file is inherited with its values by the
resources in the current and referencing projects. Thus, if a template is created in one of
these projects according to the above example definition, it will automatically have the
metadata and values defined in the project.metadata file.
M/TEXT Classic 6.26 181

Metadata
9. The metadata ModelRoles is not displayed here, because it is only used in models, not in
templates. So the display is always related to the resource type.
Metadata whose values were taken from the project.metadata file are displayed in normal
font, metadata changed or calculated in the resource are displayed in bold font.
10. A template-related document type is now assigned to the DocTypemetadata at the
template.
This also automatically changes the values of the DefaultDocumentName and
DefaultDocumentDescription metadata, since these values are calculated from the value of
the DocType metadatum.
11. In a model, the values of the metadata stored in the document can be accessed via
$Metadata.metadatenname and these values can also be output in the document.
M/TEXT Classic 6.26 182

Metadata
DocumentLanguage: $Metadata.DocumentLanguage
State: $Metadata.State
Assignee: $Metadata.Assignee
GroupAssignee: $Metadata.GroupAssignee
Benutzerdefiniert
DocType: $Metadata.DocType
12. When saving the document in the standard client, the predefined document name is
suggested to the user.
13. The description in the document structure corresponds to the evaluation in the JavaScript
at the DefaultDocumentDescription node.
11.4.2 Example 2: Template definition with output
channels
This example describes the template-specific definition of output channels.
M/TEXT Classic 6.26 183

Metadata
11.4.2.1 The requirements
• The output channels of a document are to be predefined in a template-specific way.
• The user should be able to change the output channels in the document.
11.4.2.2 The implementation
1. In the file project.metadata a metadatum (in the example OMS) with the usage type Copy to
document is defined. Since the metadatum is only needed within documents, the default
value Not searchable is left for the searchability.
2. Below the node, another node Split targets is defined as a multiple node.
The node OMS thereby automatically becomes a folder, a value assignment at this node is
then no longer possible.
3. Below the node, the nodes Name of type Text and Output of type Boolean are defined. The
node Name is assigned the value PRINT for later output to the split target PRINT, the node
Outputis preset to Yes.
M/TEXT Classic 6.26 184

Metadata
If the Split target node is selected, the Add multiple element button is available for adding
further nodes and assigning them with the output channels used in the company.
The most frequently used output channels are preset with Yes, the less frequently used
output channels with No in the Output node. This presetting can be further adapted to the
templates, since the metadata is defined with the Modifiable in inheriting elements option.
The metadata defined in this way is thus available in every document that references this
project.metadata file and can be output in a model at the beginning of the document, thus
opening the split targets.
.FOREACH $Metadata.OMS.Splitziel as $OS
.IF $OS.ausgeben=true
.OCL MSPLIT $OS.Name ORIG 01 ON
.END
.END
4. To allow the user to edit the output channels in the document, a #done.InWork.Output
model is created which, according to its name, can be called in the editor in all documents
that have the status InWork.
The Output metadata is assigned to checkbox fields in the dialog.
M/TEXT Classic 6.26 185

Metadata
.IMG CHECKBOX $Metadata.OMS.Splitziel.instance(0).ausgeben 190px 65px 'Drucken'
.IMG CHECKBOX $Metadata.OMS.Splitziel.instance(1).ausgeben 220px 65px
'Im Archiv ablegen'
.IMG CHECKBOX $Metadata.OMS.Splitziel.instance(2).ausgeben 250px 65px
'über E-Mail versenden'
.IMG CHECKBOX $Metadata.OMS.Splitziel.instance(3).ausgeben 280px 65px
'per Fax versenden'
5. The #done.InWork.Output model displays the icon defined in the model in the toolbar in
the editor. If the user clicks on the icon, the model dialog is opened. The checkboxes of the
metadata set to Yes by default are checked, the entries can be changed by the user.
M/TEXT Classic 6.26 186

Metadata
After clicking OK, the changes are saved in the document and the selected output channels
(split targets) are output at the beginning of the document when sent to M/OMS via the
print module mentioned above.
11.4.3 Example 3: Structured search tree
(hierarchical metadata)
This example describes the creation of a structured search tree that provides canned text.
11.4.3.1 The specifications
Users are to be provided with canned text in the document. The selection of the canned texts
is to be done via a structured search tree that is built up dynamically, here in the example the
claims processing of an insurance company.
11.4.3.2 The implementation
1. A basic node Processing is defined with the usage type Model. Since the value of the node
is to be different in the respective models and can also occur several times in a model, the
options Modifiable in inheriting elements and Multipleare set.
The searchability is set to Hierarchical search, the structure for the display should be
hierarchical.
2. Below the node the node Productand below Product the node Serviceis defined. Both nodes
inherit the properties of the base node Editing, Usage and Searchability are not changeable
in the subnodes.
These subnodes should also have different values in the respective models and should also
be able to occur more than once in a model, so the Modifiable in inheriting elements and
Multiple options are set.
M/TEXT Classic 6.26 187

Metadata
In contrast to metadata defined with Not searchable or Simple search, values can also be
assigned to folder nodes when Hierarchical searchis selected.
3. Since all nodes have been defined as multiple nodes, they can be added and assigned
values as often as desired in the models at each level.
4. The display of the models in the document is based on a metadata-based model search
tree. The hierarchical metadatum Machiningis selected as the metadatum on the basis of
which the search tree is to be built up dynamically.
M/TEXT Classic 6.26 188

Metadata
The system generates a Metadata.Processing{Product.Service}(Hierarchical) entry from this
selection, thus listing all subnodes defined under the hierarchical metadatum Processing.
5. If the model search folder is called in the document, the folder structure is automatically
generated from the values defined in the models in this metadata.
By clicking on the folders, the user can display the assigned models or insert them into the
document.
The procedure explained here corresponds to the procedure for setting up a
dynamic template search tree. The metadata must then be defined for use in
templates and set in the templatetree.mst resource for building the search tree.
M/TEXT Classic 6.26 189

12. The form designer
Within the form designer plugin of M/Workbench model forms can be defined and provided with
variables. They are part of the model definition. In addition to the graphical elements of the form
design, interactive elements as well as options for the barrier-free use of PDF documents are
available.
The M/TEXT forms are created and saved in a graphical editor as vector graphics and can be
positioned absolutely (with fixed position) or relatively (floating together with the text) on the
sheet.
The graphical elements in the model form are based on .GRF statements, the interactive
fields are based on .FORMFIELD statements, and the interactive form is based on
the .FORM statement. All three are explained in detail in the "M/TEXT Classic Commands"
reference.
12.1 Create form
1. Create a new form via File - New - Form, via the context menu or the shortcut <Alt + Caps
Lock + N>?
A dialog opens.
2. To select a container/project, a list of directories to which the form can be assigned is
displayed via Browse.
3. Define the name of the new form.
By default, the name of the form starts with the model character '#'. A string follows, and
blanks are also allowed.
4. Click Finish.
The form is created as a .mtxm module file and assigned to the selected project/folder.
12.2 Design form
The Form Designer is opened following the Wizard run or by double-clicking on the form file.
M/TEXT Classic 6.26 190

The form designer
Example form:
The form is defined via the Form tab. Here the graphical elements and the interactive form fields
are inserted from the palette and defined and edited in WYSIWYG mode (see Section 12.2.2.1,
“Insert elements into the form” and Section 12.2.3, “Interactive PDF form elements”).
• Note that the form view always displays the first page of the form.
• Only if necessary, the form should be manually edited in the code using
the .GRF, .FORM and .FORMFIELD control statements (see Section 12.8, “The form
code”). This way the correct syntax is guaranteed.
The menu option View - Show Conditional Graphic/Form Field Containers allows you to
specify whether containers that depend on the data situation (.IF) are displayed or
hidden in the form.
For more information on editing the form, see Section 12.6, “Arrange elements of the
form” and Section 12.7, “Organize form elements and interactive fields”.
12.2.1 The general form properties
The properties view can be found below the dialog for developing the form. You change the
settings by clicking in the value fields and entering the changes manually or by selecting a value
from the value list on the right side of the selection field.
For a better overview, the properties are divided into different categories depending on the
selected element.
• With the exception of the selection of a global scriptin the Interactive form area, all
global form properties refer to the graphical elements.
• Value changes that you make here only take effect for the individual elements that
you define after the form properties.
For example, the default assignment of the individual properties looks like this:
M/TEXT Classic 6.26 191

The form designer
Property Options
General
Display grid YES inserts a grid into the form.
Default: No
Grid size X Use this value to specify the horizontal spacing of the grid lines.
Default: 0.25cm
Grid size Y Use this value to define the vertical spacing of the grid lines.
Default: 0.25cm
Std. font Selection of the default font via a font dialog. (All True Type fonts defined in
mtext.conf.xml are available)
Default: SANS, 12.0
Fill
Std. fill color Default fill color of elements from a color dialog.
Default: white (255,255,255)
Std. pattern Default fill pattern of the elements in the selected fill color.
Default: filled with color
Interactive form
On loading As part of the support for interactive PDF forms, each form model can
reference JavaScript event handlers through the definition of global properties.
After print
Scripts can be selected to initialize variables or other general settings that affect
After saving the entire form, which will be executed when the situation specified in the
property name occurs.
Before print
For example, the form's code tab says:
Before closing
.FORM onLoad=mtx:script.js
Before saving
For more information, see Section 12.2.1.1, “JavaScript events in the
interactive form”and Section 12.2.3, “Interactive PDF form elements”.
Line
M/TEXT Classic 6.26 192

The form designer
Property Options
Std. line color Selection of the default line color via a color dialog.
Default: black (0,0,0)
Std. line width Value between 1 and 6 (in pixels)
Default: 0.1
Std. line type For the line type there are the following options: None, Full, Stroke, Dot, Dot-
Stroke.
Default: full
12.2.1.1 JavaScript events in the interactive form
The Interactive Form section defines the event that triggers a specific action via a JavaScript
resource.
Events The action is executed ...
OnLoad ... when the command to open the form is given and before the form is
loaded.
(onLoad)
After print ... as soon as the print is ordered and executed from the print dialog or
print preview.
(onAfterPrint)
After saving ... as soon as the form is saved.
(onAfterSave)
Before print ... as soon as the print command is given in the print dialog or print
preview and before it is executed.
(onBeforePrint)
Before Close ... as soon as the form close command is given, but before the form is
closed.
(onBeforeClose)
Before save ... as soon as the save command is given and before the form is saved.
(onBeforeSave)
12.2.2 Graphic elements of the form
Defining a graphic element involves configuring its properties in addition to inserting it from the
palette.
12.2.2.1 Insert elements into the form
1. Open the Design view of the form and
2. the Graphic Designer palette(Window - Display view - Palette or arrow in the upper right
corner of the form editor).
M/TEXT Classic 6.26 193

The form designer
3. Click on a graphic element in the palette.
4. Then move to the desired position in the form field.
To insert a rectangle or an ellipse, drag the desired shape using the left mouse button. The
element will be inserted as soon as you release the button.
To insert polygon and angled line, left-click in the form field for each corner point of the
shape. To finish the definition of the shape, press the right mouse button. The polygon
will then be closed. Both elements are outlined with a marker box. You can insert a line by
clicking only two corner points.
To insert a text field or an image, click with the left mouse button in the form field.
5. Then use the Properties view to set default values for the form or special details for the
element definition.
For more information about inserting data models into a form, see Section 6.5.6, “The
view of the data models”.
12.2.2.2 The properties of the graphic elements
The properties of each graphic element are described below.
12.2.2.2.1 The properties of the Line element
Option Values
Line
Line ends With a larger line width, it may be useful to define the shape of the line
ends. You can choose between:
M/TEXT Classic 6.26 194

The form designer
Option Values
• Flattened ends the filled rectangle representing the line exactly at the
end of the line.
• Rounded ends the rectangle with a semicircle whose diameter is
equal to the line width.
• Overhanging (default) extends the rectangle at the beginning and at
the end by half of the line width.
Line color By default black. You can change the RGB value (0,0,0) manually or use
to agree on an RGB or CMYK value via a color dialog.
Line width Specify as absolute value (e.g. 0.5mm). Max. three decimal places are
supported.
Linetype You have the choice between
• Solid (continuous line),
• Stroke (line ofstrokes ),
• Dot (line of dots),
• dot-dash (line of dots and dashes alternately)
Position and size
Start X, Start Y, End X, End Y Indication in cm
12.2.2.2.2 The properties of the Rectangle element
Option Values
General
Radius Rounding of the corners. Specified in cm from the imaginary center to
the respective corner.
The radius has a higher priority than line connections.
Fill
Fill color The fill color refers to the pattern used to fill the graphic. By default
this is white. You can change the RGB value (255,255,255) manually or
use to agree on an RGB or CMYK value via a color dialog.
Pattern Pattern with which the rectangle in the form will be filled. You can
choose between: No pattern, Filled with color, Horizontal lines, Diagonal
up, Vertical lines, Diagonal down, Grid, Diagonal grid.
The color of the pattern is defined by the fill color.
Line
Line ends With a larger line width, it may be useful to define the shape of the line
ends. You can choose between:
• Flattened ends the filled rectangle representing the line exactly at the
end of the line.
M/TEXT Classic 6.26 195

The form designer
Option Values
• Rounded ends the rectangle with a semicircle whose diameter is
equal to the line width.
• Overhanging (default) extends the rectangle at the beginning and at
the end by half of the line width.
Line color By default black. You can change the RGB value (0,0,0) manually or use
to agree on an RGB or CMYK value via a color dialog.
Line width Specify as absolute value (e.g. 0.5mm). Max. three decimal places are
supported.
Linetype You have the choice between
• Solid (continuous line),
• Stroke (line ofstrokes ),
• Dot (line of dots),
• dot-dash (line of dots and dashes alternately)
Line connections With a larger line thickness, it may be useful to define the shape of the
line connections. You can choose between:
Miter (miter, pointed corner), Rounded (round, round corner) and
Bevel(bevelled corner).
Line joints is overridden by the Radius parameter.
Position and size
Distance left, Distance top, Width, Specification in cm
Height
12.2.2.2.3 The properties of the Ellipse element
Option Values
General
Arc length Length of the arc from the start point (in degrees)
Arc start point Start point of the arc line counted counterclockwise from '3 o'clock' (in
degrees)
Fill
Fill color The fill color refers to the pattern used to fill the graphic. By default
this is white. You can change the RGB value (255,255,255) manually or
use to agree on an RGB or CMYK value via a color dialog.
Pattern Pattern with which the rectangle in the form will be filled. You can
choose between: No pattern, Filled with color, Horizontal lines, Diagonal
up, Vertical lines, Diagonal down, Grid, Diagonal grid.
M/TEXT Classic 6.26 196

The form designer
Option Values
The color of the pattern is defined by the fill color.
Line
Line color By default black. You can change the RGB value (0,0,0) manually or use
to agree on an RGB or CMYK value via a color dialog.
Line width Specify as absolute value (e.g. 0.5mm). Max. three decimal places are
supported.
Linetype You have the choice between
• Solid (continuous line),
• Stroke (line ofstrokes ),
• Dot (line of dots),
• dot-dash (line of dots and dashes alternately)
Position and size
Distance left, distance top, width, Specification in cm
height
12.2.2.2.4 The properties of the Polygon element
Option Values
Fill
Fill color The fill color refers to the pattern used to fill the graphic. By default
this is white. You can change the RGB value (255,255,255) manually or
use to agree on an RGB or CMYK value via a color dialog.
Pattern Pattern with which the rectangle in the form will be filled. You can
choose between: No pattern, Filled with color, Horizontal lines, Diagonal
up, Vertical lines, Diagonal down, Grid, Diagonal grid.
The color of the pattern is defined by the fill color.
Line
Line ends With a larger line width, it may be useful to define the shape of the line
ends. You can choose between:
• Flattened ends the filled rectangle representing the line exactly at the
end of the line.
• Rounded ends the rectangle with a semicircle whose diameter is
equal to the line width.
• Overhanging (default) extends the rectangle at the beginning and at
the end by half of the line width.
Line color By default black. You can change the RGB value (0,0,0) manually or use
to agree on an RGB or CMYK value via a color dialog.
Line width Specify as absolute value (e.g. 0.5mm). Max. three decimal places are
supported.
Linetype You have the choice between
M/TEXT Classic 6.26 197

The form designer
Option Values
• Solid (continuous line),
• Stroke (line ofstrokes ),
• Dot (line of dots),
• dot-dash (line of dots and dashes alternately)
Line connections With a larger line thickness, it may be useful to define the shape of the
line connections. You can choose between:
Miter (miter, pointed corner), Rounded (round, round corner) and
Bevel(bevelled corner).
Line joints is overridden by the Radius parameter.
Position and size
Distance left, Distance top, Width, Specified in cm
Height
Corner points Corner points: Via you can view the coordinates of the corner
points, modify them, add new points delete points and
change the order of the points .
M/TEXT Classic 6.26 198

The form designer
12.2.2.2.5 The properties of the Angled line element
Option Values
Line
Line ends With a larger line width, it may be useful to define the shape of the line
ends. You can choose between:
• Flattened ends the filled rectangle representing the line exactly at the
end of the line.
• Rounded ends the rectangle with a semicircle whose diameter is
equal to the line width.
• Overhanging (default) extends the rectangle at the beginning and at
the end by half of the line width.
Line color By default black. You can change the RGB value (0,0,0) manually or use
to agree on an RGB or CMYK value via a color dialog.
Line width Specify as absolute value (e.g. 0.5mm). Max. three decimal places are
supported.
Linetype You have the choice between
• Solid (continuous line),
• Stroke (line ofstrokes ),
• Dot (line of dots),
• dot-dash (line of dots and dashes alternately)
Line connections With a larger line thickness, it may be useful to define the shape of the
line connections. You can choose between:
Miter (miter, pointed corner), Rounded (round, round corner) and
Bevel(bevelled corner).
Line joints is overridden by the Radius parameter.
Position and size
Distance left, Distance top, Width, Specified in cm
Height
M/TEXT Classic 6.26 199

The form designer
Option Values
Corner points Corner points: Via you can view the coordinates of the corner
points, modify them, add new points delete points and
change the order of the points .
12.2.2.2.6 The properties of the Text element
Option Values
General
Width Width of the text (in cm). The width is based on the longest line of the
text, as well as the font size and the rotation angle. If the property
Character spacing is set, it is also included in the calculation of the
width of the field.
Rotation Specify between 0° and 360° (counterclockwise rotation).
Horizontal alignment Selection between left-aligned, centered and right-aligned
Font Selection of font, font size and font style. Available are all fonts defined
in mtext.conf.xml as Fonts available in editor. The color definition via
the font dialog is ignored.
Font color By default, the text in the text field is displayed in black. You can
change the RGB value (0,0,0) manually or use via a color dialog to
agree on an RGB or CMYK value.
Text Text in the form as it was entered in the editor. You can open the editor
again by clicking in the properties field.
Vertical alignment Selection between top, middle and bottom
Character spacing Here you specify the positive spacing between the individual
characters of the text. The default value is 0.
M/TEXT Classic 6.26 200

The form designer
Option Values
Position and size
Spacing left, spacing top Specified in cm. Defined via .TSP in the code.
The Text element inserts text into the form. If you insert the text via Drag&Drop, an editor is
opened directly for entering the text. Later, you can reopen the editor to edit the text by double-
clicking on it.
The definition is done using .GRF statements. Texts in the form are single-line and do not have
dynamic line breaks, typography or font changes.
For all non-text based elements, double-click is used to select the element in code and
syntax tree. For text-based fields (text, data model, and variable), hold down the <Ctrl>
key while double-clicking to select in code and syntax tree.
Text can also be copied into the form from external texts or forms - and later merged into one
text field either with or without a space using the Combine Text Fieldsfunction in the context
menu.
12.2.2.2.7 The properties of the Text field element
The Text field element inserts a text field into the form (in the code as .TEXTFRAME). You can
open an editor for entering the text by double-clicking it or using the function call Edit text field
in the context menu. You can arrange a fixed width of the text frame, define typography and
font changes within the text, using .TEXTFRAME statements. The default formatting is based on
the default styles, if you wish you can define a separate style for text frames, e.g. to agree on a
narrow right margin.
Within the user defaults you can define a default style for the text field:
Option Values
General
Paragraph style sheet Paragraph style sheet for the text field (see .TEXTFRAME in the
reference "M/TEXT Classic Commands")
M/TEXT Classic 6.26 201

The form designer
Option Values
Id Unique, symbolic Id. The Id is passed to output formats containing
structural information (e.g. HTML) and can be used e.g. to address
elements in "styling languages" (e.g. CSS for HTML output).
Role in the output structure The role(Artifact or Figure) is used to select a standard structure type
for paragraphs as defined in the PDF specification. It contains running
text or other elements of 'normal' paragraphs (as distinct from special
layouts like tables or lists). It is implemented accordingly when creating
output formats which contain structural information.
• Artifact: Elements that are not output as content (e.g. page
numbers, images that serve solely decorative purposes).
• Figure: element with graphical content.
For more information, see the section "Accessible PDF/
UA documents" in the manual 'M/Workbench for M/TEXT -
Administration and Configuration'.
.
Border You can define borders for all four sides of the text field using a
separate dialog:
Position and size
Spacing left, Spacing top, Width, Specified in cm.
Height
Horizontal anchor Absolute|Relative. By default, text fields are positioned absolutely.
Here you can also arrange relative positioning, where the field is
oriented to the position of the preceding text in the document. The
absolute position setting is adjusted automatically.
Overflow horizontal Here you specify how to deal with text that overflows the right
boundary of the text field.
• Ignore (default): Text flows vertically beyond the defined text box
height.
• Truncate: The text is truncated when it reaches the text box height.
• Error: A format error message is output if the text flows beyond the
defined text field height.
Vertical overflow This specifies how to handle text that flows beyond the lower boundary
of the text box.
• Ignore (default): Text flows vertically beyond the defined text box
height.
• Truncate: The text is truncated when it reaches the text box height.
• Error: A format error message is output if the text flows beyond the
defined text field height.
Vertical alignment top|center|bottom
Vertical position of the content in the text field.
Vertical anchor Absolute|Relative|Absolute (Baseline)
By default text fields are positioned absolutely. Here you can also
arrange relative positioning. The absolute position setting is adjusted
automatically. Via Absolute (Baseline) the position is based on the
baseline of the first line of the text.
To insert text fields using data models, see Section 6.5.6,
“The view of the data models”.
M/TEXT Classic 6.26 202

The form designer
12.2.2.2.8 The properties of the Image element
Option Values
General
Alternative text The alternative text is used in the context of accessibility: If you activate
the "Read aloud" option in Adobe Acrobat Reader, the description
specified here is read aloud. In addition, the description can be used
for information purposes in the user interface (e.g. in log files or status
information).
The alternative text is displayed as a tooltip in the user
interface when you move the mouse over it.
Rotation Here you specify the angle by which the graphic is to be rotated. For
output via the AFP and PCL renderers, only the rotation angles 0°, 90°,
180° and 270° are supported.
Hyperlink Enter a link here (e.g. http://www.kwsoft.de). Clicking on the image will
open the link address.
Id Unique, symbolic Id. The Id is passed to output formats that contain
structural information (e.g. HTML) and can be used, for example, to
address elements in "styling languages" (e.g. CSS for HTML output).
Position in text Graphic behind the text (default): The image is placed behind the text.
Graphic between paragraphs: The image is positioned between two
paragraphs - as if the image itself were a paragraph.
Frame By default no frame is set, with Yes you set it.
Role in the output structure With the role(Artifact or Figure) you select a standard structure type
for paragraphs as defined in the PDF specification. It contains running
text or other elements of 'normal' paragraphs (as distinct from special
layouts like tables or lists). It is implemented accordingly when creating
output formats which contain structural information.
For more information, see the chapter "Creating accessible
PDF/UA documents with M/TEXT" in the manual "M/
Workbench for M/TEXT - Administration and Configuration".
• Artifact: Elements which are not output as content (e.g. page
numbers, images which serve solely decorative purposes).
• Figure: element with graphical content.
URL URL of the resource to be included (PDF or TIFF).
• External resource: Url='file:/<path>/<name of resource>'.
• M/TEXT resource: Url='<directory>/<name of resource>'
The .IMAGE command can be used to include a single page of a
resource at a time. For a multi-page resource a corresponding number
of .IMAGE commands must be used, where the parameter ?page=nn
specifies which page is included.
Url='file:/d:/letter.pdf?page=2'
URL specifications are generally case-sensitive!
For the TIFF format all output formats are supported. If a resource is
included in PDF format, it will be taken over 1:1 for the output format
PDF, for all other output formats it will be converted accordingly.
M/TEXT Classic 6.26 203

The form designer
Option Values
Hidden/Protected With Yes the image is displayed in the document, but only output
on selected destinations. For these, the option Protected or Hidden
elements visible must be confirmed in the configuration.
Position and size
Spacing left, spacing top, Defines the position of the top edge of the resource (specified with unit
of measurement).
The Spacing Top property depends on the Vertical Anchor:
with a relatively set anchor, Top corresponds to spaceBefore,
that is, the space between the image and the preceding
paragraph. With an absoluteanchor set, Top will put
the image at the top position - if possible - by inserting
enough empty space between the image and the preceding
paragraph.
Spacing bottom Corresponds to the empty space between the image and the following
paragraph (specified with unit of measurement).
Width Defines the width of the resource (specified with unit of
measurement).
Level • Image: The image is located in the lowest of three consecutive layers
of the document instance (image, text, barcode). It is obscured by
text or barcodes above it (default).
• Barcode: The image is pushed to the topmost of three superimposed
layers of the document instance. This allows it to be visibly
superimposed over a barcode, for example to create a Swiss QR
Code.
Height Defines the height of the resource (specified with unit of
measurement).
Horizontal anchor Absolute horizontal positioning of the image on the sheet or
relativepositioning on the anchor.
Original size With Yes the image will be placed in the document in its original size.
The width and height parameters are deleted from the command for
this purpose.
If you choose No, the Width and Height parameters will be added to
the command and define the size of the graphic.
Vertical anchor Absolute vertical positioning of the image on the sheet or
relativepositioning on the anchor.
Text flow
Handling successor spacing Combine (default): Interpret the SpaceAfter attribute of the image and
the SpaceBefore attribute of the following paragraph.
Overwrite: Interpret the SpaceAfter attribute of the image and ignore the
SpaceBefore attribute of the following paragraph.
Handling preceding spacing Combine (default): Interpret the SpaceBefore attribute of the image and
the SpaceAfter attribute of the preceding paragraph.
Overwrite: Interpret the SpaceBefore attribute of the image and ignore
the SpaceAfter attribute of the preceding paragraph.
Minimum spacing to end of page Minimum distance to the end of the page. If this minimum distance is
not reached, the image will be printed on a new page.
M/TEXT Classic 6.26 204

The form designer
Option Values
The attribute is not inherited by the following paragraph.
Keep together with following With Yes the image remains on one page with the following paragraph,
paragraph i.e. it is not separated from the following paragraph by a page break.
The number of lines specified by Prevwidows are carried over from the
previous paragraph to the new page.
The attribute is not inherited by the following paragraph.
Keep together with previous With Yes the image remains on one page with the preceding paragraph,
paragraph so it is not separated from the preceding paragraph by a page break.
From the previous paragraph, the number of lines specified by
Prevwidows will be carried over to the new page.
The attribute is not inherited by the following paragraph.
Page break after Page break: Creates a new page after the image if text still follows.
Force page break (also for blank page): Creates a new page after the
image. If no more text follows, a blank page is created.
The attribute is not inherited by the following paragraph.
Page break before Page break: Creates a new page before the image if text is output there.
Force page break (also for blank page): Creates a new page before
the image. If no text is output before the paragraph, a blank page is
created.
The attribute is not inherited by the following paragraph.
Bring lines from previous Number of lines from the preceding paragraph to be taken to the
paragraph following page if the image is moved to the following page by an
automatic page break. The prerequisite is that the Keep together with
previous paragraph property is set to Yes.
The attribute is not inherited by the following paragraph.
12.2.2.2.9 The properties of the Barcode element
Option Values
General
Resolution Resolution of the graphic in dpi.
Alignment You can define the rotation angle of the barcode in 90° steps:
Invert orientation Yes: black code on white background (default) No: white code on black
background
M/TEXT Classic 6.26 205

The form designer
Option Values
Code size This specification refers exclusively to the code type ECC200 (data
matrix). The cells of the data matrix are either arranged in a square
(values 1 to 8) or in a rectangle (values 24 and 28).
Data Text or numbers that are implemented into a barcode according to the
selected type.
Data columns Between 1 and 30 data columns can be specified for the PDF417 code
type. These, together with the barcode data, affect the dimensions of
the barcode.
Error level This statement specifies the level of error correction. The levels vary
with the selected barcode type.
Tile size X Size of the smallest black/white boxes in X direction. The specification
is in pixels.
Tile size Y Size of the smallest black/white boxes in Y direction. The specification
is in pixels.
This option is not available for ECC200 and QR barcodes.
Encoding You can choose between the following common barcode formats:
ECC200, PDF417, CODE128, CODE39, ITV25, QR, EAN128 and EAN13.
The code type CODE128 is set as default.
Position in text Graphic behind the text: The barcode is placed behind the text (default).
Graphic between paragraphs: The barcode is positioned between two
paragraphs - as if the barcode itself were a paragraph.
Rotation compatibility Yes: Tile size X always means horizontal and tile size Y always means
vertical.
No: Tile size X and tile size Y depend on the orientation of the barcode.
Position and size
Spacing left, spacing top, Defines the position of the top edge of the resource (specified with unit
of measurement).
The Distance Top property depends on the Vertical
Anchor: with a relative set anchor, Top corresponds to
spaceBefore, that is, the space between the image and the
preceding paragraph. With an absoluteanchor set, Top will
put the image at the top position - if possible - by inserting
enough empty space between the image and the preceding
paragraph.
Spacing bottom Corresponds to the empty space between the image and the following
paragraph (specified with unit of measurement).
Width Defines the width of the resource (specified with unit of
measurement).
Height Defines the height of the resource (specified with unit of
measurement).
Horizontal anchor Absolute horizontal positioning of the image on the sheet or
relativepositioning on the anchor.
Vertical anchor Absolute vertical positioning of the image on the sheet or
relativepositioning at the anchor.
Text flow
Handling successor spacing Combine (default): Interpret the SpaceAfter attribute of the image and
the SpaceBefore attribute of the following paragraph.
Overwrite: Interpret the SpaceAfter attribute of the image and ignore the
SpaceBefore attribute of the following paragraph.
M/TEXT Classic 6.26 206

The form designer
Option Values
Handling preceding spacing Combine (default): Interpret the SpaceBefore attribute of the image and
the SpaceAfter attribute of the preceding paragraph.
Overwrite: Interpret the SpaceBefore attribute of the image and ignore
the SpaceAfter attribute of the preceding paragraph.
Minimum spacing to end of page Minimum spacing to the end of the page. If this minimum distance is
not reached, the image will be printed on a new page.
The attribute is not inherited by the following paragraph.
Keep together with following With Yes the image remains on one page with the following paragraph,
paragraph i.e. it is not separated from the following paragraph by a page break.
The number of lines specified by Prevwidows are carried over from the
previous paragraph to the new page.
The attribute is not inherited by the following paragraph.
Keep together with previous With Yes the image remains on one page with the preceding paragraph,
paragraph so it is not separated from the preceding paragraph by a page break.
From the previous paragraph, the number of lines specified by
Prevwidows will be carried over to the new page.
The attribute is not inherited by the following paragraph.
Page break after Page break: Creates a new page after the image if text still follows.
Force page break (also for blank page): Creates a new page after the
image. If no more text follows, a blank page is created.
The attribute is not inherited by the following paragraph.
Page break before Page break: Creates a new page before the image if text is output there.
Force page break (also for blank page): Creates a new page before
the image. If no text is output before the paragraph, a blank page is
created.
The attribute is not inherited by the following paragraph.
Bring lines from previous Number of lines from the preceding paragraph that will be taken to
paragraph the following page if the image is moved to the following page by an
automatic page break. The prerequisite is that the Keep together with
previous paragraph property is set to Yes.
The attribute is not inherited by the following paragraph.
M/TEXT Classic 6.26 207

The form designer
12.2.2.2.10 The properties of the Comb Field element
Option Values
General
Number of characters Number of characters in the comb field (correlates with the width of
the total field and the character width)
Description Explanatory text above the comb field
Background color For better readability and scannability, the comb field can be
highlighted with a background color (e.g. light blue with white lines).
These can be defined in a dialog as RGB or CMYK. The default is white
(RGB 255,255,255).
Line color Color of the comb field lines
Font Selection of font, font size and font style. Available are all fonts defined
in mtext.conf.xml as Fonts available in editor.
Font color Color of the text above the comb field
Outer lines
Height of start line Height of vertical start line
Height of closing line Height of vertical end line
Line width Width of outer vertical lines
Field separator lines
Field separators (positions) (Currently a) comma-separated list of character positions after which a
separator line is inserted.
Line height Height of inner vertical separator lines
Line width Width of inner vertical separator lines
Position and size
Distance left, distance top, Defines the position of the top edge of the resource (specified with unit
of measurement).
Width Width of the comb field in total (correlated with number of characters
and character width).
If you reduce the field width, the number of characters is
reduced, not the width of the individual fields.
Character width Width of the individual character fields (correlates with number of
characters and width of the total field)
Character separator lines
Line height Height of the inner vertical lines
Line width Width of inner vertical lines
The comb field is a field for entering structured sequences of numbers or letters (e.g. bank
codes, customer numbers).
The comb field can be combined with the input field of the interactive form fields (see
Section 12.2.3.2, “The properties of the Interactive form fields”).
12.2.3 Interactive PDF form elements
Support for interactive PDF forms is implemented through the form designer by assigning
JavaScript references for specific situations.
M/TEXT Classic 6.26 208

The form designer
For more information, see the section "Accessible PDF/UA documents" in the 'M/
Workbench for M/TEXT - Administration and Configuration' manual.
The Interactive Form Fields palette provides the following field types: Input field, Check box,
Combo box, Radio button, Button and Signature field.
For the definition of the interactive form, see Section 12.2.1, “The general form
properties”.
There are several ways to assign functions to individual events via scripts:
1. Using the button button in the property field, you can select an entire script filethat
contains additional functions. The referenced JavaScript including path is taken over into
the property field (e.g. mtx:\\Configuration\mtx:wholeFile.js).
The form code states:
.FORMFIELD COMBOBOX ... onBlur='mtx:wholeScript.js'
2. You can select a single function from a script file. The name of the function follows the #
character.
In the code of the form it says:
.FORMFIELD COMBOBOX ... onBlur='mtx:scripts.js#combo_blur'
The script file might say, for example:
function combo_blur() {
app.alert(event.value);
}
3. You can type JavaScript directly into the event definition: When you double-click inside an
event property, a script named <module><component_id><event>.js is created in the form
module project (for example, form1_button1_onBlur.js), and the entire script content is
used as the event handler.
Acrobat Reader version 11.x is required to save PDF forms created and filled with
M/TEXT.
12.2.3.1 Notes on signature field and password
The signature field can be used to create electronically signed documents. In addition to the
digital signature (a cryptographic algorithm that ensures that no changes are made to the
document on its way from the sender to the recipient), the signature field inserts printable
information into the document (e.g. the bitmap of a handwritten signature). M/TEXT provides
only the empty signature field as a container for this purpose. The field is filled by an external
application that ensures that the signer actively authenticates exactly this version of the
document.
To map a password field, you can define an input field to display the
characters as *. To do this, add the following line to the global JavaScript:
this.getField('textfield').password=true).
M/TEXT Classic 6.26 209

The form designer
12.2.3.2 The properties of the Interactive form fields
The following table explains the options that are available for all interactive form fields. Then the
additional options of each interactive form field are explained.
12.2.3.2.1 Options for all interactive form fields
Options Values
General
Alternative text The alternative text is used in the context of accessibility: If you enable the "Read
aloud" option in Adobe Acrobat Reader, the text agreed here is read aloud.
In addition, the alternative text is used for information purposes in the user
interface (e.g. in log files or status information).
The alternative text is displayed as a tooltip in the user interface
when you move the mouse over it.
Printable Yes: The field will be printed (default).
No: The field will not be printed.
Field name Automatically set field id (e.g. textfield1).
If the same value is required in several places in the form, the same
field names can be assigned for these fields so that the value only has
to be entered once in the form.
Read only The user cannot change the default value of the field.
Hidden Yes: The field exists but is not visible.
No: The field exists and is visible (default).
Appearance
Background color Background color of the field, which can be selected via an RGB selection
dialog. (Default: white)
Line color Line color: Frame color of the field, which can be selected via a selection dialog
(RGB or CMYK). (Default: black)
Events
JavaScript events that are triggered by certain actions (see Section 12.2.3.2.7.1,
“JavaScript events”).
Position and size
Distance left Position on the X axis from the left edge of the page.
Distance top Position on the Y-axis from the top of the page.
12.2.3.2.2 Additional options to the input field
Options Values
General
Horizontal alignment The text in the input field is left-aligned (default), centered or right-aligned.
Comb field With Yes, the field is divided as a comb field with several fields, each containing
one character. The number of fields is defined by the Max. Length, the
Transparent property is supported.
Max. Length Maximum length of the text in the input field (integer). -1 = unlimited
M/TEXT Classic 6.26 210

The form designer
Options Values
Comb field Line width Line width of the line after each character.
Comb field Line height Height of the line after each character.
Comb field zones Line Line width of the line after each zone.
width
Comb zones Line height Height of the line after each zone.
Comb width of first line Line width of the first line.
Comb height first line Height of the first line.
Comb field height last Height of the last line.
line
Comb field width of last Line width of the last line.
line
Comb field line color Color of the lines.
Comb field zones Zones of the comb field, specified in the format [2,12,17]. Each digit specifies
after how many characters in total a new zone begins. The specified values add
up. So for a comb field with two characters, tencharacters, five characters the
specification [2, 12, 17] is valid, because 0+2=2; 2+10=12; 12+5=17.
Multiple lines The field may contain several lines(default: No).
Text Default text that can be overwritten at runtime. Clicking on the property field
opens the editor for entering and customizing the text.
Special characters can be entered using the <Annnn> syntax, where
nnnn corresponds to the Unicode hexadecimal code of the character.
Also, the formatter supports apostrophes in the text.
Limit text lines (No Yes: Scrolling in the input field is prevented. This allows limiting the number of
scrolling) lines in the PDF, although the PDF format does not know such a limitation.
No: Scrolling in the input field is allowed. This allows any number of lines to be
entered (default).
Appearance
Font Selection of font, font size and font style. All fonts are available that are defined
in mtext.conf.xml as Fonts available in editor. (Default: Courier, 12.0)
Font color Font color that can be selected via a selection dialog (RGB or CMYK). (Default:
black)
Transparent Yes: The field is displayed in the form without background color, with gray line
color (if white is not set) and with softened font color.
With this selection, the field visually blends into the background of
the customer application (e.g. into a stored graphic).
Editor interactivity
The Update and Variable entries define the time of the update and the data
model node to be used in case manual changes are made in interactive form
fields in the editor.
Update When a value has been changed in a form field, updating the value can occur
on different events:
• On save (default): Recalculation of the data model occurs when the document
is saved, before the model dialogs are displayed, or when a refresh is
explicitly performed. This option is useful if the values are not to be output
until the final output of the document and have no further influence on the
document.
• Manual: As soon as a form field has been changed, an Apply button is
displayed in the editor's taskbar. When the button is pressed, the virtual data
model node is recalculated and the model is executed again. The button will
not be displayed again until the next change.
M/TEXT Classic 6.26 211

The form designer
Options Values
• Automatic: The update takes place immediately after the value is entered and
the focus is no longer on the field. Since this option affects performance, it
should only be selected if it affects other fields in the form (e.g., a checkbox
entry that determines whether or not a portion of the form is displayed).
Regardless of these options, unsaved form field changes are always
automatically recalculated when saving and updating the document,
before explain, and before inserting, deleting, or resolving models.
Variable Select here the data model node where the value entered in the editor should
be saved. Only if this property has a value, the field is interactive in the editor
- otherwise it is drawn as a simple graphic as usual. The variable defined here
supplements the property for the default value Text.
Events
JavaScript events that are triggered by certain actions (see Section 12.2.3.2.7.1,
“JavaScript events”).
Position and size
Width Width of the field (in cm).
Height Height of the field (in cm).
12.2.3.2.3 Additional options for the checkbox
Options Values
General
Selected Selected: The checkbox is active (default is No).
Font color Color of the cross in the checkbox.
Editor interactivity
The Update and Variable entries define the time of the update and the data
model node to be used in case manual changes are made in interactive form
fields in the editor.
Update When a value has been changed in a form field, updating the value can occur
on various events:
• On save: Recalculation of the data model occurs when the document is
saved, before the model dialogs are displayed, or when a refresh is explicitly
performed. This option is useful if the values are not to be output until the
final output of the document and have no further influence on the document.
• Manual (default): As soon as a form field has been changed, an Apply button
is displayed in the editor's taskbar. When the button is pressed, the virtual
data model node is recalculated and the model is executed again. The button
will not be displayed again until the next change.
• Automatic: The update occurs immediately after the value is entered and
the focus is no longer on the field. Since this option affects performance, it
should only be selected if it affects other fields in the form (e.g., a checkbox
entry that determines whether or not a portion of the form is displayed).
Regardless of these options, unsaved form field changes are always
automatically recalculated when saving and updating the document,
before explain, and before inserting, deleting, or resolving models.
Variable Select here the data model node in which the value entered in the editor is to
be saved. Only if this property has a value, the field is interactive in the editor
- otherwise it is drawn as a simple graphic as usual. The variable defined here
supplements the property for the default value Text.
M/TEXT Classic 6.26 212

The form designer
Options Values
Position and size
Size Size of the checkbox (in cm).
12.2.3.2.4 Additional options for the combo box
Options Values
General
Editable With Yes (Default) the values of the value list can be changed.
Default value Value that will be set as default value of the field.
Values List of values (separated by semicolons). The values are set via an editor, in
which one value per line is entered.
Special characters can be entered using the <Annnn> syntax, where
nnnn corresponds to the Unicode hexadecimal code of the character.
In addition, the formatter supports apostrophes in the text.
Appearance
Font Selection of font, font size and font style. Available are all fonts that are defined
in mtext.conf.xml as Fonts available in editor. (Default: Courier, 12.0)
Font color Font color that can be selected via a selection dialog (RGB or CMYK). (Default:
black)
Editor interactivity
The Update and Variable entries define the time of the update and the data
model node to be used in case manual changes are made in interactive form
fields in the editor.
Update When a value has been changed in a form field, updating the value can occur
on different events:
• On save: Recalculation of the data model occurs when the document is
saved, before the model dialogs are displayed, or when a refresh is explicitly
performed. This option is useful if the values are not to be output until the
final output of the document and have no further influence on the document.
• Manual (default): As soon as a form field has been changed, an Apply button
is displayed in the editor's taskbar. When the button is pressed, the virtual
data model node is recalculated and the model is executed again. The button
will not be displayed again until the next change.
• Automatic: The update takes place immediately after the value is entered and
the focus is no longer on the field. Since this option affects performance, it
should only be selected if it affects other fields in the form (e.g., a checkbox
entry that determines whether or not a portion of the form is displayed).
Regardless of these options, unsaved form field changes are always
automatically recalculated when saving and updating the document,
before explain, and before inserting, deleting, or resolving models.
Variable Select here the data model node where the value entered in the editor should
be saved. Only if this property has a value, the field is interactive in the editor
- otherwise it is drawn as a simple graphic as usual. The variable defined here
supplements the property for the default value Text.
Position and size
Width Width of the field (in cm).
Height Height of the field (in cm).
M/TEXT Classic 6.26 213

The form designer
12.2.3.2.5 Additional options for the radio button
Options Values
General
Selected By default the field is not active(No). Within a group of radio buttons, only one
radio button may be defined as active(Yes).
Print display form For interactive forms, you can define here whether the radio button is preceded
by a circle or a rectangle on a non-interactive output medium.
Group Enter a unique name for each element of the group. If the group is already
defined, select it from the list . The group can also be defined and edited via
and edit it:
Select ADD GROUP to create a group and specify an alternative name for use
with PDF/UA.
Only one radio button may be active within a group.
In the interactive PDF the alternative text is displayed as a tooltip
when you move the mouse over the group.
This "group" has nothing to do with the graphical design of the form
via grouping of elements (see Section 12.6.4, “Grouping of elements”).
Appearance
Font color Font color (default: black)
Editor interactivity
The Update and Variable entries define the time of the update and the data
model node to be used in case manual changes are made in interactive form
fields in the editor.
Update When a value has been changed in a form field, updating the value can occur
on different events:
• On save: Recalculation of the data model occurs when the document is
saved, before the model dialogs are displayed, or when a refresh is explicitly
performed. This option is useful if the values are not to be output until the
final output of the document and have no further influence on the document.
• Manual (default): As soon as a form field has been changed, an Apply button
is displayed in the editor's taskbar. When the button is pressed, the virtual
data model node is recalculated and the model is executed again. The button
will not be displayed again until the next change.
• Automatic: The update occurs immediately after the value is entered and
the focus is no longer on the field. Since this option affects performance, it
should only be selected if it affects other fields in the form (e.g., a checkbox
entry that determines whether or not a portion of the form is displayed).
M/TEXT Classic 6.26 214

The form designer
Options Values
Regardless of these options, unsaved form field changes are always
automatically recalculated when saving and updating the document,
before explain, and before inserting, deleting, or resolving models.
Variable Select here the data model node where the value entered in the editor should
be saved. Only if this property has a value, the field is interactive in the editor
- otherwise it is drawn as a simple graphic as usual. The variable defined here
supplements the property for the default value Text.
Position and size
Size Size of the radio button (in cm).
12.2.3.2.6 Additional options for the button
Options Values
General
Label Label of the button.
Special characters can be entered using the <nnn> syntax, where
nnnn corresponds to the Unicode hexadecimal code of the character.
In addition, the formatter supports apostrophes in the text.
Appearance
Color active Font color when the mouse pointer is positioned on the field. It can be selected
via a selection dialog (RGB or CMYK). (Default: black)
Background color active Background color of the button when the mouse pointer is positioned on the
field. It can be selected via a selection dialog (RGB or CMYK). (Default: pink)
Line color active Color of the border when the mouse pointer is positioned on the button, which
can be selected via a selection dialog (RGB or CMYK). (Default: red)
Font Selection of font, font size and font style. Available are all fonts defined in
mtext.conf.xml as Fonts available in editor. (Default: Courier, 12.0)
Font color Font color when the mouse pointer is not positioned on the button area. It can
be selected via a selection dialog (RGB or CMYK). (Default: black)
Transparent The field exists, but background and color are transparent.
With this selection, the field blends into the background of the
customer application.
Position and size
Width Width of the field (in cm).
Height Height of the field (in cm).
12.2.3.2.7 Additional options for the signature field
Options Values
General
Reasons for signature A list of reasons for entering the signature can be specified here. Each line
corresponds to a reason or a list entry. These will be displayed when the
signature is inserted into the PDF document in a corresponding software. The
user can then select a reason.
M/TEXT Classic 6.26 215

The form designer
Options Values
Reason optional Yes: Either one of the reasons from the list, a reason specified by the user,
or no reason can be specified when signing the PDF document. If the value
is set to Yes, the list of reasons will only be automatically displayed in Adobe
Acrobat DC if a check mark has been placed in the Specify reasons box under
Edit - Preferences - Signatures - Creation and appearance (default).
If the list of reasons is empty, the user is free to specify their own reason.
No: When signing the document, one of the reasons from the list must be
selected. If the list of reasons is empty, no reason can be specified.
Transparent No: background and frame color are visible (default). With this selection, the
field blends into the background of the customer application (e.g. a stored
graphic).
Yes: The field exists, but background and frame color are transparent.
Position and size
Width Width of the field (in cm).
Height Height of the field (in cm).
12.2.3.2.7.1 JavaScript events
In the Events section it is defined at which event (e.g. onblur, onclick ...) a certain action is
executed via a JavaScript resource. For this purpose, certain event types and actions are assigned
to the events.
JavaScript events are ignored when editing interactive form fields in the editor.
By double-clicking an event property, the designer creates a script named
<model><component_id><event>.js in the form's project. The entire script (e.g.
form1_button1_onBlur.js) is used as an event handler.
In addition, concrete events are subsequently available via concrete events to choose from:
• Send PDF document as e-mail: Enter e-mail recipient.
• Send PDF form data (FDF) as e-mail: Input of the e-mail recipient
There is no generic way to tell the email client subject, CC or message before it
implements the hyperlink after clicking mailto:.
In Outlook, subject and other mail properties can theoretically be preset. For this
purpose the extended form of mailto: is used, which already contains the encoded
M/TEXT Classic 6.26 216

The form designer
properties (e.g. mailto:miller@enterprise.de?cc=service@enterprise.de&subject=Info).
However, this requires that only Outlook is used.
• Submit PDF document with POST operation to URL: Enter the URL for the POST operation
• Open URL in web browser: Entering the URL to be opened in the web browser.
• Script: Selection of the JavaScript resource via the file system (default).
Events The action is executed when ...
On Modify ... the value of the field is changed. (In contrast to onValidate, this
action reacts to every keystroke, e.g. it reacts as soon as a letter is
(onModify) entered into an integer field.)
When printing left mouse button ... the mouse button is pressed.
(onMousepressed)
When focusing ... the field comes into focus (is activated) because the user clicks on it
or navigates to the field with the keyboard.
(onFocus)
OnClick ... the field is clicked.
(onClick)
When releasing left mouse button ... the mouse button is released.
(onMousereleased)
When validating ... the value of the field is changed. Here the new value can be checked
for validity.
(onValidate)
When leaving ... the field loses focus.
(onBlur)
To define a form field event, proceed as follows:
1. Select event
2.
click
3. Select script or event type
M/TEXT Classic 6.26 217

The form designer
4. Depending on the event type enter a resource, a mail address etc.
5. Confirm with OK
12.2.3.3 For positioning interactive forms
Interactive forms can be positioned absolutely or relatively in the document. By default,
positioning is done with absolute values, but especially in the context of dynamic document
creation, relative positioning can be useful. The .FORMFIELD START statement is used for
adequate positioning of the interactive form.
For more information, see the "M/TEXT Classic Commands" reference.
12.2.3.4 Display form field errors
When using interactive form fields in the M/TEXT editor, the fields will have a red border if a
validation of the data model nodes is performed and the value is incorrect.
Specifically, three different checks are performed for interactive fields with data model nodes:
• Checking Allow empty value=false,
• Matching the definitions in the data model node (e.g. value list or number),
• .IF query in the model code.
First the validation check for the conditions from the data model definition is done, followed by
the checks in the model (.IF/.SWITCH etc.).
If errors are found during the checks, they are indicated by a red frame around the form field
and by a red cross in the document structure. By hovering over the model in the document
structure, the message from .MSG is displayed.
For more information, see ".MSG Output of messages for model dialog fields" in the "M/
TEXT Classic Commands" reference.
12.2.4 Inserting module form elements
Via Drag&Drop it is possible to insert already defined model forms into a form, so that recurring
form areas are defined only once and can then be used again and again.
In this way, all form elements are copied into the current form.
M/TEXT Classic 6.26 218

The form designer
12.3 The Graphic Objects view
The Graphic Ob jects view displays the form elements in a clear tree structure. It serves as a
• navigation aid,
• grouping and sorting of objects,
• creation of dynamic forms with optional, relatively positioned blocks (conditions),
• simplified definition of object order or stacking order (z-axis) and jump order of interactive
form fields and
• colored background of form areas.
You open the view Graphic objects in the menu via Window - Display view - Other... - M/TEXT -
Graphic objects.
• The graphic objects are displayed when the Form tab is active.
• Using the menu option View - Show conditional graphic/form field containers you can
agree whether containers that depend on the data situation (.IF) are displayed or
hidden.
Graphic elements are grouped in graphic containers and interactive graphic elements are grouped
in form field containers. They are on the same level as text fields and bitmaps. Thus, graphic
objects include:
• Graphic container: one or more graphic elements (.GRF ...).
The name of the graphic container is defined in the property Id.The graphic elements are
displayed under their original name (e.g. rectangle).
• Form field container: one or more interactive graphic elements (.FORMFIELD)
The name defined under the Field name parameter is displayed.
• Text fields (.TEXTFRAME)
M/TEXT Classic 6.26 219

The form designer
The beginning of the entered text is displayed in the list.
• Graphics (.IMAGE)
Graphics in the form, displayed as bitmap.
• Graphic objects can be added, deleted and moved in the toolbar and the context
menu of the view. A new object is always inserted on the top level behind the
currently selected object.
• A checkbox on the right can be used to hide graphic elements, text fields and graphics
in the form. (They remain in the code)
• An element selected in the Graphic Objects view is also selected in the form - and
vice versa. The context menu of the view can also be used to focus several objects
selected in a container in the usual Windows way.
• Cut&Paste within a container is supported.
12.3.1 Container properties
Separate properties are available for graphic containers.
Separate properties are available for form field containers.
Properties of graphic containers
Properties Explanation
General
Alternative text The alternative text is used in the context of accessibility: If you enable
the "Read aloud" option in Adobe Acrobat Reader, the description
M/TEXT Classic 6.26 220

The form designer
Properties Explanation
agreed here is read aloud. In addition, the description can be used for
information purposes in the user interface (e.g. in log files or status
information). The alternative text is displayed as a tooltip in the user
interface when you move the mouse over it.
Id Name under which the container is displayed in the graphic objects
view.
Position in text • Graphics behind the text (default): The graphics are placed behind the
text.
• Graphics between paragraphs: The graphics are positioned between
two paragraphs - as if they were paragraphs themselves.
Role in the output structure With the role(Artifact or Figure) you select a default structure type for
paragraphs as defined in the PDF specification. It contains running
text or other elements of 'normal' paragraphs (as distinct from special
layouts like tables or lists). It is implemented accordingly when creating
output formats which contain structural information.
• Artifact: Elements that are not output as content (e.g. page
numbers, images that serve solely decorative purposes).
• Figure: element with graphical content.
For more information, see the section "Accessible PDF/
UA documents" in the manual 'M/Workbench for M/TEXT -
Administration and Configuration'.
Position and size
The graphic container can be positioned separately. Absolute values
are added to those of the form fields. For more information, see
Section 12.2.2.2, “The properties of the graphic elements”.
Properties of form field containers
Properties Explanation
General
Interactive in output format By default, interactive form fields are interactive not only in the editor
but also in the PDF output format. You can use this property to disable
interactivity in the PDF.
Position and size
Spacing left/top Defines the position of the top margin of the resource (specified with
unit of measurement).
For more information, see Section 12.2.3.2, “The properties of the
Interactive form fields”.
Horizontal anchor absolute / relative
By default, containers are positioned absolutely. Here you can also
arrange relative positioning, where the container is based on the
position of the preceding text in the document. The absolute position
setting is adjusted automatically.
Vertical anchor absolute / relative / absolute (baseline)
By default, text boxes are positioned absolutely. Here you can also
arrange relative positioning. The setting of the absolute position is
adjusted automatically. Using absolute (baseline)the position is based
on the baseline of the first line of the text.
M/TEXT Classic 6.26 221

The form designer
12.4 Data models and variables in the form
Using data models and variables in the form involves not only inserting the elements, but also
configuring their properties.
12.4.1 Insert data model
Data models must be available in the workspace (see at Section 6.5, “Definition of data
models”).
1. Open the data models view: Window - Display view - Other... - M/TEXT - Data models
All data models of the workspace are displayed.
2. Drag and drop the selected data model onto the form.
In this way the data model is inserted as text in the form and at runtime the values of the field
queried via the data model are output in the form. The handling of the data model in the form
corresponds to that of all graphic elements.
Several data models can be inserted into the form at the same time.
12.4.2 Inserting variables
Variables must be available in the data dictionary (see Section 10.1.2, “Variable
definition”).
1. Open the variable view: Window - Display view - Variables
2. Drag and drop a variable onto the form.
This way the variable is inserted as text into the form and at runtime a variable value is output
in the form. The handling of the variable in the document corresponds to that of all graphic
elements.
Several variables can be inserted into the form at the same time.
12.4.3 The properties of data model and variable in
the form
Data models and variables are inserted into the form as text (.GRF .TXL), so that their
properties also correspond to those of the text element.
Some properties of variables/data models
Property Values
Width Width of the field in cm
M/TEXT Classic 6.26 222

The form designer
Property Values
Rotation Specified between 0° and 360° (counterclockwise rotation)
Color By default, the text is displayed in black. You can change the RGB value (0,0,0)
manually or select via select an RGB or CMYK value in a color dialog.
Horizontal alignment Selection between left-aligned, centered, right-aligned.
Font By default SANS, 12.0. Selection of font, font size and font style. Available are all
fonts defined in mtext.conf.xml as Fonts available in editor.
Text The text in the form and property field corresponds to the name of the data
model field or variable. Clicking on the property field opens the editor for
customizing the text so that you can manually change the selection of the
retrieved data field or variable. In the form the name of the data field / variable
is taken over. You can recognize data model fields by the preceding '$' sign,
variables by the preceding '*'.
Vertical alignment Selection between top, middle, bottom.
12.5 Watermark
Watermarks are (faint) background images or text that shine through the text of a document.
They are used to automatically mark all output as "Draft" or "Internal Document", for example.
The watermarkresource is defined and managed in a separate editor, similar to the form
definition, as part of a model.
In the Destinations section of the mtext.conf.xml configuration file, it is agreed on which
output media the watermark will be output. This ensures, for example, that end users cannot
switch off the watermark.
Alternatively, a watermark can be set using the .WATERMARK command, .SECTION
watermark command, or an M/OMS stack definition (for more information, see the "M/
TEXT Classic Commands" reference and the "Configuring and Administrating of M/OMS"
manual).
If you define a watermark with the text "TEST", put it in the Destination Standard and
activate it on the test server, the watermark will be printed on all printouts from the test
server, so that no documents are sent by mistake.
12.5.1 Creating a new watermark
To develop a new watermark, a separate Wizard is available to guide you through the necessary
steps.
1. Select the project.
2. Select New - Other... from the menu or context menu. - M/TEXT Document design -
Watermark.
3. Press Next.
The Wizard opens.
4. The previously selected project is preset as a container. To select a container, click Browse to
display a list of projects and containers to which the watermark can be assigned.
M/TEXT Classic 6.26 223

The form designer
5. Select a name for the watermark.
6. Click Finish.
The watermark (a vector graphic) is saved as a model file with the .mtxm extension.
On the CODE tab, the model code with the .MODEL type=WATERMARK statement can
be viewed - but cannot be edited.
For more information on how to distribute the watermark to the destinations, see the
section "Add watermark" in the manual 'M/Workbench for M/TEXT - Administration and
Configuration'.
12.6 Arrange elements of the form
There are several features to help arrange the form elements (e.g. menus, ruler, grid, grouping,
etc.).
The methods described below apply to all graphical elements and interactive form
fields.
12.6.1 Positioning elements
The elements are inserted into the form using the mouse. If the inserted elements overlap, the
newer element is placed on top of the existing one.
Positioning and resizing is done using functions of the Arrange menu, the context menu and the
toolbar.
Options in the Arrange menu and in the context menu Icon
Bring to foreground
M/TEXT Classic 6.26 224

The form designer
Options in the Arrange menu and in the context menu Icon
Move to background
Align - Align left
Align - Align Center
Align - Align Right
Align - Balance horizontally
Align - Align Top
Align - Center align
Align - Align Bottom
Align - Balance Vertically
Adjust Width
Adjust Height
For more information, visit Section 12.6.2, “Aids for aligning the elements”.
12.6.1.1 Special tricks
• To align together, select at least two objects that you want to align.
Note that the alignment is based on the object you selected last.
• To move/enlarge/reduce an element, select it and press the dot key. The arrow for adjusting
the position and size of the item will be displayed - and with each subsequent press of the dot
key, it will move around the frame of the item until it reaches the position you want to adjust.
• To select elements specifically, use the mouse to drag a rectangle from top left to bottom
right around the elements you want to select (Marquee function).
• To zoom in or out of the form view, use the <Ctrl + +> or <Ctrl + -> shortcuts.
12.6.2 Aids for aligning the elements
For exact alignment of elements, a grid and individually set movable guidelines are available,
which can also be managed in a separate dialog.
• For relative positioning, the line height depends on the currently active font.
• If you use guidelines and grids when positioning objects and move an object, it is
automatically bound to these lines. If you want to move the object freely, press the
<Alt> key while moving the object.
M/TEXT Classic 6.26 225

The form designer
12.6.2.1 Define ruler, grid and guidelines
Method Procedure
Ruler View - Ruler
Rulers for positioning elements are displayed at the top and left edges of the
form field.
Guideline • Create ruler: Left click in a ruler or context menu of the ruler Create guideline.
• Move ruler: Move the starting point in the ruler with the mouse or double-
click on the guide line in the ruler, which opens a dialog for manual
positioning of the guide line.
• Delete guideline: Dragging the starting point into the form field.
• Bind element to guide line: Select element at or near a guideline, then select
Bind to adjacent guideline in the context menu. If you then move a guideline,
all elements bound to it will follow.
• Detach element from the guide: Select element, then in the context menu
select the Unbind from guide option. The element can no longer be moved
using the guide.
• Move element to the guideline: Move the element in the direction of the
guideline until it lights up red (right, left, top, bottom or central).
Linking to a guide line works only for single selected objects.
Grid In the properties of the form you can define whether a grid is displayed
and in which distance the horizontal and vertical lines are arranged (see
Section 12.2.1, “The general form properties”).
12.6.2.2 Manage guides
For exact positioning of the guidelines, a dialog can be used as an alternative to the ruler.
To do this, open the form and select Edit - Manage Guides.... from the menu.
Here you can ...
• add new guides,
• assign a type to them (vertical or horizontal),
M/TEXT Classic 6.26 226

The form designer
• move already defined guides,
• see how many objects are attached to each guide, and
• remove selected guides.
12.6.3 Moving and zooming in/out elements using
buttons
The individual elements can be moved, zoomed in and out using keys and shortcuts.
This functionality is part of the Graphical Editing Framework (GEF) of Eclipse
and is documented at http://www.eclipse.org/gef/newandnoteworthy/New-and-
Noteworthy-30.html.
Function Procedure
Zoom in/out element • Select element with the mouse
• Print the <.> key one or more times to select the
corner or side of the element you want to move.
• Use the arrow keys to move the corner/side in the
desired direction.
• Press the <Enter> key to confirm the change or the
<Esc> key to discard the change.
Center enlarge/reduce element • Select element with the mouse
• Press the <Ctrl> key and at the same time the <.>
key one or more times to select the corner or side
of the element you want to move.
• Use the arrow keys to move the corner/side in the
desired direction. At the same time, the opposite
corner/side will move in the opposite direction.
• Press the <Enter> key to confirm the change or the
<Esc> key to discard the change.
Move element • Select element with the mouse
•
Press the <.> key until the Move icon is
displayed.
• Use the arrow keys to move the element in the
desired direction.
• Press the <Enter> key to confirm the change or the
<Esc> key to discard the change.
Move element bound to directions • Select element with the mouse
• Press the <Shift> key and at the same time the <.>
key until the Move icon is displayed.
• Use the arrow keys to move the element in the
desired direction. Moving is now 'guided' in that it
can be done up, down, right or left, or exactly in
the directions in between.
M/TEXT Classic 6.26 227

The form designer
Function Procedure
• Press the <Enter> key to confirm the change or the
<Esc> key to discard the change.
12.6.4 Grouping of elements
It is possible to group several graphical elements and/or interactive fields of a form and define
the position of this group separately.
To form a group ...
1. select at least two objects that you want to combine into a group.
Alternatively, you can drag a rectangle with the mouse from top left to bottom
right to select the elements (Marquee function).
2. Then select one of the following functions:
Menu bar Toolbar Context menu
Arrangement - Form group Form group
Arrangement - Dissolve group Dissolve group
3. You define the position of the group using the properties:
Option Explanation
Distance left The group starts at this position from the left edge of the form (specified in
cm).
Distance top The group starts at this position from the top of the form (in cm).
Width Width of the group (in cm).
Height Height of the group (in cm).
The group can also be repositioned with the mouse.
12.7 Organize form elements and
interactive fields
To copy and paste elements, use the windows standard shortcuts or the context menu.
When pasting, the elements are superimposed and you can move them to the desired position in
the form using the mouse.
Individual elements can be deleted by first selecting them and then pressing the <Del> key or
choosing Delete from the context menu.
M/TEXT Classic 6.26 228

The form designer
12.8 The form code
M/TEXT statements (.GRF and .TEXTFRAME) are automatically generated from the graphical
elements and texts, graphics and watermarks, data models and variables that you assemble
into a form in the Form Designer. You can see the result in the Code view. Alternatively, the
statements (and thus the form) can be set or modified manually here.
Use the Syntax Tree view to move or copy code elements:
• Move: Hold the <Shift> key and double-click the element you want to move. It will be
highlighted in the code and you can use drag and drop to move it in the code.
• Copy: Hold the <Ctrl> key and double-click the element you want to copy. It will be
highlighted in the code and you can copy it in the code using Drag&Drop.
12.8.1 The size ratio of pasted graphics
Basically, the size ratio of graphics is preserved when they are pasted into a form. We
recommend to insert the graphic flexibly at first(original size: No), so that it can be adjusted to the
desired output format.
If you hold down the <Ctrl> key, the position of the graphic will always be oriented to
its center point when it is resized; if you hold down the <Shift> key, its position will be
oriented to the opposite corner. The size proportion is maintained in each case.
In the form code, this means that the .GRF MGRAF FIX A x /A y statement, to preserve the size
proportion of the graphics for output, is set only finally.
For more information, see the "M/TEXT Classic Commands" reference.
12.9 Import PDF documents into M/TEXT
forms
M/Workbench supports the import of PDF documents as M/TEXT forms.
The most common use case is to convert PDF forms to M/TEXT forms, so that, for example, text
is not implemented with .PAR statements, but in graphical text.
It is also possible to import other documents consisting mainly of text (e.g. GTCs).
However, since M/GRAF cannot display things such as shading or transparency, this
approach is not recommended.
The import will go through the following conversion process:
PDF --> M/OMS XF --> MFD --> MTXM-Renderer --> Baustein
A Graphics2D implementation is required which serializes the Graphics2D objects
into .GRF statements.
M/TEXT Classic 6.26 229

The form designer
12.9.1 Start PDF import
1. Select from the menu File - Import... - M/TEXT - Adobe PDF Documents or in the context menu
Import - Adobe PDF Documents.
2. Press Next. The Import PDF Documents dialog opens:
• Use Browse to select the source folder and then select the document(s) in it.
• Use Browse to select the destination folder of the document(s).
• Specify the name and directory of the graphics that will be saved from the PDF.
By default, an Images folder is created in the destination folder of the documents. Images
(tiff, jpeg) in the PDF document are extracted as images and placed in this folder. They
are referenced by the .IMAGE statement in the form. The image name is composed as
follows: <formname_n.png>.
• Define whether existing resources with the same name should be replaced without
warning.
• Define whether a separate model should be imported per document page.
3. Confirm with Next.
All fonts found in the PDF document are displayed on the left, all available M/TEXT fonts on
the right.
M/TEXT Classic 6.26 230

The form designer
Map the fonts of the PDF document to the M/TEXT fonts.
4. Confirm with Finish.
M/TEXT Classic 6.26 231

13. Dealing with errors
Various causes can lead to warnings being issued or errors occurring.
These are already recognizable in the project explorer of M/Workbench, where you are informed
about errors or warnings by small overlays at the resource names.
A warning for a project resource is indicated by default by a yellow triangle with
an exclamation mark, an error by a red square with a white 'x'. If desired, you can
deactivate these markings via Window - User Preferences under General - Display -
Decorations for Designations if, for example, other plugins display markers at the same
position.
13.1 Debugging
Within the debugging perspective of M/Workbench, there are a number of Eclipse functionalities
that facilitate the handling of errors, warnings and hints. The individual views of the perspective
are briefly introduced in the manual M/Workbench for M/TEXT - Administration and Configuration.
In M/TEXT TONIC JavaScript code can be debugged, in M/TEXT Classic additionally also model
code.
13.1.1 An application example
The following is a variant of using the debugger in M/TEXT Classic.
1. Insert individual .DEBUG statements into the code of a model, which, for example, describe
the action performed at the current code position. During the debug run, this will then
be displayed - at runtime, the statement will be ignored (see reference "M/TEXT Classic
Commands").
2. Use the context menu in the left gray frame of the code dialog to set breakpoints for
the .DEBUG lines.
3. Open the Debug perspective.
4.
For debugging, select the menu item Run - Run as or to choose between the following
options:
5.
In addition, you can use Execute - Execute Configurations or use Select models or data
bindings for the debug run.
6.
Run the debug via , <F11> or Execute - Debug.
M/TEXT Classic 6.26 232

Dealing with errors
Running, unlike debugging, means that the test case is executed without interruption. The
interruptions in the debug run are made by break points in the code or via the Execute to line
option.
Example of the corresponding view breakpoints:
When debugging an object with breakpoints, you can display the current variable values
by holding down the <Ctrl> key and hovering over the variable name:
Example of the corresponding view Variables:
In line 17 of the model, these variables and variable values are valid:
Use the Assign value option in the context menu of the variable dialog to agree on a new
value for the variable. With <Ctrl + S> you get the new value displayed.
Example of the corresponding view Console, where the debug statements and the text
agreed in them, as well as the variables and node values are specified:
M/TEXT Classic 6.26 233

Dealing with errors
13.2 Error handling in M/TEXT
• For information about error messages in the context of Eclipse, see www.eclipse.org.
The same applies to the version control used.
• This section applies mostly only to M/TEXT Classic. But in the API you also get
information about errors when formatting/printing Tonic documents via the object
TonicFormattingFailedException.
13.2.1 General procedure
Error handling can be controlled via M/TEXT Java API or by using an ERROR model.
To accurately break down the error situations in a document, M/TEXT uses the Java API to ensure
that all errors encountered while formatting the document are listed.
In detail this means:
• Each error message (e.g. model #ABC missing) is made available to the calling customer
application in an exception.
• In addition, information about the document and the error is provided (e.g. error number and
description).
• The DocumentPrintException object provides further detailed information about the error
that occurred.
Further information can be found in the technical documentation Javadoc for M/TEXT,
e.g. on kwconnect.
13.2.2 The procedure in detail
M/TEXT provides system variables that can be used to locate and classify the error.
An error handling model must be defined that accesses the system variables provided
(see Section 13.2.3, “Error handling model (example)”.
If an error occurs during the formatting of a document, M/TEXT automatically inserts the error
handling model at the position in the document where the error occurs. If further errors occur,
the error handling model is inserted again.
The agreement on which model is to be used as error handling model is made either
• via the .ERR <error handling model> statement in the document model or (if this is not
available)
• via the header command set onerror <error handling model> or
• via the API with the Java property ErrorModelName=<error handling-model> in the
PrintConfiguration.
In addition, M/TEXT passes an exception to the calling program (see JavaDoc, e. g. on
kwconnect).
M/TEXT Classic 6.26 234

Dealing with errors
13.2.2.1 Error information in the error handling models
In the error handling model the following variables can be used to localize the error:
Error variable Explanation
*MT-ERRNO Error number
Cf. Section 13.2.2.2, “List of error numbers”.
*MT-CURLINE Line in which the error occurs
*MT-ERRORMSG Description of the error
*MT-FMTERR Errorlevel
*MT-STKLEVEL current nesting depth of the resources
*MT-STKTRACE() name of the resource in the respective nesting level
*MT-STKLINE() line number in the respective resource
13.2.2.2 List of error numbers
| Error no. | Error | Explanation |
| --------- | ----- | ----------- |
(in the package en.kwsoft.mtext.api.)
43 VariableValueNotPrinterNameException The printer name specified in the variable is
invalid.
| 73  | PrintingFailedException | General formatting error |
| --- | ----------------------- | ------------------------ |
(EDPR6,invalid printing output)
| 89  | ProgramExecutionFailedException         | .PGM error       |
| --- | --------------------------------------- | ---------------- |
| 90  | IncludeDocumentInvalidPasswordException | Invalid password |
111 VariableValueNotArithemticException Variable is not arithmetic
| 112 | InvalidCommandException | invalid .CHK command |
| --- | ----------------------- | -------------------- |
113 VariableValueNotNumericException Variable is not numeric.
| 114 | VariableValueEmptyException | Variable is not a space. |
| --- | --------------------------- | ------------------------ |
115 VariableValueNotDateException Variable does not contain a valid date.
116 VariableValueTooLongException Variable value is too long.
| 119 | TooManyGlobalVariablesException     | too many variables     |
| --- | ----------------------------------- | ---------------------- |
| 122 | IncludedDocumentNotFoundException   | Document was not found |
|     | ModelNotFoundException              | Model was not found    |
| 183 | ProgramExecutionNotAllowedException | .PGM not allowed       |
194 VariableValueNotInListException Variable out of valid range
224 VariableValueNotTimeException Variable does not contain valid time
| 300 | InvalidCommandException      | Syntax error           |
| --- | ---------------------------- | ---------------------- |
| 301 | AbsLimitReachedException     | .ABS limit reached     |
| 302 | ClmLimitReachedException     | .CLM Limit reached     |
| 303 | DocumentLineTooLongException | Document line too long |
304 DocumentStructureException Error in document structure, e.g. .COLin
.CLM
| 306 | ModelMessageException | Model message |
| --- | --------------------- | ------------- |
M/TEXT Classic 6.26 235

Dealing with errors
| Error no. | Error | Explanation |
| --------- | ----- | ----------- |
(in the package en.kwsoft.mtext.api.)
| 307 | StkLimitReachedException | Internal limit reached |
| --- | ------------------------ | ---------------------- |
HyphenationTableFullException
ColLimitReachedException
InternalLimitReachedException
| 308 | InternalErrorException               | Internal error        |
| --- | ------------------------------------ | --------------------- |
| 309 | ModelNestingException                | Too many model levels |
| 310 | InvalidDocumentLevelCommandException | invalid instruction   |
| 311 | InvalidVariableNameException         | wrong variable name   |
312 - 313 CommandParameterOutOfRangeException Values outside the defined ranges:
|     | • 312: Value is below the limit | • .SIZ (1-200)  |
| --- | ------------------------------- | --------------- |
|     | • 313: Value is over the limit  | • . PSZ (1-200) |
• . PAG (1-200)
• . LIN (1-200)
| 314 | OutputFileOpenException | Output file cannot be opened    |
| --- | ----------------------- | ------------------------------- |
| 315 | ForcedEndOfJobException | .EOJ when formatting is aborted |
13.2.2.3 The error levels
Errorlevel Explanation
0 No error. If the error level is 0 after formatting is complete, the document is
output.
1 No critical error. The error handling model is called.
5 Critical error (119, 309, ...). The error handling model is called. Formatting is
then aborted.
7 Fatal formatting error. The error handling model is not called. Formatting is
aborted immediately.
13.2.3 Error handling model (example)
The information for the error report is compiled in such a model.
.DSC #Error - Ausgabe von Fehlern
.DSC Baustein wird über .ERR #Error in einem Dokumentbaustein aktiviert
.MODEL type=NORMAL
.PAR left=5cm first=0cm tabs=(L 5cm)
Errorlevel: *MT-FMTERR
.PAR
Fehlernummer: *MT-ERRNO
.PAR
Befehlszeile: *MT-CURLINE
.PAR
Fehler: *MT-ERRORMSG
.PAR
Schachteltiefe: *MT-STKLEVEL
.SET *i,1
.WHILE *i <=numeric(*MT-STKLEVEL)
M/TEXT Classic 6.26 236

Dealing with errors
.PAR SpaceBefore=0.1cm
Ressource: *MT-STKTRACE(*i)
.PAR SpaceBefore=0
Zeile: *MT-STKLINE(*i)
.ADD *i,1
.END
.DSC ---- Fehler zurücksetzen
.SET *MT-FMTERR,0
If the system variable *MT-FMTERR is set to 0 in the error module, the error is skipped during
formatting so that the document can also be printed with the error.
Via the model #SgnEnd you have the possibility to display a list of all occurred errors at
the end of the document - if you have designed the model accordingly.
13.3 The view Errors
Each time the configuration files are saved, the corresponding configuration is checked and
errors/warnings etc. are output in an error view. The documentation is taken from all projects
and objects of the workspace.
The view Error is opened via Window - Display view - Error or via the shortcut <Alt + Shift + Q, X>.
In the project explorer, yellow triangles indicate a warning and red exclamation marks
indicate an error.
13.3.1 Configure error view
By default, the Error view lists the errors of all files. However, you can configure this setting in
detail.
Via the following options are offered:
M/TEXT Classic 6.26 237

Dealing with errors
This is an Eclipse feature. So you can find more information at http://help.eclipse.org/
helios/index.jsp?topic=/org.eclipse.platform.doc.user/concepts/cprbview.htm.
Errors and warnings of type M/TEXT Synatxerrors can be excluded from the view Errorson a
project-specific basis. To configure the display of errors and warnings of a project, open the
project properties (focus on the project in the project explorer and select Properties in the context
menu). Under M/TEXT - Validation you can configure which messages are displayed.
13.3.2 Correcting errors / warnings
To make a correction, double-click on the message in the list and the object will be opened at the
corresponding position.
Following the correction, the display in the Project Explorer is not automatically changed
for performance reasons. To clean up, proceed as described at Section 13.3.3, “Clean up
project”.
13.3.3 Clean up project
In order to transfer corrections in objects to the error view and the project explorer, the resources
must be recompiled. To do this, select Project - Cleanup from the menu.
The dialog Cleanup is displayed.
M/TEXT Classic 6.26 238

Dealing with errors
You can select whether all or only the selected projects should be cleaned up.
Via you initiate the recompilation of the projects. Subsequently, the corrections are
also transferred to the error view and the project explorer.
13.4 Further notes and views for error
handling
Various views are available for error handling. They are briefly explained below.
13.4.1 The view Interruption points
This view displays a list of all breakpoints currently set in the code of the currently selected
model or document template. At these positions, execution is automatically interrupted in debug
mode.
The break points are set within the model via the context menu of the left gray dialog
frame or via <Ctrl + Shift + B>.
Alternatively, you can interrupt the debug run via the menu option Run - Run to line.
This is an Eclipse feature. So for more information, see http://help.eclipse.org/indigo/
index.jsp?topic=%2Forg.eclipse.jdt.doc.user%2Fconcepts%2Fcbrkpnts.htm.
M/TEXT Classic 6.26 239

Dealing with errors
13.4.2 The Expressions view
This view can be used to track specific selected variables during the debugging process.
The Expressions view is opened via Window - Display View - Expressions.
Within this view, you can define any valid M/TEXT string containing a variable or dataprovider,
or a JavaScript expression as a monitoring expression. Both single variables and complex
expressions containing many variables and string constants are conceivable. When the debugger
stops at a breakpoint, all current values of the monitoring expressions are displayed.
Alternatively, by right-clicking on a variable in the Variables view of the debugging
perspective, you can specify that this variable be used as a monitoring expression.
In this view, M/TEXT currently does not support the display of all values, but always
shows only the current value of the monitoring expression.
13.4.3 The view Console
A message is written to the console window if you select the options Debug in Explain Mode or
Debug in Page View in the overview of a M/TEXT Classic model.
All errors in the current model or document including submodules are displayed.
This is an Eclipse feature. So you can find more information at http://help.eclipse.org/
indigo/index.jsp?topic=%2Forg.eclipse.jdt.doc.user%2Freference%2Fviews%2Fconsole
%2Fref-console_view.htm.
13.4.4 Debugging virtual data model nodes
Debugging virtual data model nodes is done using Rhino JS Engine in jsdt plugin.
With this plugin, it is possible to run document data binding in debugging mode while data
binding is running in the template editor.
This way the last executed test can be called with <F11>.
M/TEXT Classic 6.26 240

Dealing with errors
13.4.5 Debugging document templates
The debugger supports debugging of M/TEXT Classic and M/TEXT TONIC document templates.
Breakpoints can be set in the M/TEXT Classic document template code (double-click in front
of the code line) and so the template can be walked through step by step during document
creation.
13.4.6 For analysis of log files
For simplified analysis of log files, programs specially developed for this purpose can be
downloaded as freeware from the Internet. With these it is possible to search within the logs,
filter and highlight selected text passages.
For example, you can use the following programs:
• Otros Log Viewer http://code.google.com/p/otroslogviewer/
• Gamut Log File Viewer http://gamutlogviewer.sourceforge.net/
• Lilith http://sourceforge.net/projects/lilith/)
M/TEXT Classic 6.26 241

14. Spell check and hyphenation
14.1 About the spell checker
The spell checker is used to check and correct documents and models stored in M/TEXT. It uses
dictionaries, which must be available in the directory \Spell, which you have defined in the
wb.ini under the entry Data=.
Via the INI entry wordset.implementation it is still possible to use an alternative wordset
implementation, which requires less memory, but is also somewhat slower.
Dictionaries are available and supplied for the following languages: German (Germany), Danish,
German (Switzerland), English (Great Britain), French, Dutch, Italian, Norwegian (Norway, on
request also Norwegian Nynorsk (New Norwegian)), Polish, Portuguese (Brazil), Portuguese
(Portugal), Russian, Swedish, Spanish, Czech.
The spell checker is called directly from the document to be checked and displayed in the edit
mode. By default, the checking and correction procedure is performed in the language currently
set in M/TEXT. If you wish, you can change the language at any time.
For more information on the language setting, see the section "Agreeing on global
settings" in the manual 'M/Workbench for M/TEXT - Administration and Configuration'.
The spell checker includes the following functions:
• Display incorrect words
• Correct incorrect words (via a configurable suggestion list)
For more information on the spell check procedure, see the manual M/TEXT User
Interface.
14.2 About hyphenation
The hyphenation is based on the information in the dictionaries. Here the possible hyphenation
positions are noted for each word.
For words that are not in the dictionary, the hyphenation positions are calculated automatically.
14.3 Checking in the source text
A spell checker is available for the M/TEXT model code editors, which is integrated in
M/Workbench via the de .kwsoft.mtext.workbench. spell plug-in.
In principle, the spell check of the source code corresponds to that in the M/TEXT editor. The
code sections are checked for spelling errors as follows:
• Text passages
M/TEXT Classic 6.26 242

Spell check and hyphenation
• contents of .DSC lines
• Text contents of .SET, .STG, .GRF, .TXL and .DSC KEY statements.
.SET *ANREDE,Herrn
The word 'Mr' is checked
Variable names are not checked.
14.3.1 Checking options
You can define whether spell checking is enabled and in which language it is performed.
Open the corresponding dialog via Window - Preferences - General - Editors - Text editors - Spell
check.
To get to this dialog faster, write Spell check in the filter field in the upper left corner.
The following dialog will open:
Here you can set ...
• whether a spell check is performed
• for which language the check is set by default.
The languages available here depend on the installed dictionaries. Default is the option "User
language - xxx", which is the language of the Workbench UI.
For the individual model or paragraph, this default language can be changed using
the .PAR HYP= statement.
M/TEXT Classic 6.26 243

Spell check and hyphenation
• in which language the check of descriptions and comments (.DSC lines) should be done.
The default here is also the option "User language - xxx", i.e. the language of the Workbench
UI.
The Do not check option switches off the spell check in the .DSC lines.
The From model option is used to apply the setting to the model texts.
14.4 Prerequisites for the spell check
The texts can be checked under the following conditions:
• The exceptions table mspell. exceptions_<locale >.xml must be imported into the
Configuration project and activated. The corresponding schema mspell.exceptions.xsd must
be registered.
For more information, see the "Configuring Spell Checking" section in the 'M/
Workbench for M/TEXT - Administration and Configuration' manual.
.
• Words of two to max. 40 characters length are checked. Longer words are not checked and
therefore not reported as incorrect. Single characters are always accepted as correct.
• The check is not performed for numbers and dates. It only applies to words formed by the
letters from A to Z, the umlauts and the letter "ß". During the check, lowercase and uppercase
letters are treated equally, i.e. upper and lowercase letters are ignored.
• Texts in models and documents are checked in the same way.
• A maximum of 999 wrong words and 3,000 lines are checked at once. If this number is
exceeded, you will receive a corresponding message. You can have the document checked
normally and then call it up a second time to have the next block checked.
• Special characters in words, e.g. the hyphen, are interpreted as a blank. Such a word then
results in a correspondingly large number of other words, which can thus be recognized as
incorrect.
• The following special characters are interpreted as blank: ; ^, . _ / \ " ' `! ? : = + ( )
• All other special characters in a word lead to error detection and thus to display as misspelled
word.
• Imported PRINT members cannot necessarily be checked in a meaningful way because of the
hyphenation (dash) that has already taken place. You cannot check V-documents from the final
form correction of M/TEXT.
M/TEXT Classic 6.26 244

15. Workflow in M/TEXT Classic
15.1 Implementation
Metadata can be used to control the assignment of documents to different employees in a
predefined sequence, i.e. to map a type of workflow by making the document available to
different agents on the basis of its data. This does not replace workflow control via a full-fledged
workflow system, but it can cover simple scenarios. The metadata described can also be used for
integration into a standalone workflow system by querying it via the M/TEXT Java API.
The most commonly used metadata here are Assignee and GroupAssignee, which are assigned
the GUID of a specific user or user group (role). As a result, the document automatically appears
in the user's virtual mailboxor group mailbox folder, which is displayed by default in the
standard interface or can also be loaded via the API.
In principle, however, all searchable metadata can be used for document control.
In addition to the mailbox and group mailbox, further virtual folders can be defined in the
document search tree resource based on the values of these metadata and access to these
folders can be controlled by assigning authorized user roles.
The value assignment to the metadata, which is used to control the workflow, i.e. the assignment
of the next work step, is usually carried out via application-specific done models. These are
available according to the current document status, which is determined by the value of the
Statemetadatum. The possible statuses can be freely selected, but it is recommended to define
them company-wide in a higher-level project.metadata via a value list.
15.2 Application examples
This chapter shows examples of a workflow in M/TEXT.
15.2.1 Example 1: Document requiring approval
The requirement
A document may only be printed if it has been approved by the supervisor.
The implementation
The following elements are prepared:
• a user-defined metadatum creator, which is available in the template and in the document
• a value list for the State metadatum with the values New and Subject to approval
• a user interface configuration in which the buttons and menu items for print have been
removed
M/TEXT Classic 6.26 245

Workflow in M/TEXT Classic
1. In the template
• the metadatum State the value New,
• the <Current User> value is assigned to the Assignee metadatum.
2. A #done model is created for the Newstate, which assigns
• assigns the current user's superior to the Assignee metadata,
• assigns the value Subject to approval to the State metadatum and
• saves the GUID of the current user in a custom metadata creator.
This will display a button with a checkmark icon in all documents that have the New status.
With a click on the button the model is executed, i.e. the metadata is set according to the
defaults. The document is then automatically displayed in the virtual folder Inbox of the or
supervisor.
3. A #done model with the status Subject to approval is created, via which the document is
• released and therefore printed or
• not released and returned to the creator.
M/TEXT Classic 6.26 246

Workflow in M/TEXT Classic
A button with a checkmark icon is displayed in all documents that have the status Subject to
approval. Clicking on the button executes the model, i.e. a dialog is displayed in which it is
decided whether the document is released (printed) or not. If the document is approved, it is
automatically sent to central printing; if it is not approved, the status is reset and the document is
reassigned to the creator.
15.2.2 Example 2: Four-eyes principle
The requirement
A document may only be printed if it has been signed by two employees from the same
department.
The implementation
The following elements are prepared:
• an M/USER role DepartmentA, to which all employees of the department are assigned,
• user-defined metadata Signature1 and Signature2, which are available in the template and in
the document,
• a metadata FourEyesDocument of type Boolean, which is available in the template and in the
document,
• a user interface configuration in which the buttons and menu items for printing have been
removed, and
• a document search tree (resource documenttree.dst) in the Configuration project.
1. In the template
• the metadatum State is given the value New,
• the value Yes to the metadata FourEyesDocument and
• the metadata Assignee is assigned the value <Current User>.
2. A virtual folder Four Eyes Documents is created in the document search tree. In this folder, all
documents are displayed for which the metadatum FourEyesDocument has the value Yes
and which were not created by the currently logged-in user.
M/TEXT Classic 6.26 247

Workflow in M/TEXT Classic
The DepartmentA role is entered as the Permission user role. The documents in the folder
are thereby visible for all users who have the role DepartmentA.
3. A #done model is created for the status New, which contains
• assigns the metadate Signature1 and/or Signature2 to the current user and
• passes the document to M/OMS if both signatures are entered.
A button with a checkmark icon is displayed in all documents that have the New status. Clicking
on the button executes the model.
The model first checks whether the dual control principle is to be applied and if so, the metadata
Signature1 is assigned the name of the creator. The document is then saved and closed by the
system and automatically appears in the virtual folder Four Eyes Documents, visible to all
colleagues in departmentA.
When the completed model is called again, the second signature is set and the document is
transferred to M/OMS.
The values set in the Done module for the first and second signature are available in the
document when it is transferred to M/OMS and can be used in a Greeting model, for example.
For more information, see Section 5.7.2, “#done - Done models”.
M/TEXT Classic 6.26 248

16. The user interface (developer
view)
16.1 The manual program call
The manual program call of the M/TEXT user interface is as follows:
de.kwsoft.mtext.client.MtextEditor <user> <password> -N:<filter> -XF:<n>
When calling the program, you can specify the following start parameters:
-N: <filter>: The document list displayed in the editor takes into account the specifications of the
specified filter.
-XF: <n>: The default font sizes of the user interface are changed: In all dialogs the number n is
added to the font size, where n can also be negative.
16.1.1 Settings when starting the program via the
M/TEXT API
If the M/TEXT user interface is opened via the M/TEXT API, either the procedure that was given
with the API call or the autoexec.proc of the project to which the document belongs is executed.
Both must have been previously imported into the M/TEXT Server database by the module
activation.
Changes in an autoexec procedure become active only after a restart of the client
application.
16.1.1.1 Agree look and feel when calling the program
For complex software, intuitive usability is crucial. If the look and feel is well thought out, users
find their way around better and can use the program efficiently without having to learn all the
functions individually beforehand. Therefore, the M/TEXT user interface offers the possibility to
choose the familiar look and feel.
Java, Windows and System look andfeel are available, with WindowsClassic and Windows
corresponding to each other.
The selection is made during the program call via the following call parameters in the start script:
set vmargs=%vmargs% -Dswing.systemlaf=com.sun.java.swing.plaf.motif.
MotifLookAndFeel
set vmargs=%vmargs% -Dswing.systemlaf=com.sun.java.swing.plaf.windows.
WindowsLookAndFeel
set vmargs=%vmargs% -Dswing.systemlaf=com.sun.java.swing.plaf.windows.
WindowsClassicLookAndFeel
set vmargs=%vmargs% -Dswing.systemlaf=swing.defaultlaf
M/TEXT Classic 6.26 249

The user interface (developer view)
The default is the Windows look and feel.
16.2 General configuration of the user
interface
The graphical user interface of M/TEXT is implemented as an SDI (Single Document Interface),
in which one main window is opened per document, in which all menu items, buttons, etc. are
available.
The M/TEXT user interface can be tailored specifically to the requirements of your company.
In concrete terms this means:
• Procedures can be assigned to the user interface with which certain actions or action
sequences can be carried out.
• The menu bars and toolbars can be configured individually for each project:
All menu items and buttons can be switched on and off,
functions/procedures triggered via menu items and buttons can be edited,
all menu items and hints of the buttons can be individually named and
nine buttons can be defined with their own icons and applications.
16.2.1 Which setting options are available?
Within M/Workbench there are the following possibilities to configure the user interface:
• Layout configuration files
• Property files
• Ini files
• Autoexec procedures
• Deposit function keys with actions
• Individual procedures
16.2.1.1 Priorities
The interface settings can be made in different ways. They have the following priority:
• Layout files for user interface configuration in the configuration project: If these files are
created for a workspace, they are valid. They can be specially adapted via autoexec files in
individual projects (see Section 16.2.1.2, “Create layout files for user interface configuration”).
• Entries in the property file: The property files contain the interface changes that the user has
made in the editor. They are restored on restart (see Section 16.2.1.3, “Property files”).
M/TEXT Classic 6.26 250

The user interface (developer view)
• Automatically generated INI file entries(see Section 16.2.1.4, “Ini files”).
• Specific entries in the INI file from previous versions (e.g. [M/TEXT] INI entries)
• 'set cua' settings in Autoexec files (see Section 16.2.1.5, “Autoexec procedures”)
16.2.1.2 Create layout files for user interface configuration
Layout files have been introduced for user interface configuration, which are used to customize
the main menus and toolbars. For example, the individual options in the user interface can be
reordered, assigned to other menus, separated from each other with separator lines, etc.
In detail, layout files can be defined for the following areas:
• documentlist.ui.layout.xml for the configuration of the document list
• editor.u i.layout.xml for the configuration of the editor
• preview.ui.layout.xml for the configuration of the print preview
The configuration files are delivered in a standard version, but in order to be used, they must
first be created in the CONFIGURATION project.
1. Select Configuration project
2. Context menu, option New - Other - User interface configuration
3. Select the desired configuration files (for document list, editor, print preview)
4. Finish
The XML files corresponding to the selection for the document list, the editor and/or the print
preview are created in the Configurationproject. They contain all available functions (see tab
Source).
At the beginning of the layout files a version is given (e.g. <ui xmlns="http://
www.kwsoft.de/mtext.ui.layout" version="1.0.0">), which is used to check if the
Layout.xml is compatible with the current version of the editor. For example, if a new
menu item is introduced, there will also be a new version number in the Layout.xml.
Layouts with a smaller version number are no longer accepted by the editor, there is a
corresponding error message at runtime. In this way, new features in the program are
also made clear.
M/TEXT Classic 6.26 251

The user interface (developer view)
The following actions can be performed via the layout files:
• Rearranging the menus, the menu items and the toolbars
• Adding separators to menus
• Arranging toolbars in rows
• Making menu options and icons visible/invisible
• Deleting menu options from menus and toolbars
Once an option is removed from the layout file, settings for that option via set cua in
the autoexec file no longer have any effect.
The settings can be customized in various ways: using XML editor means (e.g. via the context
menu), via the properties view, or directly in the source tab.
Via the code completion (<Ctrl + Space>) all available options for the menus and
toolbars are available in each case.
Property/Attribute Explanation
name Occurs in <toolbar> and <menu> and defines the name of the toolbar
or menu.
actionId Id of the action associated with the item.
Please do not change it!
parameter Parameter of the action associated with the item.
Please do not change!
Some actions have the same ActionId, but are distinguished
from each other by different parameters (For example,
actionId= "ToggleBullet" identifies all menu items of the
Bullet and Numbering menu. The enumeration type is in each
case in the parameter, e.g. parameter= "BulletType.BULLET".
visible The option is set visible/invisible in the user interface.
Notes:
• This setting can also be overridden selectively via the cua
configuration.
• Menu items marked visible=false in the default layout
file can be made visible via 'set cua <label> visible' in the
autoexec file.
cuaId cua label.
It is possible to change the cuaId in the layout file, but then it must
also be adjusted in the autoexec file.
(see Section 16.4, “Configuration of user interface via header command
'set cua”)
Examples:
Design tab:
M/TEXT Classic 6.26 252

The user interface (developer view)
Properties view:
Source tab (with all available settings):
M/TEXT Classic 6.26 253

The user interface (developer view)
16.2.1.2.1 Include AttachmentServiceProvider in Editor
The AttachmentServiceProvider allows attachments to documents, for example directly from the
archive. After implementing the AttachmentServiceProvider (*.jar), the following steps have to be
performed to include the AttachmentServiceProvider in the editor.
1. To use the AttachmentServiceProvider in the M/TEXT editor, it must be included and a
button must be defined to call it.
In the configuration file editor.ui.layout.xml a button for the display in the toolbar of the
editor can be created. By default, the following entry is available:
<item actionId="InsertAttachmentServiceDialog" cuaId="BTINSATTSERVICE" visible="false"/>
The button is hidden and must be set active. To do this, remove the entry visible="false":
<item actionId="InsertAttachmentServiceDialog" cuaId="BTINSATTSERVICE"/>
2. In the autoexec.editor.proc file, the AttachmentServiceProvider ID must then be specified
as follows:
set cua BTINSATTSERVICE<service id> visible
<service id> is the set ID of the AttachmentServiceProvider. For example, if the entry for this
were customAttach, then the entry would be as follows:
set cua BTINSATTSERVICEcustomAttach visible
3. The icon for the toolbar in the editor must be specified in the AttachmentServiceProvider.
See also the Javadoc documentation in the ...\Documentation\Javadoc\MTextCS
\MTextAPI directory or on kwconnect.
M/TEXT Classic 6.26 254

The user interface (developer view)
16.2.1.3 Property files
The settings of the M/TEXT user interface are saved in property files when the program is closed,
if the Save options on exit option is active in the editor configuration. There are property files for
general settings and others for special dialogs:
• mtext.cs.properties
• mtext.cs.editor.properties
• mtext.cs.bausteinsearchdialog.properties
• mtext.cs.datamappingui.properties
• mtext.cs.DocumentPropertiesDialog.properties
• mtext.cs.favorites.properties
• mtext.cs.list.properties
• mtext.cs.preview.properties
• mtext.cs.printers.properties
By default, the files are located in the Windows directory of the current user C:
\Documents and Settings\user name\.kwsoft. However, you can change this directory
using the [EditGUI];PropertyStorage entry in client.ini.
When the M/TEXT user interface is restarted, the settings of the property files are implemented
in the interface.
16.2.1.4 Ini files
If you want to have the interface settings always the same at program start, you can fix the
settings in the client.inifile.
The name of the property file corresponds to the section name of the file client.ini and within
the property file the individual entries are listed, described and provided with a value.
In the file mtext.cs.editor.properties there is the entry ShowParagraphMarks.
To make the paragraph marks visible by default via the client.ini file, set the
ShowParagraphMarks entry in the [MTEXT|CS|EDITOR] section to True.
There are the following value types for the entries:
Value type Explanation
Boolean true|false
Integer whole digits.
The characters in the string must be digits, only the first character can be an ASCII
minus sign to indicate a negative value.
String any string
Color Color definition.
The concrete values can be found at Section 16.5, “Color settings”.
M/TEXT Classic 6.26 255

The user interface (developer view)
Value type Explanation
Point Point(x,y), where x and y are positive integers.
WindowSize Point(x,y), where x and y are positive integers (same as the Point value).
PreviewZoom • PAGEWIDTH (page width)
• DOUBLE (two pages)
• FULL (full page)
• NORMAL (100%)
• or a positive integer specifying the zoom value in percent.
ToolbarLocation • <floating>: a boolean value indicating whether the toolbar is floating.
• <dockedLocation>: Point indicating the position of the fixed toolbar in pixels.
• <floatingLocation>: Point that specifies the position of the floating toolbar in
pixels.
The positioning of the windows is also done by the ini file. It ensures that two windows do not
completely cover each other, and allows windows to be displayed side by side.
For more information about the entries, see the reference "Serie M/ Configuration Files",
chapter "The central INI entries for M/TEXT" (SerieM_Ini_De.pdf).
16.2.1.5 Autoexec procedures
All definitions concerning the symbol and menu bar in the M/TEXT user interface can be
overwritten with Autoexec procedures.
The procedures are created and maintained using a simple text editor in M/Workbench.
Depending on which program area you are in, the corresponding autoexec procedure will take
effect:
• autoexec.proc can contain settings for all areas (document list, editor and page view)
• autoexec.list.proc for the document list
• autoexec.editor.proc in an open document (editor)
• autoexec.preview.proc in the page view (Preview)
The autoexec files are executed at program start and at each project change.
16.2.1.5.1 Autoexec files for editor and page view
The autoexec files for the editor(autoexec.editor.proc) and the
preview(autoexec.preview.proc) are processed according to the following rules:
• 1st rule: The projects are searched for autoexec files. If an autoexec file is found, its settings
are implemented.
• 2nd rule: If more than one autoexec file is found, the "most distant" file is implemented first
and then refined by the autoexec files that are closer and closer to the current project.
M/TEXT Classic 6.26 256

The user interface (developer view)
• 3rd rule: If no autoexec file is found, the configuration project is searched for an autoexec file -
and if one is found, it is implemented.
So if you need e.g. only one autoexec file, you can put it in the configuration project. But if you
want to adapt the editor settings to the current project, you have to store an autoexec file in this
project. Note that the general autoexec in the Configuration project is not automatically merged
with the project autoexec. This only happens if the configuration project is entered in the project
references of the project.
However, in case you want to make Autoexec adjustments within projects, we recommend
defining another general project (e.g. COMMON) with overlapping objects, which in turn must be
referenced.
16.2.1.5.2 Autoexec files for the document list
The Autoexec files for the document list are processed according to the following rules:
• 1st rule: First, an autoexec.list.proc is searched for in the configuration project - and if one is
found, it is implemented (= recommended procedure!).
• 2nd rule: If no corresponding autoexec file is found, then apart from the current one also all
referenced projects are searched for an autoexec file, whereby first the "most distant" file is
implemented and then the settings are refined by the autoexec files lying ever more near to
the current project.
16.2.1.6 Assigning actions to function keys
For the M/TEXT user interface, single or multiple actions can be assigned to the function keys
using the set PF nn command in the procedures.
For more information, please refer to Section 16.4.7, “The assignment of function keys”.
For more information on passing a key-value pair via the API when exiting a job in the
editor and page view, see the "Setting SET editing parameters" chapter of the "M/TEXT
Classic Commands" reference.
16.2.2 Alternative icon sets
Two additional icon sets are available for customizing the user interface(kw_black and
kw_accented).
Both sets consist of flat, black icons. In kw_accented some icons have red accents.
Icon set: kw_black
Icon set: kw_accented
They are activated by the following JVM property:
M/TEXT Classic 6.26 257

The user interface (developer view)
-Dkwsoft.env.skin=kw_black
-Dkwsoft.env.skin=kw_accented
The editor uses the .gif file extension to access icon resources. The content, however,
does not necessarily have to conform to the gif format. It is sufficient if it has a format
that Imageio supports.
Since the png format has better transparency support, the content of the icon sets is in
this format. So, when the icons are customized with Gimp, they must first be renamed
to a .png for editing and then renamed again to a .gif.
16.2.3 Setting the available fonts
The M/TEXT user interface as well as the print preview use the fonts that are stored as resources
and referenced in the font set defined for the Destination Preview. Furthermore, all system fonts
are available.
For more information, see the "Preview Destination" section in the 'M/Workbench for M/
TEXT - Administration and Configuration' manual.
.
16.2.4 Localization of the M/TEXT user interface
The language setting of the M/TEXT user interface is configurable - both with regard to the
program interface and with regard to the flexible dialogs and resources.
When the M/TEXT user interface is started, the language assigned to the calling user in M/USER is
loaded by default.
The document language used, on the other hand, can result from different settings (for more
information, see Section 16.2.4.2, “The language in dialogs and resources.”).
16.2.4.1 Setting the interface language
The M/TEXT user interface is available in the following languages:
• German
• English
• French
• Italian
• Dutch
• Czech
There are two ways to set the language:
• You set the language under the user data in M/USER.
• Or you provide an appropriate Java argument when calling the program:
M/TEXT Classic 6.26 258

The user interface (developer view)
set vmargs=%vmargs% -Duser.language=de|en|fr|it|nl|cz
16.2.4.2 The language in dialogs and resources.
Within M/Workbench, dialogs and resources can be prepared for the localization of the M/TEXT
user interface and the M/Workbench test environment.
Which language is used there depends on different factors:
1. DocumentLanguage metadatum: If a DocumentLanguage metadatum is defined, it is
used for localizing resources at runtime (see also Section 11.2.1, “DocumentLanguage”).
2. Default language in mtext.conf.xml: If no DocumentLanguage metadatum is defined,
the default language from the global settings of mtext.conf.xml is used.
The default language setting also determines the language valid at runtime
for hyphenation and spell checking. The same applies to the language agreed
under .PAR or .STYLE.
3. M/USER user language: If no default language is defined in mtext.conf.xml either, the
language defined for the current user in M/USER is used.
Multilingualism is supported in the following contexts:
• Title and description of models as well as the preview in the model search dialog (see
Section 5.4, “Model overview”).
• Name and description of static folders in the model search tree (see Section 5.8.3, “Definition
of the folders”)
• Title and description of document templates (see Section 7.2.7, “Overview of the document
template”)
• Name and description of static folders, metadata and template descriptions in the template
search tree (s. Section 7.4, “The template search tree”)
• DataBindings
• Metadata (see Section 11.3, “Custom metadata” for user-defined metadata and Section 11.2,
“The default metadata” for standard metadata).
• In addition, the display name of paragraph styles can be localized in the user interface using
the .DSC GUI Styleinfo command. For more information, see the "M/TEXT Classic Commands"
reference.
• To use multilingual forms (e.g. Form_ger . mtxm, Form_eng.mtxm, Form_fr.mtxm
etc.), the desired language can be selected at runtime via the language setting of the
DocumentLanguage metadatum in each case.
• Plain text models cannot be localized directly. In this case the language setting can be
mapped using the command .PLAINTEXT combined with .SWITCH and .CASE.
16.2.4.3 Define and manage project languages
The definition of project languages forms the basis for all localizable resources in a project.
A Wizard helps you define the project languages, creates the translation files for existing
M/TEXT Classic 6.26 259

The user interface (developer view)
resources, deletes them when the resources are deleted, and maintains them when you edit the
resources.
In detail, the Project Language Wizard does the following:
• It searches for all localizable entries within the resources. If they are not yet localized,
it replaces the current value with %key;value .
• It adds missing translation files for models, data bindings and metadata files - for all
defined languages.
• It deletes all translation files for languages that are deleted from the language list -
both in the current project and in the referenced projects.
• It updates the translation files for existing resources.
• It assigns the default value to entries in the translation files that have not yet been
translated (the TRANSLATION: prefix remains).
• It deletes entries that no longer exist in the original translation files.
To manage the project languages, select in Project and choose Manage project languages from the
context menu.
As an alternative to the method described below, you can also add and delete
languages using the project properties.
16.2.4.3.1 Add project language
You can also add new languages for localizing the project using the Manage Project Languages.
1. Select project
2. Context menu: Manage project languages
3. Add languages via Add :
4. If there are already resources in the project, the display shows which changes will be made
to each resource by the project localization.
M/TEXT Classic 6.26 260

The user interface (developer view)
5. Via Finish the dialog is closed and the agreed language files are created for all localizable
resources in the directory of the current project in the workspace:
The corresponding language files are also created for all localizable resources
in the referenced projects of the project, unless a separate project language
management is defined for them.
16.2.4.3.2 Delete project language
You can use the project language management to delete languages already defined for project
localization.
1. Select project
2. Manage project languages context menu
3. Use Remove to delete a selected language from the project localization list.
4. The changes that result from removing the language are displayed in detail.
The list also contains the affected resources of all referenced projects for which no
separate project language management is defined.
M/TEXT Classic 6.26 261

The user interface (developer view)
You can select which resources are to be deleted in detail.
5. Clicking Finish closes the dialog and the language files of the deleted project language are
deleted for all resources - unless otherwise agreed.
Not all project languages can be deleted, one language must always be retained.
16.2.4.4 How are the localization texts translated?
The translation files can either be filled manually with translation texts by opening them directly
from the file system with a text editor and translating the texts. Or you can use the dialogs
provided in the respective localization contexts. To do this, proceed as follows:
1. Select property or object (e.g. in the model dialog, in the data model, etc.).
2. click.
The Edit localization textsdialog opens.
The dialog cannot be closed with OK until a value is set for Standard, which will be
used until the translation is complete.
3. Enter translation text for each language directly into the value field of the table.
If you overwrite the texts, the prefix TRANSLATION must be deleted immediately.
The texts will be transferred to the corresponding translation files.
In the editor of the data model,the model dialogs and the metadata you can display and
edit the localization texts of only one selected language via View - Local ization or via the
context menu in the model dialog.
M/TEXT Classic 6.26 262

The user interface (developer view)
For localization of value lists in the model dialog see Section 5.2.6.2, “How are value lists
localized in model dialogs?”.
16.2.4.5 Localizations in detail
Below you will find a list of where localization can take place in the M/TEXT Classic product and
what it is based on.
With the ini entry UseUserLanguageInModelDialogs= True a localization in the area
BAUSTEINE is also possible via the user language.
MODELS Localization via.....
Title / Description (DSC / DocumentLanguage (Metadatum)
DPY)
Preview text DocumentLanguage (Metadatum)
Label model dialog DocumentLanguage (Metadate)
return value of checkbox, DocumentLanguage (Metadatum)
combo box, list box, radio
button
DOCUMENT TEMPLATES Localization via.....
Title and description User Language (M/USER)
Icon and preview graphic User Language (M/USER)
METADATA localization via.....
Designation Label DocumentLanguage (Metadata)
Description Value list DocumentLanguage (Metadatum)
entry
Error message DocumentLanguage (Metadatum)
DATA MODELS Localization via.....
List of values (value + DocumentLanguage (Metadatum)
description)
Error message DocumentLanguage (metadatum)
INSERTION POINTS Localization via.....
Description in the DocumentLanguage (metadatum)
document structure
TEMPLATE SEARCH TREE localization via.....
Description User Language (M/USER)
Folder User Language (M/USER)
MODEL SEARCH TREE Localization via.....
Description DocumentLanguage (Metadata)
M/TEXT Classic 6.26 263

The user interface (developer view)
MODEL SEARCH TREE Localization via.....
Folder DocumentLanguage (Metadatum)
16.2.5 To support multilingual labels and
descriptions in the user interface.
In dialogs, labels, descriptions and values can be flexibly adapted to the language of the current
user at runtime.
Here are the key data:
• The data model editor now supports multilingual label / description of the list of allowed
values.
• There is a new database table for metadata value descriptions.
• This table is updated during activation.
• The description of the metadata values is taken into account when creating the template
search tree.
16.2.6 Local printing via M/OMS
Within the configuration file moms.conf.xml is defined among other things over which central
printer M/OMS prints a document.
Starting from M/TEXT Rel. 6.4 a printer can be selected on the client, over which M/OMS prints
the document locally.
The local printer is accessible for M/OMS.
The following steps prepare local printing via M/OMS:
1. To activate the printer selection dialog, which also lists the local printer, in the client, you
must give a corresponding instruction in one of the procedures autoexec.editor.proc,
autoexec.list.proc or autoexec.preview.proc.
2. If you want to use the selection dialog via the default button for OMS, give one of the
following instructions:
Alternatives
set cua BTPRINTOMS e='?' visible
set cua BTPRINTOMS e='oms,pdf,?' visible
3. You can specify any destination after the e= (e.g. e='OMS,pdf,?').
The name of the destination, here OMS, is case sensitive.
M/TEXT Classic 6.26 264

The user interface (developer view)
4. If you want to use your own application button, for example, enter this statement:
set cua btanw1 visible c='p oms ?' t='24,lokaler Druck über OMS'
set cua btanw2 visible c='p OMS pdf ?' t='24,lokaler Druck mit
destination OMS und pdf'
The parameter ? is used to specify that the selection dialog of available printers should appear
before the document is sent to OMS via the BTPRINTOMS button.
If only one local printer is available, then no selection is displayed and the current
printer is used.
As an alternative to the display of available printers, custom printer names can also be
displayed in the selection dialog on the client. To make these available, the following
entries must be made in the client.ini file, for example:
Section [MText|CS|LocalOmsPrinters].
Printer list for local Printer0= Printer0=<printername>
printing with M/OMS
Printer1= Printer1=<printername>
... In the printer selection dialog of the M/TEXT editor
you can display your own printer names which you
can define here.
The list of local printers accessible for M/OMS can be viewed with the command line
tool momscmd and compared with the printer names defined on the server (see
"Configuring and Administrating of M/OMS", chapter "The command line tool momscmd").
With each of the described procedures, the selected printer is stored in the created document
under the variable *MT-SELECTED-PRINTER.
1. Then you have to define a parameter in the M/OMS configuration file, e.g.
SELECTED_PRINTER.
2. You can assign the selected printer to this parameter in M/TEXT using the following
statement in a model:
.OCL MSPLIT PARA P01 SELECTED_PRINTER=*MT-SELECTED-PRINTER
3. Finally, define an M/OMS stack (e.g. LOCAL_PRINT). This stack needs a print resource
extension which contains a configuration document print. In this configuration you can
select the parameter e.g. SELECTED_PRINTER under M/OMS parameters.
For more information about the definition of the print resource extension, please
refer to the chapter "Add print resource extension" of the manual "Configuring and
Administrating of M/OMS".
16.2.7 Configure document list
Additional columns in the document list can be shown or hidden in a popup menu opened by
right-clicking on the table header of the document list. The column with the document name is
always visible.
M/TEXT Classic 6.26 265

The user interface (developer view)
The popup menu can be turned off by the administrator with the following command in the
autoexec.list.proc file in the Configuration project.
set cua POPLISTCOLUMNS invisible
The administrator configures in the client.ini file which columns should be displayed.
[MText|CS|list]
VisibleColumnes=
The value is a comma-separated list of columns to be displayed.
Available column names are:
Name, Created, CreatedBy, Modified, ModifiedBy, LockState (flag indicating
that a document is locked, indicated by a symbol), Locked, LockedBy,
Printed, PrintedBy, State (document metadata property "METADATA.STATE"),
Assignee (document metadata property "METADATA.ASSIGNEE"), Description.
VisibleColumns=Name,Created,Modified,State,Description
The Name column is mandatory and will be added automatically if it is missing. Unrecognized
column names are simply ignored. Column widths can be preconfigured with the ColumnWidths
entry in the same ini section. The value is a comma-separated list of integer values specifying the
column width in pixels. If it is not preconfigured, the window remembers the column widths that
the user set in a previous session. (Columns can be moved or resized in the table header with
the mouse). The ColumnWidths entry is ignored if the number of values does not match the
number of visible columns.
M/TEXT Classic 6.26 266

The user interface (developer view)
16.3 The document search tree
Document search trees are used to make specific documents available in the M/TEXT user
interface. In M/Workbench, metadata and user rights are used to define which documents are
offered to the user. For this purpose, a document search tree is created and configured in the
Configuration project under the name documenttree.dst.
16.3.1 Create document search tree
To create a document search tree, select in menu or context menu: New - M/TEXT Application
Design - Document Search Tree.
The document search tree editor opens.
M/TEXT Classic 6.26 267

The user interface (developer view)
On the left side you create the folders, for each of which on the right side the criteria for the
displayed documents are defined.
Using the toolbar and the context menu of the folder tree you can create ( ), delete ( ), move
up ( ) and down ( ), or even rename them.
Notes:
Folders are created on only one level.
The folder names and descriptions can be localized:
• The localization of the name is done either in the dialog when creating the new folder
or by <F2> and . .
•
To localize the description, click in the description field and select . .
16.3.2 Document selection
The folder content of a selected folder is restricted via metadata and via user roles.
16.3.2.1 Filtering documents via metadata
In the upper part of the dialog the selection of documents is defined by metadata.
M/TEXT Classic 6.26 268

The user interface (developer view)
Click in the Operation area to activate the query.
The conditions defined here specifically restrict the folder content.
Below the query list you can see the syntax of the currently selected query displayed.
Function Explanation
This selection is used to add one of the following three conditions.
The condition itself is defined via metadata field, operator and value and can be refined via
further AND or OR conditions.
The selected condition is deleted from the list.
The selected condition is moved down.
The selected condition will be moved up.
Metadata field Select a metadata field using the icon to select a metadata field:
A Document Property can be used to filter the document selection by a user
name or user attribute. For more information, see VALUE.
M/TEXT Classic 6.26 269

The user interface (developer view)
Function Explanation
Operator The arrow takes you to the drop-down menu with the following options for the operator
between metadata field and value:
If you filter by a Document Property, only the options '=' and '!=' are available
here.
Value The agreed value is entered manually.
Strings as well as nodes coming from data providers and combinations of them can be
specified. Available data providers are $CurrentUser, $Roles and $Users. To indicate that
the data node name is completed, enter two dots "..".
Description The description is displayed next to the folder at runtime. It can be localized (see
Section 16.2.4.4, “How are the localization texts translated?”).
16.3.2.2 Filter documents by user roles
In the lower area of the folder content, the documents of the folder are selected by user roles.
Click on to select one or more from a list of M//USER roles. This way, at runtime, the folder is
displayed only to users who have permission for the selected role.
16.4 Configuration of user interface via
header command 'set cua
With the header command 'set cua' you can configure individual menu items and also the icons
of the toolbar with regard to
• Text
• Default document name
• visibility and the
M/TEXT Classic 6.26 270

The user interface (developer view)
• and the activated procedures.
set cua CLEAR
<label>
• visible|invisible
• t=text
• e=name (e.g. BRIEF-*)
• c=$name
• i=iconResource
Parameter Explanation
CLEAR Deletes the definitions previously made with 'set cua'.
This statement should be at the beginning of any procedure.
<label> CUA labels allow you to configure which options and icons should be
available in various areas of the editor. Available are configure menu,
context menus, buttons as well as function keys.
Alternatively, the label can be specified with v_ in front of it.
visible|invisible Make the default title of the <label> visible or invisible.
t=text Text that will appear in the menu, for example LETTER.
• If this string contains a blank, for example 'write BRIEF', the text
must be entered with apostrophes.
• With the text for the menu, an ampersand can be used to define a
keyboard shortcut for this menu item(mnemonics).
'BR&IEF write': the letter "i" is underlined and can be used as a
mnemonic.
e=name (e.g. Default name for the document that will be created when the
letter*) corresponding menu item is selected, for example BRIEF-*.
For PRINTOMS, BTPRINTOMS, PRINTLOCALOMS and
BTPRINTLOCALOMS the parameter e is used for the printer
name from the destinations of the mtext.conf.xml.
c=$name Name of the procedure that will be called when the corresponding
menu item is selected; the header command character'$' must be
prepended.
Using '&' several procedures can be linked together, which will be
executed one after the other when the menu item (or icon) is called.
i=iconResource This can be used to assign an icon to a toolbar button.
The icon can either be
• loaded from the classpath (e.g. i = resource/myCustomIcon.gif) or
• from the Configuration project (e.g. i = mtx: myCustomIcon.gif).
If you want to rename the subitem Protocol (with the label PROTO) in the File menu
to Meeting Sales and change the default document name at the same time, enter the
following header command:
set cua PROTO visible t='MEETING VERTRIEB' e=MEETING-*
M/TEXT Classic 6.26 271

The user interface (developer view)
Explanation of this example:
1. Since the new menu text is a string containing a blank, the text must be enclosed
in quotation marks.
2. The configuration parameters 't', 'e' and 'c' must be entered as lower case letters.
3. The corresponding label(PROTO) can be written in upper or lower case.
4. In this case, the default name for the document is the string"MEETING-" with
consecutive four-digit numbering.
Notes on localization:
The following procedure commands support localization via the *.translation file,
where the localizable area is introduced by %Label in each case.
set cua <label> t='%Label;Default text'
set cua <label> t='<icon>,%Label;Default text'
message '%Label;Default text'
set tm '%Label;Default text''
set pm '%Label;Default text''
The name of the translation resource is composed of the procedure name,
the language and country identifier, and the translationsuffix, as usual, e.g.
autoexec.editor.proc_en_DE.translation. For more information, see Section 16.2.4,
“Localization of the M/TEXT user interface”.
Notes on keyboard mapping:
If a <label> is hidden via the "invisible" parameter, the keyboard mapping for this
function is also not available.
Example: Menu item "File, New".
--> Ctrl+N can only be used if the CUA label FILENEW visible is set.
This affects all standard Windows keyboard mappings used in M/TEXT CUA labels
(among others Ctrl+P for print).
An exception is the keyboard combination Alt+F4 to close a window or quit an
application. This function can never be deactivated. Furthermore, assignments that
are not used in the M/TEXT scope (Ctrl+W to close the window or Page up|down) are
retained.
16.4.1 Overview of the Procedures (Menu Bar)
Procedures (M/TEXT command sequences), in which other base documents and models could be
embedded, can be lodged in individual menu points.
The M/TEXT commands are described in the manual M/TEXT Classic Commands.
The procedures are saved as a document or model in the current or in referenced projects.
The column "K" indicates whether the procedure is locked (S), can be designed freely (F),
or is a dummy (D):
M/TEXT Classic 6.26 272

The user interface (developer view)
• Locked means that this is a system-linked procedure that may not be deleted or changed.
These procedures, their associated base documents and models are password-protected.
• Freely designed means that this is a fully functional sample procedure that you can modify as
you like.
• Dummy procedures can be filled according to your needs.
16.4.1.1 Procedures in the M/TEXT user interface
| Menu Point | Procedure | K Base Document / Model / Explanation |     |
| ---------- | --------- | ------------------------------------- | --- |
FILE Menu
| New document     | #P$NEW    | F D$NEW     | #KOMMENTAR          |
| ---------------- | --------- | ----------- | ------------------- |
| Letter           | #P$BRIEF  | F D$BRIEF   | #KOMMENTAR#ADRESSEO |
| Serial letter    | #P$SBRIEF | D           |                     |
| General protocol | #P$PROT   | F D$PROTOK1 | #KOMMENTAR#B        |
$PROTOKOLL#B$PROTTN#B
$PROTVT
| Protocol type 2 | #P$PROT2 | D   |     |
| --------------- | -------- | --- | --- |
Protocol type 3 #P$PROT3 D The procedures can be created based on #P$PROT2.
| Protocol type 4 | #P$PROT4 | D        |              |
| --------------- | -------- | -------- | ------------ |
| Protocol type 5 | #P$PROT5 | D        |              |
| Note            | #P$NOTE  | F D$NOTE | #KOMMENTAR#B |
$NOTE#B$NOTVERT
| General report | #P$BERIC | F D$BERIC | #KOMMENTAR#B |
| -------------- | -------- | --------- | ------------ |
$BERICHT
Report type 2 #P$BERIC2 D The procedures can be created based on #P$BERIC2.
| Report type 3 | #P$BERIC3 | D   |     |
| ------------- | --------- | --- | --- |
| Report type 4 | #P$BERIC4 | D   |     |
| Report type 5 | #P$BERIC5 | D   |     |
| Application A | #P$ANWGA  | D   |     |
| Application B | #P$ANWGB  | D   |     |
| Application C | #P$ANWGC  | D   |     |
| Application D | #P$ANWGD  | D   |     |
| Application E | #P$ANWGE  | D   |     |
| Application a | #P$ANWA   | D   |     |
| Application b | #P$ANWB   | D   |     |
| Application c | #P$ANWC   | D   |     |
| Application d | #P$ANWD   | D   |     |
| Application e | #P$ANWE   | D   |     |
| Application F | #P$ANWGF  | D   |     |
| Application G | #P$ANWGG  | D   |     |
| Application H | #P$ANWGH  | D   |     |
| Application I | #P$ANWGI  | D   |     |
| Application f | #P$ANWF   | D   |     |
| Application g | #P$ANWG   | D   |     |
| Application h | #P$ANWH   | D   |     |
M/TEXT Classic 6.26 273

The user interface (developer view)
| Menu Point | Procedure | K Base Document / Model / Explanation |     |     |
| ---------- | --------- | ------------------------------------- | --- | --- |
FILE Menu
| Sign         |            |     |     | #SGN and #SGNEND |
| ------------ | ---------- | --- | --- | ---------------- |
| Send with M/ | #P$MTBSEND | S   |     |                  |
TeamBridge
| Delete | #P$LOE   | S   |     |     |
| ------ | -------- | --- | --- | --- |
| Rename | #P$RENAM | S   |     |     |
#P$RENAM2
FORMAT Menu
| Paragraph via margin | #HAN |   Normal paragraph |     |     |
| -------------------- | ---- | ------------------ | --- | --- |
specification
| Paragraph with figures | #HAZ |   Indent with number              |     |     |
| ---------------------- | ---- | --------------------------------- | --- | --- |
| Paragraph with         | #HAP |   Paragraph numbering in 4 levels |     |     |
multiple level figure
| Paragraph with letters | #HAB |   Indent with letter |     |     |
| ---------------------- | ---- | -------------------- | --- | --- |
| Paragraph with dash    | #HA- |   Indent with dash   |     |     |
EXTRAS Menu
| M/DATA            | #P$MDATAX  | D   |                              |     |
| ----------------- | ---------- | --- | ---------------------------- | --- |
| Search in archive | #P$ARCHRET | D   |                              |     |
| Store current     | #P$ARCH    | D   | In the document list ARC FF. |     |
document
| M/TeamBridge          | #P$MTBSEND | D   |     |     |
| --------------------- | ---------- | --- | --- | --- |
| M/GRAF instruction in | #P$GRAF    | D   |     |     |
new document
| M/GRAF instruction in | #P$MGRAF1 | F   |     | #MG |
| --------------------- | --------- | --- | --- | --- |
current document
| M/SPELL          | #P$MSPELL   | D   |     |     |
| ---------------- | ----------- | --- | --- | --- |
| Scan with OCR    | #P$SCOCR    | D   |     |     |
| Model dialog ... | #P$BSTIMN   |     |     |     |
| New              | #P$BSTIMN-B |     |     |     |
Change
| Applications 1 | #P$ANW1 | D   |     |     |
| -------------- | ------- | --- | --- | --- |
| Applications 2 | #P$ANW2 | D   |     |     |
| Applications 3 | #P$ANW3 | D   |     |     |
| Applications 4 | #P$ANW4 | D   |     |     |
| Applications 5 | #P$ANW5 | D   |     |     |
| Applications 6 | #P$ANW6 | D   |     |     |
| Applications 7 | #P$ANW7 | D   |     |     |
| Applications 8 | #P$ANW8 | D   |     |     |
| Applications 9 | #P$ANW9 | D   |     |     |
16.4.2 The labels in the document list
Separate labels are available for the document list in the menu, toolbar and context menu.
M/TEXT Classic 6.26 274

The user interface (developer view)
16.4.2.1 Folder in the document list
Name in the document list Label name Configuration parameters
| Mailbox       | POSTBOX         | visible|invisible |
| ------------- | --------------- | ----------------- |
| Group mailbox | GROUPPOSTBOX    | visible|invisible |
| Documents     | DOCUMENTFOLDERS | visible|invisible |
16.4.2.2 File menu
Labels and Configuration Parameters for the FILE Menu
| Menu text with Delivery | Label Name | Configuration parameters |
| ----------------------- | ---------- | ------------------------ |
| File                    | DOK        | t                        |
| &New                    | FILENEW    | t                        |
| Note                    | NOTIZ      | t,v,e,c                  |
| New                     | NEU        | t,v,e,c                  |
| O&pen...                | OPEN       | t                        |
| &Open to read           | OPENRO     | t,v                      |
| Save under …            | SAVEAS     | t,v                      |
| C&lose                  | CLOSE      | t,v                      |
| Preview                 | PREVIEW    | t,v                      |
(default=invisible)
| Print | PRINT | t,v |
| ----- | ----- | --- |
(default=invisible)
| Print on central printer | PRINTOMS | t,v |
| ------------------------ | -------- | --- |
(default=invisible)
e (can hold a destination name
from the mtext.conf.xml (e.g. OMS),
which can then be used for print
preparation).
| Local print with transfer to central | PRINTLOCALOMS | t,v |
| ------------------------------------ | ------------- | --- |
OMS
(default=invisible)
e (can hold several destination
names from the mtext.conf.xml
separated by commas (e.g.
preview,OMS), which can then be
used for print preparation.)
Please note:
The first destination has to
generate an mfd format.
Default for the first destination is
Preview; default for the second
destination is OMS. If only the
M/TEXT Classic 6.26 275

The user interface (developer view)
Labels and Configuration Parameters for the FILE Menu
| Menu text with Delivery | Label Name | Configuration parameters |
| ----------------------- | ---------- | ------------------------ |
second destination is to be
adjusted, the first destination has
to be given too.
| Preview of the list … | LSPREVIEWLIST | t,v |
| --------------------- | ------------- | --- |
(default=invisible)
Please note:
A model #S$LDIR has
to be created in the
Configuration project and
activated on the server.
| Print document list … | LSPRINTLIST | t,v |
| --------------------- | ----------- | --- |
(default=invisible)
Please note:
A model #S$LDIR has
to be created in the
Configuration project and
activated on the server.
| Properties |     | t,v |
| ---------- | --- | --- |
EDDOCHEAD
| Dele&te... | DELETE | t,v |
| ---------- | ------ | --- |
| Unlock     | UNLOCK | t,v |
The user needs the right
to unlock documents.
| R&ename...            | RENAME     | t,v |
| --------------------- | ---------- | --- |
| E&xport...            | EXPO       | v   |
| &Import...            | IMPO       | v   |
| New folder            | NEWFOLDER  | t,v |
| Delete folder...      | DELFOLDER  | t,v |
| Change user password… | PASSCHANGE | v   |
| &Quit                 | EXIT       | v   |
The File - Open Test Document option is available if the ExtraFeaturesEnabled entry in
the [M/TEXT] section of the ini file is set to true.
16.4.2.3 Edit menu
Labels and Configuration Parameters for the EDIT Menu
| Menu text with Delivery | Label Name | Configuration parameters |
| ----------------------- | ---------- | ------------------------ |
| &Search...              | LSTSEARCH  | t,v                      |
| &Search again           | LSTAGAIN   | t,v                      |
| &Set filter...          |            | t,v                      |
LSTMAP
| Search &cancel | LSTCANCELMAP | t,v |
| -------------- | ------------ | --- |
| R&efresh       | LSTREFRESH   | t,v |
M/TEXT Classic 6.26 276

The user interface (developer view)
16.4.2.4 Window menu
Labels and configuration parameters for the menu window
| Menu text at delivery |     | Label name | Configuration parameters |
| --------------------- | --- | ---------- | ------------------------ |
| Next window           |     | WNDNEXT    | t,v                      |
| Previous window       |     | WNDPREV    | t,v                      |
| Close                 |     | WNDCLOSE   | t,v                      |
16.4.2.5 Help menu
Labels and Configuration Parameters for the HELP Menu
| Menu text with Delivery |     | Label Name | Configuration parameters |
| ----------------------- | --- | ---------- | ------------------------ |
| &Content                |     | HLPCONT    | t,v                      |
| &CUA Info…              |     | HLPCUA     | t,v                      |
| Inf&o…                  |     | HLPINFO    | t,v                      |
16.4.2.6 Toolbar (document list)
Symbols in the document list
| Symbol | Hint   | Label name | Configuration parameters |
| ------ | ------ | ---------- | ------------------------ |
|        | New    | BTNEW      | t,v,e,c                  |
|        | Open   | BTOPEN     | t,v                      |
|        | Delete |            | t,v                      |
BTDELETE
|     | Unlock | BTUNLOCK | t,v |
| --- | ------ | -------- | --- |
The user
needs the
right to unlock
documents.
|     | Preview | BTPREVIEW | t,v |
| --- | ------- | --------- | --- |
(default=invisible)
Please note:
A model #S$LDIR must be
created in the Configuration
project and activated on the
server.
|     | Print document list | BTPRINT | t,v |
| --- | ------------------- | ------- | --- |
(default=invisible)
Please note:
M/TEXT Classic 6.26 277

The user interface (developer view)
Symbols in the document list
| Symbol | Hint | Label name | Configuration parameters |
| ------ | ---- | ---------- | ------------------------ |
To print the document list, a model #S
$LDIR must be created in the project
configuration, which formats the print
output. The names of the documents
are delivered to this model in a variable
*01, the description in a variable *02.
The model is called for each line of the
document list when printing.
|     | Print to central printer | BTPRINTOMS | t,v |
| --- | ------------------------ | ---------- | --- |
(default=invisible)
e (can contain a destination name from
mtext.conf.xml (e.g. OMS), which is
then used for print formatting).
|     | Local printing with | BTPRINTLOCALOMS | t,v |
| --- | ------------------- | --------------- | --- |
transfer to central OMS
(default=invisible)
e (may contain multiple comma-
separated destination names from
mtext.conf.xml (e.g. Preview,OMS),
which is then used for print formatting).
Please note:
The first destination must generate an
mfd format.
The default for the first destination is
Preview, the default for the second
destination is OMS. If only the second
destination is to be adjusted, the first
destination must be specified as well.
|     | Update | BTREFRESH | t,v |
| --- | ------ | --------- | --- |
(document list and
preview)
|     | Resolve all models | BTRESOLVEALL | t,v |
| --- | ------------------ | ------------ | --- |
including internal models
|     | Document properties | BTDOCHEAD   | t,v |
| --- | ------------------- | ----------- | --- |
|     | Set filter          | BTMAP       | t,v |
|     | Cancel filter       | BTCANCELMAP | t,v |
|     | Configuration       | BTSETUP     | t,v |
|     | Close               | BTCLOSE     | t,v |
|     | Close               |             | t,v |
BTEXIT
|     | Display help topics | BTHLPCONT | t,v |
| --- | ------------------- | --------- | --- |
M/TEXT Classic 6.26 278

The user interface (developer view)
Symbols in the document list
| Symbol | Hint                   | Label name  | Configuration parameters |
| ------ | ---------------------- | ----------- | ------------------------ |
|        | Insert attachment from | BTINSATTDLG | t,v,i                    |
resource store
|     | Insert attachment from | BTINSATTFILE | t,v,i |
| --- | ---------------------- | ------------ | ----- |
file
16.4.2.7 Document list context menu
Labels and configuration parameters for the context menu in the document list
| Menu text on delivery |     | Label name | Configuration parameters |
| --------------------- | --- | ---------- | ------------------------ |
| New folder            |     | NEWFOLDER  | e                        |
| Delete folder         |     | DELFOLDER  | t,v                      |
16.4.3 The labels in the document
The following table lists only the labels that are different in edit mode. The menu items
Window and Help correspond to those in the Document list.
Labels and Configuration Parameters for the FILE Menu
| Menu text with Deliver |     | Label Name | Configuration parameters |
| ---------------------- | --- | ---------- | ------------------------ |
| &New                   |     |            | t                        |
FILENEW
| &Save    |     | SAVE     | t,v   |
| -------- | --- | -------- | ----- |
| &Folder  |     | LIST     | t,v,c |
| Versions |     | VERSIONS | t,v   |
Details about this functionality can
be found at BTVERSIONS.
| Compare with previous version... |     | DIFF | t,v |
| -------------------------------- | --- | ---- | --- |
Details about this functionality can
be found at BTDIFF.
| &Sign...                 |     | ELO      | t,v,c,e |
| ------------------------ | --- | -------- | ------- |
| &Sort lines              |     | EDSORT   | t,v     |
| Preview                  |     | PREVIEW  | t,v     |
| Print                    |     | PRINT    | t,v     |
| Print on central printer |     | PRINTOMS | t,v     |
e (can hold a destination name
from the mtext.conf.xml (e.g. OMS),
which can then be used for print
preparation).
| Local printing with transfer to |     | PRINTLOCALOMS | t,v,e |
| ------------------------------- | --- | ------------- | ----- |
OMS
e (can hold several destination
names from the mtext.conf.xml
separated by commas (e.g.
M/TEXT Classic 6.26 279

The user interface (developer view)
Labels and Configuration Parameters for the FILE Menu
| Menu text with Deliver | Label Name | Configuration parameters |
| ---------------------- | ---------- | ------------------------ |
e=preview,OMS), which can then be
used for print preparation.)
Please note:
The first destination has to
generate an mfd format.
Default for the first destination is
Preview, default for the second
destination is OMS. If only the
second destination is to be
adjusted, the first destination has
to be given too.
| E&xport...            | EXPO     | v   |
| --------------------- | -------- | --- |
| &Import...            | IMPO     | v   |
| In new document …     | IMPOFILE | v   |
| In current document … |          | v   |
IMPOCNT
| Change user password… | PASSCHANGE | v   |
| --------------------- | ---------- | --- |
| Configuration         | OPSETUP    | v   |
If the parent label IMPO is inactive, no import is possible.
16.4.3.1 Edit menu
Labels and Configuration Parameters for the EDIT Menu
| Menu text with Delivery | Label Name      | Configuration parameters |
| ----------------------- | --------------- | ------------------------ |
| &Undo                   | EDUNDO          | t,v                      |
| &Redo                   | EDREDO          | t,v                      |
| &Cut out                | EDCUT           | t,v                      |
| &Copy                   | EDCOPY          | t,v                      |
| &Paste                  | EDPASTE         | t,v                      |
| Paste formatted text    | EDPASTEFORMATED | t,v                      |
This option is
offered only if the
PasteOnlyMTextFormated
entry in the ini file is set
to true.
| Paste as text   | EDPASTETEXT      | t,v   |
| --------------- | ---------------- | ----- |
| Duplicate       | EDDUPLICATE      | t,v   |
| M&ark all       | EDALL            | t,v   |
| &Search/Replace | EDSEARCH         | t,v   |
| &Search again   | EDAGAIN          | t,v   |
| Search bookmark | EDSEARCHBOOKMARK | t,v   |
| &Resolve model  | EDRESOLVE        | t,v,e |
M/TEXT Classic 6.26 280

The user interface (developer view)
Labels and Configuration Parameters for the EDIT Menu
| Menu text with Delivery | Label Name |     | Configuration parameters |
| ----------------------- | ---------- | --- | ------------------------ |
(only visible with a model selected
in the document)
| Resolve model including internal | EDRESOLVEALL |     | t,v,e |
| -------------------------------- | ------------ | --- | ----- |
models
(only visible with a model selected
in the document)
| Sh&ow input mask           | EDEDEXPL  |     | t,v   |
| -------------------------- | --------- | --- | ----- |
| &Refresh                   | EDREFRESH |     | t,v   |
| Sp&ell check               | EDSPELL   |     | t,v   |
| Sh&ow current model dialog | EDEXPLCUR |     | t,v,e |
16.4.3.2 View menu
Labels and Configuration Parameters for the VIEW Menu
| Menu text with Delivery |     | Label Name | Configuration |
| ----------------------- | --- | ---------- | ------------- |
parameters
| &Paragraph mark |     | VWPARBR | t,v |
| --------------- | --- | ------- | --- |
| Bookmark list   |     | VWBL    | t,v |
Mo&del mark t,v
VWMODELSEP
| I&mages                |     | VWPICT      | t,v |
| ---------------------- | --- | ----------- | --- |
| Variable names         |     | VWVARIABLE  | t,v |
| Spell check            |     | OPAUTOSPELL | t,v |
| &Document structure 1) |     | VWOL        | t,v |
There is a corresponding setting for displaying the document structure in server.ini
(ShowDocumentStructure in section [Mtext|CS|Editor], see SerieMini_en.pdf).
16.4.3.3 Insert menu
Labels and Configuration Parameters for the INSERT Menu
| Menu text with Delivery |     | Label Name | Configuration |
| ----------------------- | --- | ---------- | ------------- |
parameters
| Mo&dule browser…          |     | INSVIABR         | t,v |
| ------------------------- | --- | ---------------- | --- |
| Mod&ule search dialog…    |     | INSVIADLG        | t,v |
| &Table                    |     | INSTAB           | t,v |
| &Variable                 |     | INSVAR           | t,v |
| &Image…                   |     | INSPIC           | t,v |
| Inline Image              |     | INSINLINEPIC     | t,v |
| Inline Image from file... |     | INSINLINEPICFILE | t,v |
Image file… t,v
INSPICFILE
| Attachment…           |     | INSATTDLG  | t,v |
| --------------------- | --- | ---------- | --- |
| Attachment from file… |     | INSATTFILE | t,v |
M/TEXT Classic 6.26 281

The user interface (developer view)
Labels and Configuration Parameters for the INSERT Menu
| Menu text with Delivery |     | Label Name |     | Configuration |
| ----------------------- | --- | ---------- | --- | ------------- |
parameters
| S&pecial character… |     | INSSYM    |     | t,v                         |
| ------------------- | --- | --------- | --- | --------------------------- |
| Named bookmark ...  |     | INSBMKDLG |     | t,v (per default invisible) |
| Hyperlink           |     |           |     | t,v                         |
INSLINK
| &Page break         |     | INSPAGEBR |     | t,v |
| ------------------- | --- | --------- | --- | --- |
| Co&lumn break       |     | INSCOLUMN |     | t,v |
| Co&nditional hyphen |     | INSHYPHEN |     | t,v |
16.4.3.4 Labels in the Favorites menu
The M/TEXT user interface offers the possibility to create, save and manage individual favorites.
This functionality is accessed through the Favorites menu item, which can be hidden using the
INSFAVO label if desired.
Labels and configuration parameters for the Favorites menu
| Menu text on delivery | Label name |     | Configuration parameters |     |
| --------------------- | ---------- | --- | ------------------------ | --- |
| Favorites             | FAVOALL    |     | v                        |     |
(All defined favorites are available
for selection).
| Manage favorites...           | ORGFAVO    |     | v,t |     |
| ----------------------------- | ---------- | --- | --- | --- |
| Save selection as favorite... | NEWFAVO    |     | v,t |     |
| Select...                     | INSFAVODLG |     | v,t |     |
|                               | INSFAVO    |     | v   |     |
(The FAVORITES menu item is
shown/hidden).
The sub-items of the menu do not have separate labels.
16.4.3.5 Labels in the Format menu
Labels and Configuration Parameters for the FORMAT Menu
| Menu text with Delivery | Label Name |     |     | Configuration |
| ----------------------- | ---------- | --- | --- | ------------- |
parameters
| Paragraph…                   | PARSETUP |     |     | t,v |
| ---------------------------- | -------- | --- | --- | --- |
| Numbering and bullet points… | BLTSETUP |     |     | t,v |
| Columns…                     | COLSETUP |     |     | t,v |
| Image settings               | IMGSETUP |     |     | t,v |
| Inline image...              |          |     |     | t,v |
INLINEIMGSETUP
| Edit hyperlink | HYPERLINKSETUP |     |     | t,v |
| -------------- | -------------- | --- | --- | --- |
| Attachment…    | ATTDLG         |     |     | t,v |
M/TEXT Classic 6.26 282

The user interface (developer view)
Labels and Configuration Parameters for the FORMAT Menu
| Menu text with Delivery | Label Name | Configuration |
| ----------------------- | ---------- | ------------- |
parameters
| Hyphenation    | HYPHENATION    | t,v |
| -------------- | -------------- | --- |
| Standard       | HYPHENATION_ON | t,v |
| No hyphenation |                | t,v |
HYPHENATION_OFF
| Czech                                 | HYPHENATION_CS_CZ    | t,v  |
| ------------------------------------- | -------------------- | ---- |
| Danish                                | HYPHENATION_DA_DK    | t,v  |
| German (Switzerland)                  | HYPHENATION_DE_CH    | t,v  |
| German                                | HYPHENATION_DE_DE    | t,v  |
| English                               | HYPHENATION_EN_GB    | t,v  |
| Spanish                               | HYPHENATION_ES_ES    | t,v  |
| French                                | HYPHENATION_FR_FR    | t,v, |
| Italian                               | HYPHENATION_IT_IT    | t,v, |
| Dutch                                 | HYPHENATION_NL_NL    | t,v, |
| Norwegian (Norway, Nynorsk)           | HYPHENATION_NO_NO_NY | t,v  |
| Norwegian (Norway)                    | HYPHENATION_NO_NO    | t,v  |
| Polish                                | HYPHENATION_PL_PL    | t,v  |
| Portuguese (Brasil)                   | HYPHENATION_PT_BR    | t,v  |
| Portuguese (Portugal)                 | HYPHENATION_PT_PT    | t,v  |
| Swedish                               | HYPHENATION_SV_SE    | t,v  |
| Turkish                               | HYPHENATION_TR_TR    | t,v  |
| Insert column                         | TABINSCOL            | t,v  |
| Insert row                            | TABINSROW            | t,v  |
| Delete column                         | TABDELCOL            | t,v  |
| Delete row                            | TABDELROW            | t,v  |
| Delete table                          | TABDEL               | t,v  |
| &Left justified                       | FORLEFTAL            | t,v  |
| &Justified                            | FORJUSTIFY           | t,v  |
| &Centred                              | FORCENTER            | t,v  |
| &Right justified                      | FORRIGHT             | t,v  |
| Paragraph with d&ash                  | FORHA                | t,v  |
| Paragraph with l&etter                | FORHAB               | t,v  |
| Paragraph &with digit                 | FORHAZ               | t,v  |
| Numbering with roman numerals         | FORROM               | t,v  |
| Paragraph w&ith multiple level number | FORHAP               | t,v  |
| Up one level                          | DECINDENT            | t,v  |
| Down one level                        | INCINDENT            | t,v  |
| Do not case correct this word         |                      | t,v  |
FORNCC
16.4.3.6 Labels in the Table menu
This menu item is available as soon as the cursor is positioned in a table.
M/TEXT Classic 6.26 283

The user interface (developer view)
Labels and Configuration Parameters for the TABLE Menu
| Menu text with Delivery |     | Label Name | Configuration |
| ----------------------- | --- | ---------- | ------------- |
parameters
| Row ...              |     | TABLEROW      | t,v |
| -------------------- | --- | ------------- | --- |
| Insert               |     | POPTABINSROW  | t,v |
| Insert after current |     | POPTABINSROWA | t,v |
| Delete               |     |               | t,v |
POPTABDELROW
| Column ...           |     | TABLECOL      | t,v |
| -------------------- | --- | ------------- | --- |
| Insert               |     | POPTABINSCOL  | t,v |
| Insert after current |     | POPTABINSCOLA | t,v |
| Delete column        |     | POPTABDELCOL  | t,v |
| Table settings…      |     | TABFMT        | t,v |
| Merge cells          |     | TABMERGECELLS | t,v |
| Split cell           |     | TABSPLITCELLS | t,v |
| Delete table         |     | TABDEL        | t,v |
16.4.3.7 Labels in the Font menu
Labels and Configuration Parameters for the FONT Menu
| Menu text with Delivery |     | Label Name | Configuration |
| ----------------------- | --- | ---------- | ------------- |
parameters
| &Bold |     |     | t,v |
| ----- | --- | --- | --- |
FONBOLD
| &Italics   |     | FONITAL     | t,v |
| ---------- | --- | ----------- | --- |
| &Underline |     | FONUNDER    | t,v |
| Strike     |     | FONSTRIKE   | t,v |
| &Reversed  |     | FONREVERSED | t,v |
| Bookmark   |     | BOOKMARK    | t,v |
| Character… |     | FONDIALOG   | t,v |
16.4.3.8 Shortcut label
Label and configuration parameters for shortcuts
| Shortcut | Function | Label name | Configuration |
| -------- | -------- | ---------- | ------------- |
parameters
<Ctrl + W> Changes are saved and window is closed SAVEANDCLOSE V
M/TEXT Classic 6.26 284

The user interface (developer view)
16.4.3.9 Toolbar (Document)
Icons in document
| Icon | Hint              | Label name | Configuration parameters |
| ---- | ----------------- | ---------- | ------------------------ |
|      | New               | BTNEW      | t,v,e,c                  |
|      | Open              | BTOPEN     | t,v                      |
|      | Save              | BTSAVE     | t,v                      |
|      | Delete            | BTDELETE   | t,v                      |
|      | Side view         | BTPREVIEW  | t,v                      |
|      | Print             | BTPRINT    | t,v                      |
|      | Print document on | BTPRINTOMS | t,v                      |
the central printer
e (may contain a destination
name from mtext.conf.xml
(e.g. OMS), which is then used
for print formatting).
|     | Local printing with | BTPRINTLOCALOMS | t,v |
| --- | ------------------- | --------------- | --- |
transfer to central
e (may contain multiple
OMS
comma-separated destination
names from mtext.conf.xml
(e.g. Preview,OMS), which
is then used for print
formatting).
Please note:
The first destination must
generate an mfd format.
The default for the first
destination is Preview,
the default for the second
destination is OMS. If only
the second destination is
to be customized, the first
destination must be specified
as well.
|     | Export document as | BTPDFEXPORT | t,v |
| --- | ------------------ | ----------- | --- |
PDF
|     | Insert model | BTINSMOD  | t,v |
| --- | ------------ | --------- | --- |
|     | Update       | BTREFRESH | t,v |
(document list and
preview)
|     | Display all models | BTEXPL | t,v |
| --- | ------------------ | ------ | --- |
M/TEXT Classic 6.26 285

The user interface (developer view)
Icons in document
| Icon | Hint        | Label name | Configuration parameters |
| ---- | ----------- | ---------- | ------------------------ |
|      | Properties  | BTDOCHEAD  | t,v                      |
|      | versions... | BTVERSIONS | t,v                      |
Displays a dialog for
the history of versioned
documents.
|     | Compare with | BTDIFF | t,v |
| --- | ------------ | ------ | --- |
previous version...
For versioned documents,
this option compares the
document with its last
version. If you make changes
to the document in the editor,
the version to which you
compare the document
does not change. If there
is no previous version of a
document, the first version
of the document is compared
with the current editing state
of the document in the editor.
For unversioned documents,
the current version in the
editor is always compared to
the last saved version.
|     | Cut   | BTCUT   | t,v |
| --- | ----- | ------- | --- |
|     | Copy  | BTCOPY  | t,v |
|     | Paste | BTPASTE | t,v |
|     | Undo  |         | t,v |
BTUNDO
|     | Restore          | BTREDO           | t,v |
| --- | ---------------- | ---------------- | --- |
|     | Search           | BTSEARCH         | t,v |
|     | Search bookmarks | BTSEARCHBOOKMARK |     |
|     | Spell check      | BTSPELL          | t,v |
|     | Insert table     |                  | t,v |
BTINSTAB
|     | Insert page break | BTINSPAGE | t,v |
| --- | ----------------- | --------- | --- |
|     | Insert variable   | BTINSVAR  | t,v |
|     | Insert hyperlink  | BTINSLINK | t,v |
|     | Insert image      |           | t,v |
BTINSIMAGE
M/TEXT Classic 6.26 286

The user interface (developer view)
Icons in document
| Icon | Hint          | Label name | Configuration parameters |
| ---- | ------------- | ---------- | ------------------------ |
|      | Paragraph     | BTPARSETUP | t,v                      |
|      | Numbering and | BTBLTSETUP | t,v                      |
bullets
|     | Zoom             | BTZOOM      | t,v |
| --- | ---------------- | ----------- | --- |
|     | Paragraph mark   | BTVIEWMARKS | t,v |
|     | Show/hide images | BTPICT      | t,v |
|     | Show/hide        | BTOL        | t,v |
document structure
|     | Configuration | BTSETUP   | t,v |
| --- | ------------- | --------- | --- |
|     | Close         | BTCLOSE   | t,v |
|     | Close         | BTEXIT    | t,v |
|     | Help topics   | BTHLPCONT | t,v |
|     | Style         |           | t,v |
BTCBSTYLE
|     | Font            | BTCBFONT          | t,v |
| --- | --------------- | ----------------- | --- |
|     | Font size       | BTCBFONTSIZE      | t,v |
|     | Character       | BTFONDIALOG       | t,v |
|     | Bold            | BTFONBOLD         | t,v |
|     | Italic          | BTFONITAL         | t,v |
|     | Underlined      | BTFONUNDER        | t,v |
|     | Strikethrough   | BTFONSTRIKE       | t,v |
|     | Inverse         | BTFONREVERSED     | t,v |
|     | Superscript     | BTFONTSUPERSCRIPT | t,v |
|     | Subscript       | BTFONTSUBSCRIPT   | t,v |
|     | Bookmark        | BTBOOKMARK        | t,v |
|     | Left-justified  | BTFORLEFTAL       | t,v |
|     | Justified       | BTFORJUSTIFY      | t,v |
|     | Centered        | BTFORCENTER       | t,v |
|     | Right-justified | BTFORRIGHT        | t,v |
M/TEXT Classic 6.26 287

The user interface (developer view)
Icons in document
| Icon | Hint             | Label name | Configuration parameters |
| ---- | ---------------- | ---------- | ------------------------ |
|      | Bullets          | BTFORHA    | t,v                      |
|      | Enumeration with | BTFORHAB   | t,v                      |
letters
|     | Numbering      | BTFORHAZ | t,v |
| --- | -------------- | -------- | --- |
|     | Numbering with | BTFORROM | t,v |
Roman numerals
|     | Outline |     | t,v |
| --- | ------- | --- | --- |
BTFORHAP
|     | Bookmark list     | BTBL              | t,v |
| --- | ----------------- | ----------------- | --- |
|     | One level higher  | BTDECINDENT       | t,v |
|     | One level lower   | BTINCINDENT       | t,v |
|     | Frame             | BTTABDIALOG       | t,v |
|     | Insert line       | BTTABINSROW       | t,v |
|     | Insert column     | BTTABINSCOL       | t,v |
|     | Delete table      | BTTABDEL          | t,v |
|     | Delete row        | BTTABDELROW       | t,v |
|     | Delete column     | BTTABDELCOL       | t,v |
|     | Application       | BTANW1 ... TBANW9 | t,v |
|     | Insert attachment | BTINSATT          | t,v |
|     | Insert image      | BTINSIMG          | t,v |
16.4.3.10 Context menu in the document window
Labels and configuration parameters for the context menu of the document window
| Menu text on delivery  |     | Label name   | Configuration parameters |
| ---------------------- | --- | ------------ | ------------------------ |
| Spell checker          |     | EDSPELL      | t,v                      |
| character...           |     | POPFONDIALOG | t,v                      |
| paragraph...           |     | POPPARSETUP  | t,v                      |
| Numbering and counting |     | POPBLTSETUP  | t,v                      |
characters...
| Cutting   |     | POPCUT       | t,v |
| --------- | --- | ------------ | --- |
| Duplicate |     | POPDUPLICATE | t,v |
M/TEXT Classic 6.26 288

The user interface (developer view)
Labels and configuration parameters for the context menu of the document window
| Menu text on delivery   | Label name       | Configuration parameters |
| ----------------------- | ---------------- | ------------------------ |
| Copy                    | POPCOPY          | t,v                      |
| Paste                   | POPPASTE         | t,v                      |
| Paste as formatted text | POPPASTEFORMATED | t,v                      |
This option is
only offered if the
PasteOnlyMTextFormated
entry in the ini file is set
to true.
| Paste as text                | POPPASTETEXT    | t,v   |
| ---------------------------- | --------------- | ----- |
| Delete model                 | POPDELMOD       | t,v   |
| Save selection as favorite   | NEWFAVO         | t,v,e |
| Resolve all models including | EDRESOLVEALLALL | t,v   |
internal models
| Favorites ...  | POPFAVO      | t,v |
| -------------- | ------------ | --- |
| Edit hyperlink | POPHYPERLINK | t,v |
16.4.3.11 Attachment context menu
Labels and configuration parameters for the context menu of attachments
| Menu text on delivery | Label name | Configuration parameters |
| --------------------- | ---------- | ------------------------ |
| Copy                  | POPCOPY    | t,v                      |
| Cut                   | POPCUT     | t,v                      |
| attachment...         | POPATTDLG  | t,v                      |
16.4.3.12 Context menu for graphics
Labels and configuration parameters for context menu for graphics
| Menu text on delivery | Label name | Configuration parameters |
| --------------------- | ---------- | ------------------------ |
| Image settings        | IMGSETUP   | t,v                      |
16.4.3.13 Context menu for models
Labels and Configuration Parameters for the Context Menu for Models
| Menu text with Delivery         | Label Name | Configuration parameters |
| ------------------------------- | ---------- | ------------------------ |
| &Resolve models (only if models | GETSELMOD  | t,v,e                    |
have been selected)
| R&esolve including internal | GETSELMODALL | t,v,e |
| --------------------------- | ------------ | ----- |
models (only if models have been
selected)
M/TEXT Classic 6.26 289

The user interface (developer view)
16.4.3.14 context menu for paragraphs
Labels and Configuration Parameters for the Context Menu for Paragraphs
| Menu text with Delivery | Label Name | Configuration parameters |     |
| ----------------------- | ---------- | ------------------------ | --- |
| &Cut out                | POPCUT     | t,v                      |     |
| &Copy                   | POPCOPY    | t,v                      |     |
| &Paste                  |            | t,v                      |     |
POPPASTE
16.4.3.15 Context menu for tables
Labels and configuration parameters for context menu for tables
| Menu text for delivery | Label name       |     | Configuration parameter |
| ---------------------- | ---------------- | --- | ----------------------- |
| Line ...               | POPTABROW        |     | t,v                     |
| column ...             | POPTABCOL        |     | t,v                     |
| Insert row             | POPTABINSROW     |     | t,v                     |
| Insert line after      | POPTABINSROWA    |     | t,v                     |
| Insert column          | POPTABINSCOL     |     | t,v                     |
| Insert column after    | POPTABINSCOLA    |     | t,v                     |
| Delete row             | POPTABDELROW     |     | t,v                     |
| Delete column          | POPTABDELCOL     |     | t,v                     |
| Table format ...       | POPTABDLG        |     | t,v                     |
| Delete table           | POPTABDEL        |     | t,v                     |
| merge cells            | POPTABMERGECELLS |     | t,v                     |
| split cell             | POPTABSPLITCELLS |     | t,v                     |
16.4.3.16 context menu within the document structure
Labels and configuration parameters for context menu within document structure
| Menu text on delivery     | Label name  |     | Configuration parameters |
| ------------------------- | ----------- | --- | ------------------------ |
| Cut                       | OLCUT       |     | v,t                      |
| Copy                      | OLCOPY      |     | v,t                      |
| Duplicate                 | OLDUPLICATE |     | v,t                      |
| attachment...             | OLATTDLG    |     | v,t                      |
| Display model dialog      | OLEXPLAIN   |     | v,t,e                    |
| Display detailed document | OLFULL      |     | v,t,e                    |
structure
| Delete                           | OLDELETE     |     | v,t   |
| -------------------------------- | ------------ | --- | ----- |
| Dissolve model                   | OLRESOLVE    |     | v,t,e |
| Resolve model including internal | OLRESOLVEALL |     | v,t,e |
models
| Display tooltip | OLTOGGLETOOLTIP |     | v,t |
| --------------- | --------------- | --- | --- |
M/TEXT Classic 6.26 290

The user interface (developer view)
16.4.4 The labels in the page view
Separate labels are available for the page view in the menu, toolbar and context menu.
16.4.4.1 File menu (page view)
The labels are largely the same as those in the File menu in the Document list and in
Edit mode. The following table lists only the labels that differ for the preview.
Labels and configuration parameters for the File menu
| Menu text on delivery | Label name |     | Configuration parameters |
| --------------------- | ---------- | --- | ------------------------ |
| Export                | EXPO       |     | t,v                      |
(here: pdf file)
| Configuration | OPSETUP |     | t,v |
| ------------- | ------- | --- | --- |
(here: printer configuration)
16.4.4.2 Edit menu (page view)
Labels and Configuration Parameters for the EDIT Menu
| Menu text with Delivery | Label Name  | Configuration parameters |     |
| ----------------------- | ----------- | ------------------------ | --- |
| &Search…                | PRVSEARCH   | t,v                      |     |
| &Search again           | PRVFINDNEXT | t,v                      |     |
16.4.4.3 View menu (page view)
Labels and Configuration Parameters for the VIEW Menu
| Menu text with Delivery | Label Name   |     | Configuration parameters |
| ----------------------- | ------------ | --- | ------------------------ |
| First page              | PRVVIEWFIRST |     | t,v                      |
| &Previous page          | PRVVIEWPREV  |     | t,v                      |
| &Next page              | PRVVIEWNEXT  |     | t,v                      |
| Last page               | PRVVIEWLAST  |     | t,v                      |
| Z&oo&m in preview       | PRVVIEWZIN   |     | t,v                      |
| Zo&oom out preview      | PRVVIEWZOUT  |     | t,v                      |
| 100%                    | PRVVIEWORIS  |     | t,v                      |
| Full height             | PRVVIEWPAGE  |     | t,v                      |
| Full width              | PRVVIEWPAGEW |     | t,v                      |
| &Two pages              |              |     | t,v                      |
PRVVIEW2PAGE
| Show ruler        | PRVVIEWRULER |     | t,v |
| ----------------- | ------------ | --- | --- |
| Preview in inches | PRVVIEWUNIT  |     | t,v |
M/TEXT Classic 6.26 291

The user interface (developer view)
16.4.4.4 Toolbar (side view)
Toolbar buttons
| Icon | Hint                     | Label name | Configuration parameters |
| ---- | ------------------------ | ---------- | ------------------------ |
|      | Print document           | BTPRINT    | t,v                      |
|      | Print document centrally | BTPRINTOMS | t,v                      |
e (may contain a destination name
from mtext.conf.xml (e.g. OMS), which
is then used for print formatting).
|     | Print document and pass | BTPRINTLOCALOMS | t,v |
| --- | ----------------------- | --------------- | --- |
it to central OMS
e (may contain multiple comma-
separated destination names from
mtext.conf.xml (e.g. Preview,OMS),
which is then used for print formatting).
Please note:
The first destination must generate an
mfd format.
The default for the first destination is
Preview, the default for the second
destination is OMS. If only the second
destination is to be customized, the
first destination must be specified as
well.
|     | Go to         | BTPRVVIEWGOTO   | t,v |
| --- | ------------- | --------------- | --- |
|     | First page    | BTPRVVIEWFIRST  | t,v |
|     | Previous page | BTPRVIEWPREV    | t,v |
|     | Next page     | BTPRVIEWNEXT    | t,v |
|     | Last page     | BTPRVIEWLAST    | t,v |
|     | Search        | BTPRVVIEWSEARCH | t,v |
|     | zoom view     | BTPRVIEWZIN     | t,v |
|     | zoom out view | BTPRVIEWZOUT    | t,v |
|     | 100 %         | BTPRVVIEWORIS   | t,v |
|     | Whole width   | BTPRVVIEWPAGEW  | t,v |
|     | Whole height  | BTPRVIEWPAGE    | t,v |
|     | Two sides     | BTPRVVIEW2PAGE  | t,v |
M/TEXT Classic 6.26 292

The user interface (developer view)
Toolbar buttons
| Icon | Hint                |     | Label name     |     | Configuration parameters |
| ---- | ------------------- | --- | -------------- | --- | ------------------------ |
|      | Display ruler       |     | BTPRVVIEWRULER |     | t,v                      |
|      | Close               |     | BTCLOSE        |     | t,v                      |
|      | Exit                |     | BTEXIT         |     | t,v                      |
|      | Display help topics |     | BTHLPCONT      |     | t,v                      |
16.4.4.5 Context menu (page view)
Labels and Configuration Parameters in the Context Menu
| Menu text with Delivery |     | Label Name   |     | Configuration parameters |     |
| ----------------------- | --- | ------------ | --- | ------------------------ | --- |
| &First page             |     | PRVFIRSTPAGE |     | t,v                      |     |
| &Previous page          |     | PRVPREVPAGE  |     | t,v                      |     |
| &Next page              |     | PRVVIEWNEXT  |     | t,v                      |     |
| &Last page              |     |              |     | t,v                      |     |
PRVVIEWLAST
| Show ruler        |     | PRVVIEWRULER |     | t,v |     |
| ----------------- | --- | ------------ | --- | --- | --- |
| Preview in inches |     | PRVUSEUNIT   |     | t,v |     |
16.4.5 Configuration of the toolbars
The behavior of the toolbars can be configured using labels.
16.4.5.1 General configuration of the toolbars
Within the M/TEXT editor it can be agreed whether the individual palettes of the toolbar are
movable or not. By default, they cannot be removed from the toolbar. The setting is made via the
label FLOATTOOLB. If you set the label to 'visible', the palettes of the toolbar are movable.
Toolbar configuration
| Label name |     |     | Configuration parameter |     | Explanation            |
| ---------- | --- | --- | ----------------------- | --- | ---------------------- |
| FLOATTOOLB |     |     | v                       |     | If the label is set to |
'visible' (default), individual palettes
of the toolbar can be moved.
With 'invisible' the toolbar is
'immovable'.
M/TEXT Classic 6.26 293

The user interface (developer view)
16.4.6 Labels within dialogs
Label name Consequences in dialog Configuration
parameter
ATTDEFAULTFORMAT This label is used to display a preselection of file v, c, t
formats in the Attachment from file insertion dialog of
the M/TEXT Editor.
ATTFORMATS Use this label to configure the list of formats in the v, c, t
Insert Attach ment dialog of the M/TEXT Editor.
BLTCOLOR <rgb> Use this label to specify the color in which the v
corresponding graphics are displayed on the
Numbering and Bullet Settings tab.
BLTFONT <font> This label is used on the Numbering and Bul let v
Settings tab to specify the font in which the bullets
are displayed.
BSTROOT Root folder of the model search tree. v,c=foldername
BSTSELECTION When inserting a model via the model search tree, a v,c=folder name
subfolder agreed via c= is displayed as start folder.
This option is overwritten with
BSTPOPMNISTARTFLDR.
BSTPOPMNISTARTFLDR Start folder option in the context menu of the model v
search tree, for selecting a start folder at program
startup.
No BSTSELECTION is set.
EXFMT_<format> Use this label to define which file format is offered in v
the Export dialog.
Available for selection are:
• ANY - All files
• mtx -M/TEXT Raw text format in M/TEXT Native
Encoding (under Windows DOS Encoding)
• mtxdom - JEdi document/object model
• mtxt - M/TEXT raw text format in System Encoding
(under Windows Windows Encoding)
• mtxu - M/TEXT raw text format in UTF-16
• MTXU8 - M/TEXT raw text format in UTF-8
• MTXZ - files with embedded objects
• txt - One of the mentioned M/TEXT raw text
formats, where the encoding is determined based
on the file extension.
• pdf - Portable Document Format
• RTF - Rich Text Format
IMFMT_<format> Use this label to define which file format is offered in v
the Import dialog.
Under the label EXFMT you can see the
available formats.
M/TEXT Classic 6.26 294

The user interface (developer view)
Label name Consequences in dialog Configuration
parameter
Additionally you can import the following formats:
• DOCX - Microsoft Word Open XML file
MODDLGOPT This label is used to show or hide the checkboxes v
Model from referenced projects and procedures in the
Insert model dialog(Insert - Model search dialog...) in
the Model selection area.
MODDLGTREE Use this label to show/hide the Model dialog button v
in the Select model dialog(Insert - Model search
dialog...).
VARALLVAR By default, the entire variable list is displayed. Using v
this checkbox, you can limit it to the variables that
are specified in the model via .DSC GUI VARIABLE.
VARVARIABLES In the Insert Variable dialog, variables and data v
models are offered for selection by default. You can
use this label to make the Variables tab invisible.
VARDATA In the Insert Variable dialog, variables and data v
models are offered for selection by default. This
label can be used to hide the Data models tab.
16.4.7 The assignment of function keys
In the M/TEXT user interface, functions can be assigned directly to function keys via the set PF
command in the procedures or the Autoexec.
It is also possible to assign several functions to each function key. For this purpose, the functions
are specified separated by a comma and processed from left to right during execution.
For the different workspaces, the actions are to be specified as follows:
• Action.<action name> for all actions in document list, editor and page preview. (If an
action is not available in a dialog, this statement is skipped.)
• DocumentListAction.<action name> for actions in the document list.
• EditorAction.< action name> for actions in the editor
• PreviewAction.< action name> for actions in the page preview
Syntax example:
set PF4 EditorAction.Preview,PreviewAction.Print,Action.Close
There are some default assignments for all dialogs:
PF1 Action.HelpWindow
PF3 Action.SearchAgain
PF5 Action.Refresh
Of course, these defaults can be overwritten if desired.
M/TEXT Classic 6.26 295

The user interface (developer view)
16.4.8 Overview of all user interface functions
The following list shows which actions are available in which areas.
Actions marked with a "*)" cannot be triggered via the function keys.
| Action                    | Document list | Editor | Preview |
| ------------------------- | ------------- | ------ | ------- |
| About                     | X             |        | X       |
| AboutBox                  |               | X      |         |
| ActiveHelp *)             | X             | X      | X       |
| AttachmentServiceDialog   |               | X      |         |
| Bold                      |               | X      |         |
| Bookmark                  |               | X      |         |
| BulletSettingsDialog      |               | X      |         |
| CancelFilter              | X             |        |         |
| Center                    |               | X      |         |
| ChangeUserPassword        | X             | X      |         |
| CheckSaveChanges          |               | X      |         |
| Close                     | X             | X      | X       |
| CloseMle                  |               | X      |         |
| ColumnSetupDialog         |               | X      |         |
| ConfigurationDialog       | X             | X      | X       |
| ContinuePreviousNumbering |               | X      |         |
| Copy                      | X             | X      |         |
| CopyInDocumentStructure   |               | X      |         |
| CreateModel *)            |               | X      |         |
(Workbench only)
| CuaInfoDialog                | X   | X   | X   |
| ---------------------------- | --- | --- | --- |
| Cut                          |     | X   |     |
| CutInDocumentStructure       |     | X   |     |
| DebugDocumentContent         |     | X   |     |
| DecreaseIndent               |     | X   |     |
| Delete                       | X   | X   |     |
| DeleteCurrentModel           |     | X   |     |
| DeleteDocument               | X   |     |     |
| DeleteInDocumentStructure    |     | X   |     |
| DeleteModel *)               |     | X   |     |
| DeleteTable *)               |     | X   |     |
| DeleteWordLeft               |     | X   |     |
| DeleteWordRight              |     | X   |     |
| DocumentPropertiesDialog     | X   | X   |     |
| DuplicateCurrent             |     | X   |     |
| DuplicateInDocumentStructure |     | X   |     |
| EditField                    |     | X   |     |
| ExecuteCommand *)            | X   | X   | X   |
M/TEXT Classic 6.26 296

The user interface (developer view)
| Action                        | Document list | Editor | Preview |
| ----------------------------- | ------------- | ------ | ------- |
| ExecuteDoneModel *)           |               | X      |         |
| ExecuteFavorite *)            |               | X      |         |
| ExecuteProcedure *)           | X             | X      | X       |
| ExecuteProcedureDlg *)        | X             | X      | X       |
| ExecuteProgram *)             | X             | X      |         |
| Exit                          | X             | X      | X       |
| Explain                       |               | X      |         |
| ExplainCurrent                |               | X      |         |
| ExplainDocumentStructure      |               | X      |         |
| Export                        | X             | X      | X       |
| FavouriteFromSelectionDialog  |               | X      |         |
| Filter                        | X             |        |         |
| FirstPage                     |               |        | X       |
| FocusMenu                     | X             | X      | X       |
| FontDialog                    |               | X      |         |
| FontName *)                   |               | X      |         |
| FontSize *)                   |               | X      |         |
| GoToPage *)                   |               |        | X       |
| HelpWindow                    | X             | X      | X       |
| Hidden                        |               | X      |         |
| HyphenationLanguage *)        |               | X      |         |
| Import                        | X             | X      |         |
| ImportContent                 |               | X      |         |
| IncreaseIndent                |               | X      |         |
| InsertAttachmentDialog        |               | X      |         |
| InsertAttachmentFile          |               | X      |         |
| InsertAttachmentServiceDialog |               | X      |         |
| InsertColumnBreak             |               | X      |         |
| InsertFavoriteDialog          |               | X      |         |
| InsertField                   |               | X      |         |
| InsertHyphenationMark         |               | X      |         |
| InsertImageDialog             |               | X      |         |
| InsertImageFile               |               | X      |         |
| InsertModelDialog             |               | X      |         |
| InsertModels *)               |               | X      |         |
| InsertNoHyphenationMark       |               | X      |         |
| InsertPageBreak               |               | X      |         |
| InsertProtectedBlank          |               | X      |         |
| InsertSignature *)            |               | X      |         |
| InsertSignatureDialog         |               | X      |         |
| InsertTable *)                |               | X      |         |
| InsertTableDialog             |               | X      |         |
| Italic                        |               | X      |         |
| Justify                       |               | X      |         |
M/TEXT Classic 6.26 297

The user interface (developer view)
| Action               | Document list | Editor | Preview |
| -------------------- | ------------- | ------ | ------- |
| LastPage             |               |        | X       |
| Left                 |               | X      |         |
| LoadMacro *)         |               | X      |         |
| LocateImageSource *) |               | X      |         |
(Workbench only)
| LocatePosition *)   |     | X   |     |
| ------------------- | --- | --- | --- |
| LocateTextSource *) |     | X   |     |
(Workbench only)
| New                  | X   | X   |     |
| -------------------- | --- | --- | --- |
| NewFolder            | X   |     |     |
| NextDocument         |     | X   | X   |
| NextPage             |     |     | X   |
| Open *)              | X   | X   |     |
| OpenDialog           |     | X   |     |
| OpenInPlaceEditor *) |     | X   |     |
(Workbench only)
| OpenPopupMenu                 | X   | X   | X   |
| ----------------------------- | --- | --- | --- |
| OpenSelected                  | X   |     |     |
| OpenSelectedReadOnly          | X   |     |     |
| OrganizeFavouritesDialog      |     | X   |     |
| ParagraphSettingsDialog       |     | X   |     |
| Paste                         |     | X   |     |
| PasteAsText                   |     | X   |     |
| PdfExport                     |     | X   |     |
| Preview                       | X   | X   |     |
| PreviewDocument               | X   |     |     |
| PreviousDocument              |     | X   | X   |
| PrevPage                      |     |     | X   |
| Print                         | X   | X   | X   |
| PrintDialog                   | X   | X   | X   |
| PrintDocument                 | X   |     |     |
| PrintRemote *)                | X   | X   | X   |
| PrintRemotePrinter *)         |     | X   |     |
| RecordMacro                   |     | X   |     |
| Redo                          |     | X   |     |
| Refresh                       | X   | X   |     |
| RemoveFolder                  | X   |     |     |
| Rename                        | X   |     |     |
| Reopen *)                     |     | X   |     |
| ReplayMacro                   |     | X   |     |
| ResolveAllCurrent             |     | X   |     |
| ResolveAllInDocumentStructure |     | X   |     |
| ResolveCurrent                |     | X   |     |
M/TEXT Classic 6.26 298

The user interface (developer view)
| Action                     | Document list | Editor | Preview |
| -------------------------- | ------------- | ------ | ------- |
| ResolveInDocumentStructure |               | X      |         |
| Reversed                   |               | X      |         |
| Right                      |               | X      |         |
| Save                       |               | X      |         |
| SaveAndClose               |               | X      |         |
| SaveAs *)                  | X             | X      |         |
| SaveMacro *)               |               | X      |         |
| SaveOptions                |               | X      | X       |
| ScrollBottom               |               |        | X       |
| ScrollDown                 |               |        | X       |
| ScrollLeft                 |               |        | X       |
| ScrollRight                |               |        | X       |
| ScrollTop                  |               |        | X       |
| ScrollUp                   |               |        | X       |
| Search                     | X             |        |         |
| SearchAgain                | X             | X      | X       |
| SearchBookmark             |               | X      |         |
| SearchDialog               |               | X      | X       |
| SearchModel *)             |               | X      |         |
| SearchString *)            |               | X      | X       |
| SelectAll                  |               | X      |         |
| SetRulerUnit               |               |        | X       |
| SetupImageDialog *)        |               | X      |         |
| ShowDocumentList           | X             | X      | X       |
| ShowRulers                 |               |        | X       |
| SpellSuggestion            |               | X      |         |
| SpellcheckDialog           |               | X      |         |
| StopRecordMacro            |               | X      |         |
| Strikeout                  |               | X      |         |
| Style *)                   |               | X      |         |
| SymbolDialog               |               | X      |         |
| TableCellBordersDialog     |               | X      |         |
| TableDeleteColumn          |               | X      |         |
| TableDeleteRow             |               | X      |         |
| TableInsertColumn *)       |               | X      |         |
| TableInsertRow *)          |               | X      |         |
| TableMergeCells            |               | X      |         |
| TableSplitCells            |               | X      |         |
| Test *)                    |               | X      |         |
(in debug
versions)
| ToggleBullet *)         |     | X   |     |
| ----------------------- | --- | --- | --- |
| ToggleDocumentStructure |     | X   |     |
| ToggleDoublePage        |     |     | X   |
M/TEXT Classic 6.26 299

The user interface (developer view)
| Action                             | Document list | Editor | Preview |
| ---------------------------------- | ------------- | ------ | ------- |
| ToggleFormFocus                    |               | X      |         |
| ToggleFullDocumentStructure        |               | X      |         |
| ToggleNoCaseCorrectionMark *)      |               | X      |         |
| ToggleOnlineSpell                  |               | X      |         |
| ToggleRestartNumbering             |               | X      |         |
| ToggleRulers                       |               |        | X       |
| ToggleRulerUnit                    |               |        | X       |
| ToggleShowDocumentStructureTooltip |               | X      |         |
| ToggleVisibility *)                |               | X      |         |
| Underlined                         |               | X      |         |
| Undo                               |               | X      |         |
| Unlock                             | X             |        |         |
| Zoom *)                            |               | X      |         |
| ZoomIn                             |               | X      | X       |
| ZoomOut                            |               | X      | X       |
| ZoomPageHeight                     |               |        | X       |
| ZoomPageWidth                      |               |        | X       |
| ZoomSet *)                         |               |        | X       |
| Zoom100                            |               |        | X       |
16.5 Color settings
The color settings of the M/TEXT user interface refer to the following aspects:
• Protected text (e.g. module texts)
• Variables (fields and variables in the text)
• Module highlighting (model contents)
• Background (color of the document sheet)
• Focused elements in the model dialog
They are selected via the Configuration dialog of the M/TEXT user interface.
The agreement of the default for these color settings is done via the configuration file
serie_m.ini in the section [MText|CS|Editor]).
The settings are also stored user-specifically in the mtext.cs.editor.properties property file in
the user profile.
Four variants are available for specifying the color:
• Default color name: Here you can enter the name of the color. The corresponding RGB ident
values can be found in the table at Section 16.5.1, “Default color names”.
ColorHighlightText=green
M/TEXT Classic 6.26 300

The user interface (developer view)
• System names where the M/TEXT user interface dynamically reacts to the settings for the
Windows desktop. An overview of the colors can be found in the section Section 16.5.2,
“System names”.
ColorVariables=menutext
• Predefined colors or system colors according to the RGB pattern.
Syntax:
Color(R,G,B,ident)
ident: System color ids have negative values between -26 and -1, default color ids are between
1 and 14. If the ident is within these ranges, the RGB values are ignored and the default value
for the color setting is used.
• A user-defined specification based on the RGB pattern.
Syntax:
Color(R,G,B)
16.5.1 Default color names
The color definition of highlighted models, protected text and variables can be done by
specifying the default color names. The corresponding RGB ident value can be found in the
following table:
Standard colors Value
red color(255,0,0,1)
green color(0,255,0,2)
blue color(0,0,255,3)
white color(255,255,255,4)
black color(0,0,0,5)
lightgrey color(192,192,192,6)
gray color(128,128,128,7)
lightyellow color(255,255,192,8)
yellow color(255,255,0,9)
darkgrey color(64,64,10)
pink Color(255,175,175,11)
orange color(255,200,0,12)
magenta Color(255,0,255,13)
cyan Color(0,255,255,14)
16.5.2 System names
The color definition can be done by specifying the system names. With these, colors are assigned
to certain surface objects via the RGB scheme using the system control.
M/TEXT Classic 6.26 301

The user interface (developer view)
To select the settings for the block background, protected texts and variables, specify an object
name whose color settings are then used for the display in the M/TEXT user interface.
At the same time, the entire M/TEXT user interface reacts dynamically to the system color
settings. The assignments of interface objects and RGB ident values can be seen in the following
table:
System colors in the M/TEXT user interface
| System color name | Default value | Explanation |
| ----------------- | ------------- | ----------- |
textinactive Color(172,168,153,-26) Text in inactive edit fields etc.
textbackground Color(255,255,255,-25) Text background in edit fields etc.
| text      | Color(0,0,0,-24)       | Text in edit fields etc. |
| --------- | ---------------------- | ------------------------ |
| scrollbar | Color(212,208,200,-23) | scrollbar                |
| desktop   | Color(0,78,152,-22)    | Desktop                  |
| menutext  | Color(0,0,0,-21)       | Menu text                |
| menu      | Color(255,255,255,-20) | Menu background          |
inactivecaptionborder Color(212,208,200,-19) Inactive caption border color
inactivecaptiontext Color(216,228,248,-18) Inactive caption text color
inactivecaption Color(122,150,223,-17) Inactive caption color
activecaptionborder Color(212,208,200,-16) Active caption border color
activecaptiontext Color(255,255,255,-15) Active caption text color
| windowborder      | Color(0,0,0,-14)       | Window border color  |
| ----------------- | ---------------------- | -------------------- |
| tooltiptext       | Color(0,0,0,-13)       | Tooltip text         |
| tooltipbackground | Color(255,255,225,-12) | tooltip background   |
| activecaption     | Color(0,84,227,-11)    | Active caption color |
controldarkshadow Color(113,111,100,-10) Control (button) dark shadow color
controlshadow Color(172,168,153,-9) Control (button) shadow color
controllighthighlight Color(255,255,255,-8) control (button) light background
highlight color
| controltext | Color(0,0,0,-7) | Control (Button) text color |
| ----------- | --------------- | --------------------------- |
controlhighlight Color(241,239,226,-6) Control (button) background
highlight color
control Color(236,233,216,-5) Control (button) background color
highlight Color(255,255,255,-4) Highlighted text in edit fields etc.
| windowtext | Color(0,0,0,-3) | Window (edit field) text color |
| ---------- | --------------- | ------------------------------ |
textbackgroundhighlighted Color(49,106,197,-2) Background of highlighted text in
edit fields etc.
| window | Color(255,255,255,-1) | Window (edit field) background |
| ------ | --------------------- | ------------------------------ |
color
M/TEXT Classic 6.26 302