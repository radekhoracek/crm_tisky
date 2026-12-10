<a id="section_vr2_kvk_kkb"></a>

# Multilingualism

<a id="title_q3d_5fw_zkb"></a>

The system settings (menu, system messages, etc.) in M/TEXT TONIC are automatically based on the user language set in the system.

Based on the document language (system metadata *DocumentLanguage*), document contents can be defined and output in multiple languages.

Document-related user guidance (guide, data area) can be stored in different languages and displayed either in the user's language or in the document language.

<a id="section_uhl_ywb_f3c"></a>

## Multilingual design of document contents with AI translation service

In this example, a document is designed to be output in the document language.

<a id="section_lr4_ttt_33c"></a>

### The requirements

The document content should be output in German (Switzerland, default), Italian (Switzerland) or French (Switzerland) depending on the document language.

<a id="section_mr4_ttt_33c"></a>

### The implementation

**The following elements must be prepared:.**

- Project with a *project.metadata* file
- Data model (in the example: letter) and mapping with customer data with a data model node (in the example: language), in which the language of the customer is passed in an abbreviation**(de_CH**, **it_CH**, **fr_CH**).
- Document template with data definition and at least one model containing one or more paragraphs with text.
- Test data (xml) with different language abbreviations.
- For automatic translation using an AI service, this service must be configured and a connection from M/Workbench to the M/TEXT server must exist.

1. Focus the project in the project explorer and select *Manage project languages* in the context menu.
1. In the following dialog, add the languages Italian (Switzerland) and French (Switzerland) using the *Add* button and confirm the changes. The default language (here German) is defined in the configuration file *mtext.conf.xml* and does not need to be selected additionally.
1. Open the *project.metadata*file and select the *DocumentLanguage* system metadata. Since the document language is to be determined flexibly from the customer data, calculate it from the data model node into which the language is mapped (here Language).
1. Save the *project.metadata* file and open the document template.
1. In the structure tree at the level for which you want to define subordinate text in additional languages*(document, container, part, paragraph*...), select *Insert into - Translations* in the context menu.
1. Then select the languages Italian and French in the following dialog.

    If you have connected an AI service, you can have the translations created automatically. To do this, select the option *Insert prefix "AUTOTRANSLATED:"*. This makes it easy to find the automatically translated texts so you can check them.
