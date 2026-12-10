# M/TEXT Output Settings to M/OMS

`*.outputSettings` / `*.outputsettings` files are the main M/TEXT-side bridge into M/OMS.

End-to-end flow:

1. M/TEXT code or UI action sets output mode to `OMS` and calls the `OMS` destination.
2. `Configuration/mtext.conf.xml` defines destination `OMS` with the M/OMS postprocessor (`de.kwsoft.moms.client.postprocessor.OmsPostProcessor`).
3. M/TEXT resources reference an output settings file with `OutputSettingsRef`.
4. The output settings file creates one or more `Target` entries. Each target has a `medium`, optional `VisibleIf`, optional `ForEach`, optional `instanceIdExpression`, replacements, and OMS parameters.
5. M/OMS receives the target medium and parameters. Stacks in `moms.conf.xml` then select, sort, group, render, send, print, archive, or update status based on those values.

Typical shape:

```xml
<OutputSettings xmlns="urn:kwsoft:mtext:tonic:dom" staple="false">
 <Parameters>...</Parameters>
 <DataDefinition>...</DataDefinition>
 <Target instanceIdExpression="$OutputSetting.InstanceID" medium="EMAIL">
  <VisibleIf><![CDATA[$OutputSetting.OutputChannel.valueOf() == 'EMAIL']]></VisibleIf>
  <ForEach alias="$OutputSetting"><![CDATA[$InstanceOutputSettings.OutputSettings.OutputSetting]]></ForEach>
  <Replacements>...</Replacements>
  <Parameter>
   <Name type="string"><![CDATA['MAIL_TO']]></Name>
   <Expression><![CDATA[$OutputSetting.EMAIL.Recipient]]></Expression>
  </Parameter>
 </Target>
</OutputSettings>
```

Review checklist:

- Root is `OutputSettings` in namespace `urn:kwsoft:mtext:tonic:dom`.
- `mtext.conf.xml` has destination `OMS` and an `OmsPostProcessor`.
- `OutputSettingsRef uri="..."` references resolve through the current project or inherited projects.
- Each `Target medium="..."` can be matched to the intended M/OMS stack selection. Many workspaces use `KW_MEDIUM`; others select through project-specific parameters, so inspect `Select`.
- `VisibleIf` conditions match business routing, for example archive flags, email attachment flags, PDF retrieval labels, or selected archive systems.
- `ForEach` points at the data collection that should create one M/OMS target per output instance/exemplar.
- `instanceIdExpression` is stable and unique enough for split/attachment cases.
- Parameters written by `Target/Parameter` are declared in `moms.conf.xml` when they are persistent M/OMS parameters, especially if stacks select, sort, or group by them.
- Parameters used by M/OMS stack `Select`, `SortParameters`, or grouping should be indexed where appropriate.
- `Replacements` for placeholders such as `%%%OMSKV%%%` and `%%%OMSID%%%` match the document models/layout components that emit those placeholders.
- Do not confuse destination `OMS` with renderer destinations such as `OMS-PDF`, `OMS-HTML`, `OMS-PCL`, `OMS-AFP`, `OMS-TIFF`, or `OMS-PDFVT`. Destination `OMS` hands documents to M/OMS; renderer destinations are used later inside M/OMS stacks.
- Renderer key values are not the same thing as output-setting parameters. `*.outputSettings` creates M/OMS target parameters; `RendererExtension/KeyConfiguration` later maps selected M/OMS/runtime parameters to M/TEXT renderer keys such as AFP TLE/NOP variables.
