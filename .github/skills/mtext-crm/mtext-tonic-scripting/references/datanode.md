# DataNode Safety

Tonic data variables are usually `DataNode` objects, not primitive strings or numbers.

## Access Rules

- `$Name` accesses a parameter or data node.
- `$Name.Child` navigates a data tree.
- `$current` is a mutable node in computed-node contexts.
- `$root` is the current data model root.
- Use `.valueOf()` when comparing or combining primitive values.

## Comparisons

Use value comparison for computed arithmetic and careful equality:

    $A.valueOf() == $B.valueOf()

Use identity comparison only when you mean object identity:

    $A === $B

`VisibleIf` / Part condition idioms (presence helpers, literal `==` / `!=`) live in `part-scripts.md`.

## Undefined Published Data

Published data may be undefined. Guard before `.valueOf()`:

    ($publishedData.X !== undefined ? $publishedData.X.valueOf() : "")

## Defaults

Declared but unfilled data nodes can normally be `.valueOf()`-ed and return type defaults. The exception is undefined external/published paths.
