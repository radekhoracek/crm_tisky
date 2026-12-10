<a id="section_lzq_y2m_zcb"></a>

# Configure permissions for the end user

In connection with interactive document editing, the assignment of change permissions to parts of the document model plays a central role. By default, a document template does not define change permissions, i.e. no data fields can be edited and no content can be changed or added. If parts of the document are to be modifiable by the user, this must be defined by assigning appropriate change permissions to the areas to be edited.

M/TEXT TONIC supports authorization control based on M/USER user roles. The assignment of permissions takes place in the editing rights area*(ModificationRights*) of Parts. The assigned permissions apply to the part in which they were defined and inherit to its child elements. The inherited permissions can be extended or restricted in nested parts.

A permission entry*(ModificationRight*) defines for a user role which editing operations are allowed or prohibited for the elements contained in the part. The following operations are available:

- INPUT: editing of data fields added to the data input area by the part or included in it as inplace-editable data fields.
- EDIT: editing (modification, deletion, addition) of content of the part
- ANNOTATE: Add annotations/annotations in the document for use in editing workflows
- REMOVE: Delete the entire part or model

Permission entries can be defined as allowing*(allowed*) or disallowing*(denied*) entries. When checking the permissions for the current user, his roles are first searched in the list of allowed editing operations and accumulated accordingly. Then the list of prohibited editing operations is searched. If a previously allowed operation for one of the user roles is explicitly prohibited there, this definition takes precedence.

By defining a usage condition in the **ApplyIf** child element of an authorization entry, the authorization assignment can be made dependent on the data situation.

**Example.**

The following example shows a section of a template in which it is defined in the root part that generally all users (_EVERYONE_) have the permission to edit data fields in the data input area and inplace editing (allowed: INPUT), but otherwise have no permission to change content (denied: EDIT). Another part (SectionPart) creates an insertion point for free text and models. In it, the permissions for all users are extended to change content (allowed: EDIT). The insertion of annotations is permitted for all users.

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
   ...
   <ModificationRights>
      <Allowed>
         <ModificationRight role="_EVERYONE_" operations="INPUT"/>
      </Allowed>
      <Denied>
         <ModificationRight role="_EVERYONE_" operations="EDIT"/>
      </Denied>
   </ModificationRights>
   <Document>
      ...
      <SectionPart>
         <UIContribution>
            <GuideArea>
               <ContentLink title="Freitext eingeben" targetId="Freitext"/>
            </GuideArea>
         </UIContribution>
         <ModificationRights>
            <Allowed>
               <ModificationRight role="_EVERYONE_" operations="EDIT,ANNOTATE">
            </Allowed>
         </ModificationRights>
         <Container id="Freitext">
            <Style>
               <RegionRef>Body</RegionRef>
            </Style>
               <Par>
                  <Span><Text></Text></Span>
               </Par>
         </Container>
      </SectionPart>
      ...
   </Document>
