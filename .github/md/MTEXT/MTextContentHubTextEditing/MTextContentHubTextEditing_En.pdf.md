Serie M/ 6.26

User manual

Text editing with M/TEXT TONIC
Content Hub

This manual was released at 01.04.2026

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

1.  What  is  new? ......................................................................................................................... 1
1.1. New features for Release 6.26 .................................................................................... 1
2. How M/TEXT TONIC Content Hub works ................................................................................ 2
2.1. Introduction to M/TEXT TONIC Content Hub ............................................................... 2
2.2. Functions of M/TEXT TONIC Content Hub ................................................................... 2
2.3. The resource workflow in Content Hub ....................................................................... 3
3. Calling up M/TEXT TONIC Content Hub .................................................................................. 4
3.1. Call up M/TEXT TONIC Content Hub ............................................................................ 4
4.  The  editing  workflow ............................................................................................................. 5
4.1.  Open  template ............................................................................................................ 5
4.2. Create new templates ................................................................................................. 5
4.3.  Save  resources ............................................................................................................ 6
5. The document model ............................................................................................................ 7
5.1. Introduction to the document model .......................................................................... 7
5.2. Structure in the editor ................................................................................................ 7
6.  The  user  interface ................................................................................................................. 9
6.1. The Metadata view ..................................................................................................... 9
6.2. Preparing models for the model search tree ............................................................. 10
6.3.  The  Data  view ........................................................................................................... 11
6.4.  Change  test  data ...................................................................................................... 12
6.5.  Check  language ......................................................................................................... 12
6.6. Searching resources .................................................................................................. 13
6.7. Search references ..................................................................................................... 14
6.8.  Using  rulers .............................................................................................................. 15
6.9.  The  Navigator ........................................................................................................... 15
6.10. References to resources .......................................................................................... 16
6.11. Edit source code ..................................................................................................... 17
6.12. Keyboard operability ............................................................................................... 18
7.  Editing  form  fields ............................................................................................................... 19
7.1.  Form  fields ................................................................................................................ 19
7.2.  Form  field  types ........................................................................................................ 19
7.3. Form field properties ................................................................................................ 19
8. Graphics and attachments ................................................................................................... 22
8.1. Insert graphic and system references ....................................................................... 22
8.2. Change graphic and system references ..................................................................... 22
8.3. Upload graphic or attachment .................................................................................. 22
9. Values of data model nodes ................................................................................................ 24
9.1. Display values from data model nodes ..................................................................... 24
10.  Logic .................................................................................................................................. 25
10.1.  Document  logic ....................................................................................................... 25
10.2.  Create  loops ............................................................................................................ 25
10.3. Create OTHER conditions ........................................................................................ 27
10.4. Create conditions .................................................................................................... 27
10.5.  Case  selections ....................................................................................................... 28
10.6. Create case selection .............................................................................................. 29
10.7.  Create  case ............................................................................................................. 29
10.8.  Edit  logic ................................................................................................................. 29
11.  Models ............................................................................................................................... 31
11.1.  Models .................................................................................................................... 31
11.2.  Extract  models ........................................................................................................ 31
11.3.  Clone  models .......................................................................................................... 31
11.4. Create models directly ............................................................................................ 31
11.5.  Editing  models ........................................................................................................ 32
12. Refactoring in M/TEXT TONIC Content Hub ........................................................................ 33
12.1. Refactoring resources in Content Hub .................................................................... 33

Text editing with M/TEXT TONIC Content Hub 6.26

iii

Table of Contents

13. The element selection ........................................................................................................ 34
13.1.  Selection ................................................................................................................. 34
13.2. Insert and edit selection ......................................................................................... 34
13.3. Inserting and editing elements in the selection ....................................................... 35
14.  Translations ....................................................................................................................... 36
14.1.  Translations ............................................................................................................. 36
14.2. Switch translations .................................................................................................. 36
14.3. Insert translations without AI translation service ..................................................... 37
14.4. Insert translations with AI translation service .......................................................... 38
15.  Spell  check ......................................................................................................................... 41
15.1. Spell check with spell check dictionaries ................................................................. 41
15.2. Request dictionary inclusion ................................................................................... 41
15.3. Edit dictionary inclusion request ............................................................................. 42
15.4. Revoke dictionary inclusion request ........................................................................ 43
16.  Barcodes ............................................................................................................................ 44
16.1. Create barcodes ...................................................................................................... 44
16.2. Barcode properties ................................................................................................. 44
17.  User  interactions ............................................................................................................... 46
17.1. Guide elements and data input elements ............................................................... 46
17.2. Insert user interaction elements ............................................................................. 46
17.3. Properties of the Field element ............................................................................... 47
17.4. Properties of the element Field group ..................................................................... 48
17.5. Properties of the content link element .................................................................... 48
17.6. Translate UI elements with AI translation service .................................................... 50
17.7. Translate UI elements without AI translation services .............................................. 51
17.8.  Assign  an  ID ............................................................................................................ 51
17.9. Properties of the action link element ...................................................................... 52
17.10. Properties of the Guide folder element ................................................................. 53
17.11.  Test  templates ....................................................................................................... 54
17.12. Assigning dynamic values to interactive fields ....................................................... 54
18. Modification rights in M/TEXT TONIC Content Hub ............................................................ 56
18.1. Modification rights .................................................................................................. 56
18.2. Create modification rights ....................................................................................... 56
19.  Comments ......................................................................................................................... 58
19.1.  Comments .............................................................................................................. 58
19.2. Insert comments ..................................................................................................... 58
20. Working with clients .......................................................................................................... 59
20.1. The concept of working with clients ........................................................................ 59
20.2. Working for different clients ................................................................................... 59
20.3. Create client-specific graphics ................................................................................. 60
21. Working with (feature) branches ........................................................................................ 62
21.1. (Feature) Branches .................................................................................................. 62
21.2. Working with (feature) branches ............................................................................. 62
22.  Troubleshooting ................................................................................................................. 64
22.1. Delete empty folders .............................................................................................. 64
22.2. Updating the in-memory workspace ....................................................................... 64

Text editing with M/TEXT TONIC Content Hub 6.26

iv

1. What is new?

Our products are continuously improved and developed. All new features, compatibility
notes, improvements as well as corrections for release 6.26 can be found in the
corresponding ReleaseNotes.

A selection of the most important changes for M/TEXT TONIC Content Hub is listed
below.

1.1 New features for Release 6.26

Workflow

• If the reference search is used, resources can be searched using a full-text search (see

Section 6.7, “Search references”).

• If reference search is used, resources can be refactored during Move/Rename and Unlock

operations (see Section 12.1, “Refactoring resources in Content Hub”).

• When extracting a model, the system now automatically suggests the path last used for this

template. You can also select from the last five globally used paths.

Automatic translation

• You can now have translations of paragraphs and UI elements translated automatically if an
AI translation service is connected to M/TEXT (see Section 14.4, “Insert translations with AI
translation service” and Section 17.6, “Translate UI elements with AI translation service”).

Spell check

• You now have the option to submit requests to add words that have been marked as incorrect/

unknown by the spell checker to the central spelling dictionaries. The suggested words are
submitted to an administrator, who decides whether they will be included to the extension list
for the spell checking dictionaries (see Section 15.1, “Spell check with spell check dictionaries”).

Usability

• The Structure tab contains the new context menu functions Insert after and Insert before. These

allow you to insert another element before or after an element on the same level.

• The editor now supports moving and copying images using drag&drop with the mouse.

• The editor now supports resizing images with the mouse through handlers.

• Translation elements can now also be inserted on enclosing elements in the structure tree. For
example, you can select a model and have translations generated for all elements within that
model.

Text editing with M/TEXT TONIC Content Hub 6.26

1

2. How M/TEXT TONIC Content Hub
works

2.1 Introduction to M/TEXT TONIC Content
Hub

The template creation process includes both technical and functional aspects. In practice, the
corresponding tasks are typically carried out by people with different skills and roles.

Technical editors create the framework template and associated resource frameworks with
central elements such as layouts and styles (CI/CD). They take care of the template-specific data
supply and define the rules for output control and the associated basic structure of the template.
Technical editing is carried out with M/Workbench.

