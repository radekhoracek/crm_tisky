Serie M/ 6.26

User manual

M/TEXT TONIC User interface

This manual was released at 23.04.2026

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
1.1. New features in Release 6.26 ...................................................................................... 1
2. The M/TEXT TONIC user editor .............................................................................................. 2
2.1.  Introduction ................................................................................................................ 2
2.2.  Accessibility ................................................................................................................. 3
3. Interface M/TEXT TONIC User editor ...................................................................................... 4
3.1. Standard interface ...................................................................................................... 4
3.2.  User  interface ............................................................................................................. 4
3.3.  Toolbar ....................................................................................................................... 6
3.4.  The  Control  area ......................................................................................................... 6
3.5.  The  tab  Guide ............................................................................................................. 7
3.6.  Notifications ................................................................................................................ 8
3.7.  The  Data  tab ............................................................................................................... 8
3.8.  The  Navigator  tab ....................................................................................................... 9
3.9.  The  Notes  tab ............................................................................................................. 9
3.10. The Language tab ................................................................................................... 11
3.11.  The  editor ............................................................................................................... 12
3.12.  Models .................................................................................................................... 13
3.13.  The  rulers ............................................................................................................... 13
3.14. The properties area ................................................................................................ 14
3.15. The Document tab .................................................................................................. 14
3.16.  The  Table  tab .......................................................................................................... 15
3.17.  The  tab  Cell ............................................................................................................. 16
3.18.  The  Text  tab ............................................................................................................ 17
3.19. The attachment tab ................................................................................................ 19
4. Using the M/TEXT TONIC user editor ................................................................................... 20
4.1. Switch on accessibility support ................................................................................. 20
4.2. Use spelling correction in the Editor area ................................................................. 20
4.3. Request dictionary inclusion ..................................................................................... 21
4.4. Edit dictionary inclusion request ............................................................................... 22
4.5. Revoke dictionary inclusion request .......................................................................... 23
4.6. Check and correct language ...................................................................................... 24
4.7. Filtering in the Data tab ............................................................................................ 25
4.8. Insert line breaks in data values ............................................................................... 26
4.9.  Insert  tables .............................................................................................................. 26
4.10.  Edit  tables ............................................................................................................... 28
4.11. Assign table styles ................................................................................................... 28
4.12. Assign table headers ............................................................................................... 29
4.13. Assign table footers ................................................................................................ 30
4.14. Show and hide areas .............................................................................................. 31
4.15. Create annotations ................................................................................................. 32
4.16. Edit annotations ...................................................................................................... 32
4.17. Answer comments .................................................................................................. 33
4.18.  End  notes ................................................................................................................ 33
4.19. Delete annotations .................................................................................................. 34
4.20. Compare versions of a document ........................................................................... 34
4.21. Restore an older version of a document ................................................................. 36
4.22. Create tab stops in the ruler ................................................................................... 37
4.23. Create indents in the ruler ...................................................................................... 38
4.24. Edit table columns in the ruler ................................................................................ 38
4.25. Inserting models ..................................................................................................... 39
5. Keyboard operability ............................................................................................................ 40
5.1. Keyboard operability in the M/TEXT TONIC user editor ............................................. 40
5.2. Keyboard operability in the Guide tab ...................................................................... 41
5.3. Keyboard operability in the Data tab ........................................................................ 41

M/TEXT TONIC User interface 6.26

iii

Table of Contents

5.4. Keyboard operability in the properties area .............................................................. 42
5.5. Keyboard operability in the toolbar area ................................................................... 42
5.6. Keyboard operability in the Editor area ..................................................................... 43
5.7. Navigation in the Editor area .................................................................................... 43
5.8. Inplace fields in the Editor area ................................................................................ 44
6. Accessible operation ............................................................................................................ 45
6.1. Screen reader support .............................................................................................. 45
6.2. M/TEXT TONIC Add user-specific JAWS scripts for JAWS screen reader support .......... 46

M/TEXT TONIC User interface 6.26

iv

1. What is new?

Our products are continuously improved and developed. All new features, compatibility
notes, improvements and corrections for release 6.26 are documented in the
corresponding ReleaseNotes.

A selection of the most noteworthy changes in M/TEXT TONIC is listed below.

1.1 New features in Release 6.26

• The guide now allows groups of entries to be expanded and collapsed for greater clarity.

• In the Text tab, you can use a new button, Highlight text, to assign a background color to

selected text using a color palette.

• You now have the option to submit requests to add words that have been marked as incorrect/

unknown by the spell checker to the central spelling dictionaries. The suggested words are
submitted to an administrator, who decides whether they will be included to the extension list
for the spell checking dictionaries (see Section 4.3, “Request dictionary inclusion”).

• The editor now supports moving and copying images using drag&drop with the mouse.

• The editor now supports resizing images with the mouse through handlers.

• Editing in-place text fields has been simplified. You can now edit text directly, even if it comes

from a data node. A dialog box opens while you are editing.

• You can now use the keyboard shortcut Alt+B or. Alt+Shift+B to jump to bookmarks, if they

have been created in the document.

• Marker references (e.g., tables of contents or cross-references) are no longer automatically

updated when a marker changes. You can trigger the update via a message in the Guide (see
Section 3.6, “Notifications”).

• When inserting models, you can perform a full-text search across all available models. You can

insert a model from the list of results (see Section 4.25, “Inserting models”).

M/TEXT TONIC User interface 6.26

1

2. The M/TEXT TONIC user editor

2.1 Introduction

The M/TEXT TONIC user editor is implemented as a browser-based HTML5 application. It offers
a WYSIWYG editor and a clear design. The user editor can be configured in M/Workbench so that
only the required editing elements are listed for each individual customer. It therefore offers
optimum adaptation to special work situations and tasks. The user editor can be operated via
the keyboard.

Figure 2.1. The user editor

Related topics:

Section 2.2, “Accessibility”

Section 3.2, “User interface”

M/TEXT TONIC User interface 6.26

2

The M/TEXT TONIC user editor

2.2 Accessibility

The M/TEXT TONIC user editor is accessible. As it can be operated entirely via the keyboard,
visually impaired people can navigate in the user editor without restriction and fill and design
the document with additional content. The user editor supports the use of assistive technologies
such as screen readers, a Braille display and magnification software.

