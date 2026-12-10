<a id="chapter_ck3_yqh_2lc"></a>

# Configure the Editor

<a id="section_wbs_blr_hlb"></a>

## Global configuration

A button can be positioned and configured both cross-project and project-specific. For a cross-project representation of a button, the configuration is done in the **default.editor.layout.xml** file. The following example shows how the user interface can be customized across projects.

<a id="section_ocv_wgd_r3b"></a>

### The requirements

- The M/TEXT TONIC editor is to be preconfigured for the end user.
- The color of the editor interface should match the corporate design of the company.
- The *OMS* option in the *Print* menu in the editor toolbar is to be deleted because a separate *guide entry* is provided for this option.
- It should be possible to generate HTML for all documents.

<a id="section_mgv_wgd_r3b"></a>

### The implementation

1. Select in M/Workbench in the menu *File - New - Other*... - *M/TEXT TONIC - TONIC user editor configuration*.
1. Then set the *branding color of* the M/TEXT TONIC editor in the following dialog by clicking on the colored field.

    The branding *foreground* color specifies the color in which text and symbols are output on a background in the branding color. Possible values are black and white.
1. The **default.editor.layout.xml** configuration file created in the *Configuration/ui* folder is opened automatically. It contains various default settings. To remove the *OMS* option of the *Print* menu from the editor toolbar, find the *Toolbars/Toolbar/ComplexAction* element, which has the content *ActionCode:DOCUMENT_EXPORT* in the *code* attribute. To use the search function via the shortcut *Ctrl + F*, switch to the *Source* tab, which is located at the bottom left of the Designer and contains the XML source text.
1. Use the context menu *Remove* to delete the corresponding node *ComplexAction/Actions/Action* whose attribute *code* has the content *ActionCode:PRINT_OMS*.
1. To make the generation of HTML available across projects, use the context menu to add another *Action* child element to the **default.editor.layout.xml** file and the corresponding attributes.
1. Perform a repository synchronization in the *M/TEXT Server* perspective.

    You have designed the user editor in the corporate colors, removed a button and created a button to generate an HTML document.

**Good to know...**

|   |
| --- |
| - Multiple output targets can be defined in one button for the EXPORT_PDF and PRINT_OMS ActionCodes. For example, a document can be exported as TIFF and sent to OMS at the same time.<br>&nbsp;&nbsp;&nbsp;&nbsp;*Destination* and *AdditionalDestinations* can be used to define the output targets. They must be named exactly like the destinations created in *mtext.conf.xml*. *AdditionalDestinations*accepts a comma-separated list of names.<br>&nbsp;&nbsp;&nbsp;&nbsp;The *title* attribute can be used to customize the button name. It can also be localized, e.g. *title-it* for Italian.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Example.**<br>&nbsp;&nbsp;&nbsp;&nbsp;```xml<br>&nbsp;&nbsp;&nbsp;&nbsp;<Action code="ActionCode:EXPORT_PDF" role="BUTTON"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;parameter="Destination=tif AdditionalDestinations=OMS"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;title="Als TIFF exportieren" title-it="Esporta in TIFF"/><br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- By default, the model list is opened in the user editor via the hash key #. The INSERT_MODEL_MENU entry can be used to specify a different shortcut for opening the model list.<br>- In the default **.editor.layout.xml** file it is also possible to change the default colors that a user can select in the user editor.<br>&nbsp;&nbsp;&nbsp;&nbsp;If you want to add, delete or change the name of colors (important for using the user editor with a screen reader), stick to the following format:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can also enter *none* as the color value.<br>- You can also add elements and attributes using the *Source*tab. Here, the &lt;Ctrl&gt; + &lt;Space&gt; shortcut provides you with auto-completion.<br>&nbsp;&nbsp;&nbsp;&nbsp;```xml<br>&nbsp;&nbsp;&nbsp;&nbsp;<Action<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;code="ActionCode:EXECUTE_SCRIPT" role="BUTTON"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;name="HTML Vorschau" title="HTML"<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;title-de_DE="Exportiere nach HTML"><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<Script><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$context.export('application/html');<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</Script><br>&nbsp;&nbsp;&nbsp;&nbsp;</Action><br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- The &lt;Script&gt; element with CDATA content is used to define a script that will be executed in a custom toolbar or menu button.<br>- You can change the icons of the buttons in the M/TEXT TONIC User Editor, the Standard UI and the Content Hub UI. You can also add icons to buttons you define yourself. For this, the graphic files must be available in the *ui/icons*folder - either globally in the *Configuration* project or for project-specific use in an M/TEXT project.<br>&nbsp;&nbsp;&nbsp;&nbsp;To include a specific icon, add the *icon* attribute to the *Action* or *ActionModification* element in the corresponding configuration file. Assign as value the name of the graphic (e.g. *save.png*) or a relative path referring to the *ui/icons* folder (e.g. *selected/save.png*).<br>&nbsp;&nbsp;&nbsp;&nbsp;To use a different icon when the action is disabled or selected, add the *disabledIcon* or *selectedIcon* attributes and assign the path to the graphics file as the value here as well. Actions are disabled if they are not available at this point. For example, selected is the icon for bold print, if the mouse pointer is inside a bold text.<br>&nbsp;&nbsp;&nbsp;&nbsp;Icons must be available as PNG or GIF files and are converted to PNG at runtime. Icons for symbols in the editor use the format 24px x 24px. Icons in the document list have the size 32px x 32px. Larger graphics are cut off. Smaller ones remain unchanged, but therefore do not appear centered. |

