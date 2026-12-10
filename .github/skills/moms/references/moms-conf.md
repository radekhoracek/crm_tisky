# `moms.conf.xml`

`Configuration/moms.conf.xml` is the central M/OMS configuration file. It is XML with the default namespace:

```xml
<Configuration xmlns="http://www.kwsoft.de/moms/conf">
```

Common top-level areas:

- `Stacks`: processing stacks and their extensions.
- `Parameters`: M/OMS parameters, including indexed parameters used for selection, sorting, grouping, filtering, and API visibility.
- `PrintingParameters`: printer queues and print types.
- `StackGroupIDs`: reusable group IDs referenced by stacks.
- `MailServers` and `MailServerUsers`: mail transport configuration.
- Online eraser and status cleanup sections, depending on the product version.

Important operational rule: configuration activation validates `moms.conf.xml`. Changes to indexed M/OMS parameters, stackrun parameters, or collectfile parameters can require database schema updates. Do not activate or synchronize a new configuration unless the user explicitly asks for that operational step.

When editing:

- Preserve namespaces and existing extension namespace prefixes.
- Keep names stable unless the user is intentionally renaming a resource.
- Prefer adding a new stack or parameter near related existing entries.
- Search for every reference before deleting or renaming a stack, parameter, group, printer queue, print type, mail server, mail user, destination, or script resource.