Related topics:

Section 4.1, “Switch on accessibility support”

Section 6.1, “Screen reader support”

Section 6.2, “M/TEXT TONIC Add user-specific JAWS scripts for JAWS screen reader
support”

M/TEXT TONIC User interface 6.26

3

3. Interface M/TEXT TONIC User
editor

3.1 Standard interface

In the standard interface, templates for creating documents are offered and existing documents
can be viewed. Documents assigned to the respective user or group for editing are displayed in a
personal and a group mailbox.

After logging in, the interface for selecting a template appears:

Click on the description of the template to highlight it. Details are then displayed in the lower
area. Here, the template can be marked as a favorite using the star to the left of the name. Data
sources for use in the template can be specified. Metadata for the template is displayed, as
well as a preview graphic if a graphic has been defined for this in M/Workbench or generated in
M/TEXT TONICContent Hub.

Click on the name of the template to open it in the editor.

Related topics:

Section 3.2, “User interface”

3.2 User interface

The user editor is the central tool for end users to interactively create and edit documents in
M/TEXT TONIC. It is an HTML5 application and enables editing in WYSIWYG mode.

M/TEXT TONIC User interface 6.26

4

Interface M/TEXT TONIC User editor

The user editor is divided into the following areas:

1.

2.

3.

4.

Toolbar

Control, with tabs for user guidance and text quality:

• Guide and Data

• Navigator

• Language

• Annotations

• Insert model

Editor

Properties, with the tabs:

• Document (always visible)

• Table

• Cell

• Text

• Barcode

• Image

Related topics:

Section 3.1, “Standard interface”

Section 3.3, “Toolbar”

Section 3.4, “The Control area”

M/TEXT TONIC User interface 6.26

5

Interface M/TEXT TONIC User editor

Section 3.11, “The editor”

Section 3.14, “The properties area”

3.3 Toolbar

The toolbar is located at the top of the user editor.

Various actions can be carried out in the document here, such as

• saving and closing the document

• inserting models or attachments,

• inserting additional resources or tables into the document,

• print output options,

• scaling the document

• and changing paragraph styles.

These functions can also be called up via the context menu and are possible depending on the
user's permissions.

Related topics:

Section 3.2, “User interface”

Section 4.9, “Insert tables”

Section 5.5, “Keyboard operability in the toolbar area”

3.4 The Control area

The Control area is located on the left-hand side of the M/TEXT TONIC user editor. It consists of
various tabs, such as the Guide tab. The following tabs are available in the user editor:

• Guide and Data

• Navigator

• Notes

• Language tab

• Insert model

Related topics:

Section 3.2, “User interface”

Section 3.5, “The tab Guide”

Section 3.7, “The Data tab”

M/TEXT TONIC User interface 6.26

6

Interface M/TEXT TONIC User editor

Section 3.8, “The Navigator tab”

Section 3.9, “The Notes tab”

Section 3.10, “The Language tab”

Section 4.14, “Show and hide areas”

Section 5.2, “Keyboard operability in the Guide tab”

Section 4.25, “Inserting models”

3.5 The tab Guide

The guide leads the user through the document, e.g. by targeting relevant text passages or
missing data entries. It is divided into individual points which, when clicked on, lead to the
corresponding element. If necessary entries are missing, they are displayed here.

There is a checkbox for each guide entry. The respective processing status (unprocessed, clicked)
is marked accordingly via this checkbox. The marking can also be set or removed separately.
It has no influence on whether the document can be completed, but only provides a better
overview.

Please note that inserting a model into the document can add further guide entries or
data entry fields, as the contents of the Guide and Data areas can be defined both on
templates and on models.

Accessibility properties: Relevant data entry fields and text passages can be targeted
in the Guide tab. This eliminates the need to manually search for the relevant places in
the document.

M/TEXT TONIC User interface 6.26

7

Interface M/TEXT TONIC User editor

Related topics:

Section 3.2, “User interface”

Section 3.4, “The Control area”

Section 3.7, “The Data tab”

Section 4.7, “Filtering in the Data tab”

Section 4.8, “Insert line breaks in data values”

Section 4.14, “Show and hide areas”

3.6 Notifications

Notifications are displayed at the top of the Control area. These can be error messages, notices
of missing data, or update notices.

• Notification Document processing required: Click on the message to see details.

• Notification You have changed the marker content. Please click this button to update the

references.: Markers contain text passages that can be output elsewhere in the document. For
example, the headings of the terms and conditions can appear in a table of contents. If you
change the content of a marker (e.g., a heading), this notification appears. For performance
reasons, the marker references (e.g., the table of contents) are only updated when you click on
the notification. When you print the document, all references are updated automatically.

Related topics:

Section 3.5, “The tab Guide”

3.7 The Data tab

The Data tab is located below the Guide tab. Data from business applications, for example, can
be checked and changed here.

Please note that inserting a model into the document can add further guide entries or
data input fields, as the contents of the Guide and Data areas can be defined both on
templates and on models.

Accessibility properties: The data input area makes document editing easier,
especially for visually impaired applications. As all required data can be checked and
changed centrally at this point, there is no need to search for data input fields in the
document.

Related topics:

Section 3.4, “The Control area”

Section 3.5, “The tab Guide”

Section 4.7, “Filtering in the Data tab”

Section 4.8, “Insert line breaks in data values”

M/TEXT TONIC User interface 6.26

8

Interface M/TEXT TONIC User editor

Section 4.14, “Show and hide areas”

Section 5.3, “Keyboard operability in the Data tab”

3.8 The Navigator tab

The Navigator tab is located on the left-hand side of the user editor next to the Guide tab. Data
from business applications, for example, can be checked and changed here.

The Navigator provides an overview of the pages in the document. It offers the option of
jumping directly to pages. Depending on the permission, attachments can be added to and
deleted from the document in the Navigator.

Related topics:

Section 3.2, “User interface”

Section 3.4, “The Control area”

Section 4.14, “Show and hide areas”

3.9 The Notes tab

In the Annotations tab, you can leave annotations on the document that can be read,
commented on and closed/resolved by subsequent users. The annotations are not usually
transferred to the final document that is sent to the customer. However, they can be read and
processed when the document is rendered.