Specialist editors add the specialist content to the framework template. They create texts, tables
and forms using elements provided by the framework template and the resource framework
(styles, models, graphics, etc.). Technical editing is typically carried out in the company's specialist
departments.

M/TEXT TONIC Content Hub is the editorial system of Serie M/. It enables the creation and
modification of M/TEXT TONIC templates and models as part of the technical editing process.

2.2 Functions of M/TEXT TONIC Content
Hub

Templates and models that are created or edited with the editing system are part of the Serie M/
project structure. The editorial system has a project explorer in which all application projects are
displayed. Technical editing projects (library projects), which contain resources that are only used
in technical editing, are not displayed in the project explorer.

Text editing with M/TEXT TONIC Content Hub 6.26

2

How M/TEXT TONIC Content Hub works

Templates are only created in the editorial system in application projects and are always based
on framework templates that have been prepared by technical editors. A new template is created
by cloning a frame template in a Wizard. Frame templates that have been stored by technical
editors in application projects can be edited directly. If an application project is not visible in the
Content Hub, the corresponding permission may be missing. The technical content of a template
is maintained using an editor that basically corresponds to the TONIC user editor. The editor is
also equipped with a structure tree.

The following actions can be performed via the structure tree and the WYSIWYG editor:

• Creating and editing containers, paragraphs, paragraph parts (spans), tables, graphics,

barcodes, form fields

• Creating and editing translation texts for paragraphs

• Accessing data model nodes to output their values or use them in conditions, case selections

or loops

• Filling content extensions from framework models

• Inserting models

• Editing models from application projects

• Extracting content as models in application projects

• Creating and editing internal comments

• Creating and editing guide and data input elements for interactive editing of the document in

the TONIC user editor

• Editing user authorizations for document parts

2.3 The resource workflow in Content Hub

In M/TEXT TONIC Content Hub, existing templates and models are cloned and the copies edited.
In this way, elements that are provided via a framework, such as the stationery, footers and
address fields, are simply copied and do not have to be created.

After editing, the changes are saved. Saving changes does not yet lead to their publication. Until
they are published, the changes are only visible to the creator and administrators.

When they are published, the changed resources are stored and saved in a version management
system. In a successive process, the resources are checked by technical editors and made
available for the M/TEXT TONIC user editor.

Text editing with M/TEXT TONIC Content Hub 6.26

3

3. Calling up M/TEXT TONIC Content
Hub

3.1 Call up M/TEXT TONIC Content Hub

1. Go to M/TEXT TONIC Content Hub via the URL http://<hostname>:<portname>/contenthub.

                        http://localhost:8080/contenthub

2. Depending on the configuration, you will be redirected to a Git hosting platform after logging

in to Content Hub and asked to grant permissions for resources.

You have opened the M/TEXT TONIC Content Hub Editor.

Text editing with M/TEXT TONIC Content Hub 6.26

4

4. The editing workflow

4.1 Open template

•

To open a document template in M/TEXT TONIC Content Hub, double-click on the template
in the project explorer.

The editor opens. The template and the models it contains can be changed.

4.2 Create new templates

To create a new template, an existing template is cloned and then modified accordingly.

1.

To clone, select a template in the project explorer and in the context menu select Clone. Also
enter a name and specify a target folder and then select Clone.

Text editing with M/TEXT TONIC Content Hub 6.26

5

The editing workflow

2.

You can create a new folder in the resource store in the dialog using the Create folder
button. However, this is only transferred if you also store a template directly in the folder.
Otherwise, the folder will not appear in the project explorer after closing the dialog.

You have created a new template that has the same content as the cloned template. The
template is marked New in the project explorer.

4.3 Save resources

1.

2.

In the project explorer, select the checkbox next to My resources.

You will see an overview of the resources that you have changed or created.

3.

Save your changes using the shortcut CTRL+S or via the Save button. In the following dialog,
you can decide which changed resources should be saved and which of your changes you
want to discard. Use the Undo button to return the resource to its original state.

You have saved changed or new resources.

Saving changes does not yet lead to them being published. Until they are published, the
changes are only visible to you and administrators.

Text editing with M/TEXT TONIC Content Hub 6.26

6

5. The document model

5.1 Introduction to the document model

A TONIC document template is made up of various document elements. These describe the
content, the dynamization rules and the data situation of the document. The elements are
arranged hierarchically and are subject to clearly defined nesting rules. At the outermost level
is the document, which contains one or more sections. This contains one or more containers
containing tables, paragraphs, graphics, etc. Document instances also contain the document
data in the form of data models.

Unlike the TONIC user editor, the Content Hub Editor displays the structure of the document
alongside the WYSIWYG area (WYSIWYG from "what you see is what you get"). Not all elements of
this structure can be edited.

Parts that do not directly represent a displayed element but serve to make the document more
dynamic occupy a special position. They encapsulate one or more elements of the document
model in order to

• provide them with a visibility condition (IF),

• produce them repeatedly in a loop (FOR ALL),

• provide them with a case selection,

• assign change rights to them.

Parts are displayed differently in the Structurearea according to these functions.

5.2 Structure in the editor

If you click on an element in the Structure area, it is displayed in focus and outlined in the editor
area. In addition, further views are displayed in the Properties area, in which settings can be
made that relate to the corresponding element.

Conversely, the Structure area adapts to the focus in the editor area. The structure is expanded
when you click on an element in the editor area. If the element is part of the template that you
cannot change, you will only see the model in the structure. If you have editing rights, you will
see other structural elements such as containers, paragraphs, paragraph parts, tables or user
interactions.

Text editing with M/TEXT TONIC Content Hub 6.26

7

The document model

Text editing with M/TEXT TONIC Content Hub 6.26

8

6. The user interface

6.1 The Metadata view

In the Metadata view, the user has the option of editing the values of the existing metadata.

Standard metadata and user-defined metadata are displayed. Metadata that cannot be changed
is grayed out. If a metadata is edited, the associated template or model is locked to avoid
conflicts.

The Metadata view is divided into several parts:

The upper section of the view displays the metadata of the document template, while the
lower section displays the metadata of the model that is focused in the editor. The name
and description can be changed via [...]. Information can be entered for all languages of the
document template or model.

Text editing with M/TEXT TONIC Content Hub 6.26

9

The user interface

6.2 Preparing models for the model search
tree

1. Open the Metadata view in the bottom right-hand sidebar.

2.

3.

Expand the model metadata area at the bottom via

 .

In the editor area, click on the model you want to prepare. The name of the model is
displayed in the Metadata view in the lower area.

Text editing with M/TEXT TONIC Content Hub 6.26

10

The user interface

4.

5.

Enter values in the Name and Description fields via [...]. These are displayed in the model
search tree of the M/TEXT TONIC user editor.

If necessary, restrict to whom the model is displayed in the model search tree by opening the
Standard tab and clicking on the value next to the metadata ModelRoles*.

6.

In the dialog, select the user role that is to display the model.

The model now appears in the model search tree with a name and description and only the
assigned user role.

6.3 The Data view

In the Data view, you can view the values of the existing data and change them for test purposes.
The view can be opened in the right-hand area of the screen via the Data tab at the bottom.

In the table of the view, you can see the current data situation at the focused point of the
document template. The data nodes have a name and can have a value. Data nodes for which
several values exist (so-called multiple data nodes) are marked with an *. The data situation
differs at different points in the document template.

Text editing with M/TEXT TONIC Content Hub 6.26

11

The user interface

6.4 Change test data

Dynamic document templates should apply to different data situations. It therefore makes sense
to test the template with different data assignments.

1.

2.

3.

4.

To change individual values, overwrite the values of the data nodes in the Value column.
You can see the effects directly in the middle editor area. Changed values are displayed in
bold in the data view.

To undo all changes made to the values, press the Reset test case button in the test case bar
of the data view. If you do not reset changed values and save and publish the template, the
changes to the test case are also published.

To access prepared test cases with a complete set of data, select another test case in the test
case bar.

It is also possible to create test cases based on data source files (XML, JSON). To do this,
select Add test case in the test case bar. In the Select data source window, you can add the
desired resource (changes apply to all users after publication).

