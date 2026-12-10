<a id="chapter_pky_gnf_fvb"></a>

# Testing templates and other resources

During template development, various tools are available to test templates and modules, as well as resources such as data models, data mappings and others. Warnings, syntactical errors and errors in the interaction of the various resources are displayed in the editor and project explorer by synbole directly at the error location. *In* the M/Workbench problems view, you will find a listing of all errors in an area, so that you can keep track of unfinished jobs.

This chapter describes how to handle template tests in M/Workbench and Regression Test Tool as well as how to test JavaScript scripts.

<a id="section_bzk_hrd_vvb"></a>

## Template testing in WYSIWYG mode in M/Workbench.

M/Workbench displays templates and models already during creation and editing in WYSIWYG mode with all document data, i.e. while working on the various resources such as layouts, styles, text fragments, you can immediately view the result rendered in the editor. This display enables fast and safe template creation and supports the template developer with comprehensive tools. More advanced tests such as testing the action links and the data input area can be performed from the M/TEXT user editor on a Serie M/ test server.

**Note.**

You can switch between design and WYSIW mode in the template editor using the tool button  to switch between design and WYSIWYG mode. In design mode (button engaged), the template editor for variable data displays the name of the variable; in WYSIWYG mode (button disabled), it displays sample/test data.

The following sections assume that the template editor is operated in WYSIWYG mode (i.e. "design mode", , is deselected).

<a id="section_qjr_pdp_5xb"></a>

### Data changes live in the document