M/TEXT TONIC User interface 6.26

9

Interface M/TEXT TONIC User editor

A comment can become a discussion thread by creating replies to it. The replies are arranged
below the comment and can themselves be replied to. As long as a comment or reply has not
been replied to, it can be changed or deleted by the creator.

If the Annotations tab is activated, the referenced texts in the document are highlighted in color.
The annotations and the referenced texts are linked to each other. If an annotation is activated,
the associated text is focused and vice versa. The first time the Annotations tab is activated
after opening the editor, the most recent annotation is focused.

The following rules apply to the creation of annotations:

• Annotations are possible for texts, images and entire models that have been inserted into the

document in the sense of free text input.

• Annotations for parts of a model are not possible. Instead, the comment is extended to the

entire model call or model content.

• Annotations are only possible if you have been assigned an annotation right for the area.

Existing open annotations in a document are displayed in the Annotations tab with a number,
as shown in the following graphic.

The following example shows the view of the Annotations tab with an annotation:

Related topics::

Section 3.2, “User interface”

Section 3.4, “The Control area”

Section 3.12, “Models”

Section 4.14, “Show and hide areas”

M/TEXT TONIC User interface 6.26

10

Interface M/TEXT TONIC User editor

Section 4.15, “Create annotations”

Section 4.16, “Edit annotations”

Section 4.17, “Answer comments”

Section 4.18, “End notes”

Section 4.19, “Delete annotations”

3.10 The Language tab

The Language tab in the user editor displays the results of the semantic text analysis and
grammar check provided by a connected engine. Depending on the engine, different information
is displayed.

You receive an overview of grammatical errors, suggestions for improvement and comments,
each with a category, description, suggested corrections and details of the reporting engine.

The underlines generated in the editor area are not transferred to the finished document. Entries
are only generated for texts for which you have editing rights. The suggested corrections can be
transferred directly into the document.

Related topics:

Section 3.2, “User interface”

Section 3.4, “The Control area”

Section 4.2, “Use spelling correction in the Editor area”

Section 4.6, “Check and correct language”

M/TEXT TONIC User interface 6.26

11

Interface M/TEXT TONIC User editor

Section 4.14, “Show and hide areas”

3.11 The editor

The WYSIWYG editor is located in the middle of the user editor, in which the document is
displayed in its current editing status. Data can also be entered directly in the editor in some
cases. In addition, content can be inserted into the document and style properties can be
changed at designated points. Attachments can be added to the document by dragging and
dropping them into the editor, if you have permission to do so.

The left-hand side of the editor displays which parts of the document can be edited manually.
There are three colors for this:

• dark gray - you have editing rights

• red - you have editing rights and the paragraph is focused

• light gray - you do not have editing rights, but users with a different role have editing rights

In the texts in the editor, spelling or typing errors and grammatical errors are underlined. In
some cases, you will receive correction suggestions via the context menu.

You have the option to submit requests to add words that have been marked as incorrect/
unknown by the spell checker to the central spelling dictionaries. The suggested words are
submitted to an administrator, who decides whether they will be included to the extension list
for the spell checking dictionaries (see Section 4.3, “Request dictionary inclusion”)

Models that you insert directly after the letter salutation usually begin automatically
with a lowercase letter. This is due to the preconfigured lower case at this point.
However, if you make manual changes to the text directly after the letter salutation,
these are not automatically written in lower case.

M/TEXT TONIC User interface 6.26

12

Interface M/TEXT TONIC User editor

Related topics:

Section 3.2, “User interface”

Section 3.13, “The rulers”

Section 4.1, “Switch on accessibility support”

Section 4.9, “Insert tables”

Section 4.25, “Inserting models”

Section 5.6, “Keyboard operability in the Editor area”

Section 5.7, “Navigation in the Editor area”

Section 5.8, “Inplace fields in the Editor area”

3.12 Models

Models in M/TEXT TONIC are generic reusable components in M/TEXT templates that can consist
of text, graphics, dialogs for user input, external program calls and/or program logic. Without
logic, it is a plain text model or text model.

In M/TEXT TONIC, prepared models can be loaded directly into the document using the # hash
key.

When models are inserted into a document, the name of the model is displayed in the editor.

Not every model can be inserted at any position in the document. If a model cannot
be inserted, a message is displayed next to the corresponding model or read out by a
screen reader.

Related topics:

Section 3.2, “User interface”

Section 3.11, “The editor”

3.13 The rulers

A horizontal and a vertical ruler are available in the editor area. The vertical ruler is purely
informative, the horizontal ruler can be used to control the following:

• Tabs: You can choose between tab stop left (

 ), tab stop right (

 ), tab stop decimal (

 )

and tab stop centered (

 ).

• Indents: The markings on the horizontal ruler can be used to set the total left/right indent (

 ) and the indent of the first line (

 ) of a paragraph or a table cell can be determined.

• Table columns: The markings on the horizontal ruler can be used to change the width of table

columns (

 ) can be changed.

M/TEXT TONIC User interface 6.26

13

Interface M/TEXT TONIC User editor

Related topics:

Section 3.11, “The editor”

Section 4.22, “Create tab stops in the ruler”

Section 4.23, “Create indents in the ruler”

Section 4.24, “Edit table columns in the ruler”

3.14 The properties area

The properties area is located on the right-hand side of the M/TEXT TONIC user editor. It consists
of various tabs, such as the Document tab. Other tabs are displayed depending on the context.
The following tabs are available in the user editor:

• Document (always visible)

• Text

• Table

• Cell

• Attachment

• Barcode

• Image

Related topics:

Section 3.2, “User interface”

Section 3.15, “The Document tab”

Section 3.16, “The Table tab”

Section 3.17, “The tab Cell”

Section 3.18, “The Text tab”

Section 3.19, “The attachment tab”

Section 4.14, “Show and hide areas”

Section 5.4, “Keyboard operability in the properties area”

3.15 The Document tab

The Document tab displays detailed information about the document regarding output,
signatures, metadata and versions. Different versions of a document can be compared with
each other via the Versions area. Further information on this can be found in the section
"Versioning documents in M/TEXT TONIC" in the manual 'Ressource management in Serie M/'.