5. Use the Data retrieval button to simulate a data retrieval. This is possible if you have

changed the value of a data node that is used to reload data (e.g. the customer number).

6.5 Check language

The Language tab displays the results of the semantic text analysis and grammar check provided
by a connected engine. Depending on the engine, different information is displayed.

1. Open the Language tab in the user editor to view the analysis results for the text currently

being edited.

2. Click on the Check button to perform a grammar check. The results are displayed in color-

coded form:

• Blue: grammatical errors

• Orange: text comprehensibility

• Red: violations of the corporate language

3. Move the mouse over an entry to highlight the corresponding passage in the editor area.

The entries are underlined in color and can be expanded to display detailed descriptions and
correction suggestions. You can use to accept correction suggestions directly.

4.

To hide an entry, click on Ignore entry. Ignored entries can be displayed again via Ignored
entries.

5. Click on Refresh to check newly added or modified text.

You will see an overview of grammatical errors, suggestions for improvement and comments,
each with a category, description, suggested corrections and details of the reporting engine. The
underlining in the editor area is not transferred to the finished document.

Text editing with M/TEXT TONIC Content Hub 6.26

12

The user interface

6.6 Searching resources

You can search through the available resources, such as building blocks and templates. You can
search by resource name or perform a full-text search within the content of the resources.

1. On the Projects tab, enter a search term in the search field.

2. Perform either a search for resource names with Enter or a full-text search with Ctrl+Enter.

The search results will be displayed.

Text editing with M/TEXT TONIC Content Hub 6.26

13

The user interface

For resource searching to work, the reference search must be configured correctly. For
more information, see ' Installation Guide '

6.7 Search references

If you change a model, this affects all templates that reference (call) this model. It is therefore
important to know whether a model you want to make changes to is still called in other contexts.
Use the reference search to find all models and templates that call a specific model.

1. Open the Projects area.

2. Call up the context menu on a model and select Find calling templates/models.

The result is displayed at the bottom in the Referencesarea. Here you can choose between
viewing the calling and called models.

Text editing with M/TEXT TONIC Content Hub 6.26

14

The user interface

6.8 Using rulers

The vertical ruler is purely informative, the horizontal ruler can be used to control the following:

1.

Tabs: In the top left-hand corner of the editor area, set the tab stop to be placed by clicking
on one. You can choose between tab stop left (
)
and tab stop centered (

), tab stop decimal (

), tab stop right (

).

Insert a new tab stop by clicking on the horizontal ruler and move it to the desired position
using drag & drop. To remove a tab stop, drag it outside the ruler.

2.

Indents: Use the markings on the horizontal ruler to determine the total left/right indent

(

) and the indent of the first line (

) of a paragraph or a table cell.

3.

Table columns: Change the width of table columns using the markings on the horizontal

ruler (

).

You have used the horizontal ruler.

6.9 The Navigator

The Navigator tab is located in the left-hand area.

The navigator provides an overview of the pages in the document. It offers the possibility to
jump directly to a page. Attachments can be added to and deleted from the document in the
Navigator.

Text editing with M/TEXT TONIC Content Hub 6.26

15

The user interface

6.10 References to resources

A user editing a complex template that contains many nested models has the option of finding
out what the actual reference to a model is (whether it is relative or absolute) and to which
specific resource such a reference resolves.

To do this, focus on a model or graphic and open the Resource tab on the right-hand side of the
screen. There are two fields under Information:

• Reference displays the reference to the selected element exactly as it appears in the template

code, e.g. models/header.model or mtx:graphics/company/header.jpg.

• Resource shows which resource the reference resolves to, e.g. bsp_Common\Bausteine

\Header.model or Invoice[GER]\Grafiken\company\header.jpg.

Text editing with M/TEXT TONIC Content Hub 6.26

16

The user interface

6.11 Edit source code

M/TEXT TONIC Content Hub offers advanced users the option of editing the source code of
models and templates. To do this, the user must be assigned the appropriate rights.

1. Open a model or template via the context menu in the source code editor and edit it in the

source code.

2. After editing the template or model, close the source code editor using the close button.

3.

The template that has now been changed is reloaded.

You have edited a template or model in the source code editor.

Models can also be opened from templates:

• In the source code editor: place the cursor in the path of a model and press the F3

key.

• If a template is open in the editor area: Use the </> symbol to open a model in the

source code editor.

Text editing with M/TEXT TONIC Content Hub 6.26

17

The user interface

6.12 Keyboard operability

M/TEXT TONIC Content Hub can be operated via the keyboard in the same way as the M/TEXT
TONIC user editor. Using the shortcut Ctrl+Alt+H to open a help dialog that displays all keyboard
shortcuts, divided into individual sections. You can find more detailed information on how the
keyboard works in the manual M/TEXT TONIC User Editor.

Text editing with M/TEXT TONIC Content Hub 6.26

18

7. Editing form fields

7.1 Form fields

Form fields are elements that are used in an interactive output format (PDF, HTML) to save
entered data. They create interactive elements in the output format and are used in forms in
particular. PDF and HTML-specific field events can be defined for the fields. Form fields can
include the label of a field in the field label child element

7.2 Form field types

There are the following types of form fields:

• Input fields (InlineField) can be linked to a data model node, allowing the form to be pre-

assigned and the entered value to be saved. The validation and format rules defined on the
data model node can be checked in the PDF form directly during input. The appearance of
input fields differs depending on the value of the dialog box in the Validation area, whereby
the possible values here depend on the type of data model node: Text field (Input field dialog
box), drop-down list/combination field (Combination field dialog box), checkbox (Boolean type,
Checkbox dialog box), date field or time field (Date and time type).

• Comb fields are input fields with a separator between the characters to be entered. The comb
field properties are assigned to an input field via styles. Tabs are automatically present in the
field identifier of a comb field at the points where the zone positions begin. For example, a
comb field for entering a date can be easily labeled with separate zones for the day, month
and year.

• Radio buttons (InlineRadioButton) are used to select an option. Each radio button in the form
can either be in the selected or unselected state. If there are several possible values for a data
model node, this can be mapped using several radio buttons. Each option field is assigned a
value from the value list. The properties of a group of radio buttons are configured in the DOM
element PDF radio button group (PDFRadioGroup). This is a child element of a section. It has
no graphical representation in the document.

• Buttons (InlinePushButton) create a button in the interactive form that triggers an action when

clicked. The actions are assigned via field event styles.

• Signature fields (InlineSignature) create a signature field in the interactive form that can be

digitally signed.

7.3 Form field properties

In M/TEXT TONIC Content Hub, you can customize the following properties of form fields:

Property

Property Description

Data model node

Specifies the associated data model node.

Text editing with M/TEXT TONIC Content Hub 6.26

19

Editing form fields

Property

Description

Field ID (PDF, HTML)

Form ID (HTML)

Spell check

Comb field

Maximum length

Property Description

Contains the description of an element. This is displayed for
some elements in the user editor and can be read out by a
screen reader.

The following applies to option fields: The description is
displayed as a note in PDF viewers and read out by screen
readers if no field ID is specified.

Name of the field that is transferred to a PDF or HTML form.
Corresponds to the HTML attribute name.

Possible values are a string or the reference to a data node
(no complete JavaScript). The reference is resolved during
formatting and the formatted data node value is used as the
field ID in the PDF/HTML.

If the value does not start with a dollar sign, it is interpreted
as a string. A dot at the beginning of the value serves as an
escape character if you want to use a string that begins with a
dollar sign.

The value Field creates a field with the name "Field" in
the PDF file.

With the value $Field1, the data node Field1 is used.
If the data node exists, dots are removed from its
formatted value and the result is used as the field
name in the PDF output. If the data node does not
exist, a formatting error is generated.

The value .$Field1 creates a field with the name
"$Field1" in the PDF file.

The following applies to radio buttons: The value of the
field ID is displayed as a hint in PDF viewers and read aloud by
screen readers.

Assigns the field to an HTML form. Corresponds to the HTML
attribute form.

Specifies whether spell checking should be used in an element
or not.

