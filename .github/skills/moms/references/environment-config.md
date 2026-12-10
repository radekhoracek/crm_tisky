# Environment Configuration

Environment-specific M/OMS values are usually stored in `*-moms.conf.properties` files. `moms.conf.xml` can reference them with:

```text
config-param:KEY_NAME
```

Typical keys:

- collect root folders.
- archive, central print, local print, PDF/VT, and transfer paths.
- printer queue names.
- mail server/user settings.
- API base URLs, token URLs, and client identifiers.
- DMS/archive system host, port, system, user, and password keys.

Safety rules:

- Never print property values that might be secret. Report only key names and whether they are present.
- Verify each `config-param:*` key exists in every intended environment file.
- Keep key names stable across DEV/TEST/QS/PROD profiles unless the deployment process intentionally maps them differently.
- After property changes, revalidate the M/OMS configuration before activation.
- The server resolves the property file by its OMS environment name: environment `<env>` reads `<env>-moms.conf.properties`. A file named after the workspace or a generic profile is silently ignored.
- Path values must be valid and writable on the server host. Do not put local Windows paths into properties used by a Linux server.