M/TEXT TONIC User interface 6.26

14

Interface M/TEXT TONIC User editor

Related topics:

Section 3.2, “User interface”

Section 4.14, “Show and hide areas”

3.16 The Table tab

In the Table tab, you can assign table styles and add table headers and table footers.

M/TEXT TONIC User interface 6.26

15

Interface M/TEXT TONIC User editor

Related topics:

Section 3.2, “User interface”

Section 4.9, “Insert tables”

Section 4.10, “Edit tables”

Section 4.11, “Assign table styles”

Section 4.12, “Assign table headers”

Section 4.13, “Assign table footers”

Section 4.14, “Show and hide areas”

Section 4.24, “Edit table columns in the ruler”

3.17 The tab Cell

You can configure the properties of cells in the Cell tab.

M/TEXT TONIC User interface 6.26

16

Interface M/TEXT TONIC User editor

Related topics:

Section 3.2, “User interface”

Section 3.16, “The Table tab”

Section 4.9, “Insert tables”

Section 4.14, “Show and hide areas”

Section 4.24, “Edit table columns in the ruler”

3.18 The Text tab

The Text tab contains the style design area. Focused elements can be customized here in the
WYSIWYG editor. The area is only available if the properties of the focused element can be
changed. The editing options are divided into different categories, e.g. font and alignment. Text
marked in the editor can be defined as a hyperlink here. Predefined paragraph or text styles can
also be selected.

Paragraph styles affect the entire paragraph, text styles only affect the selected text. The number
of styles is limited when you tap on the style selection. For example, if you type an "H" as the first
letter in the style selection, only styles beginning with the letter "H" will be displayed. You can
also select No style to cancel a style selection.

The Language & Spelling category is also located here. The language to be checked can be set
and a spell check of the document can be carried out.

M/TEXT TONIC User interface 6.26

17

Interface M/TEXT TONIC User editor

Accessibility properties: Focused elements can be provided with styles in the Text
tab. Only those style properties that can be changed are listed in a context-sensitive
manner. In addition, the number of available options can be further reduced using
the central editor configuration, which makes navigation easier. In extreme cases, all
possible paragraph styles can be predefined in templates, simplifying the selection of
styles as much as possible.

Related topics:

Section 3.2, “User interface”

Section 4.2, “Use spelling correction in the Editor area”

Section 4.6, “Check and correct language”

Section 4.14, “Show and hide areas”

Section 4.22, “Create tab stops in the ruler”

M/TEXT TONIC User interface 6.26

18

Interface M/TEXT TONIC User editor

3.19 The attachment tab

You can configure page areas, size and alignment of attachments in the Attachment tab.

Related topics:

Section 3.2, “User interface”

Section 4.14, “Show and hide areas”

M/TEXT TONIC User interface 6.26

19

4. Using the M/TEXT TONIC user
editor

4.1 Switch on accessibility support

To enable accessibility support, perform the following steps when opening the first document:

1.

Log in to the M/TEXT TONIC editor.

2. Press the shortcut Ctrl+Alt+Z.

3.

In the Accessibility settings dialog, activate the Enable speech output support function

4. By clicking on the Enable Braille support function, this can now also be activated.

5. Confirm the desired settings with OK.

You have switched on accessibility support for speech support and Braille support. The setting is
saved individually for each user and reused when opening further documents.

Related topics:

Section 2.2, “Accessibility”

Section 6.1, “Screen reader support”

Section 6.2, “M/TEXT TONIC Add user-specific JAWS scripts for JAWS screen reader
support”

4.2 Use spelling correction in the Editor
area

To correct typing or spelling errors, proceed as follows:

1.

In the editor, place the cursor in an underlined word that the system recognizes as incorrect.

2. Open the context menu (left-click or use the shortcut Shift+F10 ).

3.

Select an entry by clicking with the mouse or navigate through the list using the up and
down arrow keys and confirm a suggested correction or the Ignore here option by pressing
the Enter key.

M/TEXT TONIC User interface 6.26

20

Using the M/TEXT TONIC user editor

In Browse mode, you can also use the W key to go directly to the next spelling error.

Related topics:

Section 3.10, “The Language tab”

Section 3.18, “The Text tab”

Section 4.6, “Check and correct language”

4.3 Request dictionary inclusion

To request a dictionary inclusion, proceed as follows:

1. Place the mouse pointer on a word marked as “incorrect” or “unknown.” It is indicated by a

red dotted line below the word..

2.

Select the entry Request dictionary inclusion from the context menu..

3.

Enter your comments on the dictionary entry in the following dialog box.

If necessary, mark the check box to request dictionary inclusion for all languages.

M/TEXT TONIC User interface 6.26

21

Using the M/TEXT TONIC user editor

4. Click on Request dictionary inclusion.

The suggested word is submitted to an administrator. The administrator decides whether it
will be included in the expansion list for the spelling dictionaries.

Until this decision is made, a turquoise dotted line appears below the word.

Related topics:

Section 3.11, “The editor”

Section 4.4, “Edit dictionary inclusion request”

Section 4.5, “Revoke dictionary inclusion request”

4.4 Edit dictionary inclusion request

Only the user who created the inclusion request can edit it.

To process the request for dictionary inclusion, proceed as follows:

1. Move the mouse pointer over a word you have requested to be included to the dictionary.

2.

Select the Edit dictionary inclusion request entry from the context menu..

M/TEXT TONIC User interface 6.26

22

Using the M/TEXT TONIC user editor

3.

In the following dialog box, you can edit the comment and change the checkbox Edit
dictionary inclusion request for all languages.

4. Click on Edit dictionary inclusion request.

The edited request is submitted to the administrator in edited form. The administrator
decides whether the requested word will be added to the extension list for the spelling
dictionaries.

Until this decision is made, a turquoise dotted line appears below the word.

Related topics:

Section 3.11, “The editor”

Section 4.3, “Request dictionary inclusion”

Section 4.5, “Revoke dictionary inclusion request”

4.5 Revoke dictionary inclusion request

Only the user who created the inclusion request can revoke it.

To revoke a dictionary inclusion request, proceed as follows:

1. Move the mouse pointer over a word that you have previously requested to be included in

the dictionary.

2.

3.

