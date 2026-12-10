Serie M/ 6.26

Product description

M/View for AFP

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

1. M/View for AFP - Viewer and editor for AFP documents ......................................................... 1
1.1. Introduction to M/View for AFP ................................................................................... 1
1.2. Installing and starting the M/View for AFP standalone application ............................... 1
1.3. M/View for AFP - Perspective AFPViewer ..................................................................... 2
1.4. Supported font technologies ....................................................................................... 2
2.  Program  interface .................................................................................................................. 3
2.1.  General  functions ....................................................................................................... 3
2.2. Views of the M/View for AFP ....................................................................................... 4
2.3. Problems view AFP error ............................................................................................ 4
2.4.  Properties  view ........................................................................................................... 4
2.5.  Problems  view ............................................................................................................ 5
2.6.  Views  Structure ........................................................................................................... 5
2.7. External AFP resources ............................................................................................... 6
3. Using M/View for AFP ............................................................................................................ 8
3.1. Calling up the M/View for AFP perspective .................................................................. 8
3.2.  Page  information ........................................................................................................ 8
3.3.  Text  search ................................................................................................................. 9
3.4. Set AFP resource folder ............................................................................................ 10
3.5. Extract AFP resources with the Import Wizard .......................................................... 10
3.6. Saving AFP resources ................................................................................................ 11
3.7. Extract AFP object data ............................................................................................. 12
3.8. Change language ...................................................................................................... 12
4.  Troubleshooting ................................................................................................................... 14
4.1. Problems with program start .................................................................................... 14
4.2. Reset window layout ................................................................................................. 14

M/View for AFP 6.26

iii

1. M/View for AFP - Viewer and
editor for AFP documents

1.1 Introduction to M/View for AFP

M/View for AFP is a viewer and editor for AFP print data streams.

The AFP viewer can be run as:

• Standalone application:

Is packaged as a standalone Eclipse RCP application designed exclusively for analyzing and
editing AFP files under Windows.

• Perspective M/View for AFP in M/Workbench:

In M/Workbench, the AFP viewer is integrated as the M/View for AFP perspective. Using the
Import Wizard, it is possible to extract AFP resources from the displayed file into a project
to be selected and have the corresponding adjustments made automatically in the M/TEXT
configuration file.

This option is only available via the perspective in M/Workbench.

The functions of M/View for AFP are

• Read and edit AFP documents and their resources

• Display AFP files that only contain graphical resources without pages:

• Overlay

• PageSegment

• GOCA

• IOCA

• barcode

• ObjectContainer

1.2 Installing and starting the M/View for
AFP standalone application

To install the M/View for AFP standalone application, proceed as follows:

1. Download the current version of M/View for AFP here:

https://connect.kwsoft.com/neu-kostenloser-afp-viewer-2/

M/View for AFP 6.26

1

M/View for AFP - Viewer and editor for AFP documents

2. Unzip the folder.

3.

Start the afpviewer.exe file.

1.3 M/View for AFP - Perspective AFPViewer

The M/View for AFP perspective in M/Workbench corresponds to the standalone version of M/
View for AFP in terms of function and operation.

In addition, it is possible to use the Import Wizard to extract AFP resources from the displayed
file into a project to be selected and have the corresponding adjustments made automatically in
the M/TEXT configuration file.

This option is only available via the perspective in M/Workbench.

1.4 Supported font technologies

The following font technologies are currently supported:

• Laser matrix fonts

• PFB fonts

• TrueType fonts (in object containers, mapped via MDR - data object fonts)

M/View for AFP 6.26

2

2. Program interface

2.1 General functions

Various functions are available for navigating through the AFP file, which are briefly explained
below.

You will find these functions listed under the menu bar.

• Zoom the document up to 800 %.

• Zoom in / zoom out view

• Full height / Full width

• Counter-clockwise and clockwise rotation of the document. This can be useful as the viewer

