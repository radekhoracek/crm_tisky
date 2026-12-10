<a id="chapter_af1_hdn_lhc"></a>

# Interactivity

M/TEXT TONIC supports interactive document editing by the user in an HTML5-based document editor.

The extent to which the user is guided in document editing and the changes he or she is allowed to make are defined by the administrator during template design in the user interaction area (UIContribution) and in the editing rights area (ModificationRights) of Parts.

The editor consists of the following elements:

- a Guide, which guides the user through the editing process by displaying editing steps,
- a data entry area for entering variable data fields to be entered manually,
- a WYSIWYG editor for entering and designing free text, for inserting models and for in-place editing of variable data fields to be entered manually,
- a navigator, in which the document pages can be displayed and navigated as thumbnails.

<a id="section_zdt_jkp_fdb"></a>

## Guide

The guide (GuideArea) contains a list of editing steps to be performed for the document. Which steps to include is determined by the administrator during template design. Templates and models can add editing steps to the guide dynamically depending on the data situation (VisibleIf). For a better overview, editing steps can be grouped together. The guide displays which steps have already been executed and which are still to be executed. If the document contains errors (e.g. incomplete or incorrect data), corresponding error messages are displayed at the beginning of the guide.

Guide entries are either of the content link or action link type. Content links have a link to a data field in the data entry area or an inplace editable data field in the editor area and/or an element in the document model. When clicked, the linked element is brought into focus, animated, and activated.

Action links are used to perform automated activities for the document. They are typically used in connection with the intermediate storage as well as the transmission of the document for finalization. To make the actions to be performed as flexible as possible, the definition is made in a script (JavaScript) that is assigned to the action link.

Data and functions of the current document are made available to the script via a context object**($context**). The following interactions with the document are possible from the script via this object:

- Read and write access to the data (data models) and metadata of the document.
- Read access to parts of the document content**($context.DOM**). This provides access to the parts of the document and the information about whether the part was added or modified in the current edit operation. The information can be used, for example, to ensure that inserted models correspond to a valid combination.
- Call functions to close the editor and to save, print and export the document.

Other possible functions in action scripts are

- Read access to some M/User data (**$context.roles** und **$context.users**).

If actions to be performed require manual user input to be made before the action is executed (e.g. setting shipping options), a block in the data input area can be assigned to the action link for this purpose. Its content is displayed as a modal dialog when the action link is clicked before the action script is executed. Alternatively, it is possible to make user entries in customer-specific dialogs. The dialog is called via the context object**($context.showForm**) and using a JavaScript function to build the dialog. M/TEXT TONIC integrates the JavaScript form library form **.io**, which is a variant for customer-specific dialog creation.

**Cross reference.**

All information about $context can be found in the *target\\bin\\API\\mtextJsDoc\\actionlinks* directory in the product or on kwconnect. For more information about using form.io with M/TEXT TONIC, see the 'Form_io' manual.

**Note.**

In action scripts the *load()* function must not be called in Promise functions (e.g. not in $context.showForm(), $context.putAttachment(), ...). It should be called in the main script instead.

```
load("Skripte\\utils.js");
    
$context.showForm(formFunc, nodeDatamodel, layout).then(function(result) {
    load("Skripte\\utils.js"); // !!! call load() here -> raises error
    …}
```

<a id="section_a2t_jkp_fdb"></a>

## Data input area

The data input area**(InputArea**) contains variable data fields**(Field**) to be entered manually during document processing. Which data fields should be included is defined by the administrator during template design. Templates and models can add data fields dynamically to the data input area depending on the data situation (VisibleIf). For a better overview, data fields can be combined in field groups**(Group**). In the data input area, all data fields that have been added via the template or via models are always listed below each other. The list is subdivided by field groups, i.e. the data fields of a field group are arranged under the heading with the group name. The layout of the data input area cannot be influenced. The order of the data fields corresponds to the order in which they are defined in the document model.