Select the entry Revoke dictionary inclusion request entry from the context menu.

If necessary, mark the checkbox Revoke dictionary inclusion request for all languages.

M/TEXT TONIC User interface 6.26

23

Using the M/TEXT TONIC user editor

4. Confirm by clicking Yes.

You have successfully revoked the request for dictionary inclusion.

In the editor area, the color of the dotted line under the word changes to red.

Related topics:

Section 3.11, “The editor”

Section 4.3, “Request dictionary inclusion”

Section 4.4, “Edit dictionary inclusion request”

4.6 Check and correct language

To check and correct the language, proceed as follows:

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

You have checked and corrected the language.

M/TEXT TONIC User interface 6.26

24

Using the M/TEXT TONIC user editor

Related topics:

Section 3.2, “User interface”

Section 3.10, “The Language tab”

Section 4.2, “Use spelling correction in the Editor area”

Section 4.14, “Show and hide areas”

4.7 Filtering in the Data tab

Data can be filtered and displayed in the Data tab for a better overview. There are two options
for this.

Some guide entries can restrict the data in the Data tab:

1. Click on a guide entry to restrict the Datatab.

This is implemented via the filter bar in the Data tab.

2. Delete the filter using the cross symbol in the filter bar to display the complete Data tab

again.

The data in the Data tab is displayed in full again.

M/TEXT TONIC User interface 6.26

25

Using the M/TEXT TONIC user editor

Filter via the filter bar in the Data tab:

1.

Enter text in the filter bar to filter by.

2. Delete the filter using the cross symbol in the filter bar to display the complete Data tab

again.

The data in the Data tab is displayed in full again.

Related topics:

Section 3.5, “The tab Guide”

Section 3.7, “The Data tab”

4.8 Insert line breaks in data values

In some cases it is necessary to create a line break within a data value, for example to increase
readability or to enable certain formatting.

1. Position the cursor at the point in the data entry field where the line break is to be inserted.

2. Print Shift+Enterto insert a line break.

The inserted line break is shown in the data entry field by an arrow (↵).

Related topics:

Section 3.5, “The tab Guide”

Section 3.7, “The Data tab”

4.9 Insert tables

There are two ways to insert tables in the M/TEXT TONIC user editor.

Inserting a table via the toolbar:

1. Click on the Table entry in the toolbar.

2. Use the tile field to select the size of the table.

M/TEXT TONIC User interface 6.26

26

Using the M/TEXT TONIC user editor

You have created a table in the document via the toolbar.

Further setting options can be found in the Properties area, in the Table and Cell tabs.

Insert a table via the context menu:

1. Place the cursor in the document at the desired position

2.

In the context menu, select Insert table

3.

Specify the size of the table.

4. Confirm with the Insert table button.

You have created a table in the document via the context menu.

Related topics:

Section 3.3, “Toolbar”

Section 3.16, “The Table tab”

Section 4.10, “Edit tables”

Section 4.11, “Assign table styles”

Section 4.12, “Assign table headers”

Section 4.13, “Assign table footers”

Section 4.24, “Edit table columns in the ruler”

M/TEXT TONIC User interface 6.26

27

Using the M/TEXT TONIC user editor

4.10 Edit tables

In tables, rows and columns can be added, joined, moved and deleted. For example, to add
another column to the right of the active cell, proceed as follows:

1.

2.

In the editor, click in a cell to the left of the column you want to add.

In the context menu, select Column → Insert then.

You have created a column to the right of the active cell.

Related topics:

Section 3.16, “The Table tab”

Section 4.9, “Insert tables”

Section 4.11, “Assign table styles”

Section 4.12, “Assign table headers”

Section 4.13, “Assign table footers”

Section 4.24, “Edit table columns in the ruler”

4.11 Assign table styles

To assign table styles in the M/TEXT TONIC user editor, proceed as follows:

1. Place the cursor within the table.

2.

In the Table properties area, select the desired table style.

You have assigned a table style.

Related topics:

Section 3.16, “The Table tab”

Section 4.9, “Insert tables”

Section 4.10, “Edit tables”

M/TEXT TONIC User interface 6.26

28

Using the M/TEXT TONIC user editor

Section 4.12, “Assign table headers”

Section 4.13, “Assign table footers”

Section 4.24, “Edit table columns in the ruler”

4.12 Assign table headers

To create table headers, proceed as follows:

1. Place the cursor within the table.

2.

The Table tab with the Table headers section appears in the Properties area. Click on the
Add button there.

3.

Enter the desired number of rows.

4.

Specify the occurrence of the table headers.

You have created a table header.

M/TEXT TONIC User interface 6.26

29

Using the M/TEXT TONIC user editor

Related topics:

Section 3.14, “The properties area”

Section 3.16, “The Table tab”

Section 4.9, “Insert tables”

Section 4.10, “Edit tables”

Section 4.11, “Assign table styles”

Section 4.13, “Assign table footers”

Section 4.24, “Edit table columns in the ruler”

4.13 Assign table footers

To create table footers, proceed as follows:

1. Place the cursor within the table in the editor.

2.

The Table tab with the Table footer section appears in the Properties area. Click on the Add
button there.

3.

Enter the desired number of rows.

M/TEXT TONIC User interface 6.26

30

Using the M/TEXT TONIC user editor

4.

Specify the occurrence of the table footer.

You have assigned a table footer.

Related topics:

Section 3.14, “The properties area”

Section 3.16, “The Table tab”

Section 4.9, “Insert tables”

Section 4.10, “Edit tables”

Section 4.12, “Assign table headers”

Section 4.24, “Edit table columns in the ruler”

4.14 Show and hide areas

The areas and tabs in the user editor can be shown and hidden.

1.

2.

3.

Close the areas in the left and right window area using the close symbol (
right.

 ) at the top

Click on the arrow symbol on the left edge of the window

 to show the guide tabs again.

Click on the arrow symbol on the right-hand side of the window
tab again.

 to show the properties

You have hidden and unhidden the areas in the user editor.

Related topics:

Section 3.2, “User interface”

M/TEXT TONIC User interface 6.26

31

Using the M/TEXT TONIC user editor

Section 3.4, “The Control area”

Section 3.14, “The properties area”

4.15 Create annotations