does not evaluate settings for portrait and landscape format.

• Display tooltip with coordinates:

If the mode is active, rectangles can be marked in the document with the mouse and the
position of the rectangle just dragged (top left corner) and its size are then displayed in a
tooltip. In the status bar of such a tooltip, different units can be selected for the display (point,
mm, cm, inch). The tooltip can also be anchored there.

If the mode is not active, the position in the document over which the mouse pointer is
currently located is also displayed in the status bar.

• Select and examine elements of the page: If this mode is active, the following behavior results:

Clicking or selecting a page selects corresponding elements in the outline and highlights the
bounding boxes on the page.

Clicking on an element on the page displays the selected element on the page.

Selecting a resource (such as PageSegment or Overlay) selects all instances of the resource in
the entire document.

• Validate AFP file

• Previous page / Next page

• Direct specification of the page number

M/View for AFP 6.26

3

Program interface

2.2 Views of the M/View for AFP

The user interface can be customized using various views.

The following views are available in the Window / Display view menu:

• AFP error

• Properties

• Project Explorer

• Problems

• Outline

• Other...

2.3 Problems view AFP error

In the menu under Window → Display views → AFP errors all errors that were detected when
"drawing" the document are displayed. It is important to note that, for example, an include of a
damaged resource on page 300 is only recognized when the user actually scrolls down to page
300.

2.4 Properties view

In the properties view in the menu under Window → Display view → Properties window displays
detailed information on the selected AFP element, e.g. for TLEs and NOPs.

• The view displays read-only information for the currently selected structure field/triplet in an

outline.

• Structure fields that contain PTOCA/GOCA commands can be examined in detail using the tree

structure in the view.

M/View for AFP 6.26

4

Program interface

• "Data" elements in the view can be examined in a simple preview with HEX and decoded text.

2.5 Problems view

In the event of an error, e.g. an error during rendering, the Problems view in the menu under
Window → Display view → Error window provides helpful information.

2.6 Views Structure

In the Outline view, in the menu under Window → Display view → Outlinewindow, basic document
editing can be carried out, such as

• Rearranging and deleting structure fields

• Deleting an element via the context menu

• Rearrange using drag & drop

• Saving the modified document

We recommend that you save your file in advance before editing a document, as
editing can create invalid AFP structures and the AFP viewer does not support an UNDO
function.

The structure tree within the Outline view offers two modes for document editing, the detailed
mode and the simplified mode. You can easily switch between the two modes at the touch of a
button or via the settings.

The detailed mode (on the left in the following image) allows you to analyze all AFP structure
fields and triplets, while the simplified mode (on the right in the following image) only allows
you to analyze the basic document structure of pages/page groups and TLE / NOP metadata
structure fields.

M/View for AFP 6.26

5

Program interface

The Link to editor button allows automatic scrolling to the selected page when the page (or its
"child") is selected in the outline.

For AFP fields containing binary data, the bytes are displayed under Data in the Properties view.
In the additional fields under Structured Field Content, the decoded value is shown for some
encodings. Clicking the three dots at the end of the fields opens a window (Show element value)
where you can select from additional encodings to view the decoded values.

2.7 External AFP resources

For cases where the document refers to an external resource (fonts, overlays, etc.), simply place
the resource in a predefined "Resources" folder with the same file name, which will be used

M/View for AFP 6.26

6

Program interface

automatically when the document is opened. When loading a document that requires a font
(BFN) named CZH200, it will look for a file named "CZH200" in the resource folder.

The default resource folder is located at:

%appdata%\Roaming\AFPViewer.

M/View for AFP 6.26

7

3. Using M/View for AFP

3.1 Calling up the M/View for AFP
perspective

To call up the M/View for AFP perspective in M/Workbench, proceed as follows:

1.

Start the M/Workbench.

2.

In the menu, select Window → Perspective → Open perspective → Other... → M/View for AFP.

3.2 Page information