1. The paragraphs are then automatically translated for each language and marked with AUTOTRANSLATED:.
1. To check the translation of the texts in the respective languages, enter the value **it_CH** in the *DocumentLanguage* field in the *Data* view at document level. The paragraphs for Italian, beginning with AUTOTRANSLATED:, are now displayed in the editor and can be checked. Also delete the prefix AUTOTRANSLATED:.
1. Then change the *DocumentLanguage* to **fr_CH**and enter the French text.
1. Delete the *DocumentLanguage*value and check your changes by switching to data with Italian and French language abbreviations in the test cases.
1. Check whether any AUTOTRANSLATED labels have been overlooked by clicking the search icon in the structure tree and selecting AUTOTRANSLATED in the selection field at the bottom. Any remaining occurrences will be displayed. These may also be found in the *Properties* view if they are titles in the user guide (see [Design multilingual user guidance with AI translation service](#section_vp5_fsw_23c)).
1. You have designed your document template with different languages, and your customers will receive the document template in the language that is stored for the customer.

**Good to know...**

|   |
| --- |
| - The *$document* object can be used to access data model instances that exist in the document across data models.<br>- If a new or changed translation is checked by another person or department, you can mark the translations. To do this, delete the TRANSLATE prefix and select Mark for *review* in the context menu in the structure tree of the translated paragraphs. This will give the paragraph the prefix REVIEW.<br>- As an alternative to checking the translated texts in M/Workbench, you can generate a translation file in CSV format. You can forward this to a translation agency or similar for checking (see [Exporting and importing translation files](#section_q1y_by4_psb)) |

<a id="section_skv_3gk_f3b"></a>

## Multilingual design of document contents without AI translation service

In this example, a document is designed to be output in the document language.

<a id="section_ynv_3gk_f3b"></a>

### The requirements

The document content should be output in German (Switzerland, default), Italian (Switzerland) or French (Switzerland) depending on the document language.

<a id="section_brv_3gk_f3b"></a>

### The implementation

**The following elements must be prepared:.**

- Project with a *project.metadata* file
- Data model (in the example: letter) and mapping with customer data with a data model node (in the example: language), in which the language of the customer is passed in an abbreviation**(de_CH**, **it_CH**, **fr_CH**).
- Document template with data definition and at least one model containing one or more paragraphs with text.
- Test data (xml) with different language abbreviations.

1. Focus the project in the project explorer and select *Manage project languages* in the context menu.
1. In the following dialog, add the languages Italian (Switzerland) and French (Switzerland) using the *Add* button and confirm the changes. The default language (here German) is defined in the configuration file *mtext.conf.xml* and does not need to be selected additionally.
1. Open the *project.metadata*file and select the *DocumentLanguage* system metadata. Since the document language is to be determined flexibly from the customer data, calculate it from the data model node into which the language is mapped (here Language).
1. Save the *project.metadata* file and open the document template.
1. In the structure tree at the level for which you want to define subordinate text in additional languages*(document, container, part, paragraph*...), select *Insert - Translations* in the context menu. Then select the languages Italian and French in the following dialog.

    The paragraphs will then be duplicated for each language and TRANSLATE will be added.
1. To translate the texts into the respective languages, enter the value **it_CH** on the document level in the view *Data* under *DocumentLanguage*. In the editor, the paragraphs for Italian, starting with TRANSLATE, are now displayed and can be translated.
1. Then change the *DocumentLanguage* to **fr_CH**and enter the French text.
1. Delete the *DocumentLanguage*value and check your changes by switching to data with Italian and French language abbreviations in the test cases.
1. You have designed your document template with different languages, and your customers will receive the document template in the language that is stored for the customer.

**Good to know...**

|   |
| --- |
| - The *$document* object can be used to access data model instances that exist in the document across data models.<br>- If a new or changed translation is checked by another person or department, you can mark the translations. To do this, delete the TRANSLATE prefix and select Mark for *review* in the context menu in the structure tree of the translated paragraphs. This will give the paragraph the prefix REVIEW. |

<a id="section_q1y_by4_psb"></a>

## Exporting and importing translation files

This example shows how to export CSV files for translation of TONIC templates and models and how to import them after translation.

<a id="section_ljy_by4_psb"></a>

### The requirements

- In an existing template with translation elements, several paragraphs are changed in the default language.
- A file is to be created in which the elements to be translated can be quickly found or filtered.
- After the corresponding elements of the file have been translated, the translations are to be imported into the template.

<a id="section_mjy_by4_psb"></a>

### The implementation

**The following elements must be prepared:.**

Template containing paragraphs in **de_CH**(default), **fr_CH** and **it_CH** languages.

1. Open the document template.
1. Open the Data view and enter the value **de_CH** or the default language under *DocumentLanguage*.
1. Make a change to a paragraph text.
1. To make the paragraph where there was a change recognizable for translation, select the *translations of*the paragraph in the structure tree and select Mark for *review* in the context menu.

    The text *REVIEW:*has been inserted into the translation elements.
1. If you make changes to a paragraph text that does not need to be applied in the other languages (for example, correcting typos), do not mark the translations for correction.
1. Once all changes have been made, the paragraph translations are exported to a CSV file. To do this, select in the menu *File - Export*... - *M/TEXT TONIC - TONIC Paragraph Transl*ations.
1. Follow the instructions in the dialog. You will receive a CSV file in the specified folder, which has the following structure in each line:

    ```
    "<Absoluter Resourcenname>","<Text (Standardsprache)>",
    "<Text (Sprache x)>","<Outdated Markierung (Sprache x)>",
    "<Text (Sprache y)>","<Outdated Markierung (Sprache y)>", ...
    ```

    All paragraphs in the resources are considered. Even those that do not have a *translation* element. Paragraphs without translatable content are not exported. The *Outdated* label indicates whether the text in the default language in this paragraph has been changed in the TONIC template designer (in the Design tab).
1. For translation, import the file in a spreadsheet program. For translation applies:

    - Do not change the resource name or the default language text.
    - Translate texts that begin with *TRANSLATE:*.
    - Check texts that begin with *REVIEW:*. In most cases, the text in the source language has been changed here.
    - Check texts that begin with *AUTOTRANSLATED:*. These have been translated automatically and may contain errors.
    - Delete translations to a language by deleting columns in the CSV file.
    - Add additional translation languages by inserting appropriate columns.
    - Delete individual entries that should not be translated.
    - You can also add more paragraphs as rows. In this way, the template can evolve during translation. However, an error will be issued during import if the paragraph does not exist in the template.
    - Styles that cover the entire paragraph are deliberately not included in the translation file.
    - The styles *italic* and *bold* can be specified within a paragraph for individual paragraph parts as follows: **Text{italics}italic text{italics}text** or **Text{bold}bold text{bold}text**. The marks can be in any order. This applies analogously to all other styles.
    - You cannot insert additional styles into the text in the translation file if they are not also present in the original text (or in the existing translated paragraph).
    - Named styles, IDs or hyperlinks are identified by corresponding elements in the CSV file and can be used under the same name in the translation if they are also included in the original text in the same paragraph.
    - Unnamed styles within the text are marked by a {style} element in the CSV file. Changing these styles in the translation file is therefore not possible. When importing the CSV file, a {style} element is assigned the same style that is used in the source language (or the existing translated paragraph).

        If there are several {style} elements in a paragraph, their order in the translation during import will always be the same as in the source language (or the already existing translated paragraph). Therefore, it is problematic to swap text parts within the translation file that contain different unnamed styles. The order of the styles is maintained even if the text has been rearranged.
    - Except for text, you cannot generate components of a span by inserting them into the CSV files. However, if a component of a span is already defined in the source language, you can use it in the translation (for example, page number, graphic, input field, etc.).
1. After translation, import the CSV file again. To do this, use the wizard under *File - Import*... - *M/TEXT TONIC - TONIC Paragraph Translations* and follow the instructions.
1. The translated texts are now inserted into your resources.

**Good to know...**

|   |
| --- |
| - Importing a CSV file with paragraph translations works according to the atomicity principle. So the import always works completely or not at all and does not stop after a part of the changes. |

<a id="section_vp5_fsw_23c"></a>

## Design multilingual user guidance with AI translation service

This example shows how to adapt the user guidance in the user editor in the guide to the document language or to the user's language.

<a id="section_wp5_fsw_23c"></a>

### The requirements

The entries in the guide and in the data entry area should be displayed in the user's language and the user should thus be guided through document editing in his or her language.

<a id="section_xp5_fsw_23c"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with fields for user interaction.
- The project languages must be preconfigured.
- For automatic translation using an AI service, this service must be configured and a connection from M/Workbench to the M/TEXT server must exist.

1. Open the document template.
1. Focus on an element in the structure tree that contains user guidance elements.
1. Select *Insert into – Translations* from the context menu.
1. In the following dialog box, select *Generate translations for UI elements* and the option *Add "AUTOTRANSLATED:" prefix*. This makes it easy to find the automatically translated texts so that you can check them yourself or have them checked.

    Select all languages to be translated and the source language.
1. To check the automatically translated names, open the search bar in the structure tree.
1. Select the search term AUTOTRANSLATED: from the selection field below.
1. Check the translated strings in all elements displayed in the *Properties* view by opening the localizable properties (Title, Description, etc.) in the *Properties* view.
1. Delete the prefix AUTOTRANSLATED: after checking the translation.
1. Test the translation result directly in the user editor. To do this, select a test case in the respective language and click the *Template Test button in the user editor* in M/Workbench. .
1. By default, the titles in the guide and data area are displayed in the document language after these adjustments.

    To display the entries in the user's language, open the configuration file for the editor interface, *default.editor.layout.xml*, and add a new element in the *Design* tab in the context menu of the ui node: *Add Child – New Element...*
1. Set the element name to **UIContributionLanguage** and enter **UserLanguage** as the value.

**Good to know...**

|   |
| --- |
| - The configuration file **default.editor.layout.xml** is created via *File - New - Other - M/TEXT TONIC - TONIC user interaction designer configuration* in the *Configuration/ui*folder of the workspace. (For more information, see [Editor Configuration](17-editor-configuration.md#chapter_ky5_wgd_r3b).)<br>- As an alternative to checking the translated texts in M/Workbench, you can generate a translation file in CSV format. You can forward this to a translation agency or similar for checking (see [Exporting and importing translation files](#section_q1y_by4_psb)) |

<a id="section_pmj_qmg_l3b"></a>

## Designing multilingual user guidance without AI translation services

This example shows how to adapt the user guidance in the user editor in the guide to the document language or to the user's language.

<a id="section_uqj_qmg_l3b"></a>

### The requirements

The entries in the guide and in the data entry area should be displayed in the user's language and the user should thus be guided through document editing in his or her language.

<a id="section_k5j_qmg_l3b"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with fields for user interaction.
- The project languages must be preconfigured

1. Open the document template.
1. Focus on the guide entry to be customized in the User Interaction Designer.
1. In the *Advanced* tab of the *Properties*view, click in the *Label* field and use the button  button to open a dialog in which you can enter the corresponding translations.
1. The designation in the data area can also be adapted accordingly in the *Properties* view. If no designation is specified in the *Properties* view, the values entered in the *Validation* tab of the data model are used, which can also be localized there.
1. Test the translation result directly in the user editor. To do this, select a test case in the respective language and click the *Template Test button in the user editor* in M/Workbench. .
1. By default, the designations in the Guide and data area are displayed in the document language after these adjustments.

    To display the entries in the language of the respective user, open the configuration file of the editor interface **default.editor.layout.xml** and add a new element in the tab *Design* in the context menu of the node *ui*: *Add subordinate element - New* element...
1. Assign **UIContributionLanguage** as the element name and enter **UserLanguage** as the value.

**Good to know...**

|   |
| --- |
| - In the toolbar, the User Interaction Designer is displayed via the icon *(Show/Hide User Interaction* Designer) icon in the toolbar.<br>- The configuration file **default.editor.layout.xml** is created via *File - New - Other - M/TEXT TONIC - TONIC user interaction designer configuration* in the *Configuration/ui*folder of the workspace. (For more information, see [Editor Configuration](17-editor-configuration.md#chapter_ky5_wgd_r3b).) |

[Text Administration chapter index](README.md)