You can create new annotations in the Annotations tab as follows:

1. Activate the Annotations tab.

2.

In the editor, select the element that is to receive an annotation (e.g. text, image or entire
model).

3. Click the New annotation button.

Annotations are only possible if you have been assigned an annotation right for the
area.

4. Write the annotation text and save the annotation by clicking Add. (The text that is selected

in the editor at the time of adding is enclosed by the annotation).

You have created a new annotation.

Related topics:

Section 3.2, “User interface”

Section 3.9, “The Notes tab”

Section 4.14, “Show and hide areas”

Section 4.17, “Answer comments”

Section 4.16, “Edit annotations”

Section 4.18, “End notes”

Section 4.19, “Delete annotations”

4.16 Edit annotations

Editing self-created annotations in the Annotations tab.

1.

Select the desired annotation in the Annotations tab.

2. Click on the Edit annotation icon

 .

3. Change the text of the annotation.

M/TEXT TONIC User interface 6.26

32

Using the M/TEXT TONIC user editor

4.

Finish editing with the Edit button.

You have edited the annotation.

Related topics:

Section 3.9, “The Notes tab”

Section 4.15, “Create annotations”

Section 4.17, “Answer comments”

Section 4.18, “End notes”

Section 4.19, “Delete annotations”

4.17 Answer comments

Reply to annotations in the Annotations tab.

1.

Select the desired annotation in the Annotations tab.

2. Click on the Reply to annotation icon

 .

3. Create a reply in the text field.

4.

Finish creating the reply by clicking the Add button.

You have created a reply to the annotation.

Related topics:

Section 3.9, “The Notes tab”

Section 4.15, “Create annotations”

Section 4.18, “End notes”

Section 4.19, “Delete annotations”

4.18 End notes

Exit / delete annotations in the Annotations tab.

1.

2.

Select the desired annotation in the Annotations tab.

Click on the End annotation icon

 .

The annotation is grayed out. It is noted in the document metadata that there are no open
annotations in the document. This information can be used to design workflows.

Related topics:

M/TEXT TONIC User interface 6.26

33

Using the M/TEXT TONIC user editor

Section 3.9, “The Notes tab”

Section 4.15, “Create annotations”

Section 4.17, “Answer comments”

Section 4.16, “Edit annotations”

Section 4.19, “Delete annotations”

4.19 Delete annotations

Delete annotations in the Annotations tab.

1.

Select the desired annotation in the Annotations tab. You can only delete annotations that
you have created yourself and that have not yet been answered.

2. Click on the Delete annotation icon

 .

You have deleted the annotation.

Related topics:

Section 3.9, “The Notes tab”

Section 4.15, “Create annotations”

Section 4.16, “Edit annotations”

Section 4.17, “Answer comments”

Section 4.18, “End notes”

4.20 Compare versions of a document

You can view older versions of a document, compare them with other versions, or transfer them
to the editor for further use.

The prerequisite for this is that the document is versioned.

1. Open a document for which older versions have already been saved.

2.

3.

In the Properties area, open the Document tab.

In the Versions section, you will find a list of all older versions of the document.

M/TEXT TONIC User interface 6.26

34

Using the M/TEXT TONIC user editor

4.

Select two of the versions (CTRL+Klick) and select the Compare button.

5. A comparison of the two variants opens in a new tab in read-only mode.

• Texts deleted in the current version are displayed in red and crossed out.

• New texts are shown in green.

• Differences in changes that are not visible in the document (such as annotations) are not

displayed.

M/TEXT TONIC User interface 6.26

35

Using the M/TEXT TONIC user editor

Related topics:

Section 4.21, “Restore an older version of a document”

4.21 Restore an older version of a
document

You can view older versions of a document, compare them with other versions, or transfer them
to the editor for further use.

The prerequisite for this is that the document is versioned.

1. Open a document for which older versions have already been saved.

2.

3.

In the Properties pane, open the Document tab.

In the Versions section, you will find a list of all older versions of the document.

M/TEXT TONIC User interface 6.26

36

Using the M/TEXT TONIC user editor

4.

5.

Select a version from the list and click the button Show.

The older document is displayed in a new tab in read-only mode.

6. Check the version. Do not print it out or send it to M/OMS.

7.

8.

If you want to use the older version instead of the newer one, go back to the original tab,
select the version again, and click the button Load in editor.

Save the document. This saves this version of the document as the current version. A new
version is displayed in the list of versions.

Related topics:

Section 4.20, “Compare versions of a document”

4.22 Create tab stops in the ruler

Create a tab stop in the ruler as follows:

1. Click in the top left-hand corner of the editor area, within the ruler.

Click several times until the desired tab stop symbol is displayed:

• Tab stop left (

 )

• Tab stop right (

 )

• Tab stop decimal (

 )

• Tab stop centered (

 )

2.

Left-click on the horizontal ruler to insert the tab stop.

M/TEXT TONIC User interface 6.26

37

Using the M/TEXT TONIC user editor

3. Use drag & drop to move the symbol to the desired position. To remove a tab stop, drag it

outside the ruler.

You have now learned how to create tab stops in the horizontal ruler.

Related topics:

Section 3.11, “The editor”

Section 3.18, “The Text tab”

Section 4.23, “Create indents in the ruler”

Section 4.24, “Edit table columns in the ruler”

4.23 Create indents in the ruler

Markings on the horizontal ruler can be used to determine the left, right and indent of the first
line. To do this, proceed as follows:

Create left indent:

1. Position the cursor in the editor in the desired text area.

2.

 Move the Left indent marker on the horizontal ruler to the desired position.

Set indent for the first line of a paragraph:

1. Position the cursor in the editor in the desired paragraph.

2.

 Move the First line indent marker on the horizontal ruler to the desired position.

Create indent on the right:

1. Position the cursor in the editor in the desired text area.

2.

 Move the Right indent marker on the horizontal ruler to the desired position.

You have now learned how to create indents.

Related topics:

Section 3.11, “The editor”

Section 4.22, “Create tab stops in the ruler”

Section 4.24, “Edit table columns in the ruler”

4.24 Edit table columns in the ruler

To change the size of the table column using the ruler, proceed as follows:

1. Place the cursor in the table in the column to be resized.