Specifies whether an input field is displayed as a comb field.
Comb fields are divided into compartments by vertical lines,
into each of which a single character can be entered. Further
requirements for a field to be displayed as a comb field: The
style properties Comb field and Maximum length are set.

Possible values are: None (normal input field), Comb field
(comb field lines), Underlined (only the lower comb field line is
printed. The comb field properties for zone, start and end line
height and thickness are ignored. This option can be used to
display input fields with a line underneath).

Specifies the maximum number of characters that can be
entered in the text field. This value is mandatory for comb
fields and specifies the number of chambers. If the comb
field flag Comb field is not set, the limitation on the number of
characters can be removed by specifying the value -1.

Text editing with M/TEXT TONIC Content Hub 6.26

20

Editing form fields

Property

Property Description

Comb field, zones (positions)

Value index

Comma-separated list with ascending integers that specify the
positions of the zone separators. The specification 2,5,10, for
example, creates zone lines after the second, fifth and tenth
character.

Option fields are used for data model nodes where a value
list is stored and one of the values is to be "ticked". An option
field is usually created for each entry in the value list. All radio
buttons for the same data model node are given the same
group ID so that only one can be selected by the user in the
finished document. The Value index property specifies the
value of the value list to which the radio button belongs. The
value 0 stands for the first element of the value list, the value
1 for the second and so on. The value -1 means that the radio
button is always activated.

If no field ID and no description are set for the radio button,
the description of the value is displayed as a hint in PDF
viewers and read out by screen readers. If there is no
description of the value, the value itself is used.

Group ID (PDF, HTML)

Group ID that is transferred to a PDF or HTML form.

Possible values are a string or the reference to a data node
(no complete JavaScript). The reference is resolved during
formatting and the formatted data node value is used as the
group ID in the PDF.

If the value does not begin with a dollar sign, it is interpreted
as a string. A dot at the beginning of the value serves as an
escape character if you want to use a string that begins with a
dollar sign.

Contains the name of an element. Some of the designations
are displayed in the user editor.

The names of the following elements can also be specified
dynamically via data model nodes: Section, elements in the
guide area and the data input area. A subsequent space is
interpreted as the end of the data model node and is not
output. To display a $ character, enter $$ twice. The value
displayed in the user editor changes dynamically when the
data model node value is changed by the user.

A list of reasons for the signature can be specified here. The
Optional reason  property determines whether the signatory
can or must select a reason when signing digitally.

Specifies whether the specification of a reason for the
signature is optional. The default setting is true.

Name

Reasons for signature

Reason optional

Text editing with M/TEXT TONIC Content Hub 6.26

21

8. Graphics and attachments

8.1 Insert graphic and system references

You can insert graphic and attachment references into templates in M/TEXT TONIC Content Hub.
The graphic/attachment is already available in the Serie M/ memory.

1.

2.

3.

In a template, focus on the position where you want to insert a graphic/attachment
reference.

In the editor area, open the context menu Insert → Graphic or Insert → Attachment.

Select a graphic / attachment in the upper area of this dialog. All graphics or attachments
contained in the current project and in referenced projects can be selected.

4. Print the Insert button.

The selected reference has been inserted into the document.

8.2 Change graphic and system references

In M/TEXT TONIC Content Hub, you can change the reference to another existing graphic or
attachment. Attributes already set on the original image (size, alignment, pages) are retained.

1.

In a template, focus on the graphic/attachment in the editor area.

2. Click the Select graphic button in the Properties / Graphicarea or the Select attachment

button in the Attachment area .

3.

Select a graphic / attachment in the upper area of the dialog. All graphics or attachments
contained in the current project and in referenced projects can be selected.

4. Print the Insert button.

The selected reference has been changed in the document.

8.3 Upload graphic or attachment

You can upload a new graphic or attachment to M/TEXT TONIC Content Hub - either as a new
resource or as a replacement for an existing resource in the database

1.

In the editor area, open the context menu Insert → Graphic or Insert → Attachment.

2. A dialog opens.

3.

The lower area of the dialog is intended for uploading graphics or attachments to the
Serie M/ resource store. Click on the Open button behind the File name field.

4.

The browser dialog box is displayed. Select a file to upload.

Text editing with M/TEXT TONIC Content Hub 6.26

22

Graphics and attachments

5. Click on the Uploadbutton behind the Resource name field.

The selected graphic or attachment is uploaded. It is saved with the name Resource name in the
folder that is currently selected in the folder structure at the top of the dialog. It can be inserted
directly into the template. (see Section 8.1, “Insert graphic and system references”).

Text editing with M/TEXT TONIC Content Hub 6.26

23

9. Values of data model nodes

9.1 Display values from data model nodes

The values of data model nodes can be displayed and formatted in documents.

1.

2.

In the template, select from the context menu Insert → Data.

Select a data model node.

The value of the data model node is output.

To select an output format for the display, it must be created in M/Workbench.

Then you can assign a named output format:

1.

2.

Select the data element in the structure tree or editor.

In the right pane, under the Common tab, select an Output format name under Structure tree
element.

The value of the data model node is displayed in the selected output format.

Text editing with M/TEXT TONIC Content Hub 6.26

24

10. Logic

10.1 Document logic

Document logic includes visibility conditions, OTHER conditions, loops, case selections or change
rights. Document logic dynamically adapts a document template to different data situations.
Document logic can be created and edited in M/TEXT TONIC Content Hub.

Document logic is assigned to parts in the M/TEXT TONIC Document Object Model (DOM). In the
structure tree, the part is displayed according to its function as FOR ALL (loop), IF(condition), CASE
or FALSE SELECTION.

More information on conditions (VisibleIf), loops (ForEach) and case selections (Switch/
Case) can be found in the manual "M/TEXT TONIC - Text administration" in the section
"Dynamization of parts".

10.2 Create loops

Loops allow a part to be repeated several times with changed values.

1.

In the structure tree, select an element around which the loop is to be inserted.

2.

In the context menu, select Insert → Logic → Loop.

3. A dialog for selecting a data model node appears.

4.

Specify a multiple data model node as the basis for the loop. The content of the loop is
produced once for each existing instance of the multiple node.

Text editing with M/TEXT TONIC Content Hub 6.26

25

Logic

5. Using the context menuInsert → Data context menu, insert a child data model node of the

loop parameter.

6.

In the dialog, select the data of the first entry above. It represents the element that changes
in each loop pass.

Text editing with M/TEXT TONIC Content Hub 6.26

26

Logic

You have created a loop in which a data node is output for each existing instance.

10.3 Create OTHER conditions

Conditions enable the output of a part only under certain conditions. Otherwise conditions
specify which part is to be output if the preceding condition is not fulfilled.

1.

Focus on an existing condition in the structure tree.

2.

In the context menu, select Insert → Logic → OTHER condition.

3. A part (marked as OTHER in the structure tree) with a paragraph is created in the document.

4. Activate the OTHER condition via the checkbox in the structure tree to edit the paragraph.

This paragraph then contains the content that is displayed when the SONST condition is
fulfilled.

You have created an OTHER condition.

10.4 Create conditions

Conditions enable the output of a part only under certain conditions.

1.

In the structure tree, select an element around which the condition is to be inserted.

2.

In the context menu, select Insert → Logic → Condition.

3. A dialog appears.

4. Create one or more conditions and link them with AND or OR. Use the data model node,

comparison operator and value specifications.

Text editing with M/TEXT TONIC Content Hub 6.26

27

Logic

You have surrounded an element with a condition. If the condition is fulfilled, the element is
visible in the document.

10.5 Case selections

A case selection can be created to store document content for several different data
assignments. When the document is created, the value of the data model node specified in the
case selection is compared with the values in the cases below it. The case whose comparison
value matches the case selection value is output. An OTHER case encapsulates the content that
is displayed if none of the existing cases occur.

Text editing with M/TEXT TONIC Content Hub 6.26

28

Logic

10.6 Create case selection

1.

Focus on an element in the structure tree around which you want to create a case selection,
for example a paragraph.

2.

In the context menu, select Insert → Logic → Case selection.

3. A dialog opens in which you can select a data model node. The value of this data model

node determines which case is displayed in the document.

You have created a case selection around the selected element.

Section 10.7, “Create case”

10.7 Create case

