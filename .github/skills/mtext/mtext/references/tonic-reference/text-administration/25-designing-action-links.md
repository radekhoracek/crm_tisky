<a id="section_o5g_llp_lpb"></a>

# Designing action links

Action links can be used to perform automated activities for the document such as caching, printing, etc., set metadata and data model nodes, or validate document content. The definition of the activities is done in a script (JavaScript), to which data and functions of the document are made available via a context object**($context**).

For any required user input, a block can be assigned to the action in the data entry area, which is displayed as a modal dialog when the action link is clicked before the action script is executed.

For the use of complex dialogs, the JavaScript library **formIO** is integrated by us.

The definition of the formIO dialog is done in formIO files, which can be called via the **showForm** function in the respective template using a JavaScript.

<a id="section_plq_zg3_thb"></a>

## Finalization of a document

Metadata is data that can be used to control processes in document creation. For example, they can be used for multilingual settings or to make sense of document templates in the editor's template search tree. At this point, metadata should determine the information for continued processing of a document at runtime.

<a id="section_frq_zg3_thb"></a>

### The requirements

- The user should be able to finalize the document by a simple click in the editor, i.e. print, archive or send it by e-mail.
- The document should then be given the status 'Finished' so that it can later be captured and deleted by appropriately configured erasers. It should also be stored with the information on the output channels, transferred to the output management system and closed.

<a id="section_ewq_zg3_thb"></a>

### The implementation

**The following elements must be prepared:.**