2.

 Move the column markers on the horizontal ruler to change the size. You have changed

the size of the table column.

M/TEXT TONIC User interface 6.26

38

Using the M/TEXT TONIC user editor

Related topics:

Section 3.11, “The editor”

Section 4.22, “Create tab stops in the ruler”

Section 4.23, “Create indents in the ruler”

4.25 Inserting models

To insert models in the editor, proceed as follows:

1. Position the cursor in the editor at the position you want to insert and press the # key.

2.

In the model list that appears in the Control area of the Models tab, use the Down and Up
arrow keys to navigate.

A focused model is displayed as a preview in the WYSIWYG editor.

Not every model can be inserted at any position in the document. If a model cannot
be inserted, a message is displayed next to the corresponding model or read out by
a screen reader.

3. Confirm with Enter (to exit the model selection, press Esc).

The model is inserted in the editor and its name is displayed.

You have inserted a model into the document.

As an alternative to the key # You can access the option to insert modules via the context menu
in the Editor area: Insert → Model

You can also perform a full-text search in all available modules in the tab Text search.

For the model text search to work, the reference search must be configured correctly.
For more information, see ' Installation Guide '

Related topics:

Section 3.11, “The editor”

Section 3.12, “Models”

M/TEXT TONIC User interface 6.26

39

5. Keyboard operability

5.1 Keyboard operability in the M/TEXT
TONIC user editor

The editor uses the shortcut Ctrl+Alt+H key combination to open a help dialog that displays all
keyboard shortcuts, divided into individual sections.

Navigation in the user editor takes place in several steps. The first step is to use a shortcut to
specify which of the areas you want to jump to.

If you leave an area of the user editor and then return to the same position, the focus jumps to
the previously focused position.

Navigation within the individual areas is always similar, except in the Editor area:

• Using the Tab key and the shortcut Shift+Tab to navigate to the next or previous element.

• In areas where there are different categories, you can navigate between the categories using

the shortcut Ctrl+Shift+down/up to navigate between the categories.

• You can navigate between different tabs (e.g. Guide and Navigator or Document and Text)

using the shortcut Ctrl+Shift+left/right to navigate.

• Switches are activated with the Enterkey.

• Combo boxes and menus contain a list of possible input values. This list and its various entries

are accessed using the up and down arrow keys.

M/TEXT TONIC User interface 6.26

40

Keyboard operability

• Rotary switches are focused as a whole when they are activated. If the value is to be changed,

one of the up and down arrow keys is used to switch to the switch. The value of the switch can
now be increased using the up and down arrow keys or a new value can be entered directly.

Related topics:

Section 3.11, “The editor”

5.2 Keyboard operability in the Guide tab

The individual guide entries can be accessed using the Tab button. If the guide is exited and
reactivated, the last active entry is focused again. For a better overview, there is a checkbox for
each guide entry. To set or remove the checkmark in a checkbox manually, use the right/left
arrow keys to focus on it and press the Enterkey.

The entries in the guide can be grouped in several levels. When selecting a group entry, the focus
is not on the group, but on the first child element. When using a screen reader, the name of the
parent group element is read out.

Error messages or status information, e.g. about reloading data, are displayed at the top of the
Guide area. These messages can be displayed from the Guide using the shortcut Shift+Tab
above the top guide entry. Pressing the Enter key opens the list of messages, which can be
scrolled through using the Tabor Shift+Tab can be used to navigate. The Enter key leads directly
to the corresponding faulty element.

A screen reader indicates error messages and status information when they occur.

Related topics:

Section 3.5, “The tab Guide”

Section 5.3, “Keyboard operability in the Data tab”

5.3 Keyboard operability in the Data tab

If a date needs to be entered, it can be typed in directly. Alternatively, the downarrow key can be
used to open a date selection in the form of a calendar. In this date selection, you can navigate
between the days and weeks using the arrow keys. With the shortcut Ctrl+Right arrow key
or Ctrl+Left arrow key to jump to the next or previous month. With Ctrl+Up arrow key or
Ctrl+down arrow key to jump to the next or previous year. This behavior also applies to data
entry fields that are located directly in the document(Inplace fields).

Related topics:

Section 3.5, “The tab Guide”

Section 3.7, “The Data tab”

Section 4.7, “Filtering in the Data tab”

Section 4.8, “Insert line breaks in data values”

M/TEXT TONIC User interface 6.26

41

Keyboard operability

5.4 Keyboard operability in the properties
area

The Document and Text tabs are available in the Properties area, as are the Tableand Cell tabs
depending on the context. The left and right arrow keys are used to navigate between the tabs.
The tab is selected using the Enter key, whereupon the focus jumps directly to the first editable
element. To return to the tab selection, press the shortcut Shift+Tab is used.

If the focus is within a tab, the shortcut Ctrl+left/right to navigate between the tabs.

The Text tab consists of several categories (e.g. paragraph style, font, alignment, ...). These
organize the area thematically and each contain several elements. You can navigate between the
elements using Tab and Shift+Tab to navigate between the elements. Some of the categories
can still be expanded. The More or Less button can be activated. The category is then expanded
or reduced using the Enter button.

For quick navigation, the shortcut Ctrl+down/up to navigate directly to the first element of the
next or previous category.

If an area of the document is not released for editing, the properties area is deactivated
and cannot be accessed. A screen reader gives a corresponding message if an attempt
is made to switch to the properties area, although this is not possible.

The colors that are available when selecting a color (e.g. when selecting the font color) can be
configured. The color names that a screen reader reads out can also be configured. If no color
name is preconfigured, the RGB value of the color is announced. A color selection is opened with
the Enter key and the arrow keys are used to navigate through the colors arranged in a table.

Related topics:

Section 3.14, “The properties area”

Section 3.15, “The Document tab”

Section 3.16, “The Table tab”

Section 3.17, “The tab Cell”

Section 3.18, “The Text tab”

Section 3.19, “The attachment tab”

5.5 Keyboard operability in the toolbar area

Navigation in the toolbar area works as described in the general section. Only those elements
that are available can be accessed in a context-sensitive manner.