The user can navigate through the data fields by pressing the tab key. By linking a data field or a field group with a guide entry (see [Guide](#section_zdt_jkp_fdb)), a specific control can be achieved when clicking on the guide entry.

A data field is always assigned a data model node (global or local) that contains the field value or accepts the changed value. Values entered in the data field are checked according to the validation rules defined for the data model node. Fields with incorrect entries are highlighted in red. The error message stored in the validation rules is displayed below the data field and added to the error notes in the guide. The definition of cross-data field validation rules is done in a script (JavaScript) that is assigned to the field group. If a data model node is assigned to multiple data fields within a document, only the first of these data fields is output. This situation can occur when multiple models insert the data model node into a data field.

**Example.**

The following example shows snippets of two models, each adding an entry to the guide and one or more fields to the data entry area. The result in the document editor is shown in the screenshot.

**Customer data access.model**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Brief" ref="Brief.datamodel"/>
   </DataDefinition>
   <UIContribution>
      <GuideArea>
         <ContentLink title="Datenzugriff" hint="Kundennummer für
              Datenzugriff eingeben" dataNode="$Brief.Kundennummer"/>
      </GuideArea>
      <InputArea>
         <Group title="Datenzugriff">
            <Field dataNode="$Brief.Kundennummer"/>
         </Group>
      </InputArea>
   </UIContribution>
   ...
</SectionPart>
```

**Address.model**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Adresse" ref="Adresse.datamodel"/>
   </DataDefinition>
   <UIContribution>
      <GuideArea>
         <ContentLink title="Adresse" hint="Adressdaten prüfen"
                      dataNode="$Adresse.Anrede"/>
      </GuideArea>
      <InputArea>
         <Group title="Adresse">
            <Field dataNode="$Adresse.Anrede"/>
            <Field dataNode="$Adresse.Titel"/>
            <Field dataNode="$Adresse.Vorname"/>
            <Field dataNode="$Adresse.Nachname"/>
            <Field dataNode="$Adresse.Strasse"/>
            <Field dataNode="$Adresse.Postleitzahl"/>
            <Field dataNode="$Adresse.Ort"/>
         </Group>
      </InputArea>
   </UIContribution>
   ...
</SectionPart>
```

**Document editor**

The M/TEXT TONIC template designer provides a graphical editor with the **User Interaction Designer** window, which is used to define the entries in the guide or the data fields in the data input area for templates and models. The elements of the user interaction are also displayed in the structure tree.

<a id="section_e2t_jkp_fdb"></a>

## Inplace editing of data fields

In certain application situations, it may be useful to edit variable data to be entered manually not in the data input area, but directly at the point in the document where the value is output.

Data model nodes that are output via the *data element* in paragraph parts (*span*) can be marked for inplace editing for this purpose*(editable="true")*. The user then has the possibility to change the value of the data field directly in the editor area, in the context of the surrounding text.

<a id="section_ik2_pbr_k3c"></a>

## Bookmarks

Bookmarks can be added to the document for targeted navigation in the user editor. These are created using the *Bookmark type* property of a paragraph section. Bookmarks can be highlighted in color in the user editor. These bookmarks are not transferred to the final document.

<a id="section_g2t_jkp_fdb"></a>

## Free text input, model insertions and favorites

In the M/TEXT TONIC document editor, the document is displayed during the entire editing process exactly as it will look when it is later output (WYSIWYG). The input of free text and the insertion of models also takes place in this WYSIWYG mode.

During template design, the administrator defines where free text can be entered in the document, which styles are available, where which models can be inserted and which model outputs can be modified. The definition of these editing options is primarily a matter of assigning permissions based on user roles. Basically, it is possible to edit all elements of the document model with the editor, regardless of whether they originate directly from the template or from models. If model outputs - or parts of the document model in general - are to be protected from modification by the user in the editor, this must be defined by assigning appropriately restrictive permissions for the areas to be protected. If a model output is edited, this results in the reference to the model being detached and the content of the model being transferred to the document as free text.

**Example.**

The following example shows a section of a template in which an entry for free text editing is added to the guide. A container with an empty paragraph is referenced as the content link, which acts as the insertion point. At the template level, the permissions are assigned so that no user is allowed to make changes to elements of the document. Only changes to data fields in the data input area (INPUT) or via inplace editing are allowed. For the part (SectionPart) containing the container with the insertion point, the permissions for all users are extended to change (EDIT) content (see [Configure permissions for the end user](12-configure-permissions-for-the-end-user.md#section_lzq_y2m_zcb)).

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
   ...
   <ModificationRights>
      <Allowed>
         <ModificationRight role="_EVERYONE_" operations="INPUT"/>
      </Allowed>
      <Denied>
   </ModificationRights>
   <Document>
      <Section>
         ...
         <SectionPart>
            <UIContribution>
               <GuideArea>
                  <ContentLink title="Freitext eingeben"
                               targetId="Freitext"/>
               </GuideArea>
               <InputArea/>
            </UIContribution>
            <ModificationRights>
               <Allowed>
                  <ModificationRight role="_EVERYONE_"
                                     operations="EDIT"\>
               </Allowed>
               <Denied/>
            </ModificationRights>
            <Container id="Freitext">
               <Par>
                  <Span><Text> </Text></Span>
               </Par>
            </Container>
         </SectionPart>
         ...
      </Section>
   </Document>
</RootPart>
```

Model insertions are based on a predefined model search tree. This is the model search tree definition that is also used in M/TEXT Classic and contains the models from both product lines mixed together. Since the models from the two product lines are not compatible with each other, the models from the other product line are automatically filtered out when the model search tree is displayed in the document editor. The search tree takes into account the user role permissions*(ModelRoles*) assigned to models and the metadata filters defined for the insertion point.

<a id="section_nf2_s1m_jwb"></a>

### The model search tree

In model search trees, models are compiled for specific work situations so that they are offered to users in the document for selection in a context-related and structured manner. The provision can take place both statically and dynamically via the metadata assigned to the models.

In a project, exactly one **model** search tree **modelsearchtree.mst** can be defined, which is not combined (merged) by the system with the search trees from referenced projects. However, in order to offer the users in the current search tree also models from search trees from referenced projects, these search trees can be included as reference in the current search tree.

<a id="section_uf2_s1m_jwb"></a>

#### Define model search tree

1. Select a project in the project explorer and choose in the menu and context menu: *New - Other...*- *M/TEXT application design -* model search tree.

    The Wizard for creating a model search tree opens.

    All projects of the workspace are listed for which no model search tree has been defined yet. If you have previously selected a project without a model search tree, it is preselected. If it already has a model search tree, you will be prompted to select another project.
1. Click *Finish*.

    The model search tree editor opens.

<a id="section_vf2_s1m_jwb"></a>

#### The model search tree editor

The model search tree *editor* is used to define folders and assign models to the folders.

**On the left,** you define the folders of the model search tree. Parent is always the root folder.

**On the right**, you select the models for the individual folders of the model search tree either dynamically or via specific selection.

<a id="section_wf2_s1m_jwb"></a>

#### Definition of the folders

The folder structure can be freely defined according to the requirements.

To do this, select the folder and click in the *Description* column next to the folder name. An input field opens and you enter the description.

**Localization of folders in the model search tree.**

The title and description of the folders can be localized.

- The localization of the title is done either in the dialog when creating the folder or via &lt;F2&gt; and .
- For localization of the description click into the description field and select .

<a id="section_xf2_s1m_jwb"></a>

#### Assignment of models to folders

The assignment of models to the individual folders of the model search tree is done either dynamically via metadata or via the direct assignment of concrete models.

<a id="section_yf2_s1m_jwb"></a>

##### Dynamic model selection via metadata

If the option *Automatically generate subfolders and* model *list* is set, model metadata defined as searchable can be specified, via which the models are dynamically compiled.

The sequence in the **Metadata Hierarchy** window results in the folder structure generated by the system in the current folder for the search tree. The names of the folders in the search tree are formed from the respective values of the metadata in the models.

**Cross reference.**

For more information on the structure of a hierarchical search tree and the prerequisites, see [Structured model search tree (Hierarchical metadata)](32-integration-into-a-superordinate-workflow.md#section_l54_5jp_rz).

The option *Leave folder empty (suppress display of contained resources)* causes models to be displayed only within the folders in which they are located during model selection at runtime. By default, all models located within a folder are displayed at the same level as the folder.

A **metadata query** can be used to restrict the display to specific metadata values.

<a id="section_zf2_s1m_jwb"></a>

##### Adding models directly

If the option **Assign models manually (statically)** is activated, the models included in the **models** window section are permanently assigned to the defined folders.

**Note.**

If one of these models is deleted in the system, it will still be listed in the model search tree editor with the *Not available* flag and may have to be deleted manually.

<a id="section_vv3_r1m_jwb"></a>

### Favorites

Users can mark parts of the document in the M/TEXT TONIC user editor and save them as personal favorites for reuse in other documents. Favorites saved in this way can also be made available to a group of users (group favorites).

**Note.**

Intensive use of favorites runs the risk of undermining the advantages of central resource administration. In the worst case, a "shadow world" of resources is created that no longer participate in centrally made changes (e.g. in terms of a uniform CI/CD).

<a id="section_n4p_5rv_mwb"></a>

#### Create favorites

The creation of a favorite is done by a corresponding function in the editor window, via which a marked text can be saved as a favorite.

The window is displayed via the context menu *Save as* favorite. The user determines whether a personal favorite or a group favorite is to be created and in which folder and under which name the storage is to take place.

**Note.**

The use of group favorites must be prepared beforehand in M/Workbench. For this purpose, the administrator creates the available top-level folders and assigns the users the rights for these folders via M/USER roles.

The storage of the favorites is done in the M/TEXT database. The tables are used in which the favorites from M/TEXT Classic are also stored. An existing folder structure from M/TEXT Classic can still be used and favorites from both product lines can be located in one folder.

Since the favorites from M/TEXT TONIC and M/TEXT Classic are **not compatible**, the favorites from the other product line are hidden in the respective interfaces.

<a id="section_o4p_5rv_mwb"></a>

#### Inserting favorites

Inserting a favorite in the document is activated by a corresponding function in the editor window. In the favorites window, which is displayed via the context menu or the *Insert - Favorite*toolbar, the user selects the desired favorite. When navigating through the list, the focused favorite is displayed as a preview in the document.

**Note.**

Favorites can be created from documents that differ in document structure and data situation from the ones they are inserted into. Depending on the content of the favorite, this can lead to restrictions or errors during insertion.

**Examples:**

- A favorite contains model calls that do not exist in the target document due to a different project base. In this case, the model calls are resolved in the target document, i.e. the model contents are transferred to the document as free text.
- A favorite contains references to data models that do not exist in the target document. In this case, the name of the data model node is output as text and a corresponding warning is displayed.
- A favorite that contains parts of a table (e.g. two table cells) is inserted outside a table or into a table with a different structure. When inserting, the table information contained in the favorites is always ignored. Only the cell contents (paragraphs, graphics, ...) are inserted.

<a id="section_p4p_5rv_mwb"></a>

#### Manage favorites

For a better overview, favorites are stored in a freely definable folder structure. The available favorites can be displayed, deleted, renamed and moved between the folders via the context menu *Manage* favorites. New folders can also be created and deleted in this management window.

Subfolders of the group favorites can only be deleted by the user who created them or by the administrator in M/Workbench.

<a id="section_gxw_y2m_jwb"></a>

#### Permissions

Users need the *FavoritesAccess* attribute with the value *a* for full access or *r* for read access to work with favorites. Users with the value *n* in this attribute have no right to create or use favorites.

The permission can be defined via a corresponding role assignment or directly on the user in the *M/TEXT - Access to Favorites* property window.

The permissions for the folders of the group favorites, are defined in the M/USER perspective of the M/Workbench in the tab *User Permissions* in the left panel under *Favorites - Group*.

<a id="section_iym_gty_25b"></a>

## Part selectors

Part selectors (SELECTION in the structure tree) provide an easy way to offer a group of parts (or models) to the user for selection.

The selection is offered to the user in the data input area of the editor. Like parts (see [Parts](09-template-development.md#section_bwq_y2m_zcb)), part selectors are also typed *(DocumentPartSelector*, *ContainerPartSelector*, ...). The parts to be offered for selection are contained in the part selector as child elements. The part selector defines the **title** with which the selection is presented in the data input area. The **constraint** determines whether all **(any_of**) or only one **(one_of**) of the contained parts are selectable and whether the selection is mandatory or **optional**.

Parts that are used in a part selector are displayed in the selection with their **title** as checkboxes *(any_of*) or as option fields *(one*_of). You use the **selector** default to specify whether the corresponding element in the selection is selected *(true/false*) or **mandatory**. Mandatory parts are not offered to the user in the selection. Their integration into the part selector only serves to ensure that they are guaranteed to be inserted at a certain position - before or after selectable parts.

If a part is selected and this part adds data fields to the data input area *(UIContribution*), these data fields are displayed directly below the selector element representing the part for better overview.

**Example.**

The following example shows a section of a template in which three paragraphs encapsulated in ContainerParts are included in a selection via a ContainerPartSelector. The selection is displayed to the user with the title "The choice is yours!" in the data entry area. In the selection, the first and third paragraphs are included as checkboxes with the titles "Optional text 1" and "Optional text 2", respectively. The second paragraph is not offered for selection. It is mandatory and will always be present in the document between the optional first and third paragraphs. The selection is optional, i.e. the user can select none, only one or both checkboxes (or paragraphs).

```xml
<ContainerPartSelector constraint="any_of" title="The choice is yours!"
            optional="true">
     <ContainerPart selectorDefault="false" title="Optional text 1">
      <Par>
       <Span>
        <Text>This is optional text 1.</Text>
       </Span>
      </Par>
     </ContainerPart>
     <ContainerPart selectorDefault="mandatory">
      <Par>
       <Span>
        <Text>Mandatory text, between optional text 1 and 2.</Text>
       </Span>
      </Par>
     </ContainerPart>
     <ContainerPart selectorDefault="false" title="Optional text 2">
      <Par>
       <Span>
        <Text>This is optional text 2</Text>
       </Span>
      </Par>
     </ContainerPart>
    </ContainerPartSelector>
```

<a id="section_sps_dtz_32c"></a>

## Document annotations in the editor

The M/TEXT TONIC user editor offers users the option of leaving annotations, i.e. comments, in an M/TEXT document. The annotations can be viewed, further commented on or terminated / "deleted" by subsequent users who edit the document. In this way, relevant questions can be marked and discussed directly on the document during approval and review processes.

The Annotations section in the M/TEXT TONIC user editor

To create a new annotation, a user selects a text from the document and activates the *New annotation* button in the *Annotations* area. The annotation text is written in the *Annotations* area. Each annotation is displayed in a box and, in addition to the annotation text, also contains the user name of the creator, the creation date and buttons for editing the text or deleting the entire annotation.

A comment can become a discussion thread by creating replies to it. The replies are arranged below the comment and can themselves be answered. As long as a comment or reply has not been answered, it can be changed or deleted by the creator.

The following rules apply to the creation of annotations:

- Annotations are generally possible for all texts, images and entire models that were inserted into the document during free text input.
- Annotations are not possible for content that originates from models. Instead, the model call is enclosed with a annotation and thus the entire model content is marked in the user editor.
- Annotations can extend over several DOM elements, for example, they can start in one paragraph in a table cell and end in another paragraph in a different table cell. If the selection for an annotation begins or ends within a model, it is always extended to the entire model content.
- Annotations can also be made in areas where the user has no editing rights or if the document has been opened in read-only mode. However, annotations are only possible if the user has been assigned an annotation right (ANNOTATE) for the area in the part authorizations (for authorizations, see [Configure permissions for the end user](12-configure-permissions-for-the-end-user.md#section_lzq_y2m_zcb)).

Annotations are saved in the document in the DOM element *Annotations*. The *AnnotationStart* element marks the start of the content that is enclosed by the annotation. It contains the annotation text and all responses. The *AnnotationEnd* element marks the end of the content that is enclosed by an annotation. You can view the document annotations of an \*.mtxz document when you open it in M/Workbench. Changes to the annotations of existing documents cannot be made in M/Workbench.

**Example.**

The following example shows an excerpt from a document (\*.mtxz) in which the users *paul*, *mary* and *peter* have left comments. The comment thread was ended by the user peter. The comment extends over several paragraphs of the document.

```xml
<Par>
  <Span>
    <Annotations>
      <AnnotationStart type="document" id="1">
        <Message authorId="paul" authorName="Paul Rose" date="..."
           completionAuthorId="peter" completionAuthorName="Peter Moon"
           completionDate="...">
          <Text>This is not OK.</Text>
          <Replies>
            <Message authorId="mary" authorName="Mary Stone" date="...">
              <Text>Sure, this is actually fine.</Text>
            </Message>
            <Message authorId="peter" authorName="Peter Moon" date="...">
              <Text>It is actually very fine.</Text>
            </Message>
          </Replies>
        </Message>
      </AnnotationStart>
    </Annotations>
    <Text>Some text.</Text>
  </Span>
</Par>
<Par>
  <Span>
    <Annotations>
      <AnnotationEnd id="1"></AnnotationEnd>
    </Annotations>
    <Text>The annotation ends</Text>
  </Span>
  <Span>
    <Text> in the middle of a sentence.</Text>
  </Span>
</Par>
```

In the *default.editor.layout.xml* file, you can deactivate the option to annotate M/TEXT documents (*Settings* area, entry *AnnotationsEnabled*).

The metadata nodes **$Metadata.Editor.Annotations.Modified** and **$Metadata.Editor.Annotations.HasPending** indicate whether annotations have been added to a document or whether there are still annotations in a document that have not been completed. You can use these metadata nodes to make the editing of all existing annotations a condition for sending a document.

You can access the annotations during rendering using the TONIC Scriptable Renderer and TONIC HTML Renderer via a Freemarker template (see manual 'MWorkbench').

<a id="section_j2t_jkp_fdb"></a>

## General editor configuration

The layout and the functionality of the document editor can be defined centrally by the administrator in the configuration file **\\Configuration\\ui\\default.editor.layout.xml**. Via the configuration file **editor.layout.modifications.xml** in the subfolder **ui** of a project, project-specific adjustments can be made. The configuration for the M/TEXT TONIC Content Hub interface is defined in the file **\\Configuration\\ui\\default.contenthub.layout.xml**. If the configuration files do not exist, system defaults are used.

[Text Administration chapter index](README.md)