- A **project.metadata** in the project or a referenced project with the defined boolean metadata **print, archive and email** in a folder OMS
- Document template in which the metadata OMS\\Print and OMS\\Archive are set to true and OMS\\Email to false (default settings for the selection dialog)
- Output targets defined in the document template (see [Create different output targets](29-m-oms-output-control.md#section_xfk_yms_wjb))

1. Open the document template.
1. Add a *user interaction* in the *structure tree* at document level using the context menu.
1. Open the user interaction designer via  in the toolbar and select *Insert action link in* the context menu in the *Guide* area on the document name.
1. In the *Advanced* tab of the *Properties*view, assign a name that will later be displayed to the user in the editor, e.g. **Finalize**.
1. In the *action script* , set the State metadate, save the document and close it after it has been sent to OMS:

    ```
    $context.setDataValue($Metadata.State,'Finished');
    $context.save();$context.print('OMS');$context.close(); 
    ```
1. Enter a meaningful *note text*for the clerk, e.g. **Close document and send to M/OMS**.
1. For the dialog display, select *Insert field group* via the context menu on the document name in the lower area of the User Interaction Designer in the *Data* area and assign a name in the *Advanced* tab of the *Properties* view, e.g. **Document close**.
1. Add the fields (metadata) **Print**, **Archive** and **Email** via the context menu of the field group.
1. Now connect the action link to the field group. To do this, first focus on the field group and enter a name in the *Properties* view on the *Advanced* tab in the *ID*  field, e.g. **Document closure**. Then focus on the action link and enter the same name in the *Properties* view on the *Advanced* tab in the *Field group ID for modal dialog* field.
1. Finally, to ensure that only the output targets selected by the user are used in OMS, add a *Visible* *if*  condition to the output targets defined in the document so that they are only called if the respective metadatum is set.
1. The desired output media can now be selected in the user editor.

**Good to know...**

|   |
| --- |
| - The User Interaction Designer is activated via the button *(Show / Hide User Interaction Designer*) in the toolbar.<br>- Long action scripts do not have to be entered in the small *Script*field. By double-clicking in the field, the focus jumps to the right place in the *Scripts* tab, where you can easily enter a long JavaScript expression, which can also be multi-line. The *Scripts* tab can also be reached by switching tabs in the content window at the bottom left. At this point, all scripts used in the context of the template are displayed. A validation of the scripts entered here takes place when switching the tab. Endless loops entered by mistake can be interrupted by a timeout in the *User Defaults-M/TEXT-M/TEXT TONIC*window.<br>- Action links can be provided with a visibility condition in the *Visible if* field and thus be displayed contextually.<br>- **Cross reference.**<br>&nbsp;&nbsp;&nbsp;&nbsp;More information about $context can be found in the *target\\bin\\API\\mtextJsDoc\\actionlinks*directory in the product or on kwconnect.<br>- You can configure the action link to be displayed in the user editor toolbar rather than in the *guide*. For more information, see [Toolbar display button](36-reference.md#Eigenschaft_showInToolbarAs). |

<a id="section_ad3_llp_lpb"></a>

## Check document content

Via action links in the *guide of* the M/TEXT TONIC user editor, you have read access to the current document with the context object *$context*, among other things. The following is an example of a use case.

<a id="section_agj_llp_lpb"></a>

### The requirements

The use of a certain model (B) should only be possible if another model (A) exists in the document.

<a id="section_mjk_llp_lpb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with the possibility to insert models and an action link to finalize the document (see [Finalization of a document](#section_plq_zg3_thb))
- User-insertable models (A) and (B)

1. Open the model (A) and assign the ID "MUST" in the *Advanced* property window on the part.
1. Open the model (B) and assign the ID "CAN" to the part in the *Advanced* property window.
1. Open the document template and switch to the Scripts tab.
1. In the action script, before setting the metadatum, use the getByID method to check whether model B without model A exists in the document.

    ```
    if (($context.DOM.part.getById('KANN') != undefined) &&(
    $context.DOM.part.getById('MUSS') == undefined)) {
    throw validationError('B', 'Der Baustein (B) darf nur zusammen mit Baustein (A)
    verwendet werden. Bitte löschen Sie Baustein (B) oder fügen Sie zusätzlich
    noch Baustein (A) ein.');}
    ```
1. If the condition is true, the defined error message will be displayed during finalization.

**Good to know...**

|   |
| --- |
| - The error message configured in the *validationError* function is also listed in the *guide* in the M/TEXT TONIC user editor in the list of error notes. |

<a id="section_jbq_qpv_sjb"></a>

## Creating dialogs for user input with form.io

Input dialogs for the end user are opened in M/TEXT TONIC via an element in the *Guide* section. There is an option to create such dialogs in the *user interaction designer* itself (see [Finalization of a document](#section_plq_zg3_thb)). More complex dialogs can alternatively be included in a document template using the *showForm* function.

There is a standard implementation of the *showForm* function which generates the dialog using the form.io framework. The definition of the dialog content is read from a form.io form definition file, which is located as a resource in an M/TEXT project. There is also the option to generate the showForm JavaScript function for a custom implementation.

<a id="section_i1t_tpv_sjb"></a>

### The requirements

- In the user editor, a dialog is to be opened via a click in the *guide*, via which any number of co-insured persons can be added to a contract.
- The language of the dialog should be based on the document language.

<a id="section_tft_tpv_sjb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a contract
- Data model **contract**, in which a multiple occurring node **CoinsuredPerson** contains the nodes **first name**, **last name** and **date of birth**.

    Note that the structure of the data model must always match the structure of the form 1:1.

1. Open the document template.
1. Include the **Contract** data model in your document template (see [Insert address data into a letter](22-embedding-data.md#section_zk3_mvw_jhb)).
1. In the content area, add the line to the contract: **Co-insured are the following persons**:
1. Create a table below with two columns, one row and a header row.
1. In the *structure tree*, focus on the *row of* the table and insert a loop via the *Logic - Loop* context menu.
1. The focus automatically jumps to the Properties view. Select **$Contract.CoInsuredPerson**under *Loop via* the data model node here.
1. Use the shortcut *Ctrl + Spacebar* to reach the data selection. Insert the data model nodes **$Co-insuredPerson.firstName** and **$Co-insuredPerson.lastName** into the first cell and the data model node **$Co-insuredPerson.date of birth into** the second cell.
1. To create the form using the form *.io*component, select*form.IO* via *File - New - Other*  in the Wizard. Select *Sample Documents* as the container. Assign the name **MyForm**.
1. The form.io designer opens. Here you can create a form via *Drag&Drop*.

    Under *Data* you will find a *Data Grid* element. Drag it to the center area.
1. A dialog opens. Specify **co-insured under** *Label*. In the *API* tab, in the *Property Name*field, enter **CoinsuredPerson**. Save the element.
1. Now drag into the *Data Grid* two text fields*(Textfield*), which you can find under *Basic*. Name them **FirstName** and **LastName.**
1. Since the data type for the **$Contract.CoInsuredPerson.BirthDate** node is stored as Date, drag a Date field under *Advanced* *Date/Time* into the *Data Grid*.

    For all elements, make sure that the *Property Name* specified under the *API* tab matches the name of the associated data model node. This means, for example, the *Property* Name of the *FirstName* text field should be **firstName**, and that of the Data Grid should be **CoInsuredPerson**.
1. Change the *label of* the *Submit* button to **Confirm**.
1. To include the form in the template, switch to the template and create an *action link in* the user interaction (see [Finalization of a document](#section_plq_zg3_thb)).
1. In the *Properties* view, give the *action link* the *name* **Specify Co-Insured Persons**.
1. Double-click on the Script field. This will open the *Scripts* tab, where you can conveniently edit longer scripts.
1. Here, enter the following expression:

    ```
    var form = $context.FormIO.createForm("MeinFormular.formio");
    var title ='Mitversicherte:';
    var options = {"title": title,
    		"height":"800",
    		"width":"600",
    	}

    $context.showForm(form, $Vertrag, options);
    ```

    The *showForm*  function in the last line opens a modal dialog. Its content can also be generated by a custom implementation of the *showForm* JavaScript function. The data exchange between document and dialog is done via a data model node that is passed to the *showForm*function as a parameter, here the data model node **$Contract**.

    The first line of the expression shows the default implementation of the *showForm* function, which generates the dialog using the form.io framework from the **MyForm.formio** file.
1. For translation to other languages, create a file **MyForm.formio.i18n**.

    The name of the file must be the same as the name of the form file and have the additional extension *.i18n*. When a form is created, the corresponding *.i18n* resource is searched for and given to the formIO.createForm function as another parameter.
1. Add to the file all the markup to be translated, in the following form (here for Italian and French):

    ```
    {	"it": {
    "Mitversichert":"Coassicurato",
    "Vorname":"Nome",
    "Nachname":"Cognome",
    "Geburtsdatum":"Data di nascita",
    "Bestätigen":"Confermare",
    "Weitere Person hinzufügen":"Aggiungere un'altra persona"
    	},
    	"fr": {
    "Mitversichert":"Co-assuré",
    "Vorname":"Prénom",
    "Nachname":"Nom",
    "Geburtsdatum":"Date de naissance",
    "Bestätigen":"Confirmer",
    "Weitere Person hinzufügen":"Ajouter une autre personne"
    	}
    }
    ```

    A default translation file default **.formio.i18n** can also be created **.** This is always used when a form is created. If a specific translation file exists for a form, it will be merged with the default translation file.
1. To change the title of the dialog, the local variable *title* is adjusted. In the template designer, switch to the *Scripts* tab and redefine the local variable:

    ```
    if ($Metadata.DocumentLanguage.valueOf() =="ITA") {
        title ='Persone coassicurate';
    } else if ($Metadata.DocumentLanguage.valueOf() =="FRA") {
        title ='Personnes co-assurées';
    } 
    ```

    The result looks like this:

    ```
    var form = $context.FormIO.createForm("MeinFormular.formio");
    var title ='Mitversicherte:';

    if ($Metadata.DocumentLanguage.valueOf() =="ITA") {
        title ='Persone coassicurate';
    } else if ($Metadata.DocumentLanguage.valueOf() =="FRA") {
        title ='Personnes co-assurées';
    }

    var options = {"title": title,
    		"height":"800",
    		"width":"600",
    	}

    $context.showForm(form, $Vertrag, options);
    ```
1. For documents with the document language Italian or French, the form in the user editor is now translated accordingly:

**Good to know...**

|   |
| --- |
| - The form elements offer various design options for the form via their settings. For example, visibility conditions can be specified in the *Conditional*tab, and validation rules for the values to be entered can be specified in the *Validation*tab. The global functions and classes available in the JavaScript context can be found in the documentation, which can be found in the **/target/bin/API/mtextJsDoc** folder after successful assembly or on kwconnect.<br>- You can also specify the height and width of the Form.io dialog using the relative size to the window width, e.g.<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;var options = {"title": title,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"height":"80%",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"width":"60%",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- For creating FormIO dialogs, the**formioOptions** subnode can be supplied to the ActionLink function **showForm** in the JSON parameter**formOptions**:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;var options = {<br>&nbsp;&nbsp;&nbsp;&nbsp;"height":"900",<br>&nbsp;&nbsp;&nbsp;&nbsp;"width":"800",<br>&nbsp;&nbsp;&nbsp;&nbsp;"title":"Personal info",<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;formioOptions: {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sanitizeConfig: {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allowedAttrs: ['ref','src','url','data-oembed-url'],<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allowedTags: ['iframe','oembed'],<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;addTags: ['iframe','oembed'],<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;addAttr: ['url','data-oembed-url']<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;};<br>&nbsp;&nbsp;&nbsp;&nbsp;$context.showForm(form, $Person, options);<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- Nested forms can also be created. To do this, a *Nested* Form is placed in the form in the form.io form designer under *Premium*. In the properties of the *Nested* Form, the form to be included can be selected in the *Form* tab.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Note.**<br>&nbsp;&nbsp;&nbsp;&nbsp;In the dialog of the *Nested Form*, *Save as reference* must be deactivated in the tab *Form*.<br>- Form.io forms have the .formio file extension.<br>- For detailed information on the functions of the **form.io**form designer, please visit `https://help.form.io`. For information about **form.io** in the context of M/TEXT TONIC, see the 'Form_io' manual. |

[Text Administration chapter index](README.md)
