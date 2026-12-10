<a id="chapter_nbb_2v4_jhb"></a>

# Document creation in practice

This chapter shows in the form of examples how the theoretical principles are implemented in practice. You will find common use cases of document creation described.

At the end of some examples you will find a red info box with further helpful information and valuable tips, adapted to the respective topic of the task.

**Note.**

When switching from M/TEXT Classic to M/TEXT TONIC, you do not need to create a second folder structure and workspace. The M/TEXT TONIC document templates work with the same structure of data models and data mappings, which can therefore continue to be used. In addition, document templates and models of M/TEXT Classic can be located in the same folder as M/TEXT TONIC document templates and models, so you can keep the structure of your workspace.

<a id="section_at2_p1y_zxb"></a>

## Contents of the exercises

The examples in the following chapters refer to concrete use cases. At the beginning of each example, it is indicated which requirements are implemented in the example.

The following table provides an overview of which techniques and concepts are used in which example.

**Cross reference.**

For further information, please also refer to the *Good to know*... boxes at the end of the examples.

| Area | Technique and concept | Example |
| --- | --- | --- |
| Layout | Regions |  |
|  | Guidelines/auxiliary lines |  |
|  | Content rotation |  |
|  | Layout package |  |
|  | Responsive Layout |  |
|  | Section style | [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b)<br>[Including Responsive Layouts in the Template](20-define-layouts.md#section_uzc_wbn_3pb) |
|  | Assignment between container and region |  |
| Styles | Default.styleCollection | [Define new styles](21-dealing-with-styles.md#section_nn3_nz3_j4b)<br>[Bullets/numbering and multi-column text formatting](23-design-document-contents.md#section_fqv_4mv_lhb) |
|  | Style definition |  |
|  | Inheritance of styles |  |
|  | Override styles |  |
|  | Responsive styles |  |
|  | Style variants |  |
|  | Application of individual styles | In almost all examples you can find the application of a style. |
|  | Highlighting texts by styles |  |
|  | Dynamic styles |  |
|  | Numbering styles |  |
|  | Truncation allowed (minimum output lines) |  |
| Data | Insert parameters into the template |  |
|  | Insert data values into the template |  |
|  | Create test cases |  |
|  | Local data model nodes |  |
|  | Editing data model nodes |  |
|  | Data input area in the user editor |  |
|  | Validation of data situation |  |
|  | Dynamic content |  |
|  | Testing of visibility conditions |  |
|  | Output of data in dynamic table | [Tabular preparation with summation](23-design-document-contents.md#section_vzt_dck_qpb)<br>[Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb) |
|  | Output of data in dynamic charts |  |
|  | Making data model nodes available template-wide<br>(publishedData |  |
|  | Enumerations/Numbering |  |
|  | Columns |  |
|  | Output and query data in forms |  |
|  | External data source |  |
| User interaction: guide and data entry area | Content links | [Inserting content links to data model nodes in user interaction](22-embedding-data.md#section_o55_4mv_lhb)<br>[Insert content link for free text input](22-embedding-data.md#section_k4p_zg3_thb) |
|  | Data entry fields |  |
|  | Model selection / choice |  |
|  | Action links | [Finalization of a document](25-designing-action-links.md#section_plq_zg3_thb)<br>[Check document content](25-designing-action-links.md#section_ad3_llp_lpb)<br>[Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb) |
|  | Display dialogs | [Finalization of a document](25-designing-action-links.md#section_plq_zg3_thb)<br>[Check document content](25-designing-action-links.md#section_ad3_llp_lpb)<br>[Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb) |
|  | Multilingual user guidance |  |
| Working in the template | Inserting models | [Insert a Greeting model](23-design-document-contents.md#section_nwy_rzd_p3b)<br>[Insert model selection](22-embedding-data.md#section_xp2_fpz_4tb)<br>[Inserting formatted text from previous systems](22-embedding-data.md#section_off_cqk_3sb) |
|  | Outsource models |  |
|  | Locking resources in the structure tree | [Insert a Greeting model](23-design-document-contents.md#section_nwy_rzd_p3b) (Good to know...)<br>[Use content extensions](24-use-content-extensions.md#section_grw_cmw_nvb) |
|  | Tables | [Tabular preparation with summation](23-design-document-contents.md#section_vzt_dck_qpb)<br>[Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb)<br>[Create forms](28-create-forms.md#section_aml_mtr_rhb) |
|  | markers, marker references | [Tabular preparation with summation](23-design-document-contents.md#section_vzt_dck_qpb)<br>[Footnotes and cross references](23-design-document-contents.md#section_vfl_mtr_rhb)<br>[Creating a table of contents](23-design-document-contents.md#section_fs2_yg4_blb) |
|  | Attachments | [Add attachments and preset form fields](35-create-attachments.md#section_rmv_4mv_lhb)<br>[Adding attachments dynamically via models](35-create-attachments.md#section_zjb_2yq_gsb) |
|  | Table of contents |  |
|  | Notes |  |
|  | Cross references |  |
|  | Barcodes |  |
|  | Optional containers |  |
|  | Diagrams |  |
|  | Content extensions |  |
|  | Forms |  |
|  | Form fields, comb fields |  |
|  | Events on input fields |  |
|  | Spell check and hyphenation |  |
| Document logic | Visibility conditions |  |
|  | Marker loop |  |
|  | Dynamic styles |  |
|  | Loop | [Tabular preparation with summation](23-design-document-contents.md#section_vzt_dck_qpb)<br>[Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb) |
|  | Switch |  |
| Graphics |  | [Create and swap a Greeting model with signature](23-design-document-contents.md#section_v3v_4mv_lhb)<br>[Insert Inline Graphics](23-design-document-contents.md#section_bkp_2fw_n4b)<br>[Let text flow around graphic](23-design-document-contents.md#section_fxb_rqz_c5b) |
| Project structure and workflow | Fragment projects |  |
|  | Content enhancements |  |
|  | Metadata-driven workflow | [Metadata definition at the template](32-integration-into-a-superordinate-workflow.md#section_v4h_b5z_jw)<br>[Document requiring approval](32-integration-into-a-superordinate-workflow.md#section_osy_zp5_rxb) |
| Working with languages | Multilingual form.io dialog |  |
|  | Multilingual document content |  |
|  | Translation files |  |
|  | Multilingual user interface |  |
|  | Spell checking and hyphenation |  |
| Output control | Output control script |  |
|  | Overview of output control properties |  |
|  | Output targets | [Create different output targets](29-m-oms-output-control.md#section_xfk_yms_wjb)<br>[Create multiple instances of an output target](29-m-oms-output-control.md#section_vyl_yms_wjb)<br>[Creating and stapling copies](29-m-oms-output-control.md#section_i5j_n5d_1lb) |
|  | Output destination parameters |  |
|  | User-defined instance ID | [Create multiple instances of an output target](29-m-oms-output-control.md#section_vyl_yms_wjb)<br>[Creating and stapling copies](29-m-oms-output-control.md#section_i5j_n5d_1lb) |
|  | Copies |  |
|  | Replacements |  |
|  | Renderer metadata |  |
|  | Watermark |  |
| Editor configuration | User interface language |  |
|  | Spell checker configuration |  |
|  | General information about configuration files default.editor.layout.xml, default.portal.layout.xml |  |
|  | Prepare buttons for user editor | [Global configuration](31-configure-the-editor.md#section_wbs_blr_hlb)<br>[Project specific configuration](31-configure-the-editor.md#section_j3s_blr_hlb) |
|  | Configuration file editor.layout.modifications.xml |  |
|  | Action and ComplexAction |  |
|  | Prepare model search tree |  |
|  | Edit rights |  |
| Debugging |  |  |

<a id="section_vbj_bmw_nvb"></a>

## Preparing template tests on the server

Usually, the template/framework developer installs (or has installed) an M/TEXT test server for runtime tests. This so-called development server is used for tests that go beyond the pure static appearance of the document, since this can be tested to a large extent using the WYSIWYG function of M/Workbench.

This test server can be deployed on the template developer's PC or on a central computer. If the test server is deployed on the template developer's PC, this has the advantage that ad hoc resource testing can be performed bypassing the version control system by configuring the repository synchronization on the test server as *local repository synchronization*. To do this, use the *Local* template for the repository synchronization script:

Server connection context menu, provided templates for repository synchronization.

Instead of checking out from a VCS, the *local*repository synchronization script simply copies the workspace content from M/Workbench directly to the server.

[Text Administration chapter index](README.md)