Cases that are printed under the specified circumstances are to be inserted into an existing case
selection.

1.

Focus on the case selection element in the structure tree.

2.

Insert the content of the case, for example a paragraph.

3. Around this element, you then create a case selection via Insert → Logic → Case to create the

Case element.

4. A dialog opens for entering the comparison value for the case. Select a data model node.

The value of the selected data model node is compared with the value of the case selection
at runtime.

5.

If you want to specify a fixed comparison value for the case, you can do this after closing the
dialog in the Logic area under Case - Type. Select the value Constant as the type here.

6.

Enter the comparison value in the Script area.

7.

To be able to edit the contents of the case, change the assignment of the test data in the
Data area.

You have created a case in a case selection.

10.8 Edit logic

The logic of a logic element (loop, condition, case selection, case or OTHER condition) is to be
changed.

1.

Select a logic element in the structure tree.

2. Open the Logic tab on the right-hand side of the screen. (The Properties tab must be open at

the bottom of the screen).

Text editing with M/TEXT TONIC Content Hub 6.26

29

Logic

3. Delete existing logic scripts using the Empty button.

4. Call up an editor dialog via the Edit button to modify the corresponding script.

You have adjusted the logic of the element.

Text editing with M/TEXT TONIC Content Hub 6.26

30

11. Models

11.1 Models

Models are reusable parts of a document template. They can be created and edited in the
M/TEXT TONICContent Hub. They can be created either by extracting content into a model, by
cloning an existing model or by creating a model from the project explorer.

11.2 Extract models

Elements can be marked in the structure tree or in the editor area and then extracted as a
model, i.e. swapped out. This makes the extracted elements reusable in other templates.

1.

2.

Select elements in the editor area that are to be extracted as a model. Select complete valid
elements. Extracting one and a half paragraphs as a model is not possible, for example.

In the following dialog, enter a name for the new model and select a destination where it
should be saved. Only a folder within the current project can be selected as the destination
here, whereby you can create a new folder using the Create folder button.

The newly created model is inserted in the template instead of the extracted content. The change
is immediately visible in the editor area, in the structure tree and in the project explorer. The
resource is marked as New in the project explorer.

11.3 Clone models

Similar to templates, models can also be cloned to create new models.

1.

To clone, select a model in the project explorer and select the following in the context menu
Clone.

2. Also assign a name and specify a target folder and then select Clone.

3.

To change the cloned model, it can be inserted into a template and edited there. If a suitable
editing template has been configured, the model can also be opened directly by double-
clicking on it.

You have cloned a model and can edit it.

11.4 Create models directly

1.

In the Content Hub project explorer, select the following in the context menu Create models:

Text editing with M/TEXT TONIC Content Hub 6.26

31

Models

2.

Enter the name and the type (Can be inserted in) in the following dialog.

The model can now be inserted into a template and changed. If a suitable editing template has
been configured, the model can also be opened directly by double-clicking on it.

Please note that a model created via the structure tree does not define any parameters.
Only the metadata is available as usable data.

11.5 Editing models

Models can be edited directly in the M/TEXT TONIC Content Hub if a corresponding editing
template has been prepared.

•

Open the desired model from the project explorer.

The model is then opened in the editor area, embedded in the context of a template. However,
you can only edit the model, not the template. You can also only see the structure of the model
in the Structure area.

If no corresponding editing template has been prepared, models can only be edited within
templates.

1. Open a template from the project explorer.

2. Open the Structure area.

3.

Insert the model that you want to edit via Insert → Model.

The model is now open in the template and can be edited. Please note that you have also
changed the template by inserting the model.

Be careful when changing models:

The change also affects all templates in which the model is referenced. To find out
which templates reference the model, use the reference search in the context menu of
the model (see Section 6.7, “Search references”).

Text editing with M/TEXT TONIC Content Hub 6.26

32

12. Refactoring in M/TEXT TONIC
Content Hub

12.1 Refactoring resources in Content Hub

In M/TEXT TONIC Content Hub, resources can be refactored. The refactoring process is triggered
as soon as you Rename/Move or Unlock a resource. All other resources that reference this
resource are identified and suggested for automatic modification in a dialog box. Changes can
also be made without refactoring.

Resources can be refactored if they

• are Content Hub (Overlay) resources,

• are not blocked by another user,

• have the status New.

For refactoring to work, the reference search must be configured correctly. See '
Installation Guide '

In the refactoring dialog of M/TEXT TONIC Content Hub, you can select the changes you want to
make and start the refactoring process.

If a resource cannot be refactored (for example, because it is not locked), the
corresponding checkbox is disabled and unchecked. For these resources, the Details
button explains why they cannot be refactored.

Text editing with M/TEXT TONIC Content Hub 6.26

33

13. The element selection

13.1 Selection

A selection includes several parts/models to offer them to the user for selection. The content of
the parts/models selected by the user is inserted into the document.

You can design a selection so that several parts/models can be selected at the same time, or so
that only one of the parts/models offered can be selected. You can also use the selection preset
to define whether the corresponding element in the selection is preselected or mandatory.
Mandatory parts are not offered to the user in the selection. Their integration in the part selector
only serves to ensure that they are guaranteed to be inserted at a specific position - before or
after selectable parts.

13.2 Insert and edit selection

1.

To insert a selection, open the structure and select Insert → Selection on the object in which
you want to insert the selection.

2.

Focus on the selection and make the following settings in the Logicarea under Selection:

• Name: The selection is displayed under this name in the user editor.

• Condition: Here you specify whether all elements of the selection should be selectable in

the editor (checkbox) or only one element (radio button).

• Optional selection: Defines whether it is mandatory for the user to select at least one

element.

You have created a selection.

Text editing with M/TEXT TONIC Content Hub 6.26

34

The element selection

13.3 Inserting and editing elements in the
selection

You can insert elements into an existing selection, which are then available for selection in the
M/TEXT TONIC user editor.

1.

To insert elements into a selection, open the structure, focus on the selection and select
Insert → Model or Insert → Part.

2. When you select Insert → model the model selection is displayed. Select a model. With Insert
→ Part the part is inserted directly into the selection. Fill it with any content that fits into the
structure of the document template at this point.

3.

Focus on the part/model and make the following settings in the Logic area under Selection
affiliation:

• Preselected: Determines whether the part/model should be preselected for the end user.
With the value Mandatory, the part/model is inserted into the document and cannot be
deselected. This option is used to ensure that a part/model is inserted in the correct
position before or after other parts/models.

You have inserted elements into a selection.

Text editing with M/TEXT TONIC Content Hub 6.26

35

14. Translations

14.1 Translations

The content of a document can be adapted to the language of the recipient. This turns a
template into an English or German document, depending on whether the recipient is English-
or German-speaking. The necessary translations are inserted into the templates. The project
languages that were previously defined in M/Workbench are available for the translations.
Via the context menu Insert → Translations context menu in Content Hub, a translation can be
created for each defined project language for both parts and paragraphs.

The translations are linked to the paragraph, i.e. each new paragraph requires its own
translation.

14.2 Switch translations

The language in which the template is edited can be changed by selecting Translations below the
structure tree. This allows translations to be edited.

Text editing with M/TEXT TONIC Content Hub 6.26

36

Translations

14.3 Insert translations without AI
translation service

To translate a template into different languages, proceed as follows:

1. Open a template.

2.

In the Structure tab, position the cursor on the element that contains the paragraphs to be
translated and use the context menu to select Insert → Translations:

3.

The following dialog appears:

Text editing with M/TEXT TONIC Content Hub 6.26

37

Translations

After confirming the dialog, translations are added to the existing paragraphs.

4. Now select the desired language under Translations below the structure tree and insert your

translation into the paragraphs marked with TRANSLATE:.

When entering the translations, make sure that you do not add any paragraphs
using the ENTER key, as otherwise these newly created paragraphs will not have
any translations. For a soft line break, use SHIFT → ENTER.

You have translated a template into another language.

14.4 Insert translations with AI translation
service

To use this feature, an AI translation service must be connected to M/TEXT.

To translate a template into different languages, proceed as follows:

1. Open a template.

Text editing with M/TEXT TONIC Content Hub 6.26

