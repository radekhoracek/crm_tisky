# Rhino And ES5

Tonic JavaScript runs in an ECMAScript 5 style environment with Rhino on the server side and browser execution for editor-side behavior.

## Rules

- Avoid modern JavaScript syntax unless workspace evidence proves support.
- Avoid closures in global scripts; scope serialization can break them.
- Treat server-only Java or filesystem access as non-portable to browser/editor contexts.
- Keep scripts deterministic for regression testing.
- `load()` belongs in the main script flow, not inside Promise callbacks.

## Review Checklist

- No `let`, `const`, arrow functions, classes, modules, or optional chaining.
- No hidden dependency on browser-only APIs in server formatting scripts.
- No hidden dependency on server-only Java APIs in browser/editor scripts.
