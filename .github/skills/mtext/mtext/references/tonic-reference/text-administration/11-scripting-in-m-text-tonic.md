<a id="chapter_izj_v3j_lvb"></a>

# Scripting in M/TEXT TONIC

M/TEXT TONIC allows dynamic behavior or behavior calculated at runtime at various points. For this purpose, user-defined scripts in the JavaScript language can be introduced at various points in the document formatting process. The JavaScript language is an easy-to-learn, universal scripting language that is executed both on the M/TEXT server and in the M/TEXT TONIC web application during formatting and display of M/TEXT documents.

This chapter describes the basics and technical framework when using JavaScript and gives an overview of the main scripting extension points in M/TEXT. It is assumed that the reader is familiar with JavaScript syntax and functionality.

**Please note.**

The data structures of M/TEXT documents and other resources can be accessed and modified both through the scripting interfaces in the document itself via JavaScript (covered in this chapter) and by external Java programs via the M/TEXT Java API. Access via the Java API is done through the Java interface, which is different from the JavaScript API. The concepts are partially transferable, but different in detail. Access via the Java API is not covered in this chapter.

**Note.**

Other sections of this manual explain extended scripting options for different areas. In some cases, further objects and functions are available in scripts in specific areas, such as in the guide.

**Background.**

The use of JavaScript in Serie M/ Subsystem M/OMS behaves similarly, but with certain differences, and is not the subject of this chapter.

<a id="section_c1k_v3j_lvb"></a>

## The basics

User-defined code in the form of JavaScript can be inserted at various points in M/TEXT TONIC documents. The basic operation is always the same; in M/Workbench, a JavaScript script is entered in the document at the relevant extension point, which is then automatically executed when the document is formatted. The execution of the script happens in the end user editor, during "dark" formatting, but also in Workbench. Depending on the extension point, the respective scripts have access to special, context-specific (M/TEXT) data and must generate one or more calculation results. Generally valid functions and constants can be outsourced to global scripts, which are loaded on demand.

- The variable context, i.e. the set of variables accessible from the script, depends on where the script is called.

    It is provided by the calling system based on the current document context. For example, a script to compute a virtual data model node has access to the current parent node and thus can access all connected parent and sibling nodes, while a JavaScript script in M/OMS finds a different variable situation.
- The script is brought to execution by Serie M/ in a Virtual Machine (VM) at the given time. It should be noted that the same scripts are executed in different JavaScript VMs. JavaScript scripts in M/TEXT data models, templates and models are executed both in the JavaScript engine of the M/TEXT server and, when using the M/TEXT TONIC user editor, also in the JavaScript engine of the browser used. This affects, for example, whether you can access a surrounding Java VM from a script.

Depending on the extension point, M/Workbench offers different input options for the JavaScript scripts. Some of these editors provide a syntax completion feature that lets you press *Ctrl* + *Space* to open a context menu of available JavaScript commands.

**Note.**

