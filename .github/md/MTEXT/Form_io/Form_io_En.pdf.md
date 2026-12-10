Serie M/ 6.26

Advanced data entry in M/TEXT

Form.io

This manual was released at 10.04.2026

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

1. M/TEXT TONIC Form.io Integration ........................................................................................ 1
1.1. Create a Form.io dialog in M/Workbench .................................................................... 2
1.2. Embedding the dialog into the template ..................................................................... 4
1.2.1. Passing multiple data model nodes ................................................................. 4
1.3.  Return  values .............................................................................................................. 4
1.4. Basic dialog element settings ...................................................................................... 7
1.4.1.  Display ............................................................................................................. 7
1.4.2.  Data ................................................................................................................. 8
1.4.3.  Validation ......................................................................................................... 8
1.4.4.  API ................................................................................................................... 9
1.4.5.  Conditional ....................................................................................................... 9
1.4.6.  Logic ............................................................................................................... 10
1.4.7.  Layout ............................................................................................................ 10
1.5. Basic dialog elements ............................................................................................... 11
1.5.1.  Text  Field ........................................................................................................ 11
1.5.2.  Text  area ........................................................................................................ 11
1.5.3.  Number .......................................................................................................... 11
1.5.4.  Password ........................................................................................................ 12
1.5.5.  Checkbox ....................................................................................................... 12
1.5.6.  Select  Boxes ................................................................................................... 12
1.5.7.  Select ............................................................................................................. 12
1.5.8.  Radio .............................................................................................................. 17
1.5.9.  Button ............................................................................................................ 17
1.5.10. Submit Button .............................................................................................. 19
1.6. Advanced dialog elements ........................................................................................ 20
1.6.1.  E-mail ............................................................................................................. 20
1.6.2.  Date/Time ...................................................................................................... 20
1.6.3.  Adress ............................................................................................................ 21
1.7.  Layout  elements ....................................................................................................... 21
1.7.1. HTML Element ................................................................................................ 21
1.7.2.  Content .......................................................................................................... 21
1.7.3.  Columns ......................................................................................................... 21
1.7.4.  Field  Set ......................................................................................................... 22
1.7.5.  Panel .............................................................................................................. 22
1.7.6.  Tabs ............................................................................................................... 22
1.7.7.  Well ................................................................................................................ 23
1.8.  Data  elements .......................................................................................................... 23
1.8.1.  Container ....................................................................................................... 23
1.8.2.  Data  Grid ....................................................................................................... 23
1.9. Premium elements .................................................................................................... 28
1.9.1.  Nested  Form .................................................................................................. 28
1.10. Integrate your own dialog elements ........................................................................ 28
1.11. Design dialogs with your own CSS classes ............................................................... 28
1.12. Embedding customized libraries ............................................................................. 29
2.  Examples ............................................................................................................................. 30
2.1. A simple input dialog ................................................................................................ 30
2.2. Design dialogs multilingually ..................................................................................... 35
2.3. Custom validation using JavaScript ........................................................................... 37
2.4. Call follow-up form ................................................................................................... 39
2.5. Customize the Form.io designer ............................................................................... 40
2.5.1. Develop and integrate your own component ................................................. 40
2.5.2. Customize Form.io Designer .......................................................................... 42

Form.io 6.26

iii

1. M/TEXT TONIC Form.io
Integration

Together with M/TEXT TONIC, Form.io offers the option of creating customized user dialogs for
entering data into the M/TEXT TONIC Editor. This makes it possible to provide more complex data
entry options than can be provided using only the Guide and data area.

The Form.io dialogs can be created via a form editor that is integrated in M/Workbench. The
integration of the dialogs in document templates is done in action scripts in the guide via
JavaScript.

Form.io dialogs are always transferred to data model nodes or data model child nodes. The
transferred data model’s sub-nodes can then be filled and edited using dialog elements.

Form.io is not a kwsoft® product. Therefore, this Guide may not contain all available
information regarding the program. You can find detailed Form.io documentation here:
https://help.form.io

The default directories //Configuration/formio/js and //Configuration/
formio/css are used as folders for JavaScript and CSS files. However, Form.io also
searches the subdirectories /formio/js and /formio/js of the base project and all
referenced projects. This can be helpful if a user without access to //Configuration/
needs to modify JavaScript or CSS files.

Form.io dialog example:

Form.io 6.26

1

M/TEXT TONIC Form.io Integration

1.1 Create a Form.io dialog in M/Workbench

In order to create a new Form.io dialog in M/Workbench, select New - Other... from the context
menu.

Select the option TONIC <form.io> Dialog and assign it a file name during the next step.

Form.io 6.26

2

M/TEXT TONIC Form.io Integration

The Form.io dialog designer will open. Dialog elements (or components) can be selected on the
left-hand side of the designer. They can then be dropped via drag&drop into the design area
on the right-hand side of the screen and edited there. The most important dialog elements are
described below.

Form.io 6.26

3

M/TEXT TONIC Form.io Integration

1.2 Embedding the dialog into the template

The dialog is embedded via the JavaScript function $context.FormIO.createForm() and saved as
a function in a variable. You will also need a layout in the form of a JavaScript variable and one or
more data model nodes. All three elements - the function, the layout, and the data model node
- are then transferred to the function $context.showForm(), which displays the dialog in the
M/TEXT TONIC Editor.