38

Translations

2.

In the Structure tab, position the cursor on the element containing the paragraphs to be
translated and select via the context menu Insert → Translations:

3.

The following dialog box appears:

Text editing with M/TEXT TONIC Content Hub 6.26

39

Translations

Select the option Add prefix "AUTOTRANSLATED:". This makes it easy to find the automatically
translated texts so you can check them.

After confirming the dialog, translations will be added to the existing paragraphs. These are
marked with AUTOTRANSLATED:.

4. Now select the desired language under Translations below the structure tree and check the

automatically generated translations. Remove the prefix AUTOTRANSLATED:.

When entering translations, make sure that you do not add paragraphs using the
ENTER key, as these newly created paragraphs will not have any translations. Use
SHIFT → ENTER for a soft line break.

You have translated a template into another language.

Text editing with M/TEXT TONIC Content Hub 6.26

40

15. Spell check

15.1 Spell check with spell check
dictionaries

Spell check is performed using the central spell check dictionaries for the respective languages.

The editor helps you request that words marked as incorrect/unknown by the spell checker
be added to the central spell checking dictionaries. The suggested words are submitted to an
administrator, who decides whether they should be included in the spell checking dictionaries
extension list (mspell.exceptions_<language>.xml).

15.2 Request dictionary inclusion

To request a dictionary inclusion, proceed as follows:

1. Place the mouse pointer on a word marked as “incorrect” or “unknown.” It is indicated by a

red dotted line below the word..

2.

Select the entry Request dictionary inclusion from the context menu..

3.

Enter your comments on the dictionary entry in the following dialog box.

If necessary, check the box to request that the term be added to the dictionary for all
languages. This is useful for internationally recognized terms that are the same in all
languages used.

Text editing with M/TEXT TONIC Content Hub 6.26

41

Spell check

4. Click on Request dictionary inclusion.

The suggested word is submitted to an administrator. The administrator decides whether it
will be included in the expansion list for the spelling dictionaries.

Until this decision is made, a turquoise dotted line appears below the word.

15.3 Edit dictionary inclusion request

Only the user who created the inclusion request can edit it.

To process the request for dictionary inclusion, proceed as follows:

1. Move the mouse pointer over a word you have requested to be included to the dictionary.

2.

Select the Edit dictionary inclusion request entry from the context menu..

Text editing with M/TEXT TONIC Content Hub 6.26

42

Spell check

3.

In the following dialog box, you can edit the comment and change the checkbox Edit
dictionary inclusion request for all languages.

4. Click on Edit dictionary inclusion request.

The edited request is submitted to the administrator in edited form. The administrator
decides whether the requested word will be added to the extension list for the spelling
dictionaries.

Until this decision is made, a turquoise dotted line appears below the word.

15.4 Revoke dictionary inclusion request

Only the user who created the inclusion request can revoke it.

To revoke a dictionary inclusion request, proceed as follows:

1. Move the mouse pointer over a word that you have previously requested to be included in

the dictionary.

2.

3.

Select the entry Revoke dictionary inclusion request entry from the context menu.

If necessary, mark the checkbox Revoke dictionary inclusion request for all languages.

4. Confirm by clicking Yes.

You have successfully revoked the request for dictionary inclusion.

In the editor area, the color of the dotted line under the word changes to red.

Text editing with M/TEXT TONIC Content Hub 6.26

43

16. Barcodes

Barcodes are versatile, machine-readable graphics in which data can be encoded. They can be
created and edited in M/TEXT TONIC Content Hub.

16.1 Create barcodes

1.

To create a barcode, select in the context menu or in the toolbar Insert → Barcode.

2. By default, a barcode of type Code 128 is created.

3. When you focus on the barcode, you will see the Barcode tab in the Properties pane.

4. Here you can change the content and appearance of the barcode using its properties.

You have created a barcode. (see also Section 16.2, “Barcode properties”)

16.2 Barcode properties

Properties

Code type

Encoding

Data

Alignment

Description Code type

Here you can set the type of coding. Possible values
are Code 128, Code 39, EAN-13, EAN-128, Data Matrix,
Interleaved 2 of 5, PDF417 and QR Code.

Defines the type of encoding for the barcode if the code
type QR is selected.

The data to be encoded in the barcode is entered here.
You can either enter a number or a string (e.g. https://
kwsoft.de/) or select a data model node, the value of which
is then encoded as a barcode.

Specifies the orientation of the barcode. Possible values
are rotation by 0°, 90°, 180° and 270°.

Reverse alignment

Specifies whether the barcode should be mirrored.

Resolution

Tile size-X

Tile size-Y

Degree of error

Specifies the resolution in PPI.

Specifies the tile size in the X direction in pixels.

Specifies the tile size in the Y direction in pixels.

Numerical value that indicates the level of error
correction.

For the code type Code 39, possible values are 0 (the
generated code does not receive an additional control
character) and 1 (the generated code receives an
additional control character).

For the code type PDF417, possible values are 0 (no error
correction) and 1 to 8 (PDF417 error correction level).

For the code type QR, possible values are 0 (level L: 7% of
the code words/data can be recovered), 1 (level M), 2 (level
Q) and 3 (level H).

Text editing with M/TEXT TONIC Content Hub 6.26

44

Barcodes

Properties

Code size

Columns

Inline parameter

Description Code type
For the code type Interleaved 2 of 5, the specification of
the error level has no effect.

No error level can be specified for the other code types.

Specifies the size of the barcode. Valid for the Data Matrix
code type.

Specifies the number of barcode columns. If the value is
not set, it is automatically calculated based on the input
string. This ensures that the data remains complete. Valid
for code type PDF417.

Data model nodes are defined as parameters here. These
can be selected in the selection menus of the properties
above under $Inline parameter name.

Text editing with M/TEXT TONIC Content Hub 6.26

45

17. User interactions

17.1 Guide elements and data input
elements

In M/TEXT TONIC Content Hub, elements for the guide and the data input area can be created
and edited in the TONIC user editor. The following graphic shows which types of interactive
elements are possible and how they are displayed in the user editor:

Guide folders can be used to group related guide entries (action link, content link). Action links
execute a specific action stored as a JavaScript expression. Content links prompt users to enter
content - either in the data area, in a modal dialog or directly in the document.

Related data fields can be grouped into field groups. Each field is linked to a data model node
whose value is to be entered or checked.

Interactive guide elements and data entry elements are placed in a document template within
a user interaction. There can also be several user interactions within a template. These are
displayed in the user editor combined in just one guide and one data area. User interactions can
be defined either on the Document element or on a part. This is relevant if the parts are located
within models. The user interaction is then saved in the model and therefore belongs to every
document that calls the model. A user interaction that is inserted on the Document element only
belongs to documents that are created from this template.

17.2 Insert user interaction elements

1.

2.

To create a user interaction, open a document template or a model in the Content Hub.

In the Structure area, focus on the document or a part.

Text editing with M/TEXT TONIC Content Hub 6.26

46

User interactions

3.

4.

In the context menu, select Insert → User interaction.

Insert the user interaction via the context menu Insert context menu to insert the individual
interactive elements. (Insert → field, Insert → field group, Insert → Action link, Insert → Content
link or Insert → Guide folder)

5.

Focus on the inserted element and add the corresponding values in the Properties area.

You have created user interaction elements.

17.3 Properties of the Field element

The Field element is displayed in the Data area of the user editor. It is used to enter or check the
values of data model nodes. You have the following setting options for this in the User interaction
area in Content Hub:

Properties

Property Description

ID Parent field group

Here you can specify a field group into which the field is to be
inserted in the user editor. The specification is used to insert
fields in field groups that are not defined in the same user
interaction but occur in the document. If the specified field
group does not occur in the document, the specification is
ignored and the field is displayed alone. The specification is
not necessary if the field is already inserted in a field group in
the user interaction or if the field is not to be inserted in a field
group at all.

Name

Spell check

Data model node

The name entered here is displayed for the field in the user
editor.

Should the entered value be spell-checked?

Enter the data model node whose value is to be entered or
checked here.

Text editing with M/TEXT TONIC Content Hub 6.26

47

User interactions

Properties

