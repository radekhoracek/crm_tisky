<a id="section_nwk_p3j_tkb"></a>

# Output control

This chapter describes M/OMS parameterization, renderer metadata and page binding.

<a id="section_mzq_y2m_zcb"></a>

## M/OMS parameterization

M/OMS output targets are assigned for sections. For each output target for which the section is relevant, an output target element (Target) is added to it in its output control area (OutputSettings). The output target defines the symbolic name of the output target (e.g. Print, Archive), specifies parameters such as copies and text substitutions, and assigns the output target parameters.

**Example.**

The following example shows an excerpt from a section that defines the output targets **Print** and **Archive** and assigns the output target-specific parameters.

```xml
<Section>
   <OutputSettings>
      <Target medium="Print">
         <Parameter name="VERSICHERUNGSNUMMER">
            <![CDATA[$Brief.Briefdaten.Versicherungsnummer]]>
         </Parameter>
         <Parameter name="PLZ">
            <![CDATA[$Brief.Adresse.Postleitzahl]]>
         </Parameter>
      </Target>
      <Target medium="Archiv">
         <Parameter name="VERSICHERUNGSNUMMER">
            <![CDATA[$Brief.Briefdaten.Versicherungsnummer]]>
         </Parameter>
         <Parameter name="VERSICHERUNGSART">
            <![CDATA[$Brief.Briefdaten.Versicherungsart]]>
         </Parameter>
      </Target>
   </OutputSettings>
   ...
</Section>
```

On the level of the document*(Document*) the definition of standard output targets*(OutputSettings*) is possible. All sections of the document are automatically assigned to these standard output targets with the parameter assignments defined in them. In addition to simplifying the definition, this also makes it possible to outsource sections without output target definition to models and use them in documents with different standard output targets. The definition of standard output targets is also possible on *DocumentParts* level. The defined standard output targets then apply to all sections bundled in them.

If output targets are defined both at higher level*(Document*, *DocumentPart*) and at section level, both definitions are combined for the section. If identical parameters are assigned, the assignments in the section take precedence. A combination also occurs when a section defines an output target that is not defined at a higher level. In this case, the section is assigned to the standard output targets and the output target explicitly defined in the section.

The output target definition can be made dynamic by assigning a visibility condition*(VisibleIf*) or a loop condition*(ForEach*).

One use case for using a visibility condition is to explicitly log off sections of standard output targets. This is done by "repeating" the definition of the standard output target in the section and assigning an unsatisfied visibility condition (VisibleIf=False) to the redefinition in the section.

**Example.**

In the following example, a template defines that all contained sections should be assigned to the output targets **Print** and **Archive.** The template uses a general model that contributes a section containing the terms and conditions. The terms and conditions are to be taken into account for all output targets of the template used, but are explicitly not to be archived. The terms and conditions section in the model therefore explicitly logs off from the **archive** output target as a precaution.

**Template.template**

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
   ...
   <Document>
      <OutputSettings>
         <Target medium="Print">
            <Parameter name="VERSICHERUNGSNUMMER">
               <![CDATA[$Brief.Briefdaten.Versicherungsnummer]]>
            </Parameter>
            <Parameter name="PLZ">
               <![CDATA[$Brief.Adresse.Postleitzahl]]>
            </Parameter>
         </Target>
         <Target medium="Archiv">
            <Parameter name="VERSICHERUNGSNUMMER">
               <![CDATA[$Brief.Briefdaten.Versicherungsnummer]]>
            </Parameter>
            <Parameter name="VERSICHERUNGSART">
               <![CDATA[$Brief.Briefdaten.Versicherungsart]]>
            </Parameter>
         </Target>
      </OutputSettings>

      ...
      <Section>
         ...
      </Section>
      ...
      <DocumentPartRef uri="\\tonic\AGB.model"/>
   </Document>
</RootPart>
```

**AGB.model**

```xml
<DocumentPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <Section>
      <OutputSettings>
         <Target medium="Archiv">
            <VisibleIf><![CDATA[false]]></VisibleIf>
         </Target>
      </OutputSettings>
      ...
   </Section>
</DocumentPart>
```

The assignment of a loop condition to an output target is necessary if a section with identical content but with different parameter assignment is to be assigned to an output target multiple times.

**Example.**

An example of this is an identical policy to different contractors:

```xml
<Section>
   <OutputSettings>
      <Target medium="Print">
         <ForEach><![CDATA[$Vertrag.Partner]]></ForEach>
         <Parameter name="EMPFÄNGER_NAME">$Partner.Nachname</Parameter>
         <Parameter name="EMPFÄNGER_PLZ">$Partner.Postleitzahl</Parameter>
      </Target>
   </OutputSettings>
   ...
