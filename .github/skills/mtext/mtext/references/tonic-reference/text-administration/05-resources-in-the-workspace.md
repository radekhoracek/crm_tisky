<a id="chapter_fq4_fml_hwb"></a>

# Resources in the Workspace

The resources required for document creation are organized in *projects* or*fragment projects* in the workspace. The projects are stored in the version management system and transferred to the Serie M/ resource store on the server when a consistent tested status is available.

The Serie M/ resource store contains all (development) resources that have been synchronized with the repository synchronization. They are kept there ready for use by the clients. The resource store keeps its own internal versioning of the individual resources independently of an upstream VCS in order to have access to older resource statuses at runtime. Furthermore, the resource store holds documents that are currently being processed by the user.

**Cross Reference.**

The superordinate sequence of resource processing in the workspace, checking in into version control, transfer to the Serie M/ resource store up to the use of the resources in the runtime system is described in the manual 'RessourceManagement'.

M/TEXT TONIC resource types are:

- Graphics
- Fonts
- Configuration files
- Data models and data mappings
- Layout definitions and Responsive layout definitions
- Templates and models
- Metadata
- Test XML data
- Template and model search trees
- Insertion point rules
- Spell check and hyphenation files

The following sections briefly introduce the different types of resources according to their affiliation:

<a id="section_dr4_fml_hwb"></a>

## Configuration

- Server descriptor for the connection from M/Workbench to the Serie M/ server.

    Resource: **\*.serverconfig**
- M/TEXT Configuration

    Resources: **mtext.conf.xml** and if necessary server specific configuration **servername-mtext.conf.xml**
- Definition of the editor user interface

    Resource: **default.editor.layout.xml**
- Project specific individual customization of the user interface e.g. by individual buttons

    Resources: **editor.layout.modifications.xml**, **editor.layout.modifications.js**
- Definition of the Contenthub user interface

    Resource: **default.contenthub.layout.xml**
- Definition of M/TEXT standard user interface

    Resource: **default.portal.layout.xml**
- Javascript configuration for loading a script that is available when calling *host:port/mtext* in TONIC Browser Editor

    resource:**tonic-script.conf.xml**
- Font files for the fonts used in the documents

    Resources: **TrueType fonts, PCL fonts, AFP fonts ...**
- Configuration file for regression testing, if applicable.

    Resource: **\*.xml**
- If applicable, definitions for printer-specific tray and output tray mappings

    Resource: **printerInfo.xml**
- Dictionaries and rules files for checking spelling and hyphenation in the languages used in each case

    Resources: **\*.bin**, **\*.json** in Configuration project, /spellchecking subdirectory, **language.xml** in /hyphenation subdirectory and **mspell.exceptions_language.xml** in Configuration project
- StyleSheets and HTML templates for rendering M/TEXT documents to html format.

    Resources: **\*.css**
- Freemarker scripts for creating custom output formats with the Scriptable Renderer

    Resources: **\*.ftl**

<a id="section_er4_fml_hwb"></a>

## Java and JavaScript

- Java class and JavaScript code that is called in data models, documents and via buttons in the user interface

    Resources: **\*.jar**, **\*.js**

<a id="section_fr4_fml_hwb"></a>

## Application design

- Template search trees for determining available templates

    Resources: **templatetree.mst**
- Model search trees for determining the available models in documents

    Resources: **modelsearchtree.mst**
- Document search tree for defining predefined document searches in the portal user interface

    Resource: **documenttree.dst**
- Rule files for insertion points in the document

    Resource: **\*.mipr**
- Global and/or project-specific definition of metadata used

    Resource: **project.metadata**
- Editing template assignment, which defines in which editing template models should be opened

    Ressources: **model-editing-templates.met**

<a id="section_hr4_fml_hwb"></a>

## Data modeling

- Data models with the structure definitions for used document data, which are used as exchange containers between business applications and text system as well as between templates and models

    Resource: **\*.datamodel**, **\*.datamodel.js**
- Data mappings that specify the mapping rules of XML or JSON data from the business applications into the data models in order to make the text application independent of the concrete data structures of the business application and thus make the text application more flexible

    Resource: **\*.mapping**, **\*.xslt**
- Files with test data for document design and creation of data mappings

    Resources: **\*.xml**, \*. **csv**, **\*.json**

<a id="section_gr4_fml_hwb"></a>

## Document design

- Templates that are the basis for document design. They describe the layout and content of a document and define the data situation used in the document

    Resource: **\*.template**
- Models that usually contain logic, texts and their formatting. Models can be used in any documents

    Resource: **\*.model**
- Layout and layout packages that describe the page structure of one or more pages in the document

    Resources: **\*.pageLayout**, **\*.pagelayouts**, **\*.responsiveLayout**
- Style collections with the definitions of the available styles (formatting)

    Resource: **Default.styleCollection**
- Image files used in the documents

    Resources: **\*.jpg**, \*. **tif,**\*. **png**, \*. **svg**, \*. **pdf**
- Form.io dialogs for interactive editing in the document

    Resource: **\*.formio**, **\*.formio.js**

<a id="section_xry_rnz_5wb"></a>

## Templates

- A template is a resource that defines how the input data in xml, csv or json format is transformed into the template-specific data model and what the initial document content is that makes this data display.

    Resource: **\*.template**

    A template can be customized using metadata. This metadata can be used to customize the overall processing capabilities of the template.

    Resources: **\*.template.metadata**

    Test cases are stored on a template to support the template developer in implementing different variants of the template and can be used in regression testing to validate the template. The test cases are created from xml, json or csv files and can be customized in the data view.

    Resources: **\*.template.testcases**

<a id="section_t3t_bv2_xwb"></a>

## Documents

- A document (or document instance) is a resource that represents a processing state of a document in the system. A document is created from a template, but has no technical dependency on the template afterwards.

    A document can exist in M/TEXT in the resource store (database), in the end-user editor memory, or as a resource (file) in the file system.

    Resource: **\*.mtxz**

[Text Administration chapter index](README.md)