In the template designer in M/Workbench, you can view the final formatted document based on the current states of the resources involved (data models, layouts, document content, etc.). In addition, the *Data* view displays the current test data. You can either enter test data directly in the Data view manually or have it provided via [Template test cases](#section_dzk_hrd_vvb). Manually entered data allows you to test specific data situations directly in the document, e.g. particularly long or unusual text entries.

**Note.**

Caution! In some cases, manually changing the values in the Data view does not adjust the test case, but the data assignment. Values in italics are JavaScript expressions and not test data.

You can recognize by the symbol  in front of the name of the data model node that the value of a **test** date has been changed manually. If the data model symbol  remains without a "pen", you have made a change to the data assignment.

<a id="section_dzk_hrd_vvb"></a>

### Template test cases

The WYSIWYG display of a template in M/Workbench always shows it in the form of a formatted sample document based on test data. You can view and modify this test data in the *Data* view. By default, the Data view is displayed in the M/Workbench *M/TEXT TONIC* perspective to the right of the template editor. The Data view automatically adjusts its content to the template that had the last input focus. For this template it displays all parameters and local data model nodes with their assignments in the test case. In addition, it is possible to switch between the test cases in the data view via the combo box.

**Note.**

In the upper part of the data view you can trigger functions for test case management and debugging:

- Select test case whose data is to be applied in the document.
- Create new test case
- Edit test case
- Delete test case
- Start debugging, see [Testing scripts in M/TEXT TONIC](#section_phg_4lz_1r)
- Re-import test data from data sources. This overwrites manually changed test data.

Test cases represent consistent document situations, as they are also intended for documents that are created in production operation. This makes it possible to display the dynamic document parts as in a real situation. A test case contains test data (also called "mock" data) for all defined data sources of a template. Any number of test cases can be created to test different document situations. With the help of test cases, a template can thus be displayed in the editor at creation time with all its dynamic characteristics of all *VisibleIf* and *Switch/Case* as well as *ForEach elements*.

Test cases are developed and saved along with the template. If no test cases are explicitly configured on a template, a default test case is nevertheless automatically active and the WYSIWYG editor displays the template in a minimal configuration where all test parameters are assumed to be empty.

The data assignments of a test case are provided by one or more mock XML files according to their input data model provided in the mapping. These test XML files thus have the same format as the data in the later productive system and can thus be provided in advance by the supplying system as a test data stream or also generated manually. Usually, the mock XML files are also stored in the workspace and checked into the version management system.

For smaller, manual (ad-hoc) tests, the test data can also be manually modified individually in the data view.

Test cases also form the basis of **regression tests**, which can be executed automatically across all documents in the workspace.

**Cross Reference.**

For more information about regression testing, see [Automatic template tests](#section_fzk_hrd_vvb).

<a id="section_ezk_hrd_vvb"></a>

#### Configure test cases

To create a test case, press the *Add Test Case* tool button in the Data view. Several parameters will be prompted:

- The name is used to display and identify the test case.
- Via the data sources you provide the test data for the test case. The specified data source (XML file or address of a data providing web service) must contain/supply test data of the format expected by the data mapping in the data source.

    Since test case data can also be modified manually via the data view, it is not mandatory to specify the data source mapping.
- You make attachments and other embedded objects available to the test document via the objects to be embedded.
- Via the *Regression Test* section you can mark and set the test case for automatic execution during regression tests. To prepare and execute regression tests, the Regression *tests* section in the *mtext.conf.xml* configuration file must be filled in.

    The *Refresh* button formats the template with the current test data and saves the result of the rendering over the all set Destinations as "reference documents". The Destinations are explicitly configured for test document output so that the test output remains stable over time and changes to the production Destinations do not affect the creation of the test documents.

    These reference documents serve as comparison (reference) documents during subsequent regression testing to detect differences. See [Automatic template tests](#section_fzk_hrd_vvb).

The test case and the test data read in from the data sources are displayed in the data view:

**Note.**

The test data is read in at the time a new test case is created as well as when the *Reset test case data function* is explicitly executed via the button . The read-in test data can be changed manually. The test data is saved with the template and is retained even if, for example, the content of the test data XML file changes. This ensures stable test data for recurring manual tests as well as regression tests.

<a id="section_czk_hrd_vvb"></a>

### Ad-hoc testing of visibility constraints

Document parts that have a visibility condition (*IF*) and their counterparts*(OTHER*) are displayed or hidden at document production time depending on the corresponding value of their visibility condition. For a test display of these parts in the Workbench, the visibility condition can be temporarily switched on and off. To do this, check the checkbox in front of the visibility condition in the structure tree whose part is to be displayed as visible in the document preview. This checkbox overrides the concrete value of the condition resulting from the current test case. An overridden visibility condition is represented by a black checkbox. If the checkbox is gray, the visibility of the part is derived from the test case.

These ad-hoc tests help to temporarily test the *IF* and *OTHER visibility conditions*. However, to test the document in its entirety in a consistent test situation, use test cases.

**Attention.**

Note: If a regression test is associated with the current test case, overriding the visibility condition will also affect the regression test. See also [Configuring test cases for regression tests](#section_pmq_tym_rwb).

<a id="section_cvn_vhz_g1c"></a>

### Testing Data Provisioning

Data Provisioning is a service for loading data into a document that is open in the user editor. The user enters a key argument that is used to search for the required data in the system. Technically, the data retrieval is implemented through a customer-specific plugin that is stored on the Serie M/ server.

You can simulate Data Provisioning in M/Workbench.

The configuration for this is done in the project properties under *Data Provisioning*. Here, you can define a list of data access plugins that apply to the current project and any projects that reference it. The configuration consists of the name of the data retrieval plugin and the path to an XML test file that should be returned by the simulation. The XML path is specified relative to the workspace and supports parameters in the format `${parameter_name}`.

The example provided in [Data Provisioning](10-integrate-data.md#section_gzq_y2m_zcb) calls a data access plugin named *Customer_from_CustID*, where the parameter expected by the plugin, *CustID*, is set to the value of the data model node *$Kundendaten.Kundennummer*. To simulate this example Data Provisioning in M/Workbench, create the following entry in the project properties:

If you now change the value of *$Kundendaten.Kundennummer* in the *Data* view in the M/Workbench template, the remaining data in the *CustomerData* parameter will be loaded, provided that a suitable test file is available.

**Note.**

Please note that this configuration is only intended for testing in M/Workbench. On the server, you still need to use the real data access plugin that searches for addresses in a database or via a web service.

<a id="section_dds_rvf_tsb"></a>

## Test document template in the user editor

During template development some functions cannot be tested in M/Workbench, for example the behavior of action scripts in the guide, the function of user rights or the model search tree. To test these features in advance, a document template can be tested from M/Workbench in the TONIC user editor. The active test case is used as data basis. All required resources are pulled from the workspace and therefore do not need to have been activated in the resource store on a server.

The connection to the server must be established via the server type WebServices REST. Then the template can be opened via the icon  in the toolbar.

Data provisioning is also taken into account in template testing. There are test scenarios in which data provisioning calls should only be simulated locally in M/Workbench instead of executing them on the server. Definitions for simulating data provisioning can be stored in the local workspace. The definition is done in the project properties under *M/TEXT - Data Provisioning Service* (see [Testing Data Provisioning](#section_cvn_vhz_g1c)).

If data provisioning calls occur during template testing and corresponding definitions for simulation are available, the calls are simulated (i.e., executed locally in M/Workbench). If they are not available, the data provisioning calls are executed on the connected server.

**Note.**

The default implementation of the Data Provisioning *tonicXMLResource* is always executed locally with data from the workspace.

<a id="section_yyk_hrd_vvb"></a>

## The "Errors" view in M/Workbench

A wide variety of causes can lead to warnings being issued or errors occurring. A central tool for testing resources is the problems view.

The error locations are already visible in the project explorer of M/Workbench, where small overlays at the resource names indicate errors or warnings. The view "Errors" displays all error messages collectively and across projects, but also offers various filtering options. For example, it can make sense to display only the errors in the currently edited resource (template, model, ...).

The problems view is automatically displayed in the *debug perspective*, but you can also open it explicitly via the menu *Window - Display view*.

**Note.**

A warning for a project resource is marked by default by a yellow triangle with exclamation mark, an error by a red square with white 'x'. If desired, you can disable these markups via *Window - User Preferences* under *General - Display - Decorations for Labels*, if e.g. other plugins display markers at the same position.

To jump to the error location, double-click on a message in the error list and the object will open at the corresponding position. In many cases this will take you directly to the error location, but in some cases the error view will not directly display the resource containing the error.

<a id="section_yhg_4lz_1r"></a>

### Configuring the problems view

By default, the problems view lists the problems in all files. However, you can configure this setting in detail.

The following options are offered via the view's settings menu:

You can define the errors to be displayed in the menu item Show. The problems view filter configuration has a predefined entry *M/TEXT TONIC Content Designer* which, when selected, shows only Content Designer related problems of the currently opened Content Designer editors.

**Note.**

If Content Designer shows the message *This or some of the referenced resources contains errors. For more information check the problems view*, it is recommended to activate this filter and deactivate all others.

The display of errors can be further configured using the *Filters* icon in the *Problems* tab.

<a id="section_zyk_hrd_vvb"></a>

### Configure displayed error messages per project.

Errors and warnings of the type *M/TEXT Synatx* *errors*can be excluded from the problems view on a project-specific basis. To configure the display of errors and warnings for a project, open the project properties (focus on the project in the project explorer and select *Properties* in the context menu). Under *M/TEXT - Validation* you can configure which messages are displayed.

<a id="section_azk_hrd_vvb"></a>

## The build process (creating projects)

M/Workbench already detects many types of possible errors in the workspace while you are editing the resources in the editor. The error detection runs automatically during the input and additionally in the background while **creating****(building**) the projects.

**Background.**

The term "build" in IDEs like M/Workbench covers the processing of the resource files. The build process creates a model in the memory of M/Workbench of the resources coded by the user, such as data models, templates and models for various IDE functions such as searching, renaming but also error analysis.

The build in M/Workbench runs automatically in the background as soon as resources are changed and saved, provided that the menu item Build *automatically* is checked in the *Project* menu. It can also be triggered manually in this menu, either for the currently selected project only or for all projects.

The *Purge function* deletes the IDE's internally calculated model from the resources and recreates it. This can sometimes be necessary if error messages do not disappear after the error origin in a resource has been fixed.

**Note.**

In case of very "stubborn" error messages, you can also delete them manually in the error view via the context menu. This has no negative effect, for existing errors error messages will automatically be displayed again the next time the "Create" function is run.

**Note.**

To improve the performance of M/Workbench, you can deactivate the automatic build process under *Project - Build automatically* and thus avoid "unnecessary" build processes. Advantage: Prevents changes to configurations or data from triggering a complete rebuild of the workspace. Disadvantage: Requires a manual build (via *Project - Cleanup*), especially after adjustments to configurations, metadata or libraries.

<a id="section_kyf_plz_1r"></a>

## Export and ad-hoc comparison of test documents in M/Workbench

Templates can be rendered from M/Workbench with test data into an output format and saved. This enables quick visual testing of a document. In addition, M/Workbench supports direct comparison of an edited template with the same template in the resource store on the server.

**Note.**

Test documents also contain sections that would normally be hidden due to the data situation but are made visible in the structure tree by checking a box.

<a id="section_dd1_vzp_1gb"></a>

### Export documents to output format

Within M/Workbench, documents can be exported ad-hoc to an output format. All destinations defined in the M/TEXT configuration are offered as target formats. You can select whether the entire document should be exported or whether you only want to export the sections of a document that belong to an output target. The export/preview function is displayed in the toolbar at the top of M/Workbench when a template is open (in the Design tab). The export button is divided into two parts and offers the "quick" export to the last selected format on one side and a list of defined destinations as selection on the other side. You can also specify that the regions and guidelines defined in the page layout are also output for test purposes.

|   |   |
| --- | --- |
| Export button | The function button carries the icon of the output format of the last selected destination; in this case PDF output. Clicking it will cause rendering to this format.<br>After clicking the arrow, a list of all defined destinations is displayed:<br>**Example.**<br>Select the destination whose settings are to be used for rendering.<br>To send the active test document to the connected M/OMS for processing there, select the Send *to M/OMS* menu item. |
| Destination button | Here you can select which document parts are to be exported when you click on the Export button. You can choose between all output destinations in the template. Multiple selections are possible.<br>**Example.** |
| Button<br>Visualize page layouts in destination test | If the button  is activated, the regions and guidelines defined in the page layout are also output when the template is exported. The exported document can, for example, be passed on to people who need to check layout specifications and who do not have access to M/Workbench.<br>The visual display of the page layouts in the output format can be configured comprehensively under *Window – Preferences – M/TEXT TONIC – Content Designer – Page Layout Visualization*.<br>**Example.**<br>Result of an export to an output format with regions and guidelines from the page layout: |

**Cross reference.**

For information on configuring Destinations, see the Destinations (output channels) section in the MWorkbench manual.

<a id="section_wms_1w5_jzb"></a>

### Output test document via OMS destination

To test documents that are to be processed in an M/OMS stack, the document can be sent directly from the editor to an OMS destination. For this purpose, the **Send to M/OMS (server: "*servername*")** option is offered via the icon in the toolbar.

**Prerequisite.**

**The following requirements must be met:**

1. An OMS destination must be defined in the M/TEXT configuration file **mtext.conf.xml**, which uses the M/OMS postprocessor (see section "Destination OMS" in the manual 'MWorkbench').
1. A server descriptor for connecting to the M/OMS server must be available.

    **Note.**

    By default, the same connection settings are used as for the M/TEXT client. Alternatively, other settings for a separate test environment can be made via the connection settings (see section "The \*.serverconfig file" in the manual"MWorkbench").
1. The M/OMS client plugin for this feature must be installed (*\\workbench\\features\\de**.kwsoft.moms.client.feature*).

    **Cross reference.**

    The procedure for this is described in the section "Configuring software updates" in the manual "MWorkbench". Select **M/OMS client support** in the Workbench-UpdateSite under **Workbench**.
1. The server connection must be established (view *Server*: select server and connect via double click or context menu).

<a id="section_wjt_ycj_mfb"></a>

### Compare template results

M/Workbench provides a quick comparison of a template in progress with its last saved version on the Serie M/ Server.

The function executes the template and test case on which the current test document in the editor is based on a server system to be selected, using the template and resource state available there.

**Prerequisite.**

The function is only active if an M/TEXT server is connected and the current template exists under the same path on the server.

In addition to the *appearance comparison*, which also takes layout features such as indentations, spacing, line breaks and page breaks into account, a purely textual or *content comparison* is also possible.

| Comparison type | Explanation |
| --- | --- |
| Content comparison | The content comparison takes into account changes in the document structure (e.g. splitting a paragraph into two paragraphs) and textual changes.<br>It does not take into account changes to the layout (e.g. changing spacing before or after paragraphs) or the effects of textual changes on pagination.<br>The result of the content comparison is presented in a PDF document for display. |
| Appearance comparison | The appearance comparison allows quick, visual recognition of changes. An overlay is created, so to speak, so that you can immediately see the differences.<br>After selecting an output format that will be used to produce the comparison documents, the document is created on the selected server system using the template and resources available there. The created output files are compared with each other and the comparison result is presented in a PDF document for display. |

<a id="section_nyf_plz_1r"></a>

## Graphics: The Image Inspector

M/Workbench provides a function to display properties of graphic files (e.g. color scheme, resolution). This is especially useful for compatibility with output options.

To open a graphic with the Image Inspector, select *Open with - Image Inspector* in the context menu of the graphic.

The Image Inspector will be opened:  Below the graphic and via the menu bar you can select the displayed color channels and the display format of the graphic. Using the menu bar you can scroll through multi-page graphics. Via the context menu the *image metadata* can be displayed as XML structure.

In addition, the values of the graphic are displayed in the *properties view*.

**Please note.**

The values cannot be edited (the property **Can be edited** refers only to the system flag 'read-only' of the graphic file).

<a id="section_fzk_hrd_vvb"></a>

## Automatic template tests

In addition to manual tests, Serie M/ also supports automatic template tests to ensure stable, consistent output over time. This ensures that the generated output of the templates does not change, both during further development of the workspace and when updating new versions of the Serie M/.

<a id="section_omq_tym_rwb"></a>

### Regression testing with Serie M/

Automated tests are performed in the Serie M/ using the Compare Server, which visually compares a saved reference document with a current document. Reference documents are created in M/Workbench based on test cases. The actual regression tests are performed using the *regression test tool*.

The regression testing tool is a Java batch application designed to automatically and regularly execute regression tests. The regression tests are prepared by the template developer or the business department by providing specific test cases in the form of reference documents. When executed, the test tool renders the relevant test documents and compares the results with prepared reference documents using the Serie M/Compare Server. This allows changes in the documents to be detected during resource maintenance. Regression tests are used to repeatedly and regularly execute test cases in order to detect regressions, i.e., new errors in documents that have already been tested.

Two types of test documents are supported for running automated regression tests:

- (Data) test cases can be marked as regression test cases in the Data view in M/Workbench. These test cases are then included by the regression testing tool. Data-driven test cases can be used to test all automatically generated documents (background processing).
- Document exports from live documents (\*.mtxz files) created in the user editor can be included in regression tests by saving them to specially designated directories in the Workspace. This type of test document ensures that documents created and edited interactively are also tested (inserting models, entering text, changing data via dialogs or input areas, etc.).

**Note.**

The file name pattern for generating reference documents via M/Workbench can be configured in the mtext.conf.xml configuration file under the "Regression Tests" subnode; see also [Basic configuration of regression tests in M/Workbench](#section_mhj_j5h_rwb). Depending on your needs, you can also have the reference documents generated in a separate M/Workbench project, for example, which you can store in a separate VCS. To do this, you can also use a project in M/Workbench whose storage location is outside the Workspace directory but which is still integrated into M/Workbench as a project. Reference documents can only be generated from within M/Workbench in the integrated projects.

**Cross Reference.**

For a description of how to run the tool, see the chapter "The Regression Test Tool" in the manual 'SerieM_Tools'.

Template developers and the relevant department prepare regression tests by providing the reference documents.

- For data-driven regression testing, test cases are marked as regression tests in M/Workbench. Based on these test cases, the template developer generates reference documents for the final templates in the desired output formats, so that even format-specific changes to the documents can be detected.
- To include live documents in regression tests, they can be saved from the M/TEXT user editor. The saved .mtxz files must be placed in the directory specified for test documents in the M/TEXT configuration.

If necessary, the template developer updates these reference documents to reflect any (desired) changes to the templates. These reference documents will then serve as a reference for recurring regression tests.

The reference documents created in M/Workbench are usually stored in a repository to keep them for the later regression tests. The location of the reference documents is freely selectable within the Serie M/ Workspace and can be defined in the M/TEXT configuration *mtext.conf.xml*. In the simplest case, the reference documents are stored in the same M/TEXT project as the templates in a separate folder. In the default configuration, the reference documents are created in the template project in a folder *ReferenceDocuments*, under which subfolders are created for each configured destination.

In this standard configuration, the reference documents are stored and versioned together with the templates in the same M/TEXT project in the version management system. This ensures that the stored reference documents match the template status and that suitable versions of the reference documents are found again in the VCS in the case of further developments.

**Note.**

Since the reference documents are only needed when running the regression tests, but should not be synchronized to the Serie M/ resource  *repository*, M/Workbench automatically adds an exception to the . *repositorySynchronisation.ignored* file. This causes the reference document directory not to be copied from the repository synchronization to the Serie M/ resource store.

**Cross Reference.**

The configuration of ignore patterns for repository synchronization is described in the chapter "Excluding resources from synchronization" in the manual 'RessourceManagement'.

Reference documents for template tests are created/managed in M/Workbench. The actual regression tests are controlled in a separate procedure, separate from template development, via the regression test tool batch application.

<a id="section_mhj_j5h_rwb"></a>

### Basic configuration of regression tests in M/Workbench

To use regression testing with Serie M/, configuration of some data in *mtext.conf.xml* is necessary.

The regression test settings in the M/TEXT configuration *mtext.conf.xml* are used both when generating reference documents from the various M/Workbench functions and by the regression test tool. The configuration is set up under the “Regression Tests” configuration node, which you can add via the context menu on the “Configuration” root node.

Adding a regression test configuration in mtext.conf.xml

The configuration shows the following setting options:

Basic regression test configuration.

Configuring regression tests for templates

The individual configurations have the following meanings. Further notes about each option are displayed in the ToolTip on the option name.

| Configuration option | Explanation |
| --- | --- |
| Current date | When reference documents are generated or a template is rendered during a regression test case, the system date for the respective formatting operation is fixed to this fixed value.<br>In this case, the date is returned by the **$system.FixedDate** system function and by the system via the parameterless **new Date()** date constructor.<br>Specify the date in the Java date format *yyyy-MM-dd'T'HH:mm:ss*, for example: **2026-04-20T09:00:00**. The format is also displayed in the ToolTip of this option. |
| Output/result file names | The path pattern specified here is used by the regression test tool to form the file paths of the comparison documents generated during the test. |
| Reference file names | The path pattern specified here is used by the various functions in M/Workbench to form the file paths of the reference documents generated. The path pattern must form a relative path that is applied to the root of the workspace.<br>**Note.**<br>Note that the path is evaluated as a resource path in M/Workbench, i.e. the first path segment (up to the first '/') must name the name of a project contained in M/Workbench. Relevant is the name displayed in M/Workbench and not directory name and storage location of the project in the file system, which may differ.<br>With the default value **${project}/ReferenceDocuments/${destination}/${templatefolder}/${template}_${testCase}****.${extension}**the reference documents are generated in a corresponding folder in the same project as the templates. |

Configuring regression tests for "live" test documents

In the "Test Documents" node, you configure the paths for regression testing of live documents. The input fields in the "Test Documents" node have the following meanings:

| Configuration option | Explanation |
| --- | --- |
| Storage location | This directory must contain the .mtxz files so that the regression testing tool can include them in the automated tests. |
| Output/result file names | The path pattern specified here is used by the regression testing tool to construct the file paths of the comparison documents generated during the test. |
| Reference file names | The Live Document reference files must be stored in this directory. |

Furthermore, you must specify at least one destination to be used for rendering the reference and test documents. Note that the destination settings may affect the visual output of the rendered reference and test documents and therefore also affect the regression tests. Therefore, either make sure that the destination configuration does not change over time or use a separate destination for the regression tests if necessary.

Configuration of destinations for regression tests

<a id="section_pmq_tym_rwb"></a>

### Configuring test cases for regression tests

To include a test case in the automatic regression tests, select it in the test case configuration:

Configure a test case as a regression test.

Use the *Update button to* automatically create reference documents for the template with the current test case. One reference document is created for each set destination. The documents are stored at the file path configured by the name pattern set in the configuration, see [Basic configuration of regression tests in M/Workbench](#section_mhj_j5h_rwb).

**Note.**

The setting to include the test case in regression tests can also be made via the tool button for test case configuration in the *data view*:

Configuration of a test case as a regression test via toolbutton.

**Note.**

Reference and test documents are typically generated based on the data specified in the test case. In particular, this means that for conditionally visible parts, visibility depends on the configured visibility condition and the test data:

However, if the visibility condition for this test case is overridden, this setting is also taken into account when generating reference and test documents. This makes it possible to make specific parts visible for individual tests, even if the configured visibility condition does not apply to the test data.

<a id="section_qmq_tym_rwb"></a>

### Create reference documents from M/Workbench

To create reference documents automatically from M/Workbench, the following functions are available.

- You can explicitly create the reference documents for a single test case by pressing the *Update*button in the test case configuration.
- You can have all reference documents of an M/TEXT project created automatically in M/Workbench by selecting the menu item "Update test cases/reference documents" in the context menu of a selection of projects or subfolders in M/Workbench. Make sure that all changes are saved.

<a id="section_d3n_byc_wcb"></a>

### Dealing with changing data

Since regression tests in Serie M/ are always executed visually, variable values such as dates or times in timestamps, QR codes or the like lead to comparison differences and thus to errors in the regression test. For this purpose, M/TEXT provides the *$regressionTest* system variable in the data model. This variable can be used in data models or template code to programmatically determine whether a regression test is currently running and, for example, to ensure that variable values in the document are always assigned a fixed, predefined value. In this way, the output of the document always remains the same over time and the regression tests can be repeated with comparable results. Especially date or time information that is output directly or indirectly (e.g. in a QR code) in the document is assigned a fixed date value during the regression tests and during the generation of reference documents. During a regression test, the system variable *$system.FixedDate* and the parameterless Date constructor *new Date()* return the fixed date/time value specified in the regression test configuration (see [Basic configuration of regression tests in M/Workbench](#section_mhj_j5h_rwb)).

**Example.**

The *$regressionTest* variable can be queried via JavaScript to react to the situation of the regression test. This can be done, for example, in a virtual data model node or in an inline script in a M/TEXT TONIC template (or model).

```
if ($regressionTest == true) { 
   // Handle regression test scenario, e.g. return a fixed value
} else { 
   // Default behavior
} 
```

<a id="section_vsr_qrs_w2c"></a>

### Results of the regression tests

The results of the regression tests are output in JUnit XML format and can therefore be read out in Jenkins/Hudson, for example.

<a id="section_htr_qrs_w2c"></a>

#### Summary of the results in HTML format

The regression test tool supports the output of test results as HTML. This is stored in the results directory of the test results.

To activate this function, an XSLT file named junit_xml.xslt must be present in the root directory of the configuration project. This file is created automatically when a sample workspace is created.

<a id="section_phg_4lz_1r"></a>

## Testing scripts in M/TEXT TONIC

In order to test the flow of the different JavaScript scripts and the allocation of the data in the respective context, you can " **debug** " the scripts in M/TEXT TONIC.

Thereby you have the possibility to follow every single called script in its sequence and to examine the data allocation.

When debugging, you should be familiar with the concepts taught in [Scripting in M/TEXT TONIC](11-scripting-in-m-text-tonic.md#chapter_izj_v3j_lvb).

<a id="section_gzk_hrd_vvb"></a>

### Debugging JavaScript with M/Workbench

In the imperative programming model, which also underlies JavaScript, code is processed line by line at runtime, and the order of evaluation of individual expression fragments ( *for* example, in the expression *$adr.firstname.valueOf() + " " + $adr.lastname.valueOf()*) is dictated by a fixed prioritization of operator executions. There are control flow statements that affect the program flow, for example, the *for loop* or the *if condition*.

When debugging, you have the possibility to follow the execution of the JavaScript code line by line and check the assignments of the data model nodes and variables in each step.

<a id="section_hzk_hrd_vvb"></a>

#### The display in the debug perspective

The debugger provides the ability to pause the code in its specified flow before evaluating each statement (e.g., accessing a data model node) and before executing each statement (e.g., calling a function). This state is displayed to the user in M/Workbench in the debug perspective something like this:

M/Workbench in debug perspective during debugging.

One recognizes in the editor area in the center an opened data model (here *DM2.datamodel*), with which a computed data model node is selected (here: *Calc*). Data model and calculated node have no technical sense here, they are deliberately simple and show the basic aspects. In a real case an address or control data model could be debugged here.

In the code window of the calculated node you can see a line highlighted in green, this marks the code line that will be executed next once you let the debugger continue.

The other views are explained below.

<a id="section_izk_hrd_vvb"></a>

#### Starting the debugger

To start debugging, set a *breakpoint* in the JavaScript code at the point where you want M/Workbench to stop executing the code, as preparation.

**Please note.**

For debugging, all relevant files must be saved (data models, template, ...). Only saved states can be debugged.

Breakpoints can be set in scripts entered in the template as well as in the code of calculated data model nodes.

Below is an example of how to set **breakpoints**:

- In the M/TEXT TONIC document template, open the *Scripts* tab at the bottom left. There you will see all JavaScript scripts that are included in the template.

    **Note.**

    The *Scripts* tab displays only those scripts that M/TEXT TONIC stores directly in the template file. Scripts such as part scripts are stored in the workspace and linked by their path. Breakpoints can also be set in these externally stored scripts by explicitly opening them in the JavaScript editor.
- Set breakpoints to individual expressions or statements by double-clicking on the left margin.

    - or -.
- Open a used data model and set breakpoints in a computed node.

To start the debugger, proceed as follows:

- In the document template, open the *Data* view and start debugging by clicking the icon  (Debug document template).

    **Note.**

    The *Data* view is hidden by default in the debug perspective. So, to start the debugger, either switch to the *M/TEXT TONIC perspective* or explicitly display the Data view using the Window menu. If the template has already been debugged once, you can also start debugging the template again by pressing the button *(Debug as*...) button in the Debug perspective toolbar.

    **Note.**

    The debugger for JavaScript expressions is a separate process that connects to M/Workbench (Eclipse) via the local network interface. Therefore, at this point you may be asked by your firewall software if you want to allow the connection. Please confirm this.
- Depending on your configuration, you may be asked if you want to switch to the *Debug* perspective. Confirm with *Switch*.
- In the *Debugging* perspective, the line of code at which the debugger paused the program flow is displayed in the middle area. The corresponding line is highlighted in green.

    **Note.**

    In some cases, the line where the debugger paused execution is not automatically highlighted in green; if you then click with the mouse on the stack frame in the left *Debug* view, the current program line appears in green: Mark stack frame when debugging

<a id="section_jzk_hrd_vvb"></a>

#### Checking variable values

M/Workbench in debug perspective during debugging

You now have the possibility to see all data assignments in the current context in the right view *Variables*. Since the debugger is in the code of a computed data model node, all nodes of the data model are available here, as well as other data such as *$current*, *$document* and others. Also, local variables are displayed, in this example the variable str. This gives you the possibility to see the current assignments of all local and global variables.

For simple data types like *string*, the current value of the variable is displayed just to the right of the name. The full text is displayed in the lower part of the variable window when you click on the variable (here: " *Test value"*).

In the "Expressions" view, you can also have freely definable JavaScript expressions evaluated in the current context, that is, including function calls such as valueOf():

Expressions view to monitor freely definable expressions.

The values in the expressions view are automatically re-evaluated by the debugger at each code step, so the value displayed there is always up-to-date.

Most other variables, such as data model nodes, are represented in the Variables view in their complex form as JavaScript objects that do not reveal the value of the data model node. To retrieve the value of a data model node, you can also make use of the expressions view by entering, for example, the expression *$Metadata.State.valueOf()*, which gives you the current occupancy of the data model node. The *valueOf()*method computes a string representation of the data model node, you can apply it to all data model nodes.

Another way to let the debugger evaluate expressions ad-hoc is to select an expression or sub-expression visible in the code and display the value of this selected expression (sub-expression) ad-hoc via context menu entry "Evaluate":

Ad-hoc evaluation of a selected expression.

Just like the evaluation of expressions via the "Expressions" view, this ad-hoc evaluation only works while the code execution by the debugger is paused and the variable context given by the current code location allows the evaluation of the marked expression (i.e. all variables and functions contained in the expression are visible / accessible).

<a id="section_kzk_hrd_vvb"></a>

#### Program flow control

The current program line (highlighted in green) can be advanced in the debugger using the step control symbols. The following possibilities are available:

| Program flow control actions in debug mode |  |
| --- | --- |
| Step in | Makes the debugger stop the program flow in the next line which is within the first called function in the current program line.<br>**Example.**<br>For a program line *var name = calculateFirstName() + " " + calculateLastName();* the debugger would stop at the first line of the *calculateFirstName()* function. |
| Step over | Makes the debugger execute the program flow the entire current line and stops the code at the next line. All functions called on the current line are executed in their entirety. |
| Step out | Makes the debugger finish executing the program flow the current function and stops in the calling code. |
| Resume | Keeps the program running. The debugger stops again at the next breakpoint if necessary. |
| Stop execution | Stops the debugger, no further code will be executed. Note that to display the template in WYSIWYG mode, M/TEXT TONIC continues to run the scripts in the background. |

<a id="section_lzk_hrd_vvb"></a>

### Other views and tools for testing code

Various views are available to support template testing. Some of them are briefly explained below.

<a id="section_b3g_4lz_1r"></a>

#### The Breakpoints view

This view displays a list of all breakpoints currently set in the code. At these positions, execution is automatically interrupted in debug mode.

<a id="section_et1_zcn_bq"></a>

#### The Expressions view

This view can be used to track specific selected variables and JavaScript expressions during the debugging process. The view displays the current values of the tracked expressions at each step during debugging.

The *Expressions* view is opened via *Window - Display View - Expressions*.

The expression must be formulated in JavaScript syntax (no trailing semicolon!). You can use all JavaScript operators, e.g. the dot (.*)* to resolve a property in an object / data model node, all arithmetic operators*(+*, - *,* *\**, */*), logical operators, etc.

If the program flow is manually advanced or the debugger stops at an interruption point, all current values of the monitoring expressions are displayed.

<a id="section_mzk_hrd_vvb"></a>

#### The call stack overview

To demonstrate the use of the call stack view, in this chapter we debug a small computation script of a virtual data model node. To do this, we created a data model *AccountData* with a data model node *AccountHolder* containing the name of the account holder, a data model node *IBAN* containing the IBAN number combination without spaces, and a computed node *AD_Formatted* to present a formatted view of the data. In a sample *BankDetails.template*, a data model instance named *AccountData* was created as a parameter in the template and assigned sample data. The actual example is interchangeable and is only intended here to demonstrate some debugger functions. In the following graphic you can see the example script that is supposed to calculate the print output of the account holder. It gets as input the data model node *$AccountHolder* with the value *"Michael Smith"* and the node *$IBAN* with the value *"DE89370400440532013000"*. We want to calculate the output string *Michael Smith, DE89 3704 0044 0532 0130 00*.

For debugging, we set a breakpoint in the calculation code of the virtual data model node *AD_Formatted* and start the debugger.

The call stack overview displays the current source code positions in those JavaScript functions where the current program execution is paused. The calculation statement sequence used here is a bit more complicated than is actually necessary, and it uses intermediate value calculation variables to demonstrate the variable view while switching between stack frames:

The program flow pauses in the main calculation code at the breakpoint. If the line is not highlighted in green as in the screenshot, click the stack frame on the left in the *debug view* to set the view to it.

As you go along, pay attention to the combination of the *Debug*and Variables *views*. In this situation, the variables view displays the variables of this namespace. Here you will find the variable *output*with its current value *"Michael Smith"* assigned in line 13. The Debug view on the left displays the templates currently running in debug mode, which is usually no more than one. Of interest to the tester is the contents of the node *"Thread \[Rhino - ...\]"* (Note. "Rhino" is the name of the JavaScript execution environment). Here you can see the call hierarchy of the functions as it is given in the current situation. In this situation, we are still in the main code at line 14, which is evident from the selected entry *"AccountData.AD_Formatted.js line: 14"* in the *debug view*. The individual steps in the call hierarchy are called *"stack frames"*.

You could now use the program flow control commands to manually continue the program execution or use breakpoints to specifically interrupt the program flow again at a certain point - in this example we set a breakpoint in line 9 and let the debugger continue running until this breakpoint (via ). The program flow is then paused again at line 9:

The debug view now displays two stack frames. The upper one (line 9) represents the state of the program flow in the current situation - the program flow was paused in line 9 before the last piece of the IBAN is appended to the variable *result*. The variable view displays the variables of the function in which the program flow is located (here: the *printableIBAN()* function). In this case, these are the variables *i*, *iban*, *lm_iban* and *result*. *result* here contains the first five fragments of the IBAN, consisting of four digits each. The variable *output of* the parent scope is also visible here because it was declared globally in the current script.

This situation is characterized by the fact that program execution now pauses simultaneously in two stack frames:

- The main code pauses at line 15, and program execution waits for the result of the *printableIBAN()* function.
- The *printableIBAN()* function is paused by the debugger at line 9 before returning to the caller via the *return statement* at line 10.

You can now switch back and forth between the two stack frames via the debugging view and display the variable situation of the currently selected stack frame in each case. Clicking on the outer stack frame (the bottom row in the debug view) makes the currently paused outer stack frame visible with its variable situation:

In non-trivial scripts, such a situation is the norm - possibly involving a call hierarchy of dozens of stack frames. The *debug view* can be a useful tool here.

Please don't take the code and the example shown so seriously, it has been deliberately designed to demonstrate the aspects shown. You could code the example more simply and elegantly.

<a id="section_nzk_hrd_vvb"></a>

#### Debug output with print()

Inside the scripts you can output texts with the *print()* function.

**Example.**

```
print("Das ist der Inhalt der Variablen X in Situation ...: " + X);
```

The output of the *print()* function is written to the *log/workbench.log* file in the *M/Workbench* directory *.* You can call M/Workbench with the parameter **-consoleLog** to additionally output the outputs in the DOS console of M/Workbench, which is automatically visible when starting with the parameter.

**Example.**

```
workbench.exe -consoleLog
```

<a id="section_e3g_4lz_1r"></a>

#### For the analysis of log files

For simplified analysis of log files, programs specially developed for this purpose can be downloaded as freeware from the Internet. With these it is possible to search within the logs, to filter and to highlight selected text passages.

For example, you can use the following programs:

- Otros Log Viewer `http://code.google.com/p/otroslogviewer/`
- Gamut Log File Viewer `http://gamutlogviewer.sourceforge.net/`
- Lilith `http://sourceforge.net/projects/lilith`/)

<a id="section_ozk_hrd_vvb"></a>

## Testing data mappings and data models

Data models can be tested in M/Workbench in the data mapping editor. This involves applying a data mapping to an appropriately populated test XML file and returns a populated instance of the defined data model. The process is the same internally as for the construction of data model instances when instantiating a template. Thus, during testing, a data model instance is created as it would be at formatting time with the given test data. At the same time, you test the mapping (have all mapping rules been executed correctly, has all data been transferred to the data model correctly?) and the data model (do the defined input and output format declarations provide the correct values? Are the calculated data model nodes filled correctly?).

Test of a data mapping in connection with its data model in the data mapping editor.

The *Mapping Result* tab displays a data model instance generated from the sample data source via mapping. Calculated data model nodes in particular can be tested quickly and easily in this way by providing the XML file set as the test data source with different value constellations or by using different test XML files.

**Note.**

If you change data models during testing (e.g. by making adjustments to the calculation script of a virtual node), the displayed mapping result will not update automatically. To trigger the recalculation of the mapping result, switch the tab in the Mapping Editor from "Mapping Result" to another tab (e.g. "Mapping") and back to "Mapping Result". Changes in the data model must be saved.

<a id="section_mtc_sf5_tsb"></a>

## Test documents in M/TEXT TONIC

A M/TEXT TONIC template can be saved using the button  *Save test document* in the toolbar to save it as a test document (\*.mtxz). This can then be sent to a server. The test document contains the current status of the template as well as the current data supply.

Via the icon  *Send test document to server* creates a test document that is sent directly to the server. It is saved in the home folder of the currently connected server.

You can find out how to send test documents directly to M/OMS in the [Output test document via OMS destination](#section_wms_1w5_jzb).

<a id="section_w21_wkb_3vb"></a>

## Test user in M/Workbench

M/Workbench offers the possibility to load arbitrary local test users from the M/USER database. This makes it possible to test different user and role constellations in documents. If a test user is active, the data provider *$CurrentUser* provides the values of this test user.

<a id="section_bd3_dnm_vbc"></a>

## Benchmark test of the user editor

The TONIC UI Benchmark application is a browser application that simulates predefined actions in the user editor, such as entering text or reformatting the document, which takes place at runtime after a major change to the document by the user. The user editor is not displayed. The duration of the individual actions is logged as a result and all results are displayed in an overview.

The TONIC UI Benchmark allows you to easily test whether your client system is large enough in terms of hardware and browser to allow comfortable use of the TONIC user editor. Enter the address Related material in your browser. The required resources are then downloaded from kwsoft's own benchmark server and the test is executed on your system. The results are evaluated in cooperation with kwsoft.

It is also possible to develop your own benchmark for the TONIC user editor. This allows you to run the test with your own templates and resources. An individual test can be useful, for example, to test the effects of major changes to your templates in the TONIC user editor.

A TONIC UI benchmark is configured in a file with the extension .benchmark. You can create *.benchmark* files in several projects. The demo projects that you receive via the welcome page of M/Workbench contain a sample benchmark project with the configuration file *Default.benchmark*.

[Text Administration chapter index](README.md)