The menu selection Insert → Data menu selection opens a dialog for data selection. All data that
can be inserted is displayed in this dialog. They can be divided into different data models. A
reduced data model can be opened with the arrow button on the right. Use the up and down
arrow keys to navigate between the data model nodes. The left arrow button is used to navigate
to the parent element or to reduce an expanded data model.

The Insert menu opens a dialog box via the Symbol entry, from which symbols can be selected.
Here you can navigate up/down between the symbols using the arrow keys and the Pos1, End

M/TEXT TONIC User interface 6.26

42

Keyboard operability

and Image keys and insert a symbol using the Enter key. After inserting a symbol, the focus
returns to the Editor area and the dialog remains open. The shortcut Alt+Shift+W switches the
focus between the dialog box and the editor. This behavior applies to all non-modal dialogs.

Related topics:

Section 3.3, “Toolbar”

Section 4.9, “Insert tables”

5.6 Keyboard operability in the Editor area

The WYSIWYG editor displays the document in its current state. Various shortcuts for navigation
and text editing are available here, which is why this section is divided into different topics.

• Within the Editor section, the Tab key is not used for navigation, as is usually the case
in the user editor, but for indenting the cursor. It therefore produces a tab character
here.

• When working in the Editor area, please ensure that the modes of your screen reader
known as virtual or browse mode are not active and that you are working in form or
focus mode instead.

If you switch back to the Editor area from another area, a screen reader reads out the name of
the current region and the current line or the currently selected text for orientation.

There may be protected areas in documents in which it is not possible to edit the text or
enter text, tables, etc. If an attempt is made to write something in such an area, a screen
reader reads out a corresponding message.

Related topics:

Section 3.11, “The editor”

Section 4.2, “Use spelling correction in the Editor area”

Section 5.7, “Navigation in the Editor area”

Section 5.8, “Inplace fields in the Editor area”

5.7 Navigation in the Editor area

As a document consists of various elements, some of which are nested, there are various
shortcuts for navigation in the Editor area. You can find an overview of these in the user editor
via the shortcut Ctrl+Alt+H.

There is a separate browse mode in the Editor area, which can be opened using the shortcut
Ctrl+Alt+R key combination. Browse mode enables navigation in the document with a virtual
cursor without moving the position of the input cursor. The selected object is read out. It is not
possible to enter characters in the document in this mode. When you exit browse mode, the
focus returns to the input cursor.

Related topics:

M/TEXT TONIC User interface 6.26

43

Keyboard operability

Section 3.11, “The editor”

Section 4.2, “Use spelling correction in the Editor area”

Section 5.6, “Keyboard operability in the Editor area”

Section 5.8, “Inplace fields in the Editor area”

5.8 Inplace fields in the Editor area

Inplace fields can be jumped to. To do this, use the shortcut Ctrl+Right arrow / Left arrow or
Alt+I / Alt+Shift+I is used.

The ESC key is used to exit an Inplace field. The focus jumps to the beginning of the line.

Text fields can be edited directly. A dialog box will appear, allowing you to confirm your entry,
discard the changes, or move to the next or previous field. Enter line breaks via Ctrl+Enter.

You can toggle Boolean data fields (Yes/No fields) that you have selected by pressing the Enter
key.

If the date fields are selected, use the Down Arrow key to open the date picker.

Related topics:

Section 3.11, “The editor”

Section 5.1, “Keyboard operability in the M/TEXT TONIC user editor”

Section 5.6, “Keyboard operability in the Editor area”

M/TEXT TONIC User interface 6.26

44

6. Accessible operation

6.1 Screen reader support

From a technical viewpoint, the WYSIWYG editing area of the M/TEXT TONIC user editor is a
special interface element in which a separate cursor is managed. Screen reader functions based
on reading the technical object tree and on information from system and virtual cursors are not
supported in this window area.

As the availability of extensive read-aloud and navigation functions is essential for editing a
document by a visually impaired person, the M/TEXT TONIC user editor provides appropriate
screen reader support optimized for the editor's functionality.

Accessibility support must be explicitly activated when the first document is opened. The setting
is saved individually for each user and reused when further documents are opened.

The support includes navigation functions that can be used to navigate to specific elements of
the document using appropriate shortcuts. These include not only typical content elements such
as paragraphs, headings and graphics, but also structural elements such as regions, sections,
models or the next possible position where document editing is possible or permitted.

Furthermore, the formatting of text and the roles of elements can be read aloud if screen reader
support is switched on.

In the standard case, the screen reader is output via voice output. In addition, the output can
also be provided via a Braille display. Braille support is part of the barrier-free support. Like
speech support, it is also switched on in the Accessibility settings dialog.

A separate browse mode enables navigation in the document via a virtual cursor. With this
navigation, the visible cursor remains at the original position, i.e. the focused position is retained.
In browse mode, the keyboard also switches to a navigation mode. In this mode, navigation is
carried out by simply pressing a key rather than using more complicated shortcuts. For example,
pressing the H key in browse mode takes you to the next heading.

Please ensure that the modes of your screen reader known as virtual or browse mode are not
active when working in the Editor area of the M/TEXT TONIC user editor. In the other areas or in
dialogs, virtual mode and browse mode can also be used.

For optimum support of the JAWS screen reader, application-specific JAWS scripts are
supplied with M/TEXT TONIC.

Related topics:

Section 2.2, “Accessibility”

Section 4.1, “Switch on accessibility support”

Section 6.2, “M/TEXT TONIC Add user-specific JAWS scripts for JAWS screen reader
support”

M/TEXT TONIC User interface 6.26

45

Accessible operation

6.2 M/TEXT TONIC Add user-specific JAWS
scripts for JAWS screen reader support

To add the application-specific JAWS scripts supplied by M/TEXT TONIC, proceed as follows

1. Open the assembled directory \AddOns\MTextCS\JAWS

2. Copy the existing scripts to the JAWS profile:

(%USERPROFILE%\AppData\Roaming\Freedom Scientific\JAWS\<jaws_version>
\Settings\<jaws_installation_language>)

You have added the M/TEXT TONIC application-specific JAWS scripts for optimal support of the
JAWS screen reader.

Related topics:

Section 2.2, “Accessibility”

Section 4.1, “Switch on accessibility support”

Section 6.1, “Screen reader support”

M/TEXT TONIC User interface 6.26

46