In the template, the dialog is included in an action link. The action script is structured as in the
following minimal example:

var formFunc = $context.FormIO.createForm("\\\\Project\\Path\\Dialog.formio");
var options = {
 "height": "80%",
 "width" : "60%",
 "title" : "Title"
};
$context.showForm(formFunc, $DataModelNode, options);

You can find more detailed examples at Chapter 2, Examples.

Other possible options are customCSS, onChangeEvent and formioOptions. For a technical
description of the JavaScript functions and options, see the \target\bin\API\mtextJsDoc
\actionlinks folder in your Serie M/ assembly directory or on kwconnect.

1.2.1 Passing multiple data model nodes

When using multiple data model nodes in a single Form.io dialog, reference an instance of type
DataNodeList, which holds a list of data model nodes:

var formFunc = $context.FormIO.createForm("\\\\Project\\Path\\Dialog.formio");
var options = {
 "height": "80%",
 "width" : "60%",
 "title" : "Title"
};
var list = new DataNodeList();
list.add($Letter);
list.add($Customer);
$context.showForm(formFunc, list, options);

When calling $context.showForm with multiple data model nodes in a list, the following
applies: In the Form.io dialog, you then address a child data node along with its parent
node, e.g. Customer.Name. If $Customer is passed as the only data model node to the
showForm function, it is sufficient to refer to the child node without parent node, e.g.
Name.

1.3 Return values

Data nodes that were entered/changed in a Form.io dialog at runtime are transferred to the data
model after closing the dialog if they were entered in the Form.io component under API - Property
name. A direct mapping takes place here.

For each node in the data model there must/could be a component in the Form.io dialog. In
special cases it can happen that on the basis of e.g. the selection within a select component

Form.io 6.26

4

M/TEXT TONIC Form.io Integration

several values are to be written back into the data model. However, only one value can be
written via the mapping between the node in the data model and the property of the component
API - Property name.

You can write multiple values back to the data model by implementing an onChange method to
the respective Form.io component with the (in the example below) Select and writing multiple
values back to the component under the data object. These values are then available in the
dialog.

The $context.showForm() function returns a JSPromise object. If you query the result object of
the Promise to see if the form has been submitted, the values of the form can be queried in
result.submissionData and can then be assigned to the individual data accounts of the data
model.

The following is an example where only one personnel number is selected in the Form.io dialog.
Based on the selected number, the Data Provisioning Service is then used to reload data that is
not available in the M/TEXT resource storage.

1.

The action script in the template consists of the lines:

load('\\\\bsp_FormIO_onchange\\Skripte\\formIO_onChange.js');
setSelectedPersonAttributes('DataAcquisition');

2.

The script in the formIO_onChange.js resource contains the following:

/**
 * Gets the SelectBox PersonAuswahl from the form.io view and looks up data with
 * dataProvisioning (cmp data-provisioning-1.0.0.jar).
 * The returned Person data is written to the json of the form and the
 * submissionData is set to the data dataModel when the
 * form is submitted.
 */
function setSelectedPersonAttributes(provisioningServiceName) {

 // Create the form
 var formFunc = $context.FormIO.createForm("\\\\bsp_FormIO_onchange\\formIO\\
       bsp_FormIO_onchange.formio");

// debugger;
 // onchange function that handles form initialization and writing data to
       // the submissionData
 onChangeFunction = function(event, form, FormioUtils) {
  if (event.changed) {
   if (event.changed.component.key === 'PersonAuswahl') {
    // Get the component from form.io
    const selectComp = FormioUtils.getComponent(form.getComponents(),
                            'PersonAuswahl', true);
    // set the selected value from selectBox for dataProvisioning
    var serviceParams = { "PersonalNummer" : selectComp.data.PersonAuswahl.value };
    // data is retrieved from the dataProvisioning service and set
    // for submissionData
    $context.executeDataProvisioning(provisioningServiceName, serviceParams)
     .then(function(resultNode) {
      // Convert resulting node to json object for assignment
      var Person = {};
      resultNode.children.forEach(function(child)
         {
       Person[child.name] = child.value;
         });
      selectComp.data.Personen.selectedPerson = Person;
//         debugger;
     })
     .catch(function(error) {
     throw validationError("Der Aufruf von executeDataProvisioning für " +
                                    provisioningServiceName + " ist fehlgeschlagen.");
     });
   }
  }

Form.io 6.26

5

M/TEXT TONIC Form.io Integration

 }

 // Attention: Here the onChangeFunction for the form is set.
 var layout = {
   "height": "400",
   "width" : "600",
      "title" : "Person auswählen",
      onChangeEvent : onChangeFunction
 };

 $context.showForm(formFunc, $Allgemein, layout)
  .then(function(result) {
   if (result.submitted) {
    // set values returned by submissionData to datamodel
    $context.beginBulkUpdate();
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Id,
                            result.submissionData.Personen.selectedPerson.Id);
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Vorname,
                            result.submissionData.Personen.selectedPerson.Vorname);
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Nachname,
                            result.submissionData.Personen.selectedPerson.Nachname);
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Geschlecht,
                            result.submissionData.Personen.selectedPerson.Geschlecht);
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Geburtsdatum,
                            result.submissionData.Personen.selectedPerson.Geburtsdatum);
    $context.setDataValue($Allgemein.Personen.selectedPerson.Person.Durchwahl,
                            result.submissionData.Personen.selectedPerson.Durchwahl);
    $context.endBulkUpdate();
   }
  })
  .catch(function(error) {
   throw validationError("Der Aufruf des Promise bei submit ist fehlgeschlagen.");
  });
}