The viewer displays whether a page is a front or back page and also provides further information
about the page side of each page.

The duplex mode and the page side are displayed in a number of places:

• Page icons (in both simplified and extended structure tree mode)

• In simplified structure tree mode, the information is also displayed in the properties of a

selected page.

• In extended structure tree mode, the properties view contains "triplet information" so that the

duplex and page pages are displayed directly in the structure tree instead.

M/View for AFP 6.26

8

Using M/View for AFP

• When the mouse pointer is over a page, the information is displayed in the taskbar.

3.3 Text search

To search for text within a document, proceed as follows:

1. Print shortcut Ctrl+F.

The AFP search opens.

2.

Enter the search text and define the desired search options.

3. Confirm by clicking on Search.

M/View for AFP 6.26

9

Using M/View for AFP

3.4 Set AFP resource folder

To change the resource folder, proceed as follows:

1.

2.

In the menu, select User preferences → M/View for AFP → AFP resources:

Enter the desired path.

The default resource folder is located at:

%appdata%\Roaming\AFPViewer.

3. Click the Apply and close button

3.5 Extract AFP resources with the Import
Wizard

To extract resources from one or more AFP files to a target folder in the workspace, proceed as
follows:

This option is only available via the perspective in M/Workbench.

1.

In the menu, select File → Import → M/TEXT → AFP resources from AFP file.

M/View for AFP 6.26

10

Using M/View for AFP

2. Click on Next.

3.

In the dialog, select an AFP file for the resource extraction by adding it.

You can also leave the field empty and not select a file.

If you leave the field empty, the configuration entries for the AFP resources found in
the project are generated in the M/TEXT configuration file mtext.conf.xml.

4. Under Select project for storage of extracted AFP resources, select a project.

5. Click the Next button.

6.

Select whether you want to write a new configuration or simply update the existing
configuration in the M/TEXT configuration file mtext.conf.xml in the Configuration -
Destinations - Destination default values - AFP resources area.

7. Click the Next button.

3.6 Saving AFP resources

To save structures as an AFP resource, proceed as follows:

M/View for AFP 6.26

11

Using M/View for AFP

1.

In the menu, select Window → Display view → Other... → Outline

2. Right-click on a resource, in the menu select Save selection.

3.

Enter the desired name in the dialog for saving.

3.7 Extract AFP object data

To extract structures as AFP object data, proceed as follows:

1.

In the menu, select Window → Display view → Other... → Outline

2. Right-click on a resource, in the menu select Extract object data.

Pages, page groups and resources from the resource group (CodePages, CharSets,
FormDefs...) can be extracted to files or saved to separate files.

The resource types and their file extensions are

• Pages and page segments: afp

• CodePage: cpd

• CharSets: chs

• FormDefs:

3.

Enter the desired name in the dialog for saving.

3.8 Change language

The application language is automatically recognized via the JVM property user.language. To
change the language manually, proceed as follows:

M/View for AFP 6.26

12

Using M/View for AFP

1.

Exit the program.

2. Add the following to the end of afpviewer.ini:

-Duser.language=en

3. Restart the program.

Another option is

1.

Exit the program.

2. Call afpviewer.exe with the following argument:

-nl en

M/View for AFP 6.26

13

4. Troubleshooting

4.1 Problems with program start

To solve problems when starting the application, proceed as follows:

1. Delete the application configuration directory:

%APPDATA%\AFPViewer\.metadata

2. Restart the program.

You have now solved the problem with starting the program.

4.2 Reset window layout

To reset the window layout to the default settings, carry out the following steps:

1.

2.

Start the program.

In the menu, select Window → Reset interface layout

or alternatively:

1.

Exit the program.

2. Delete the file:

%APPDATA%\AFPViewer\.metadata\.plugins\org.eclipse.e4.workbench
\workbench.xmi

3. Restart the program.

You have now reset the window layout to the default settings.

M/View for AFP 6.26

14

