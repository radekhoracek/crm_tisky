# Part Scripts

Use for scripts attached to Parts and mini-script sites inside document resources.

## Common Sites

- `VisibleIf`: controls whether a Part is produced or shown.
- `ForEach`: repeats a Part over a multiple data node.
- `Switch` and `Case`: select one branch by expression value.
- Part-level script resources: shared scope for child mini-scripts.

## VisibleIf Idioms

Presence and simple equality are valid and preferred when matching existing models:

    $MAIN.Foo.notEmpty()
    $MAIN.Foo.isEmpty()
    $MAIN.Kind == "summary"
    $MAIN.Status != "closed"

Use `.valueOf()` for computed arithmetic and careful equality (see `datanode.md`):

    $A.valueOf() == $B.valueOf()

Do not invent `.equals("...")` for VisibleIf.

## Authoring Rules

- Keep expressions short and side-effect free when used as conditions.
- Use Part nesting for multiple independent behaviors rather than making one script opaque.
- Use the owning document skill for XML placement.

## Review Checklist

- Does the expression see the variables it uses in the current Part scope?
- Does it handle empty or missing values intentionally?
- Is the script ES5-compatible?
- Does a VisibleIf use presence/`==` when matching workspace idiom, and `.valueOf()` only where arithmetic or careful equality needs it?