3.

The dialog (.formio) created in
 contains a Submit button and a Select component. In this
component all personnel numbers are defined as possible selections, which are available
in the available data under $Allgemein.Personalnummern (see following image). Under API -
Property name PersonAuswahl is specified.

4.

5.

6.

The onChange function
DataProvisioningService implementation is called with the selected personnel number. This
then searches the specified target (at runtime, for example, on a database or web service)
and returns the complete personnel data.

 a jar file that performs the following tasks: A

 calls in

The onChange function is passed to the dialog via the layout.

After calling the dialog
in the dialog, the values obtained from Data Provisioning are written to the data model.

, after the selection by the user and the subsequent confirmation

Form.io 6.26

6

M/TEXT TONIC Form.io Integration

If you include the line debugger; in the JavaScript code
the browser using the developer tools. The code then stops at this point.

, the script can be debugged in

1.4 Basic dialog element settings

The following dialog settings differ in the specifics depending on which dialog element has been
selected. Only the most important settings are described below.

1.4.1 Display

Implement settings for displaying elements here. The Label field value is displayed as the field
name. Label Position determines the position at which the field name appears. The contents of
the Placeholder are displayed provided that no data has been entered. The appearance of the
element can be changed under Custom CSS class. Here you can specify a CSS class that you have
stored under \\Configuration\formio\css.

Form.io 6.26

7

M/TEXT TONIC Form.io Integration

1.4.2 Data

Use Default Value to set a default value to appear in the event that no data has been entered
into the field. If you set a default value, it will overwrite the Placeholder from the display tab.

Some input components have the Persistent property. This specifies whether the current
value of the input field is passed to the data model when the form is saved. If Persistent
is set to Server, then the value is updated in the data model. If Persistent is set to None,
then the value is not updated in the data model.

1.4.3 Validation

Depending on the input element, you can select from a variety of options for validation.

Complex custom validations are also possible using JavaScript or JSONLogic.

Form.io 6.26

8

M/TEXT TONIC Form.io Integration

1.4.4 API

The most important setting under this heading is Property Name. Enter the data model node
name that will be displayed and edited in the edit field here.

1.4.5 Conditional

Here you can define whether or not the element will be displayed or hidden depending on other
elements.

Form.io 6.26

9

M/TEXT TONIC Form.io Integration

1.4.6 Logic

You can configure advanced logic here.

1.4.7 Layout

This tab is used to define additional HTML attributes for input elements.

Form.io 6.26

10

M/TEXT TONIC Form.io Integration

1.5 Basic dialog elements

This section describes the dialog elements listed under Basic in the Form.io Designer.

1.5.1 Text Field

A text field provides a simple, one-line input element for editing text nodes.

There are a variety of options available for checking the input, such as an input mask or options
for validating the minimum or maximum number of characters entered.

1.5.2 Text area

A text area provides a multiline input element for editing text nodes.

1.5.3 Number

The input element Number allows users to enter numerical values.

Form.io 6.26

11

M/TEXT TONIC Form.io Integration

1.5.4 Password

The Password dialog element is used to enter passwords. The entered characters are displayed
hidden in the user editor.

1.5.5 Checkbox

The checkbox can be used to represent boolean data nodes.

1.5.6 Select Boxes

Select Boxes are used to allow users to select from a node’s boolean sub-nodes. It is possible to
select multiple options.

1.5.7 Select

The Select component is used to provide a selection list. This can either contain fixed values or
be filled with default values via a data node. If you do not specify any possible values, the value
list entries are taken from the data model node.

Fixed values are entered in the Data tab under Data Source Values.

Form.io 6.26

12

M/TEXT TONIC Form.io Integration

1.5.7.1 Example: Selection from value list

Data model nodes can be defined with a value list as allowed value (seeM/TEXT TONIC - Text
administration). You can automatically transfer the entries from the value list to a selection
component of the Form.io dialog.

1.

You need a data model node with a stored value list. In the following example, this is the
data model node gender.

2.

Create a TONIC <form.io> dialog and drag a selection component to the center area.

Form.io 6.26

13

M/TEXT TONIC Form.io Integration

3.

Under Label, enter the value Gender.

4. Make sure that the value gender is entered in the API tab under Property Name. This

corresponds to the name of the data model node.

5.

6.

Do not enter anything in the Data tab.

Include the dialog in an action link in a template. The action script for this is:

var formFunc = $context.FormIO.createForm("\\\\Project\\Path\\Dialog.formio");
var options = {
 "height": "400",
 "width" : "600",
 "title" : "Enter data"
};
$context.showForm(formFunc, $Client, options);

1.5.7.2 Example: Fill up a selection list with dynamic data