</Section>
```

<a id="section_ogd_wt5_blb"></a>

## Renderer Metadata

The output data streams generated by Serie M/ are often continued processing by downstream systems. Often this continued processing requires that certain data of the contained documents must be additionally included in the output data streams as metadata. Depending on the output format (AFP, PCL, PDF, ...), different metadata constructs are available for this purpose. Examples are TLE records in AFP data streams or XMP metadata in PDF documents.

The Serie M/ renderers support the configuration of rules which can be used to transform appropriately designated data of the processing documents into output format-specific metadata elements.

**Cross reference.**

Detailed information on renderer configuration can be found in the section "Defining Renderers" in the manual 'MWorkbench' (MWorkbench_En.pdf).

In M/TEXT TONIC, renderer metadata is defined either at the template level or at the page layout level.

- In the template, the renderer metadata (**RendererMetadata**) is defined as key/value pairs**(Key**) in the output control area (**OutputSettings**). Each metadata has a freely definable name**(name**), a**scope (scope**) and a value that is assigned via a JavaScript expression. Metadata with scope **document** applies to the whole document, metadata with scope **page** applies only to the pages of the section in whose output control scope it was defined.
- Renderer metadata can be defined in page layouts to restrict their scope only to certain page types (first pages, front pages, ...).

**Note.**

Renderer metadata defined in M/TEXT TONIC is passed as ".KEY statements" to the renderers or to M/OMS where it can be continued processing equivalent to .KEY statements from M/TEXT Classic.

**Example.**

The following example shows a section of a template in which the renderer metadata CONTRACT NUMBER and PAGE NUMBER are defined in the output control areas of the two sections contained. The CONTRACT NUMBER metadata is defined in the first section, but applies to all pages in the document and is assigned values from data models. The PAGE NUMBER metadatum is valid only for the pages of the given section.

```xml
<Document>
  <Section>
    <OutputSettings>
      <RendererMetadata>
        <Key name="VERTRAGSNUMMER" scope="document">
          <![CDATA[$Vertrag.ID]]>
        </Key>
        <Key name="SEITENNUMMER" scope="page">
          <![CDATA[$system.PageNumber]]>
        </Key>
      </RendererMetadata>
    </OutputSettings>
    ...
  </Section>
  <Section>
    <OutputSettings>
      <RendererMetadata>
        <Key name="SEITENNUMMER" scope="page">
          <![CDATA[$system.PageNumber]]>
        </Key>
      </RendererMetadata>
    </OutputSettings>
    ...
  </Section>
</Document>
```

<a id="section_vk5_5hn_fpb"></a>

## Page binding of the content

In connection with the support of non-page-based output formats in M/TEXT TONIC, the data structures that are passed to the rendering processes or to M/OMS have been significantly extended compared to M/TEXT Classic. When formatting a M/TEXT TONIC document, the formatter can provide not only the actual formatted document, but also the underlying document model (DOM, "frozen" to the state valid at formatting). Whether formatted document, frozen DOM or both are provided can be controlled in the output control (OutputSettings) per output target via the **OutputPaging**property:

- **paged**: only page-based output formats (e.g. AFP, PCL, PDF) are generated for the output target. Only the **formatted** document is provided in the transfer data structures.
- **pageless**: Only non-page-based output formats are generated for the output target (e.g. HTML). Only the **frozen DOM** is provided in the commit data structures.
- **unknown**: Both page-based and non-page-based output formats can be generated for the output target. In the commit data structures, the **formatted document and the frozen DOM**are provided.

The availability of the frozen DOM significantly extends the processing capabilities in rendering processes. For example, renderers now have access to style definitions and the underlying document's data models even when processing in M/OMS. However, for performance considerations, it is recommended to specifically configure the page binding of the content. If the output format type (page-based/non-page-based) for an output target is known and restricted to it, the page binding should also be configured accordingly.

If the **OutputPaging** property is not assigned for an output target, the value **unknown** is used by default. It should be noted here that the generation of the frozen DOM during the transfer to M/OMS generally only takes place if the *Include TONIC* DOM (include-tonic-dom) option is enabled in the central **M/TEXT** configuration file *\\Configuration\\mtext.conf.xml* for the **M/TEXT Intermediate Format** Renderer (MFD) of the destination **OMS**.

[Text Administration chapter index](README.md)