<a id="section_j3s_blr_hlb"></a>

## Project specific configuration

Project specific settings of the user editor are done via the resource *editor.layout.modifications.xml*. This is shown in the following example:

**Note.**

The *editor.layout.modifications.xml* file must be located in the project in a *ui* folder and must not be located in the Configuration project.

<a id="section_wd2_jss_jwb"></a>

### The requirements

- Project specific a new button **Finalize** should be available in the respective user language in the toolbar of the editor.
- The shortcut for italics in a project should depend on the user language.

<a id="section_xd2_jss_jwb"></a>

### The implementation

**The following elements must be prepared:.**

- The resource **default.editor.layout.xml** (see [Editor Configuration](17-editor-configuration.md#chapter_ky5_wgd_r3b)).

1. Open the resource **default.editor.layout.xml** in the *Configuration* project in the *ui* folder.
1. The **Finalize** button should be positioned at a specific place in the editor. To achieve this, use the context menu in the *Toolbar* root element to add another *Action* element with the following attributes:

    The button is now positioned. However, it does not yet have a function.
1. In order for the button to fulfill its function, create the file *editor.layout.modifications.xml* in a subfolder *ui* in the project in which the button is to appear via the *context* menu New - File.
1. Then add subsequent elements as well as the corresponding attributes via the context menu.

    You can also add the attributes and elements via the *Source* tab:

    ```xml
    <UIModification>
      <ActionModifications>
        <ActionModification
        name="Finalize"
        code="ActionCode:EXECUTE_SCRIPT"
      	title="Finalize"
        title-de_DE="Finalisieren"
        title-fr_FR="Finaliser"
        description ="save document, send to OMS and close"
        description-de_DE ="Dokument speichern, an OMS senden und schließen"
        description-fr_FR ="Enregistrer le document, l'envoyer à OMS et fermer">
        	<Script>$context.setDataValue($Metadata.State,'Finished');$context.save();
               $context.print('OMS');$context.close();
               </Script>
        </ActionModification>
      </ActionModifications>
    </UIModification>
    ```

    The *ActionModification* element is now created. The *name* attribute references the button created in the **default.editor.layout.xml**resource. The *script* to be executed is specified under the *Script* element. The attribute *title* defines the title of the button in the user editor. For *description* a tooltip is stored, which displays the information contained in it when viewed.
1. The element with the abbreviation *-language_region* provides the title and description in multiple languages. Add title and description in all project languages.

    In addition, the *enabledIf* and *visibleIf*attributes can be defined, both of which contain a JavaScript expression that outputs a boolean value. The attributes determine whether the button is enabled or visible and are recalculated after each data change. The default assignment is *true* for both.
1. The shortcut for italics in a project should be based on the user language. For this purpose, the project-specific file is adapted accordingly. To do this, add another *ActionModification* element with the following attributes to the *editor.layout.modifications.xml* file:
1. The attribute *shortcut* points to a resource *ui.i18n*, which can be created specifically for different user languages in the project. The name of this resource is freely selectable.

    Create a file under the name **editor.layout.modifications_en_DE.js** in the structure tree of the respective project via *New - File*.
1. Various objects for German-speaking users can be stored in this file. For switching to italics please insert the following line:

    ```
    ui.i18n.set("kursiv", "CTRL K");
    ```

    The first option refers to the name of the language-specific object assigned in the *editor.layout.modifications.xml* file in the *shortcut* attribute. The second option defines the shortcut for German-speaking users.
1. Then, for English-speaking users, create the **editor.layout. modifications_en_GB.js**file with the contents:

    ```
    ui.i18n.set("kursiv", "CTRL I");
    ```

    For users for whom no language-specific file is defined, the shortcuts defined in the **default.editor.layout.xml** resource apply.
1. You have added an additional **Finalize** button to the user interface for one project and customized a button combination to match the user's language. In other projects, you can create a similar *editor.layout.modifications.xml* file in which the *Finalize* button is assigned differently and any other project-specific changes are made.

**Good to know...**

|   |
| --- |
| - Standard buttons can also be deactivated or hidden on a project-specific basis. To do this, add the button defined via an *Action*element from the **default.editor.layout.xml** as an *ActionModification* to the *editor.layout.modifications.xml* file and extend it with an *enabledIf* or *visibleIf* attribute with a JavaScript expression as value.<br>&nbsp;&nbsp;&nbsp;&nbsp;The following graphic shows how the button for inserting a table is generally hidden on a project-specific basis.<br>- User-defined toolbar buttons can be defined in the *default.editor.layout.xml*file and assigned the properties *visible* and *enabled* there. For example, they can be globally hidden*(visible="false"*) or disabled*(enabled="false"*) and then made visible (visible="*true*") or enabled (*enabled=*"true") project-specifically via the *editor.layout.modifications*.xml file. |

<a id="section_myk_cmz_cqb"></a>

## Customize TONIC standard user interface

The M/TEXT TONIC default interface provides documents and templates that can be opened for editing. The default interface can be configured using the **default.portal.layout.xml** file in the *Configuration/ui* folder. The following example shows how to customize the standard interface toolbar.

<a id="section_hfl_cmz_cqb"></a>

### The requirements

- The buttons **Templates** and **Documents** should be displayed in the toolbar instead of in the drop-down menu.

<a id="section_kll_cmz_cqb"></a>

### The implementation

1. Create the resource **default.portal.layout.xml** via *File - New - Other*... - *M/TEXT TONIC - TONIC default interface configuration*.
1. The default **.portal.layout.xml**file opens. It has an XML structure. In the *Toolbar* element there are two *ComplexAction* elements that define expandable menus. In between there are some buttons defined directly on the toolbar. The order of the elements corresponds to their arrangement in the toolbar of the standard interface.
1. Change the *role* attribute of the first *action element* on the LABEL toolbar to SEPARATOR to create a distance on the standard UI toolbar.
1. The first element *ComplexAction* contains the selection buttons **Templates** and **Documents**, which should be moved directly to the toolbar. Move the two *Action elements* out of the *ComplexAction* to the top of the toolbar.
1. Delete the first *ComplexAction* element, which now no longer contains any *action elements*.
1. Save the file and synchronize it with the server.
1. Open the TONIC default interface in the browser using the URL *http://&lt;hostname&gt;:&lt;port&gt;/mtext/app/ui/templates/folder/templates* and check the result.

**Good to know...**

|   |
| --- |
| - In the *Toolbar* element, the *Action* and *ComplexAction* elements are supported. The *Action* element defines a button that is displayed directly in the toolbar, while the *ComplexAction* element defines a button with a drop-down menu. The MENU ("hamburger" style) and DROPDOWN_BUTTON (combo box style) representations are available here.<br>&nbsp;&nbsp;&nbsp;&nbsp;&#124; role="MENU &#124; role="DROPDOWN_BUTTON" &#124;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#124; --- &#124; --- &#124;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#124;  &#124;  &#124;<br>&nbsp;&nbsp;&nbsp;&nbsp;The drop-down menu in "hamburger" style has three columns by default. A separator or a nested *ComplexAction element* can be used to change the number of columns.<br>&nbsp;&nbsp;&nbsp;&nbsp;In drop-down menus, nested *ComplexAction elements* are ignored and all buttons are displayed in a list on one level.<br>- The columns of the document list displayed in the M/TEXT TONIC user editor can be customized. In the default.portal.layout.xml file, using the XML editor of the M/Workbench, e.g. under *PortalUI - DocumentList - Columns*, an additional column can be created by right-clicking on the context menu*(Add subordinate element - Column*) and assigning an appropriate value.<br>- The attributes *title*and *description* can be localized. For example, **title-de_CH** sets the title for Swiss-German users.<br>- Since shortcuts are not supported in the standard interface, the attribute *shortcut* is ignored. Likewise, it is not possible to script a button. |

[Text Administration chapter index](README.md)