Instead of fixed values, you can also assign values from a multiple data model node to a
selection list for example.

1.

You need a data model node with a multiple child data model node (in the example
contract). The multiple node contract later contains the possible values for the selection.
The selectedContract node is used to pick up the result from the Form.io dialog.

Form.io 6.26

14

M/TEXT TONIC Form.io Integration

2.

3.

4.

5.

Create a TONIC <form.io> dialog and drag a selection component to the center area.

Under Label, enter the value Contract.

In the Data tab, under Data Source Type, specify the value Custom.

Under Custom values, enter JavaScript code that assigns the desired multiple data node to
the values variable, in the example:

values = data.contract;

6.

On the API tab, under Property Name, specify the data node where the selected value should
be stored, in the example selectedContract.

Form.io 6.26

15

M/TEXT TONIC Form.io Integration

7.

Include the dialog in an action link of the template, specifying $Contracts as the data
model node.

1.5.7.3 Example: Remove search box

By default, a Search field (Type to search) is displayed in the selection list in the Form.io dialog.

To remove this field, open the selection component definition in the Form.io designer.

In the Data tab, under "Choice.js options", enter the following value:

{
  "searchEnabled": false
}

Form.io 6.26

16

M/TEXT TONIC Form.io Integration

1.5.8 Radio

Unlike select boxes, radio components allow the user to select one option only.

1.5.9 Button

Button provides an additional button that can perform various functions. Under Display - Action,
select Custom to define a functionality as a JavaScript expression.

1.5.9.1 Example: Add debugging button

For forms development/testing:To see which data are available in a Form.io dialog, you
can add a button to the form and use the setting Action=Custom to add your own logic.
console.log(JSON.stringify(data)); writes the data to the browser console, where it can be
checked.

To make the debug button appear only when the form is still under development, do the
following. Under Conditional - Advanced Conditions - JavaScript, add the following line:

Form.io 6.26

17

M/TEXT TONIC Form.io Integration

show = (localStorage.getItem("showDebugButton") === "true");

In the development phase, the corresponding key must be defined in the LocalStorage. To do this,
open the developer tools in the browser and switch there to the tab in which the LocalStorage is
displayed. Enter the key showDebugButton with the value true.

1.5.9.2 Example: Add cancel button

A cancel button can be created by adding a button to the form and using the setting
Action=Custom to add custom logic. The following code cancels the corresponding dialog:

// disable validators of all components...
//debugger;
function requiredOff( compsObj, offset ­) {
    for (let compName in compsObj) {
        let comp = compsObj[compName];
        //console.log(offset + "componentName=>" + compName + "<");

        if (comp.components) {
            requiredOff( comp.components, offset+"\t" ­);
        }
        if (comp.validators) {
          comp.validators = [];
        };
    }
}
requiredOff( components, "\t" ­);
//debugger;

// close the form...
form.emit('submitButton', {
  state: "cancel",
  component: component
});

Form.io 6.26

18

M/TEXT TONIC Form.io Integration

1.5.10 Submit Button

A Submit button is automatically added to every newly created form. The submit button accepts
the data and closes the form. You can use the associated label to rename the submit button.

Form.io 6.26

19

M/TEXT TONIC Form.io Integration

1.6 Advanced dialog elements

Form.io offers advanced dialog elements. The most common are described below.

1.6.1 E-mail

The e-mail dialog element offers an edit field with the option of verifying that an e-mail address
is correct. If the e-mail address is not valid, the submit button will be deactivated automatically.

1.6.2 Date/Time

The date/time dialog element allows the user to select a date and time using a calender and
time of day function. The time of day function can be disabled if only the date is required.

1.6.2.1 Calculate return date

A target date can be calculated for Date/Time dialog elements. The example adds 14 days to the
current date.

Form.io 6.26

20

M/TEXT TONIC Form.io Integration

1.6.3 Adress

With the help of the Address dialog element, the address input with search function via external
services (e.g. OpenStreetMap) is enabled.

1.7 Layout elements

The in the context of M/TEXT TONIC most commonly used layout elements are explained in this
chapter.

1.7.1 HTML Element

Via HTML Element you can insert any HTML elements into your form.

1.7.2 Content

Content provides a section in which additional information can be added to a form. The form
designer offers plenty of formatting options for this section.

1.7.3 Columns

Columns are required in order to display several dialog elements next to one another.

Form.io 6.26

21

M/TEXT TONIC Form.io Integration

1.7.4 Field Set

Dialog elements can be grouped together under a heading using a field set.

1.7.5 Panel

The panel is another tool for grouping dialog elements. The difference is that you can add a style
to a panel.

1.7.6 Tabs

Elaborate dialogs can be distributed across multiple tabs using the tabs element.

Form.io 6.26

22

M/TEXT TONIC Form.io Integration

1.7.7 Well

A well is used to optically frame an element.

1.8 Data elements

The in the context of M/TEXT TONIC most commonly used data elements are described below.

1.8.1 Container

To access a node’s sub-nodes, you need a container element.

For example, the person data node is transferred to the Form.io dialog. In order to access the
fields street, postal code, and location, the address node is transferred to a container.

1.8.2 Data Grid

