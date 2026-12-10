# AFP Renderer Keys

AFP key wiring crosses M/OMS and M/TEXT. Review both sides before changing names.

## M/OMS Side

Renderer stacks use `RendererExtension` with a `KeyConfiguration` inside `ExtensionConfiguration`.

Common groups:

- `JobKeyParametersForAllOutputs`: job-level keys added to every rendered output.
- `JobKeyParameters`: job-level keys for the current rendered output.
- `DocumentKeyParameters`: document-level keys; this is common for AFP metadata such as country or zip values.

Typical shape:

```xml
<StackExtension:KeyConfiguration>
 <StackExtension:DocumentKeyParameters>
  <StackExtension:KeyParameter
   parameter-name="RECIPIENT_COUNTRY_CODE"
   parameter-type="M/OMS-Parameter"
   key-name="LKZ" />
 </StackExtension:DocumentKeyParameters>
</StackExtension:KeyConfiguration>
```

Interpretation:

- `parameter-name` is the source M/OMS or runtime parameter.
- `parameter-type` tells where the source value is read from, for example `M/OMS-Parameter`.
- `key-name` is the renderer-facing name that M/TEXT can substitute as `${LKZ}` or expose through a `<key name="LKZ">` entry.

## M/TEXT Side

The renderer destination lives in `Configuration/mtext.conf.xml`, for example `destination name="OMS-AFP"` with `mime-type="application/X-kw-afp"`.

Common AFP metadata patterns:

- `renderer:metadata type="tle"` for tag logical elements.
- `renderer:metadata type="nop"` for NOP records, often with `encoding="cp500"`.
- `<keys><key name="...">...</key></keys>` to declare renderer keys and defaults.
- `<key-handler ...>` for custom `.KEY`/CSV side effects or customer-specific key processing.

In simple AFP wiring, M/OMS maps `RECIPIENT_COUNTRY_CODE -> LKZ` and `RECIPIENT_ZIP -> PLZ`; M/TEXT then uses `${LKZ}` and `${PLZ}` in `renderer:metadata type="tle" occurrence="document"`.

In advanced AFP wiring, the M/TEXT AFP destination may contain many `renderer:metadata type="nop"` records and a custom `key-handler`. Treat the field order, encoding, delimiter, and receiver contract as external interface details.

## Review Checklist

- The M/OMS renderer `destination` exists in `mtext.conf.xml`.
- Every `KeyParameter` has `parameter-name`, `parameter-type`, and `key-name`.
- M/OMS parameters used as key sources are declared under `Parameters` unless they are predefined `KW_*` or documented runtime-only values.
- For AFP destinations, every `key-name` is visible in the M/TEXT destination as a `<key name="...">`, a `${...}` substitution in metadata, or a documented `key-handler` contract.
- Do not rename keys casually. A key rename can break AFP metadata consumed by print, archive, transfer, or downstream OPS systems even if XML validation still passes.
- Distinguish generated print resources from keys. Stack scripts often read `STACK_PRN`, `STACK_GROUP_PRN`, or custom resource names after rendering; that is resource handling, not key mapping.

## Common Search Terms

Search for:

- `KeyConfiguration`
- `JobKeyParameters`
- `JobKeyParametersForAllOutputs`
- `DocumentKeyParameters`
- `KeyParameter`
- `application/X-kw-afp`
- `renderer:metadata`
- `type="tle"`
- `type="nop"`
- `<keys>`
- `<key-handler`