Visible if

Property Description

Specify a condition under which the field should be visible in
the user editor. The configuration of conditions is described at
Section 10.1, “Document logic”.

17.4 Properties of the element Field group

The Field group element is displayed in the Data section of the user editor. It is used to group
fields that fit together thematically. You have the following setting options for this in the User
interaction area in Content Hub:

Properties

ID

Parent field group ID

Name

Visible if

Property Description

Enter a unique identification here. This can be referenced by
fields and field groups in the ID parent field group property.

Here you can specify the ID of a field group in order to insert
"Field group A" into "Field group B". The display enables the
insertion of field groups into other field groups that are not
defined in the same user interaction but are present in the
document. If the specified "Field group B" does not appear in
the document, the specification is ignored and "Field group
A" is displayed alone. The specification is not necessary if
"Field group A" is already inserted in "Field group B" in the user
interaction.

The name entered here is displayed in the user editor for the
field group.

Enter a condition under which the field group should be visible
in the user editor. The configuration of conditions is described
at Section 10.1, “Document logic”.

17.5 Properties of the content link element

The contenthub element is displayed in the user editor in the Guide area. It is used to direct the
user to data entries or document parts that still need to be edited.

You have the following setting options for the content link in the User interaction area in Content
Hub:

Properties

ID

ID of parent guide entry

Property Description

Here you can specify a unique ID to reference the content link
from other elements.

If this option is set and a guide folder with the specified ID
exists in the document (provided by the template or another
model used in the document), the element is inserted into this
folder in the user editor at runtime.

Text editing with M/TEXT TONIC Content Hub 6.26

48

User interactions

Properties

Property Description

ID of linked content element

Name

Note text

Execution required

Execute when opening

Data model node

Visible when

Enter the ID of the element to which the content link should
refer here. The element is then brought into focus in the user
editor, animated and activated when the content link is clicked.

Elements to which the content link is to point (e.g. a paragraph
that is to be filled) must have an ID.

The name entered here is displayed in the user editor for the
content link.

The note text entered here is displayed in the user editor
under the content link.

Specifies whether the execution of the content link is
mandatory for the end user. Mandatory content links are
highlighted in the guide and listed as errors if they have not
been edited. The ValidationState metadatum has the value
ERROR if the content link has not yet been edited.

Specifies whether the content link is automatically executed
when the document is opened. This allows you to specify
which element should be focused on when the editor is
opened. Possible values: Never, Always, Once

The data model node to which the content link should
refer can be specified here. This is then brought into focus,
animated and activated in the user editor.

Specify a condition under which the content link should be
visible in the user editor. The configuration of conditions is
described at Section 10.1, “Document logic”.

Only display this field group (ID) Here you can restrict the content in the Data area of the user

editor.

If you display an ID, only the field group with this ID will be
displayed in the Data area after clicking the content link. This
restriction of the data area is implemented in the user editor
via the filter in the Data area. Users can remove the restriction
by removing the filter.

Only display referenced fields

Here you can restrict the content in the Data area of the user
editor.

Text editing with M/TEXT TONIC Content Hub 6.26

49

User interactions

Properties

Property Description
The Yes option means that after clicking on the content link,
only the fields linked to this content link are displayed in the
Data area. This restriction of the data area is implemented in
the user editor via the filter in the Data area. Users can remove
the restriction by removing the filter.

If you select No here, the Data area is not restricted.

17.6 Translate UI elements with AI
translation service

To use this feature, an AI translation service must be connected to M/TEXT.

You can translate UI elements of a document template so that each user can see the text in their
own language.

1. Open a template.

2.

3.

4.

In the structure tree, focus on a user interaction or an element that generates text on the
interface (e.g. part).

Select from the context menu Insert → Translations.

In the following dialog box, select the languages into which the interface elements should
be translated. Select the option Add prefix "AUTOTRANSLATED:". This makes it easy to find the
automatically translated texts so you can check them.

5.

The automatically translated texts are inserted into the interface elements. They are marked
with the prefix AUTOTRANSLATED:.

6. Check the translations by selecting AUTOTRANSLATED: in the search field in the structure

tree and navigating to the elements found.

Text editing with M/TEXT TONIC Content Hub 6.26

50

User interactions

7. Open the localizable text in the Properties section. Check the translations and remove the

AUTOTRANSLATED: prefix.

8.

Test the template in the user editor.

You have translated surface elements.

17.7 Translate UI elements without AI
translation services

You can translate user interaction elements of a document template so that each user can see
the text in their own language.

1. Open a template.

2.

Focus on a user interaction or an element that generates text on the interface (e.g. part) in
the structure tree.

3.

In the Properties area, open the localizable interface text, e.g., the name of the part.

4. Add missing translations for the UI text.

5.

Test the template in the user editor.

You have translated UI elements.

17.8 Assign an ID

Elements that are to be focused by clicking a content link in the user editor (e.g. a paragraph that
is to be filled) must have an ID (see ID of linked content element).

Text editing with M/TEXT TONIC Content Hub 6.26

51

User interactions

1.

2.

Focus the corresponding element in the structure tree.

Enter a unique value under ID in the General - Structure tree element area.

You have assigned a referenceable ID.

17.9 Properties of the action link element

The action link element is displayed in the user editor in the Guide area. It is used to perform
specific tasks when it is clicked. These are stored as JavaScript instructions on the action link. You
have the following setting options for this in the User interaction area in Content Hub:

Property

ID

ID of parent guide entry

Property Description

Here you can specify a unique ID to reference the action link
from other elements.

If this option is set and a guide folder with the specified ID
exists in the document (provided by the template or another
model used in the document), the element is inserted into this
folder in the user editor at runtime.

Field group ID for modal dialog Here you can specify the ID of a field group in the data entry
area. This field group is opened for editing in a modal dialog
when the action link is clicked before the action script is
executed. The field group then does not appear in the data
input area.

Text editing with M/TEXT TONIC Content Hub 6.26

52

User interactions

Property

Name

Note text

Execution required

Execute when opening

Execute on close

Property Description

The name entered here is displayed in the user editor for the
action link.

The note text entered here is displayed in the user editor
under the action link.

Specifies whether the execution of the action link is mandatory
for the end user. Mandatory action links are highlighted in the
guide and listed as errors if they have not been edited. The
ValidationState metadatum has the value ERROR if the action
link has not yet been edited.

Specifies whether the action link is automatically executed
when the document is opened. Possible values: Never, Always,
Once

Specifies whether the action link is executed automatically
when the document is closed.

Please note that the action link must contain the call
$context.close() for the document to be closed, as the actual
call to close is canceled by the property. Exception: If the action
link calls a modal dialog and not a script.

The dialog Save document is not executed automatically, but
can be built into the script.

Possible values: Never, Always, Once (Once: The action link is
executed on closing if it has not yet been run manually or
automatically).

Button for toolbar display

Specifies whether the action link is displayed in the Guidearea
or in the toolbar of the TONIC user editor.

The name of a button in the toolbar is specified here. If the
specified element is available in the toolbar at runtime, the
action link is displayed there instead of in the Guide.

A corresponding button ( Action element) in the toolbar must
be defined in M/Workbench in the file \\Configuration\ui
\default.editor.layout.xml.

Specify a condition under which the action link should be
visible in the user editor. The configuration of conditions is
described at Section 10.1, “Document logic”

A script to be executed is stored here as a JavaScript
expression. Access to the $context object is possible in the
script.

Visible when

Action script

17.10 Properties of the Guide folder
element

The Guide folder element is displayed in the Guide section of the user editor. It is used to group
action and content links that fit together thematically. You have the following setting options for
this in the User interaction area in Content Hub:

Text editing with M/TEXT TONIC Content Hub 6.26

53

User interactions

Property

ID

Parent guide entry ID

Name

Note text

Visible when

Property Description

Enter a unique identification here. This can be referenced by
action and content links as well as by other guide folders in the
ID parent guide entry property.

Here you can specify the ID of a guide folder in order to insert
"Guide folder A" into "Guide folder B". The specification allows
you to insert guide folders into other guide folders that are
not defined in the same user interaction but are present in
the document. If the specified "Guide folder B" is not present
in the document, the display is ignored and "Guide folder
A" is displayed alone. The specification is not necessary if
guide folder A is already inserted in guide folder B in the user
interaction.

