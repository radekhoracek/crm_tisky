<a id="chapter_ky5_wgd_r3b"></a>

# Editor Configuration

The user editor is configured using the **default.editor.layout.xml** resource located in the *Configuration/ui* folder.

The file is opened from the context menu *File - New - Other*... - *M/TEXT TONIC - TONIC user editor configuration* and contains all available predefined options by default. It is divided into six root elements, the content of which can be configured here for the user.

You can extend an existing toolbar or create your own toolbar. Elements can be deleted or moved as described in the [Global configuration](31-configure-the-editor.md#section_wbs_blr_hlb)example.

In addition, you can create your own buttons or define specific shortcuts, as described in the [Project specific configuration](31-configure-the-editor.md#section_j3s_blr_hlb) example.

There are descriptions for the individual root elements as well as for the sub-elements of the file, which you can call up in the view Documentation. Open the view via *Window - Display view - Other*... - *XML - Documentation*. Alternatively, you can call up the auto-completion in the *Code* tab via the shortcut &lt;Ctrl&gt; + &lt;Spacebar&gt;.

The customization of the toolbar of the default interface can be done in the **default.portal.layout.xml** file in the *Configuration/ui* directory. The file is created via *File - New - Other*... - *M/TEXT TONIC - TONIC default interface configuration*. For example, search, mailbox and group mailbox buttons can be edited in this way.

Both the standard interface configuration and the user editor configuration are versioned via the *version* element. When M/Workbench is updated to a new version, a warning is issued if there is a new version of a configuration file. You can then apply your changes to the current version of the file.

**Note.**

You have the option of having words or abbreviations entered in the user editor replaced via auto-correction. For example, you can define that an entered *mfg* will be replaced by *Mit freundlichen Grüßen*. The words to be corrected are managed centrally in the *mtext.conf* file in the *Configuration*project. For more information, see the user manual 'MWorkbench'. In the user editor, the auto-correction can be undone by entering the shortcut &lt;STRG + Z&gt;, so that the actual string to be replaced is output.

## Properties of default.editor.layout.xml

### EditorAreas (default.editor.layout.xml)

The EditorAreas root element contains the default settings for the areas on the left side of the editor (Guide, Navigator (THUMBS element), Data Entry (INPUT element), Component Selection (MODEL element), and Favorites).

### PropertyPages (default.editor.layout.xml)

The root element *PropertyPages* lists the tabs and their components that appear in the *Properties* pane of the editor (on the right).

You can hide individual editing options from the user editor by setting the *visible=false* attribute for the corresponding element. This attribute can be overridden on a per-project basis. To completely remove editing options or entire option blocks, delete their definition in the *default.editor.layout.xml*.

**Note.**

If you want to limit the selection of available styles (e.g., under Paragraph Style, Text Style, Bullets & Numbering, Table Style), use the property [Hide style in editor](36-reference.md#Stil_Stil-im-Editor-verbergen).

### Toolbars (default.editor.layout.xml)

The root element *Toolbars* defines the toolbar at the top of the editor.

The order of the toolbar elements corresponds to their appearance in the editor's toolbar from left to right.

Empty toolbar elements (&lt; Toolbar /&gt;) are used to create space between individual buttons.

### ContextMenu (default.editor.layout.xml)

The *ContextMenu* root element lists the context menu actions available in the editor.

### PredefinedColors (default.editor.layout.xml)

The colors available in the color selection are specified in the *PredefinedColors* root element.

### Shortcuts (default.editor.layout.xml)

The *Shortcuts* root element lists all the keyboard shortcuts available in the editor.

### Settings (default.editor.layout.xml)

Additional settings can be configured in the *Settings* root element.

- If the *AllowSaveAnywayInConflict* property is set to *true*, the *Save Anyway* option will be displayed in the event of a conflict during saving.
- *AnnotationsEnabled* enables annotation in M/TEXT documents.
- The *AutoCollapseSidebar* setting specifies which sidebars in the user editor are automatically collapsed when displayed on a small screen. Possible values are *Left* (left sidebar), *Right* (right sidebar), and *Both* (both sidebars).
- Under *Autosave*, you can specify whether and how often the user editor should automatically save open templates. The value is specified as an integer in minutes. The minimum possible time is one minute.
- *ExportDownloadAlways*: The PDF document created using the *Print/PDF* function is downloaded (*true*) or opened in a new browser tab (*false*). This option is provided because opening the document in a new browser tab may not work in browsers with certain security settings.
- To save space in the guide, the tooltip text for individual guide entries can also be displayed as a tooltip when the user hovers over the guide entry with the mouse in the user editor. To do this, set the value of the *Settings/GuideHintAsBubble* entry to *true*.
- *InplaceFieldBackgroundColor* sets the background color for in-place data fields (with EDIT permissions) and bookmarks in the user editor. The color is used to highlight input fields and is not applied to the document. Format: rgb(X,X,X)
- *InplaceFieldTextColor* sets the text color for in-place data fields (with EDIT permissions) in the user editor. Format: rgb(X,X,X)
- *InputUpdateDelay* specifies the time, in milliseconds, after which a change in an input field triggers a recalculation of the data in the document. The timer starts either after the user leaves the field (if *UpdateOnInputTyping* = false) or while the user is typing, if the user does not press a key for an extended period (if *UpdateOnInputTyping* = true). The default value is 850 ms.
- Use the *ModelPreviewType* property to specify how a model is previewed in the user editor. This setting takes effect when the mouse pointer hovers over a model in the model selection list. Possible values are inline or popup. When *ModelPreviewType*=inline, the model is displayed in the document at the exact location where it would be inserted. When *ModelPreviewType*=popup, the model is displayed on its own in a separate window. This can increase display speed.
- *ModelPreviewType* determines how models are displayed during model selection. The default is inline, which embeds the models as a preview in the document when the user hovers the mouse pointer over the model name. In this case, the model appears at the exact location where it will be inserted. Alternatively, the content of models can be displayed in a separate pop-up window using popup.
- *OpenInResponsiveMode* specifies whether a document that has the *Content Page Binding* property set to unknown is displayed in the TONIC Editor as pageless (*true*) or page-bound (*false*).
- If the *PasteUnformattedTextOnly* property is set to true, the system is configured globally so that text from the clipboard is always pasted without formatting.
- *ShowConfirmationOnCloseAlways* controls whether the browser's confirmation dialog, which appears when the browser window is closed, should be displayed (*true*) even if there are no unsaved changes in the document.
- *ShowRuler* specifies whether rulers are displayed (true) or not (false). The vertical ruler is for informational purposes only; the horizontal ruler is used to control tabs, indents, and table columns.
- *ShowSpinnerThreshhold* specifies the time in milliseconds after which a “loading spinner” is displayed during an update. Default: 1000. A value of -1 prevents the spinner from being displayed.
- *UpdateOnInputTyping* specifies whether user input in the data entry area immediately updates the document's data state and thus instantiates the document. The value *true* causes the document's data state to be updated as the user types in an input field. This can be time-consuming and may negatively impact performance in the user editor. The value *false* (default) means that the document's data state is updated to the current value only when the user exits the input field.
- *ValidateTextInsertion* specifies whether the system checks that entered text contains only printable characters. Possible values are *none* (default; no check is performed), *auto* (only characters included in the current font are allowed), and *codepage* (only characters included in a specified code page are allowed).
- *Zoom* defines the initial zoom level at which the editor opens. Valid values are \[30, 50, 75, 100, 125, 150, 200, 250, 300\]. If the configuration contains values outside this range, the closest value within the range is selected.
- <a id="ShowModelFrameAlways"></a>

    *ShowModelFrameAlways* controls whether block frames should also be displayed for blocks (*true*) that cannot be moved or deleted. This setting allows users to see the block name in the editor when they click on a locked block. This enables them to provide feedback to the editorial team regarding the block in question, for example, if there are text errors within the block.

<a id="section_ggd_dns_b1c"></a>

## Editing templates

**Note.**

This section applies to M/TEXT TONIC. In M/TEXT Classic, test documents are defined in the project properties.

Editing templates are used in the Serie M/ (particularly for M/TEXT TONIC and the Content Hub) to edit models in an appropriate context without having to insert them into a template first.

They provide more realistic conditions within an editing environment that includes data provision and layout, where only the model itself can be edited. The editing template itself remains unchangeable.

When an editor in the Content Hub is working on a model in an editing template, she can only modify the model. Although the editing template is visible in the editor area, it cannot be modified. The *Structure* area displays only the structural elements of the model.

Editing templates are created and managed in M/Workbench. An editing template is a standard template that contains a model call with the property *Editing placeholder (name pattern)*. When the template is opened in the Content Hub or in M/Workbench, this “marked” model is replaced by an actual model.

The mapping of which model is opened with which editing template is defined in the resource `model-editing-templates.met`. This file contains a list of all models – or the *Editing placeholder (name pattern)* for them – that are to be opened in editing templates within the project or its subprojects.

When opening a model, M/Workbench searches the edit template assignments in the following order:

1. Mapping in the current project
1. Mappings in referenced projects
1. Mapping in the *Configuration* project

When a model is opened, the "closest" editing template assignment in which a name pattern applies to the model is used. If a model requires specific data provision, you must ensure that this is guaranteed in the editing template at the insertion point. If the type of model does not match the first insertion point found (e.g. a ContainerPart model does not match a SectionPart reference), the model cannot be opened with the editing template.

**Example.**

Example of an editing template assignment *model-editing-templates.met*, in which all models located in a *Model* folder are assigned to the *EditTemplate* editing template. The insertion point must also be correctly defined in the *EditTemplate* template.

**Please note.**

When a model is opened, the system first searches for a suitable name pattern in the nearest editing template assignment. The first *target* found is used, not the most specific *target*.

<a id="section_bln_q5p_jkc"></a>

### Create an editing template

Create an editing template so that models are displayed in a specified context when opened on their own.

The editing placeholder in the editing template must match the type or element type of the model.

To create an editing template, proceed as follows:

1. Open M/Workbench.
1. Specify how many edit template mappings *model-editing-templates.met* you need and in which projects in your Workspace they should be saved.

    **note.**

    When opening a model, M/Workbench searches the edit template assignments in the following order:

    1. Mapping in the current project
    1. Mappings in referenced projects
    1. Mapping in the *Configuration* project

    The first mapping whose naming pattern matches the open model determines which editing template is used.
1. Create/copy a template that is similar in structure to other templates in your framework or project. You can name this template, for example, *Editingtemplate.template*.
1. Save the template.

    **note.**

    The nearest editing template assignment, *model-editing-templates.met*, is automatically updated.

    If no editing template assignment yet exists in the project or in a referenced project, M/Workbench automatically creates the file in the project *Configuration*.

If a model is opened from the Project Explorer in the Content Hub or in M/Workbench, it is displayed in the context of the “next” configured editing template for which the name pattern matches the editing placeholder. The template itself cannot be modified.

<a id="section_jsp_zyq_jkc"></a>

### Create an editing template assignment

The mapping of which model is opened with which editing template is defined in the resource `model-editing-templates.met`. This file contains a list of all models – or the editing placeholders (name references) for them – that are to be opened in editing templates.

The file is automatically created or updated in the project or in the project *Configuration* when you define an editing placeholder.

If you want to use additional editing template assignments in addition to the one in the *Configuration* project, follow these steps:

1. Open the *New – Other...* menu.
1. Select *M/TEXT TONIC – TONIC Model-Editing Template Assignments*
1. Confirm by clicking *Next*.
1. Select the container to save to.

    **note.**

    We recommend saving these in the *Configuration* project, where they will be accessible to all projects.
1. Confirm by clicking *Finish*.

<a id="section_grz_mtq_jkc"></a>

### Define an editing placeholder

To create an editing placeholder in an editing template, follow these steps:

1. Open the desired editing template.
1. Select the model reference in the edit template's structure tree.
1. Open the *Properties* view and, on the *Advanced* tab, enter the names or name patterns of the models for which this template is to be used as an editing template in the *Editing placeholder (name pattern)* property.

    You can specify individual models, entire folders, or regular expressions.

You have now defined an editing placeholder.

Defining an editing placeholder automatically updates or creates the file `model-editing-templates.met` in the project or in the project *Configuration*. This resource determines which model is opened with which editing template. The file contains a list of all models and their corresponding editing placeholders (name patterns) that are to be opened in editing templates (see [Create an editing template assignment](#section_jsp_zyq_jkc)).

[Text Administration chapter index](README.md)