Multi-nodes can be edited and expanded using a data grid. To do this, the multi-node is
assigned to the API - Property name in the Form.io Editor.

Form.io 6.26

23

M/TEXT TONIC Form.io Integration

As a default, if multi-nodes have not yet been assigned to a data grid, the data grid
will display an empty row after creation. This behavior can be modified using a script
in the action link. To do this, transfer the following additional properties to the layout
variables:

noFirstEmptyRow : true|false

e. g.

var layout = {
 "height": "700",
 "width" : "700",
 "title" : "Insured person",
 "noFirstEmptyRow" : true
};

The layout variable is then transferred to the function $context.showForm(), which
calls the Form.io dialog (see Section 1.2, “Embedding the dialog into the template”).

1.8.2.1 Example: Displaying multiple data nodes

In this example, the user is given the option of using the TONIC Editor to fill in a multiple data
model node. To do this, a dialog is called to which the data can be added row by row.

Form.io 6.26

24

M/TEXT TONIC Form.io Integration

The data will then be saved in the multi-node Person*.

1.

Start the dialog editor and drag a Data Grid from the data components into the working
environment.

2.

Change the Label and the API Property Name to Person.

3.

Change the display text on the button that adds additional lines. Then click Save.

4.

Now drag a Text field into the field under Person.

Form.io 6.26

25

M/TEXT TONIC Form.io Integration

5.

Change the Label and the API Property Name to Name. Then click Save.

6.

Now drag a Date/Time component into the form area.

7.

Change the Label and the API Property Name to Date of Birth. Change the date format in
the Display tab.

Form.io 6.26

26

M/TEXT TONIC Form.io Integration

8.

In the Time tab, turn off the option of displaying the time and click Save.

9.

Now change the Label on the submit button to Save.

10.

Include the dialog in a template. Test the dialog on the server.

Form.io 6.26

27

M/TEXT TONIC Form.io Integration

1.9 Premium elements

The in the context of M/TEXT TONIC most commonly used premium elements for are described
below.

1.9.1 Nested Form

Forms can be nested in other forms. In the Form.io form designer, a Nested Form element is
selected under Premium and placed in the form. In the properties of Nested Form, the form to be
nested can be selected in the Form tab.

In the Nested Form wizard in the Form tab Save as reference must be deactivated.

1.10 Integrate your own dialog elements

User defined Form.io dialog elements (components) can be embedded both into the TONIC
Editor and the Form.io-Designer in M/Workbench (for example, an input field for an International
Bank Account Number IBAN with validation and formatting rules).

Both the Editor and the designer search for a directory called \\Configuration\formio\js. If such a
directory exists, the content of each file in it is included as a JavaScript script in the Form.io page
as an additional component.

For a Form.io-specific description of how to create your own components, see https://
help.form.io/developers/form-development/custom-components.

1.11 Design dialogs with your own CSS
classes

It is possible to design form.io dialogs with your own CSS classes. To do this, save CSS stylesheets
in the workspace under \\Configuration\formio\css. You can reference all CSS classes defined in
the stylesheets in the form elements using their name. The CSS class is specified under Custom

Form.io 6.26

28

M/TEXT TONIC Form.io Integration

CSS class in the Display area of each dialog element. The styles are expressed both in the Form.io
Designer in M/Workbench and at runtime in the Form.io dialog.

Example of a CSS stylesheet which is saved under \\Configuration\formio\css\defaults.css:

.btn-primary { background-color: silver; border-color: red; }
.btn-primary:hover { background-color: silver; border-color: red; }

.page-item.active .page-link { background-color: silver; border-color: red; }
.page-link { color: red; border-color: red; }

.nav-tabs .nav-link:focus, .nav-tabs .nav-link:hover{ color: red; background-
color: silver; border-color: red; }
.nav-link{ color: red; border-color: red; }

.blueBoldText { color: blue; font-weight: 700; }

.cancelButton { color: red; font-weight: \
900; }

Example for the reference of the CSS class blueBoldText:

1.12 Embedding customized libraries

It is also possible to edit the Form.io designer in M/Workbench. If there is a file named \
\Configuration\formio\builder\formIOBuilder.html in the Workspace, this file will be used in
place of the embedded Form.io page.

You can find an exemplary implementation in the Section 2.5, “Customize the Form.io
designer”.

Form.io 6.26

29

2. Examples

The following examples demonstrate the functionality of Form.io. Examples that refer to only
one Form.io component can be found in the corresponding section for that component.

2.1 A simple input dialog

This simple example demonstrates how to create a dialog for inputting text and a number.

The data model receives the node name name (text type) and extension (number type).

These values will be filled using a Form.io dialog.

1.

Create a new Form.io dialog, either by calling the form editor on the M/TEXT Server via
{Servername}:8080/mtext/formIOBuilder.html or by using M/Workbench.

2.

Drag a text field into the target area:

3.

In the Display tab, fill in the Label and Placeholder edit fields.

Form.io 6.26

30

Examples

4.

5.

Then click Save.

Repeat the same procedure for the second edit field. This time, drag a Number type field
between the clerk edit field and the Submit button.

6.

Once again, fill in the Label and Placeholder fields.

7.