For some of the JavaScript editors displayed, you can display a line numbering. For more hints and tips, see [Tips when using JavaScript with M/TEXT TONIC](#section_anb_vmz_hvb).

Basically, scripts must be structured so that the last statement executed returns the calculated value. Which value this is in detail depends on the extension point. For example, in the virtual data model node, the calculation returns the value of the virtual/calculated node.

When you open a template in M/Workbench, you can use the *Scripts* tab in the content window at the bottom left to display all JavaScript scripts used in the template. Here you can show or hide scripts from library projects using the lock icon at the top left.

<a id="section_xvj_kpf_kvb"></a>

### Variable data and dynamic behavior in documents

M/TEXT TONIC templates and models are built in the hierarchical DOM structure. This structure is defined during design time in M/Workbench and remains largely unchanged during document formatting, except for some exceptional cases (subsequent insertion of models in the user editor, ...). Dynamics is achieved by outputting variable data directly into the document*(data elements*), passing them for parameterization of structures (e.g. a dymanic image URI) or switching whole document parts (parts) visible or invisible or repeating them several times with different data assignments in loop statements. The formatter processes the static and variable document parts and generates the output structure from them, which is called a *formatted* document*(MFD*). The formatted document thus represents the template and model code under the snapshot of the data situation for formatting.

The declaration and transport of the document data (parameters and local data model nodes) is done in the "Part" elements of the DOM structure. The different Part types*(SectionPart*, *ContainerPart*, ...) are used to encapsulate a part of the document content ("Part") and to handle it as a whole. Each part can be regarded as a self-contained and possibly reusable part of a document and therefore contains local data or parameters that are provided with values from the current context by the integrating entity when the part is included as a model. Local data and parameters are the basic placeholders for accessing dynamic document data and are addressed in all script expressions by their declared name, preceded by a *$ character*.

**Example.**

A local datum or parameter, whether defined at the template root level or at a lower part level, with the name *A* is accessed in script expressions via *$A*. Usually data is typed over data models, so access is not to the data model itself, but to a data model node, by following the variable name node name separated by a period: *$A.X.*

<a id="section_d1k_v3j_lvb"></a>

### Parameter passing to template or model

From the view of the part, it does not matter whether the parameters are supplied by a mapping (in the case of the template root element, the *RootPart*) or are passed as parameters by including a module. In the part itself, the declared parameter(s) are always accessed by their local name. The parameter declaration in template or model is called **formal parameter**.

**Example model with parameter (address) and access to the address fields.**

Example address data model in the data model editor

Access to individual data model nodes is done using the ".*"* syntax. If the address data model is declared in a model under the parameter name *Address*, access to the individual data model nodes is as follows:

**Example address model "Adresse.model" with a formal parameter "Adresse".**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
 <DataDefinition>
  <ParamDef name="Adresse" ref="\\Global\Datenmodelle\Adresse.datamodel"></ParamDef>
 </DataDefinition>
 <StaticContainer>
  <Style>
   <RegionRef>adresse</RegionRef>
  </Style>
  ...
  <Par>
   <Span>
    <Data>$Adresse.Anrede</Data>
   </Span>
  </Par>
  <Par>
   <Span>
    <Data>$Adresse.Vorname</Data>
    <Text> </Text>
    <Data>$Adresse.Nachname</Data>
   </Span>
  </Par>
  <Par>
   <Span>
    <Data>$Adresse.Strasse</Data>
   </Span>
  </Par>
  <Par>
   <Span>
    <Data>$Adresse.Postleitzahl</Data>
    <Text> </Text>
    <Data>$Adresse.Ort</Data>
   </Span>
  </Par>
 </StaticContainer>
</SectionPart>
```

The integrating entity passes to the declared formal parameter a current value from the current context, the **current parameter**. The current parameter(s) are provided by the data mapping in the case of a template, or by the parameter definition in the Ref element of the embedding code location in the case of a model.

**Including a model and transferring data.**

The embedding location includes a model using a Ref element matching the DOM position and passes the current parameter(s):

**Code that invokes a model and passes a current parameter value to the formal parameter "address".**

```xml
<RootPart ...>
 <DataDefinition>
  <ParamDef name="Brief" ...>
    ...
  </ParamDef>
  ...
 </DataDefinition>
 <Document>
  <Section>
   ...
   <SectionPartRef uri="//Global/Adresse.model">
    <Param name="Adresse">$Brief.Adresse</Param>
   </SectionPartRef>
   ...
  </Section>
 </Document>
</RootPart>
```

The type of "Ref" element depends on the enclosing container, so a *SectionPart* element can be inserted directly into a *Section element* or drawn from a paged model via a *SectionPartRef element*.

<a id="section_e1k_v3j_lvb"></a>

## Data models and metadata

Data models define the structure of variable data in M/TEXT TONIC. The data-bearing elements in data models are the data model nodes, which are arranged hierarchically. The JavaScript expression to access the data is based on the structure in which the data model nodes are arranged in their data model. A datum (local or parameter) of name *A*declared in the template is accessed using the *$A* JavaScript expression, data model nodes *X*, *Y*, and *Z* directly within *A* are accessed using the *$A.X*, *$A.Y, $A.* *Z*syntax.

The same statements apply to metadata and metadata nodes in M/TEXT, technically metadata (models) are constructed the same way as data models.

<a id="section_qkg_nlz_1r"></a>

### Calculated data model nodes

Virtual data model nodes are used to present the data model to the consumer of the data model, i.e. the document, "as needed". Virtual nodes thus enrich the data model with redundant data that is tailored for document context but is not supplied by the business application itself in this prepared form. Virtual data model nodes are calculated by scripts, and the script's task is to calculate the value of the virtual data model node.

**Example.**

Simple example:

```
// This script returns the constant value 42.
// This makes little sense, but serves as a demonstration here.
42
```

More complex example:

```
// Funktionsdeklaration
function f(x) {
    return x + 5;
}

// Berechnungscode
if ($Flag) { // Access to boolean sister node "Flag" of this node
    42 + f(19); // If $Flag was true, this line produces the result...
} else {
    9 - f(3); // ... otherwise this line
}
```

If the last statement does not return a value (for example, a print statement such as *print('xyz')*), then the node receives a value of *zero*.

**Example.**

A typical example of a virtual data model node is a letter salutation, e.g. "Dr. Müller", whose components *first name*, *last name*, *title* are supplied individually by the business application and mapped to individual nodes in the address data model. The virtual data model node concatenates the individual fragments according to specific, coded rules and delivers the salutation as a whole. Thus, the complete salutation can be retrieved in the document via the virtual data model node without having to code the logic in the document.

Depending on the use case, however, entire lists, for example, can also be structured differently, grouped, filtered, etc.

**Example.**

Example of a virtual data model node that generates a formal letter salutation

<a id="section_f1k_v3j_lvb"></a>

#### Available context variables in computed data model nodes

**Tip.**

The technical description of all JavaScript variables and functions available in the context of computed nodes can be found on kwconnect or at **/target/bin/API/mtextJsDoc/mtext** after successful assembly.

Within the calculation script, you have access to the following objects:Sample data model with syntax completion expanded in the editor (shortcut: Ctrl + Space).

- **Sibling node** ***$N1*****,** ***$N2*****, ...**: Direct sibling nodes of the scripted node, each of type *DataNode*.
- **$current**: Returns the current (virtual) node. This expression is of type *DataNode*.

    **Example.**

    ```
    var uploadUrl = "";
    if ($current.parent().Internet.UploadUrl.notEmpty()) {
        uploadUrl = $current.parent().Internet.UploadUrl;
    }
    ...
    ```
- **$root**: Points to the root node of the data model where the computed node is located. Even if the current data model is referenced in a larger data model, *$root* points to the root node of the current (referenced) data model where the computed script is located.
- Globally available objects such as **$document**, **$system**, ...: See [Globally available objects and functions](#section_f52_2xd_jvb).

<a id="section_g1k_v3j_lvb"></a>

#### The JavaScript type DataNode

Although when accessing data model nodes via the *$ syntax*, it appears that the content/value of the node is retrieved, the *$&lt;NodeName&gt;* and *$root* expressions have the JavaScript type **DataNode**, *$current* has the type **MutableDataNode**. When these objects are accessed, a *type cast* happens automatically in the JavaScript system as needed to retrieve the actual value of the node, which is why, for example, the *$FirstName* expression returns the first name as a string.

**Cross Reference.**

As you can read in the JavaScript API documentation**(/target/bin/API/mtextJsDoc/mtext**), the *DataNode* object type provides additional functions to access various properties of the data node besides the actual content value. For more detailed information, please read this technical API documentation.

For example, for data nodes defined as value lists, you can retrieve the description of the currently selected value using *$DataNode.valueDescription()*.

**Example.**

Example: for a data node declared as follows:

Example data node as value list

... the description of the current value can be accessed as follows:

Access description of a value via *valueDescription()*.

<a id="section_vlq_z11_z4b"></a>

#### Compare with data model nodes (function valueOf())

The nodes of a data model instance are objects of type **DataNode**. Basically, when they are accessed (e.g. by *$Address.FirstName*), a DataNode object is returned. When used in an expression where a different data type is required, the JavaScript engine automatically performs an implicit type conversion of the left-hand *DataNode* to a String object. The expression

```
// Implicit type cast of the DataNode
$Address.FirstName == 'John'
```

would compare a DataNode to a String without this type cast, which is an unsupported type combination for the *==* operator. To create a supported type combination for the *==*operator, the operands are aligned according to a defined rule system (Note. See ECMAScript specification, ECMAScript Language Specification, The Abstract Equality Comparison Algorithm.)if possible. In this case, this results in calling the DataNode object's **valueOf()** function for implicit type conversion to convert the left operand *$Address.FirstName to* a string, after which both left and right operands are strings so that the comparison operator can be successfully applied. The type matching rule system used depends on the operator to be evaluated, in this case the *equality operator ==*.

**Warning.**

Please do not rely on automatic type conversions by the JavaScript engine. The rules by which the engine aligns types are complex and sometimes implemented differently, so there is great potential for error here. Therefore, if possible, use the *valueOf()* function directly.

```
// Explicit retrieval of the DataNode value via valueOf()
$Address.FirstName.valueOf() == 'John'
```

**Please Note.**

We also recommend using the valueOf() function to compare two the equality of the values of DataNode objects. When comparing the identity equality of two DataNode objects, we recommend using the operator for strict equality "==="

```
\\ Comparison of the values
node1.valueOf() == node2.valueOf()

\\ Identity comparison
node1 === node2
```

**Note.**

If the data for *node* is not present in the input XML, *$node.valueOf()* can still be called as long as *node* is defined in the data model.

Unfilled data nodes are safe to use and have a default value depending on the type of data node (`false` for *boolean*, an empty string for *text*, `0` for *number* and *date time*).

Data model nodes that are addressed using *$publishedData* are not defined in any data model. If the node *node* is not published anywhere in the document, then *$publishedData.document.node* returns `undefined`. In this case, it must first be checked in a condition whether the data node is undefined before *.valueOf()* can be applied.

<a id="section_h1k_v3j_lvb"></a>

#### Structured, calculated nodes

A computed data model node can also generate complex/structured values. For example, a list supplied by the business system can be sorted, grouped and/or filtered. The procedure for this is slightly different from the procedure for simple calculated values: instead of returning the value as a calculation result, here the node structure is generated as a side effect of the JavaScript function, that is, the code actively builds the substructure. As you can see from the JavaScript API documentation of the **MutableDataNode** class (see above), this object type provides various modifying methods for this purpose, such as the *add()* method.

To create a structured node in the calculation script, proceed as follows:

1. Define the structure to be created in the data model editor as you would for non-virtual structured nodes (create subnodes, declare as *multiple*, format statements, etc.).
1. Create a calculation script on the parent node of the structure to be created, which uses the provided methods to enrich the *$current* data node with the necessary data.

**Example.**

In this simple example, a structured data model node is populated with (nonsensical) artificial values:

Building a simple, computed, structured data model node with fancy values.

**Example.**

In this simple example, a given list (multiple elements from *$Source.Value*) is filtered:

Building a more complex, computed, structured data model node via filtering a given list.

The result will look like this:

Result of filtering, displayed in the mapping editor.

A computed node and all its child nodes can only have computed values, because the system removes all values of a computed node or its child nodes before executing the JavaScript. That is, once you specify a script on a declared data model node, any mapping result in child nodes cannot be retrieved:

**Example.**

Nonsensical mapping to a subnode of a computed node.

However, the declaration of the substructure in the data model itself is necessary if the script computes a structured value.

<a id="section_i1k_v3j_lvb"></a>

### Local data models

In M/TEXT TONIC templates local data models or single data model nodes can be defined on document or part level. Local data models provide the ability to perform local data calculations that apply only to the declared element. Locally defined data model nodes can be accessed just like parameters using *$ syntax*. Thus, local data models provide the flexibility to sprinkle ad-hoc calculations into the document.

<a id="section_ldx_41r_jvb"></a>

## Data model and part scripts

<a id="section_yvh_mxb_z4b"></a>

### Global data model scripts (.datamodel.js)

Script resources named **&lt;data model name&gt;.datamodel.js** are global scripts of a data model. Global data model scripts are intended to hold functions and constants that should be available throughout the data model. The JavaScript objects declared in the global script are available in all computation scripts of child (computed) nodes in the data model.

**Example.**

**DM.datamodel.js**

```
function f(){return 42;}

var globalFunction;

function setFunction(f) {
  globalFunction = f;
}

function executeMyFunction() {
  globalFunction();
}

setFuntion(function() {print 42;});
executeMyFunction();
```

**DM.datamodel**

```
Node1:
  f() + 1; // Funktion f() ist in jedem Knoten des Datenmodells DM verfügbar
Node2:
  f() + 2;
```

For performance reasons, global data model scripts (.datamodel.js) are executed only once per document. If only functions are declared in the script, the execution generates a map from function names to function objects. The execution result (scope) is then made available to all nodes of the data model in a common cache.

**Background.**

The declarations (more precisely: the assigned names) form the computation result, the scope, of the script. Scopes are chained together so that objects of a lower level have access to all objects of higher scopes. In the data model script, the functions of the higher level, global scope (e.g. *load*, *print*, ...) are available. The scope of the script itself is in turn made available to the computed nodes. Global data model scripts thus form an enclosing scope for all computed nodes in the data model, which in turn can access the globally computed objects. A **JavaScript scope chain** is created. Each scope has access to the higher scopes, elements with the same name cover the elements of higher scopes.

**DM.datamodel - JavaScript Scope Chain**

```
Global scope - global elements like print(), load(), ...
       ^
       ^
Data model scope - global data model elements: f()
       ^
       ^
Data model node scope - node specific elements: $Node1, $current, ...
```

When declaring global data model scripts, the restrictions mentioned at [Restrictions in global scripts](#section_mbp_d4f_fvb) apply.

<a id="section_x43_v5r_4sb"></a>

### Global Part Scripts

M/TEXT TONIC offers the possibility to store global JavaScript scripts in the enclosing elements of the document model, the *Parts*. Global part scripts are intended to hold functions and constants that should be available throughout the part. A global part script is defined by entering the resource name of the JavaScript file in the **scriptResource** attribute of a *part*. It makes sense to declare a global part script at the outermost part of a file, i.e. in the *DocumentPart of* a template or in the corresponding toplevel part of a model. The JavaScript objects declared in the script are available in all ("mini") scripts defined in child elements of the part (e.g. *VisibleIf conditions*). A script resource can be declared in each part; thus, more than one global part script can be declared in the same document. At any point in the document, the declared objects of all parent Parts are available.

**Example.**

**PartScript.js**

```
function g(){return 43;}
function h(){return 44;}
```

Since global part scripts are available throughout the document, they are executed only once per document, as are global data model scripts. The execution result (scope) is then made available to all nodes of the data model in a shared cache.

**Note.**

Global part scripts form an enclosing scope for all "mini-scripts" declared in the document, such as *VisibleIf conditions* or flag reference scripts. As in the data models section, a *JavaScript scope chain* is formed. In the lower scopes the declared functions and other variables of the higher scopes are available.

**X.datamodel - JavaScript Scope Chain**

```
Global scope - global elements like print(), load(), ...
       ^
       ^
      ...
       ^
       ^
Part script scope - global elements like function declarations: g()
       ^
       ^
"mini script" scope - data models and expression specific elements:
                        $Data.xy, count, index, value, result, ...
```

When declaring global data model scripts, the restrictions mentioned at [Restrictions in global scripts](#section_mbp_d4f_fvb) apply.

<a id="section_f52_2xd_jvb"></a>

## Globally available objects and functions

Some global functions and data providers are available in scripts and in templates/models.

**Cross reference.**

For a detailed list of global objects and functions, please refer to the generated JavaScript documentation at **/target/bin/API/mtextJsDoc/mtext** or on kwconnect.

Globally available objects:

- **$document**: points to the document context, which provides access to all data models and the metadata of the embedding template. Use *$document.Metadata* to access document metadata and *$document.&lt;data_model_instance_name&gt;* to access the data model (e.g. *$document.Address.FirstName*). Please note that *$document*contains different root data models depending on the including template(s). Therefore, no code completion is available in the data model editor. Also note that *$document* is a primitive JavaScript *object* (i.e. not a *DataNode*).
- **$system**: returns various system values, among other for renderer metadata and graphical code generation (bar, QR, ... codes). Some of the members of $system are exclusively available in scripts for renderer metadata (key statements) or barcode/QR code generation. Some members of $system, such as the *resourceExists(path)* function, are also available in local data model nodes in TONIC templates, but not in standalone data models. Entries from server-specific files (e.g. *&lt;server&gt;-mtext.conf.properties*) can be accessed via *$system.environment.&lt;propertyName&gt;*.

    The specific values include, among others:

    - `$system.Destination` -- returns the name of the current destination the document is being formatted to. In the scope of editor, the value is `'preview'`.
    - `$system.PageNumber` --returns the number of the page in the scope of the formatted section. Only available in renderer metadata and barcode data.
    - `$system.DocumentPageNumber` -- returns the number of the page in the scope of the formatted document. Only available in renderer metadata and barcode data.
    - `$system.LogicalDocumentPageNumber` -- returns the number of the page in the scope of the formatted logical document. Only available in renderer metadata and barcode data.
    - `$system.PageCount` -- returns the page count of the formatted section. Only available in renderer metadata.
    - `$system.DocumentPageCount` -- returns the page count of the formatted document. Only available in renderer metadata.
    - `$system.LogicalDocumentPageCount` -- returns the page count of the formatted logical document. Only available in renderer metadata.
    - `$system.MOMS` -- returns M/OMS parameters.
    - `$system.resourceExists(resourceName)` -- checks, if a resource (model, image, attachment, ...) exists in the M/TEXT resource store. `ResourceName` can be absolute or relative.
    - `$system.FixedDate` -- returns PRINT_FIXED_DATE configuration parameter (see ConfigurationFactory.PRINT_FIXED_DATE in the API documentation).
    - `$system.DocumentName` -- returns the fully qualified document name. In case the document is not saved it returns an empty string.
    - `$system.environment.` -- returns entries values, defined in server specific property file -mtext.conf.properties.
    - `$system.CurrentLanguage` -- returns the language which is active in the current context, e.g. in a data node output format script, this will be the language at the position in document where the data node is printed. The value is an Object with the properties *language*, *country* and *variant*. Its methods `toString()` and `valueOf()` return a string which is a combination of language, country and variant separated by an underscore.
    - `$system.Creation` -- returns an object with audit trail details for the creation: Timestamp (Date), UserId (String).
    - `$system.LastModification` -- returns an object with audit trail details for the modification: Timestamp (Date), UserId (String).
- **$CurrentUser**:

    Simple M/USER user and role data of the current user is made available via this data provider.

    **Prerequisite.**

    The "current" user depends on the context.

    - In the user editor it is the logged in user.
    - In M/Workbench, it is the locally logged-in Windows user, regardless of whether there is a server connection or not.
    - If a test user is selected in M/Workbench (see [Test user in M/Workbench](15-testing-templates-and-other-resources.md#section_w21_wkb_3vb)), *$CurrentUser* contains the data of this test user.

    **Examples:.**

    - The **$CurrentUser.firstName** keyword outputs the first name of the current user.
    - The **$CurrentUser.Role.count** keyword outputs the number of roles assigned to the current user.

    **Access to role names.**

    The names of the roles assigned to the user (e.g. "Sales") are contained as attributes in the *$CurrentUser*.Role object. For role names contained in folders (e.g. "MText/MTextUser") the underscore is used as path separator (e.g. *$CurrentUser.Role.MText_MTextUser*). The contained values of these role attributes are usually not consumed directly, but it is checked via these attributes whether the current user has a certain role:

    ```javascript
    // Check if the current user has a special role
    if ($CurrentUser.Role.Sales) {
        // Some code
    } else {
        // Some code
    }
    ```

    You can also iterate over all assigned roles:

    ```javascript
    // Iterate over all roles
    for (var i = 0; i < $CurrentUser.Role.count(); i++) {
        // Some code
    }
    ```
- **$regressionTest**: Returns *true* if the document is rendered in the context of a regression test, *false* otherwise. This value can be used to make the documents easier to test, such as avoiding variable data, etc.

Globally available functions:

- Function **load(&lt;uri&gt;, &lt;interpret&gt;)**: this function executes the script located under the path *&lt;uri&gt;*in the current scope. As a result, the script content appears as if it were coded at the current location in the call script. So, swap out JavaScript fragments that you want to include in different places. JavaScript scripts are usually compiled into Java classes by the JavaScript engine for performance reasons; this allows much faster script execution. Very large scripts can exceed the maximum size of the compilation, so that the compilation fails. To work around this limitation, you can use the optional *interpret* boolean parameter to control that the script should "only" be interpreted instead. This will have a negative effect on the execution time of the script.

    **Example.**

    *load('//project/script-name.js');*

    **Please note.**

    Note that each line of JavaScript code has an impact on formatting performance, this is especially noticeable in the interactive document display in the user editor, where sometimes the different statements have to be executed many times with a changed data situation. Therefore, try to place functions and constants that are needed multiple times in the same document in as high/global a scope as possible, instead of including the code multiple times in many different places. See also [Data model and part scripts](#section_ldx_41r_jvb).

    **Note.**

    In action scripts the *load()* function must not be called in Promise functions (e.g. not in $context.showForm(), $context.putAttachment(), ...). It should be called in the main script instead.

    ```
    load("Skripte\\utils.js");
        
    $context.showForm(formFunc, nodeDatamodel, layout).then(function(result) {
        load("Skripte\\utils.js"); // !!! call load() here -> raises error
        …}
    ```
- **addDocumentAttachment(&lt;path&gt;, &lt;data&gt;)**: You can use this function (for example, in an action link) to add an attachment to the document's embedded objects.

    **Example.**

    *addDocumentAttachment('/targetFormatAttachments/ZuGFerd-invoice.xml', data);*
- **print(&lt;msg&gt;)**: Prints output to console and log file. See also [Tips when using JavaScript with M/TEXT TONIC](#section_anb_vmz_hvb).
- **validationError(&lt;targetElementId&gt;, &lt;message&gt;)**: This function informs the end user about error situations. It does not perform any validation itself. The function may only be used in validation scripts ([Part validation script](#section_mft_m3d_lvb), [Data node validation script](37-define-data-models.md#DM_SkriptVerwenden) or [Interactivity](13-interactivity.md#section_zdt_jkp_fdb)) and has different effects depending on its placement.

    As *targetElementId*, either a data node ($XXX) or the ID of a DOM element can be specified. The error message is displayed on this element in the user editor.

    If you use the function in part or data node validation scripts, the error message is displayed in the user editor both on the affected data node *targetElementId* in the data input area and in the guide in the list of error messages.

    If you use the function in an action link, it outputs a validation error in the document in an error dialogue and focuses on the specified *targetElementId* element when the dialogue is closed.

    Global validations and error signalling via invalid states should be carried out in part validation scripts, see [Part validation script](#section_mft_m3d_lvb).

    The function causes the error to be displayed in the user editor and also returns an error object, which can then be used with `throw validationError(<targetElementId>, <message>)` to abort the script immediately.

    You can also call up the function several times to signal several errors.
- Function **dataUriEncode(&lt;source&gt;, &lt;mimeType&gt;)**: Deprecated, has been superseded under TONIC by the *window.btoa(...)* function.

    This function was used in M/TEXT Classic to encode an existing byte array into a data URI, e.g. *data:image/svg+xml;base64,QUFB*.
- When a document is rendered in the course of a regression test or in the course of creating a reference document, the parameterless Date class constructor call, **new Date()**, returns the current date set in the regression test configuration. If no regression test is running, it works by default (it returns the current date).

<a id="section_i2t_m3d_lvb"></a>

## JavaScript expressions in text outputs, control structures and guide

<a id="section_gft_m3d_lvb"></a>

### Data in text outputs

Variable text outputs in M/TEXT TONIC are always contained in a *Data element* and are identified in the structure tree as nodes named "Data":

**Example.**

M/TEXT TONIC supports for formatted text output at this point only JavaScript expressions of type *DataNode*, which are all objects declared as data model nodes in data models. Not supported are e.g. general JavaScript expressions. The text displayed for the data value in data model nodes is calculated based on the output formatting statement declared in the node. The *Data element* otherwise behaves in the same way as the *Text element* for static texts. It is contained in a *span* and, just like static texts, it is provided with style definitions and formatted by the formatter with its textual value.

<a id="section_hft_m3d_lvb"></a>

### Dynamization of parts

Parts are self-contained blocks that can be both outsourced (models) and dynamized in the document itself. All different part types (e.g. *SectionPart*, *ContainerPart*, ...) support different functions for dynamization.

<a id="section_ift_m3d_lvb"></a>

#### VisibleIf

The *VisibleIf property* allows a part to be included or not in the formatting depending on a JavaScript expression (e.g. value of a data model node or comparison). If the result of the JavaScript expression entered is **true**, the part is included in the formatting (and thus output). A complementary part can also be defined to cover the *ANY case* and be formatted if the JavaScript expression entered in the VisibleIf evaluates to **false**.

<a id="section_jft_m3d_lvb"></a>

#### VisibleIfMarker

Analogous to the *VisibleIf property*, the *VisibleIfMarker* property allows you to turn a part on or off depending on the contents of a marker. In the script, you have access to some marker properties (see [Logic](36-reference.md#section_myx_s3c_lvb)).

<a id="section_kft_m3d_lvb"></a>

#### ForEach

The *ForEach property* allows you to repeat a part multiple times in the formatted output with modified values. A multiple data model node is specified as the base for the ForEach loop, and the part is produced once for each instance of the multiple node. On each loop pass, the JavaScript variable specified as the loop alias takes the current value of the current multiple node instance, and the part forms a JavaScript scope (described in [Data model and part scripts](#section_ldx_41r_jvb)) so that the alias variable is available throughout the part. Thus, within the part block, the alias variable can be accessed to retrieve values of the current multiple element. This way table rows, lists or even whole sections with different contents can be produced.

<a id="section_lft_m3d_lvb"></a>

#### ForEachMarker

Analogous to the *ForEach property*, the *ForEachMarker* property allows you to repeat the part for all or for specific marker contents. In the script, you have access to some marker properties (see [Logic](36-reference.md#section_myx_s3c_lvb)).

<a id="section_mft_m3d_lvb"></a>

#### Part validation script

The part validation script is intended to provide overarching validations for the entire part. If all data is deemed valid, the validation script is supposed to finish without a result. To signal a negative validation, the script calls the **validationError(&lt;targetElementId&gt;, &lt;message&gt;)**function, see [Globally available objects and functions](#section_f52_2xd_jvb).

<a id="section_g5l_wt3_w1c"></a>

### Switch / Case

The *switch* property makes it possible to include the appropriate content in the formatting for different assignments of a data node. For this purpose, a JavaScript to be evaluated is specified in the switch property of a part. Several parts are now placed within this part, which contain a value (in the form of JavaScript) in the case property. The case part whose case value matches the value of the JavaScript in the switch part is formatted. In the event that the expression at the switch property has a value for which no *case* is prepared, an ELSE case can be defined.

<a id="section_fkx_53j_lvb"></a>

## Technical basics and notes

The M/TEXT product uses the **Rhino** JavaScript engine product-wide, which interprets scripts in **ECMAScript standard 5**. Scripts in all M/TEXT TONIC resources such as data models, templates, and modules must conform to this ECMAScript standard.

<a id="section_udt_q1n_hw"></a>

### Warning against engine-specific JavaScript code

In the interest of good code quality, you should take care to keep JavaScript scripts as independent of the executing JavaScript engine as possible. One area that is very specific to a JavaScript engine is the use of Java classes/methods from within JavaScript. The instructions that need to be coded in the JavaScript to do this can be different in different JavaScript engines. At the time this text is written, the *Rhino* JavaScript engine is tightly integrated into M/TEXT, but you should still keep your scripts as independent of the specific engine as possible.

Very engine-specific code is necessary in the following situations, for example:

- Creating Java objects, i.e. calling constructors
- Calling static methods
- Creation of arrays
- Using objects returned by Java methods
- Passing parameters to Java methods

<a id="section_mbp_d4f_fvb"></a>

### Restrictions in global scripts

Global data model scripts and global part scripts in M/TEXT TONIC are intended to provide global functions. (Simple) constants can also be provided. Complex values such as closures, which are used e.g. in the IIFE pattern, are not supported.

**Background.**

The background is as follows: When an M/TEXT document is loaded in the user editor, a one-time script execution of the global scripts takes place on the M/TEXT server in advance for performance reasons. The script provides objects such as functions and constants under their names, the result of the execution is a key/value mapping of the names to the declared objects and is called scope. A global script with the content:

```
var a = function () {return "Hallo Welt";} // Other syntax for: function a() {...}
var b = 42;
```

creates a JavaScript scope containing two objects: *a* and *b.*

To make the declared functions and other values (the scope) available in the user editor, they are transported from the server to the browser. For this purpose, the M/TEXT server serializes this scope into a string containing a JavaScript function*"fillContext()*" in the source code:

```
function fillContext(context) {
  context.a = function () {return "Hallo Welt"};
  context.b = 42;
}
```

This function source code is sent as a string to the TONIC user editor. The browser's JavaScript engine executes the function to restore the scope for the client side execution context.

This technique restricts the possible objects in global scopes, only execution results that can be serialized this way can be transported. So please limit yourself to declaring functions and constants in global scripts.

**Closures** cannot be mapped - and thus cannot be used in global data model scripts. The closure function **y()** included in the following example cannot be used in global data model scripts.

**Fail.datamodel.js**

```
var x = function () {return "ok";}
var y = function() {
  var closureVar = "I am going to get lost";
  return function() {return closureVar;}
}(); // IIFE by usage of () - the function is already executed here
```

The function call on the M/TEXT server would result in a JavaScript function *fillContext()*, which cannot correctly map the Closure function *y()*:

```
function fillContext(context) {
  context.x = function () {return "ok"};
  context.y = function() {return closureVar;} // closureVar cannot be represented
}
```

<a id="section_zlq_nrt_ypb"></a>

### Configuration for loading JavaScript libraries (tonic-script.conf.xml)

By calling the **load** function, M/TEXT TONIC enables the use of external JavaScript libraries in global data model and part scripts. See also [Globally available objects and functions](#section_f52_2xd_jvb).

**Example.**

```
load('Projekt\\Script.js', true);
```

Depending on the JavaScript engine in which the global script is executed (Rhino on the server or JavaScript engine of the browser on the client), it may be necessary to suppress loading of libraries.

An example of this is the library **env.r**hino. *env.rhino* is used to enable the use of JavaScript libraries that are actually intended for use in a browser environment, but parts of which can also be used without a browser environment. *env.rhino* simulates an interface environment for this purpose, as it is found during script execution in a browser. If env.rhino is loaded in a global data model or part script via *load()*, this loading must only occur when the script is executed in the non-browser based JavaScript engine Rhino in the M/TEXT server. On the other hand, when the script is executed in the M/TEXT TONIC user editor in the browser's JavaScript engine, the loading must be suppressed.

In contrast, there may also be application scenarios where JavaScript libraries should be automatically loaded into the M/TEXT TONIC user interface in the browser without being explicitly loaded using the load() function in the script.

The central configuration file **\\\\Configuration\\tonic-script.conf.xml** can be used to influence the loading of JavaScript libraries. It can be used to define whether a library should be suppressed (**ignore**) or added (**inject**) during script execution in the M/TEXT TONIC user editor in the browser.

**Example.**

Example of a file **\\Configuration\\tonic-script.conf.xml**:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ScriptConf xmlns="urn:kwsoft:mtext:tonic:script-conf">
  <Script name="\\jsLib\env.rhino.1.2.js" inBrowser="ignore"/>
  <Script name="\\jsLib\Snap.svg-0.1.0/dist/snap.svg.js" inBrowser="inject"/>
</ScriptConf>
```

**Note.**

The library names in tonic-script.conf.xml must be fully qualified, absolute resource names.

This file can be created via a wizard in M/Workbench and resides in the *Configuration* project.

The file is taken into account when a JavaScript *\*.datamodel.js* file calls the *load()* function with one of the specified scripts.

If JavaScript files are used in calculated data model nodes, which in turn call Java, these scripts will work with the JavaScript engine (Rhino) integrated in the M/TEXT Server during script execution. Calling Java from JavaScript will not work if the scripts are executed in the TONIC Editor in the browser using the browser's Javscript engine. The *Script execution requires JVM (value is not updated in the browser)* option, which can be specified when defining it in the data model, prevents the JavaScript code from being executed in the browser.

**Please note.**

Very short function names (≦ 3 letters) in scripts to be injected in the browser are dangerous and should be avoided. The characteristic of the scripts configured for insertion in the browser is that they are located in the global JavaScript area of the editor window, just as if they were referenced from the editor page via an HTML tag &lt;script&gt;. This can lead to name conflicts with the JavaScript APIs of the browser or with the editor itself.

<a id="section_anb_vmz_hvb"></a>

### Tips when using JavaScript with M/TEXT TONIC

**Tip.**

- You can set the display of line numbers for the *Calculated value* input field and other text editors in the user preferences via *Window - User preferences - General - Editors - Text editors*. Check the Display *line numbers* checkbox there.
- To find possible errors in JavaScript expressions, you can debug the expression. For more information, see [Testing scripts in M/TEXT TONIC](15-testing-templates-and-other-resources.md#section_phg_4lz_1r).
- To print *()* output in the console, M/Workbench must be called with the **-consoleLog** parameter. This allows you to track output in the console instead of in the log file.
- To detect possible errors in your JavaScript code, such as invisible characters, the tool `https://jshint.com/` is a good help for analysis. You just copy your code in and get helpful feedback.

[Text Administration chapter index](README.md)