</RootPart>
```

In connection with assigning permissions for inserting and changing elements, you can also define which elements are available for insertion. This is defined by assigning an insertion point rule (\*.mipr resource) in the *insertionPointRules* attribute of Parts. It controls whether the user is allowed to insert free texts and/or models at certain points. The available models can be specified by a query on model metadata. If only models may be inserted into a part, the inserted models may be deleted, but the model contents cannot be changed.

By default, inserted models can be deleted and the content added by models can be changed. If you do not want the content of inserted or contained models to be changeable, you can control this by explicitly assigning a prohibiting editing permission (Denied: EDIT) in the model. If models are not to be deleted, a prohibitive REMOVE permission must be set on the model. In this case, models may not be deleted by the user even if they have inserted them themselves. In the case of nested models, the following applies: A model may not be deleted in the user editor if one of its child parts may not be deleted. A prohibitive REMOVE permission applies to the part itself, not to its contents. If editing the contents of the part is permitted, all contents of the model can be removed despite the deletion prohibition.

Even without a restrictive definition of permitted contents, only elements whose type corresponds to the rules for nesting the document model can always be inserted at a certain point in the document model. For example, a table cannot be inserted into a paragraph, or a model that creates a table cell and therefore starts with the root part of type *RowPart* (part of a table row) cannot be inserted directly into a table (without a table row).

Document annotations are generally permitted for texts, images and entire blocks that have been inserted into the document in the sense of free text input. This can be extended or restricted using the ANNOTATE right.

<a id="section_vjt_nmd_zwb"></a>

## Insertion points

An insertion point defines a specific position in a document template where free text or selected models can be inserted at runtime in the document according to certain rules. The introduction of these insertion points guarantees that even protected documents can only be adjusted at these positions and in the agreed manner.

The insertion rules are stored in a separate file with the extension **.mipr**. At runtime, the template accesses this rules file via the insertion point and takes the necessary information for model selection from it.

The following information can be defined for an insertion point via the insertion point rule file:

- The type of the inserted object (free text, models).

    **Free text**: only text and no models may be inserted

    **models**: only predefined models and no text may be inserted
- which models can be inserted

    **concrete model list** or

    **flexible metadata** query (already within M/Workbench a metadata based query can be used).

**Note.**

Insertion points cannot be nested.

<a id="section_wjt_nmd_zwb"></a>

### Create insertion point rule file

To create an insertion point rule file, select the project and choose *New - Other*... from the menu or context menu. *- M/TEXT Application Design - Insertion Point Rule*

The *New Insert* ion Point Rule Wizard opens.

- Choose a name for the insertion point rule and close the Wizard with *Finish*.

The XML editor for defining the insertion point rules opens.

The rules are arranged in a tree, each containing

- a metadata query for model selection and/or
- a concrete list of models allowed at the insertion point.

<a id="section_xjt_nmd_zwb"></a>

### Define insertion point rules

On the right side of the insertion point rule editor, depending on the selection on the left ...

- the **general definition** for the insertion point (allow text and/or model insertion, display model search tree),
- the value input for the **list of allowed** models and
- the definition of the **conditions for the metadata query**.

Following the definition of the rules, only the allowed models are offered when selecting models via the model search.

If an insertion point rule file includes both a model list and a metadata query, the resulting model lists are merged. If neither a list nor a metadata query is stored, all available models are offered.

**Please note.**

A matching of the offered models is only done by these rules in the . **mipr file**. Neither in the formatter nor in the API any further check is done.

The following options are available directly or via the context menus:

| Option | Explanation |
| --- | --- |
| in the tree: Insertion **point** |  |
| Allow text insertion | The user has the right to enter or delete text in the insertion point.<br>**Please note.**<br>With this selection it is also allowed to dissolve models. |
| Allow inserting models | The user has the right to insert or delete models in the insertion point. |
| Display model search tree | Default&#124;Yes&#124;No<br>**Default**: If a model search tree is defined for the current or a referenced project, it will be used and the displayed models will be filtered with the insertion point rule.<br>**Yes**: The model search tree is displayed in the editor for model selection.<br>**No**: The model list filtered by the insertion point rule is displayed. |
| Description in document structure | This setting applies only to M/TEXT Classic. |
| In the tree: **Allowed** models |  |
| Allowed models (list) | The insertion point can be given a list of allowed models via the *Details* view.<br>The selection of the models is done via where the models of the current project and all referenced projects are offered.<br>In the list of the permitted models, the models and, for better orientation, also the projects in which the models are located, are subsequently displayed.<br>**Note.**<br>The list of the models can be sorted by model name as well as by project (first click ascending, second click descending, third click back to the original order). |
| Allowed models (metadata query) | The insertion point can be given exactly one metadata query for allowed models. **Metadata-value pairs** are defined in the query, which are used for dynamic model selection.<br>The following conditions are available for defining the query:<br>The conditions can be nested.<br>**Notes on the value**: In order to adapt the model selection to the data situation in the document, not only a constant value can be set for the **value**, but also a value from a data model node or a variable from a document. For this, either the data model node ($datamodel*.node*) or the variable name (*\*variable*) must be entered in the value field.<br>**Note.**<br>Via the **ModelRoles** metadata, the selection of the models offered within an insertion point can be linked to a role defined in M/USER. |

**Note.**

Using the toolbar of the *Details* view, you can remove selected models or conditions from the list or change the order of the conditions.

[Text Administration chapter index](README.md)