The name entered here is displayed in the user editor for the
guide folder.

The hint text entered here is displayed in the user editor under
the guide folder.

Specify a condition under which the guide folder should be
visible in the user editor. The configuration of conditions is
described at Section 10.1, “Document logic”.

17.11 Test templates

To test the display and function of the user interaction elements of a document template, the
TONIC user editor can be opened directly from the Content Hub.

1.

In the toolbar, click on Test → Interactive editing (editor).

2.

The TONIC user editor opens. The current test data situation is used.

You can test the template in the user editor.

17.12 Assigning dynamic values to
interactive fields

Some of the properties in the user interaction area can be assigned dynamic values from data
model nodes. The following applies: The entered value is interpreted as a string. You can also
dynamize the value by accessing data model nodes or metadata nodes using the $ syntax. A
space or two dots mark the end of the data model node.

Example of the dynamic title of an action link:

Text editing with M/TEXT TONIC Content Hub 6.26

54

User interactions

Dokument an $Customer.Name.. senden

This syntax can be used for dynamization:

• in the ID property linked content element of content links

• in the ID property parent field group of fields in the data entry area

• in the IDs of all elements

• in the name of elements in the area of the guide and the data input area

Text editing with M/TEXT TONIC Content Hub 6.26

55

18. Modification rights in M/TEXT
TONIC Content Hub

18.1 Modification rights

In M/TEXT TONIC Content Hub, you can create permissions for users of the M/TEXT TONIC user
editor.

An authorization entry defines for a user role which editing operations are permitted or
prohibited for the elements contained in a part. The following operations are available:

• INPUT: Editing of data fields that have been added to the data input area by the part or are

contained in the part as inplace-editable data fields.

• EDIT: Editing (modification, deletion, addition) of content.

Authorization entries can be defined as permitting (Allowed) or prohibiting (Denied) entries. The
setting is inherited by all child elements of the part. If there are several definitions for change
rights at one point in the document because several parts are nested within one another, the
"closest" definition applies. Change rights can also be configured on the document element.

If a user has both permissive and denial rights to a part due to several roles assigned to them,
the denial has priority.

18.2 Create modification rights

1.

To create change rights for an element of the document, focus on the element in the
structure tree and select the following in the context menu Insert → Logic → Modification
rights.

2.

The system then creates a part around the focused element and sets the focus in the Change
rights area. Continue with the adjustment of the Allow and Deny change rights.

Text editing with M/TEXT TONIC Content Hub 6.26

56

Modification rights in M/TEXT TONIC Content Hub

3.

4.

5.

6.

To adjust the change rights for a part, focus on the part in the structure tree and open the
Logic area.

There you will find a list for Permitted and Denied under Change rights. Add user roles that are
defined in M/USER to these lists using the Add button.

Then specify whether the members of this role should have INPUT or EDIT rights for the
part. The EDIT and INPUT rights are initially set to Not set. To change this, click in the field and
uncheck the checkbox.

To add or deny change rights for another role, click on the Add button in the corresponding
list. This adds another line to the list.

7.

In the Apply if column, you can define conditions under which the created change right
applies (e.g. a text may only be changed if the document has a certain status).

You have assigned modification rights for the M/TEXT TONIC user editor.

Text editing with M/TEXT TONIC Content Hub 6.26

57

19. Comments

19.1 Comments

M/TEXT TONIC Content Hub supports todo and fixme markers. The markers make it easier to
work on templates and models by highlighting places where changes still need to be made. They
are searchable in the structure tree. They do not generate any visual output in the document.

19.2 Insert comments

1.

2.

In the structure tree, open the context menu Insert → Comment.

Set the comment type, priority and comment text on the right-hand side of the screen under
Properties - Comment.

You have created a comment for yourself or other editors.

Text editing with M/TEXT TONIC Content Hub 6.26

58

20. Working with clients

20.1 The concept of working with clients

The Content Hub user can work for different clients (also known as tenants). Several tenants
share the same resources (such as templates). However, individual elements can be kept client-
specific. For example, the sender bar can be customized for a client North.

Technically, the client-specific resource is saved in a fragment project so that the resource in the
root directory remains unchanged. Before making a client-specific change, the Content Hub user
must select the client for which they are working.

Changes are automatically saved in the appropriate fragment project. If the fragment project
does not yet exist in the Project Explorer, it is created automatically by the system. If the
fragment project exists, but not the changed resource (e.g. a model), it is created or saved in the
fragment project. Fragment projects have the same name as the master project and also have
the name of the client in square brackets.

20.2 Working for different clients

You can customize parts of resources for different clients.

1.

In the Content Hub Editor, select the client for which you want to customize the template in
the toolbar.

2.

If you make changes, these are automatically saved in the appropriate fragment project. If
the fragment project or the resource in it does not yet exist in the project explorer, it will be
created automatically by the system.

Text editing with M/TEXT TONIC Content Hub 6.26

59

Working with clients

You have made changes that only apply to the client.

20.3 Create client-specific graphics

Graphics can also be created on a client-specific basis, e.g. for client-specific logos.

1. Click on the graphic that is to be client-specific and select Select graphic.

2. A dialog is called up.

Under Open, select the client-specific graphic from the file system. The resource name
indicates the name under which the graphic is saved in the workspace.1

3.

In the directory tree, select the graphic in the client-specific fragment project in which it is to
be inserted.

4.

Then click Upload to save the graphic for the selected client in the workspace.

1In the case of client-specific graphics, the resource name should match the name of the graphic in the master project. In
this way, the model in the master project accesses the client-specific graphic when a document is created for the client.

Text editing with M/TEXT TONIC Content Hub 6.26

60

Working with clients

5. Due to the relative URL to the graphic and the identical name, the template or model now
automatically references the correct file in the fragment project. You can close the dialog.

You have customized a graphic for a specific client.

Text editing with M/TEXT TONIC Content Hub 6.26

61

21. Working with (feature) branches

21.1 (Feature) Branches

The changes you make in Content Hub are stored in a version management system after
publication. A popular way of working in version management systems is to work with feature
branches, where a separate "branch" is created for each new function or change to the resources
in order to work on the new functions in isolation. This way of working is supported by Content
Hub.

If users work with branches, the blocking of resources that have been edited in the Content Hub
only applies within a branch. This means that two different users can work on the same resource
as long as they have selected different branches.

21.2 Working with (feature) branches

You can store the changes you make in a specially designated branch in your version
management system.

1. When working in this way, select the branch you want to make changes to under Branches

before you start working in Content Hub. Depending on the configuration, first select the
corresponding repository. Click on Branches in the Projects area to select a branch.

2.

Select the repository for which you want to change the branch. You can view the projects in
the repository by clicking on the arrow in the dialog in front of the repository.

3. Now select the (feature) branch you want to work on. You will see the information on the last

commit to the branch.

Text editing with M/TEXT TONIC Content Hub 6.26

62

Working with (feature) branches

4.

5.

The resources from the selected branch are now loaded into the Structure area of the
Content Hub user interface.

To permanently display the branch you are currently working on, go to the menu and select
Project repository/Display branch.

You can now work on different branches of your version management system.

Text editing with M/TEXT TONIC Content Hub 6.26

63

22. Troubleshooting

22.1 Delete empty folders

It can happen that seemingly empty folders in Content Hub cannot be deleted by the user.

This is due to so-called overlay files that are stored in them.

The behavior can be adjusted by an administrator as described in the manual 'M/TEXT TONIC
Content Hub - Installation and Configuration'.

22.2 Updating the in-memory workspace

There are cases in which the workspace/workspace visible in Content Hub does not meet
expectations

This may be because the in-memory workspace on the connected server is not updated.

A function for reloading the workspace is available for debugging purposes. Hold down the Shift
key and click on the three vertically arranged dots in the Project Explorer menu and Refresh
server workspace. This updates the workspace on the connected server.

In a cluster environment, this function currently only updates the workspace on the
server node that is processing the request.

Text editing with M/TEXT TONIC Content Hub 6.26

64