In the API tab, the Property Name parameter has already been filled with the extension
option. This value is derived from the Label. As the node is named the same thing, there is
no need to change the name.

Form.io 6.26

31

Examples

8.

9.

Then click Save once more.

In order to call the dialog from your template, add a user interaction to the document.

10. Turn on the User Interaction Designer.

11. Now add an action link to the Guide.

12. Assign a Label under Properties.

Form.io 6.26

32

Examples

13. Start by entering a small section of code in the Script property.

14. Then switch to the Scripts tab in the template via double-lick.

15. Add the complete script to the action link. The form, data model node $Clerk, and the

options are transferred to the $context.showForm() call.

var formFunc = $context.FormIO.createForm(
                   "\\\\Framework_TONIC_Demo\\Templates\\FormIO\\
                                                        Clerk.formio");
var options = {
 "height": "700",
 "width" : "700",
 "title" : "Clerk"
};
$context.showForm(formFunc, $Clerk, options);

The "height" and "width" values specify the height and width of the Form.io dialog
in the user editor. You can either specify the values without a unit, in which case
the values are interpreted as pixel values. Or you can specify a percentage. Such
relative values refer to the window width.

16. Now, when you call the template on the server, you can click the Clerk dialog in the Guide

and then fill it in.

Form.io 6.26

33

Examples

17. To rename the Submit button, switch to the dialog editor on the server. Click on the Edit

button, located to the right of the Submit button.

You can now rename the button.

18. Save the changes and, if you are working on the server, export the JSON schema once

more. Accept the chances to the Clerk.formio file.

Form.io 6.26

34

Examples

2.2 Design dialogs multilingually

Form.io dialogs can be extended to be displayed in the language of the M/TEXT TONIC user. To
do this, proceed as follows:

1.

The used data model contains the nodes firstname and lastname.

2.

Create the Person.formio dialog as follows.

To make it clear that the names of the dialog elements are to be translated, start
them with a % sign.

3.

For translation to other languages, create a file MyForm.formio.i18n in the folder where
the dialog itself is located..

The name of the file must be the same as the name of the form file and have the additional
extension .i18n. When a form is created, the corresponding .i18n resource is searched for
and given to the formIO.createForm function as another parameter.

Open *.i18n files with a JSON editor. You can add this editor via Help - Install new
software... Under Work With, specify https://boothen.github.io/Json-Eclipse-Plugin/
for example.

To set the JSON editor as the default editor for *.i18n files, open the user
preferences. You can find the assignment under General - Editors - File Associations.

4.

Insert all the labels to be translated into the file in the following format. The strings
specified first correspond to the labels in the dialog. This is followed by the localization in
the source language.

{
 "en": {
  "%firstname": "First Name",
  "%lastname": "Last Name"
 }
}

5.

Do you have a translation service connected to the Serie M/ for automatic translation? Then
connect M/Workbench to the M/TEXT server.

Form.io 6.26

35

Examples

6.

7.

8.

Then focus on the .i18n file in the Project Explorer and select Translate Form Localization
Files (.formio.i18n) from the context menu.

Open the file and check the translated strings. Remove the prefix AUTOTRANSLATED.

If you do not have a translation service connected for automatic translation, add to the file
all the markup to be translated, in the following form (here for german and english). The
strings given first correspond to the labels on the interface in the default language. Then
follows the translation.

{
 "de": {
  "%firstname": "Vorname",
  "%lastname": "Nachname"
 },
 "en": {
  "%firstname": "First Name",
  "%lastname": "Last Name"
 }
}

A default translation file default .formio.i18n can also be created . This is always used when
a form is created. If a specific translation file exists for a form, it will be merged with the
default translation file.

9.

Include the dialog in the template.

10. To change the title of the dialog, the local variable title is adjusted in the action link that

opens the dialog. In the template designer, switch to the Scripts tab and redefine the local
variable:

if ($Metadata.DocumentLanguage.valueOf() == "GER") {
    title = 'Personen';
} else if ($Metadata.DocumentLanguage.valueOf() == "ENG") {
    title = 'Persons';
}

The entire action script looks like this:

var form = $context.FormIO.createForm("Person.formio");
var title ='Person:';

if ($Metadata.DocumentLanguage.valueOf() == "GER") {
    title = 'Personen';
} else if ($Metadata.DocumentLanguage.valueOf() == "ENG") {
    title = 'Persons';
}

var options = {"title": title,
  "height":"800",
  "width":"600",
 }

$context.showForm(form, $Person, options);

11.

For documents with the document language Italian or French, the form in the user editor is
now translated accordingly.

Form.io 6.26

36

Examples

2.3 Custom validation using JavaScript

In this example, the user can insert any number of rows into a Data Grid. However, it should be
ensured that certain values occur only once in a given column.

Custom validation is defined for the Select component within the Data Grid.

The following must be prepared:

• A Data Grid component with the Property Name recipient

• A Select component with the Property Name originalOrDuplicate

• Data Source Values of the Select component with the values Original and Duplicate

Open the form and click the edit button of the Select component:

In the dialog box that opens, we switch to the Validation tab (1) and expand the Custom Validation
section (2):

Form.io 6.26

37

Examples

The validation logic is located in the corresponding JavaScript field. The variable valid must either
be set to true (if validation was successful) or to a user-defined error message, which is then
output:

Form.io 6.26

38

Examples

// get all recipients that should receive an Original instance...
let originalRecipients = data.recipient.filter((recipient, index) => {
    return recipient.originalOrDuplicate == "Original";
});

if (originalRecipients.length > 1 && input == "Original") {
    // when we find more than one recipient we set the validation message...
    valid = "Exactly one original must be selected!";
}
else if (originalRecipients.length == 0) {
    // when we find no recipient at all than one recipient we set the validation message...
    valid = "Exactly one original must be selected!";
}
else {
    valid = true;
}

2.4 Call follow-up form

In some use cases, it should be possible at the end of a dialog to close the dialog or to call up a
subsequent form directly via a button. The following example shows the implementation of such
a case.

In the form shown, the Close button saves the entered text and closes the dialog. The Form 2
and Form 3 buttons, in addition to saving the entered value, cause a subsequent form to be
opened. To do this, they each write a value to the state object of the Promise of the dialog call
($context.showForm()). For this, the action Save to state is selected in the component.

Form.io 6.26

39

Examples

In the template, the state (result.state) is queried in the Promise after calling the dialog.
Depending on whether one of the values was set via the Form 2 or Form 3 button, a subsequent
form is opened.

var form1Func = $context.FormIO.createForm("\\\\Framework_Demo_DE\\FormIO\\de\
\Form1.formio");
var form2Func = $context.FormIO.createForm("\\\\Framework_Demo_DE\\FormIO\\de\
\Form2.formio");
var form3Func = $context.FormIO.createForm("\\\\Framework_Demo_DE\\FormIO\\de\
\Form3.formio");

var options = {
 "height" : $Auftragssteuerung.Defaults.FormIO.win_height,
 "width" : $Auftragssteuerung.Defaults.FormIO.win_width,
 "customCSS" : $Auftragssteuerung.Defaults.FormIO.customCSS,
 "language" : "de",
 "title" : "Formular aufrufen"
};

$context.showForm(form1Func, $CalculateDates, options)
 .then((result) => {
  if (result.submitted) {
   if (result.state == 'submit-form2') { // 'state' property in FormIO button
    $context.showForm(form2Func, $CalculateDates, options)
   }
   if (result.state == 'submit-form3') { // 'state' property in FormIO button
    $context.showForm(form3Func, $CalculateDates, options)
   }
  }
 });

2.5 Customize the Form.io designer

You can customize the Form.io designer to suit your needs. There is the option to predefine your
own dialog elements, which already come with certain definitions such as format and validation
specifications. These can be integrated into the designer.

In addition, you can customize the Form.io designer to your needs, as exemplified in the
Section 2.5.2, “Customize Form.io Designer”.

2.5.1 Develop and integrate your own component

A detailed Form.io description of how to create your own components can be found at
https://help.form.io/developers/form-development/custom-components.

The following points are important when creating formIOBuilder.html for integration with
Designer:

• The attribute data-tonic-builder-inject-scripts on the head element directs the designer to

embed the user defined component’s script references from the folder /Configuration/formio/js.
Otherwise they must be manually referenced from the Custom Builder page.

• The Custom Builder must call the function window.tonicCallbacks.builderChanged() with the

form JSON as a parameter if the created form changes.

• The Custom Builder must define a function called tonicReloadBuilder, which expects a string
containing the form JSON as a parameter - it is called by the designer in order to transfer the
form JSON string when the form is opened in the designer.

Form.io 6.26

40

Examples

To provide your own Form.io component (dialog element), create a JavaScript file in the
\Configuration\formio\js folder which derives its own component from an existing Form.io
component.

In the following example, we include a component that checks at runtime whether the number
entered is an even number.

To do this, the even.js file is created with a validation script, which is subsequently used in the
component:

/**
 * Check if the specified value is a whole even number.
 */
function isEvenNumber(value) {
 if (isNaN(value)) {
  return false;
 }
 value = parseFloat(value);
 return value % 2 == 0;
}

To use the script in an own component, the file EvenComponent.es6 is created. In this file, the
EvenComponent class is created and passed to Form.io via the EvenModule module.

 /**
 * Demo custom form.io component -- text field that just allows to enter whole
 * even numbers.
 */
class EvenComponent extends Formio.Components._components.textfield {
  // Standard schema
  static schema(...extend) {
    return Formio.Components._components.textfield.schema({
      label: 'Even number:',
      key: 'even',
      type: 'kwsoft-even',
      validate: {
        even: true
      }
    }, ...extend)
  }

  // Info for the builder
  static get builderInfo() {
    return {
      title: 'Even number',
      icon: 'angle-right',
      group: 'advanced',
      weight: 0,
      schema: EvenComponent.schema()
    }
  }

  constructor(...args) {
 debugger;
    super(...args)

    this.validators = this.validators.concat(['even'])
    this.validator.validators.even = {
      key: 'validate.even',
      hasLabel: true,
      message(component, setting) {
        return component.t(component.errorMessage('even'), {
          field: component.errorLabel,
          data: component.data
        })
      },
      check(component, setting, value) {
        if (!Formio.Utils.boolValue(setting) || component.isValueHidden()) {
          return true
        }

Form.io 6.26

41

Examples

        // The isEvenNumber() function is from even.js library
        // this is just to show that multiple script files can be injected
        // the scripts are injected in the alphabetical order
        return !value || isEvenNumber(value);
      }
    }

    // Register error messages for the even validator
    this.i18next.addResource('en', 'translation', 'even', 'Please enter a valid even whole \
number.')
    this.i18next.addResource('de', 'translation', 'even', 'Bitte geben Sie eine gültige \
gerade Zahl an.')
  }

  get defaultSchema() {
    return EvenComponent.schema()
  }
}

const EvenModule = {
  components: {
    'kwsoft-even': EvenComponent
  }
}

Formio.use(EvenModule)

The Even number component is now available in the Form.io designer in M/Workbench (under
Advanced).

2.5.2 Customize Form.io Designer

If you want to customize the Form.io designer in M/Workbench, create the file \\Configuration
\formio\builder\formIOBuilder.html. The structure of this file, which builds a Form.io designer,
is as follows:

<!-- Example of a custom builder page used by the M/Workbench TONIC <form.io> designer -->
<html>
    <!-- The 'data-tonic-builder-inject-scripts' attribute on the head element instructs \
the designer -->
    <!-- to inject the custom component script references from the /Configuration/formio/js \
folder. -->
    <!-- Otherwise they must be referenced manually. -->
    <head data-tonic-builder-inject-scripts>
        <!-- Form.IO library references -- these should stay exactly like this -->
        <!-- the designer serves the bundled supported versions for these URLs -->

        <!-- library references begin --->
        <link rel='stylesheet' href='https://stackpath.bootstrapcdn.com/bootstrap/latest/css/
bootstrap.min.css'>
        <link rel='stylesheet' href='https://stackpath.bootstrapcdn.com/font-awesome/latest/
css/font-awesome.min.css'>
        <link rel='stylesheet' href='https://cdn.form.io/formiojs/formio.full.min.css'>
        <link rel="stylesheet" href="https://cdn.form.io/flatpickr/flatpickr.min.css">

        <script src='https://cdn.form.io/flatpickr/flatpickr.js'></script>
        <script src='https://cdn.form.io/formiojs/formio.full.min.js'></script>
        <!-- library references end -->

        <script type='text/javascript'>
      Formio.icons = 'fontawesome';

      var builder;

      function initBuilder(initForm) {
        var builderElement = document.getElementById('builder');

Form.io 6.26

42

Examples

        builder = new Formio.FormBuilder(document.getElementById("builder"), initForm);

        builder.instance.ready.then(function() {
          builder.instance.on('change', function(event, flags) {
            if (!flags) {
                onChangeBuilder(builder.instance.schema);
            }
          });
        })

        onChangeBuilder(initForm);
      }

      var formJSON = "";

      function onChangeBuilder(builderChangeForm) {
        var formElement = document.getElementById('formio');
        var subJSONElement = document.getElementById('subjson');

        if (builderChangeForm.components) {
          formJSON = JSON.stringify(builderChangeForm, null, 4);
          Formio.createForm(formElement, builderChangeForm).then(function(instanceForm) {
            instanceForm.on('change', function(formSubJson) {
              if (formSubJson.data) {
                var subJSON = document.getElementById('subjson');
                subJSON.innerText = '';
                \
subJSON.appendChild(document.createTextNode(JSON.stringify(formSubJson.data, null, 4)));
              }
            });
          });

          /**
           * The custom builder must call the window.tonicCallbacks.builderChanged() with \
the
           * string with the form JSON as parameter, whenever the built form changes.
           */
          if (typeof(tonicCallbacks) !== "undefined") {
              window.tonicCallbacks.builderChanged(formJSON);
          }
        }
      }

      /**
       * The custom builder must define function named 'tonicReloadBuilder'
       * expecting a string with the form JSON as parameter - this will be
       * called by the designer to pass in the form JSON string when opening
       * the form in the designer.
       */
      function tonicReloadBuilder(text) {
     if (formJSON != text) {
          formJSON = text;
          var jsonText = JSON.parse(text);
          initBuilder(jsonText);
     }
      }

      window.onload = function() {
        initBuilder({components: []});
      };

    </script>
        <meta charset="UTF-8">
    </head>
    <body>
        <div class="row">
            <div class="col-sm-12" >
                <h4 class="text-center text-muted">Example custom builder</h4>
                <div id='builder'></div>
                <div class="clearfix"></div>
                <div class="row mt-4">
                    <div class="col-sm-10 offset-sm-2" >

Form.io 6.26

43

Examples

                        <h3 class="text-center text-muted">Form preview: </h3>
                        <div id="formio" class="card card-body"></div>
                    </div>
                    <div class="clearfix"></div>
                </div>
                <div class="row mt-4">
                    <div class="col-sm-10 offset-sm-2">
                        <h3 class="text-center text-muted">Data structure JSON:</h3>
                        <div class="card card-body bg-light jsonviewer">
                            <pre id="subjson"></pre>
                        </div>
                    </div>
                    <div class="clearfix"></div>
                </div>
            </div>
        </div>
    </body>
</html>

Form.io 6.26

44

