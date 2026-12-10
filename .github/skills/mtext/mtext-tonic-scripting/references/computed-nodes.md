# Computed Nodes

Use computed data model nodes when JavaScript must produce data.

## Scalar Computed Nodes

The last executed expression becomes the node value:

    $Amount.valueOf() * 1.19

Use this for derived text, numbers, dates, and booleans.

## Structured Computed Nodes

Structured or repeatable nodes mutate `$current` using mutable node APIs. The computed subtree is rebuilt by the script; do not mix mapped child data with computed child data in the same subtree unless the product behavior is explicitly known.

## Authoring Rules

- Keep scripts expression-oriented and ES5-compatible.
- Use `.valueOf()` for primitive comparisons and arithmetic.
- Put reusable helpers in the correct owning script resource only when needed.
- Review with the data skill for node placement and with this skill for JavaScript safety.

## Parent From A Leaf Field

When related fields live on sibling instances and the parent handle is not bound in the current computed-node scope, anchor on any non-absent leaf, then walk up:

    var leaf = /* first non-absent sibling leaf */;
    var parent = leaf.parent ? leaf.parent() : null;

Try several leaf names; first non-absent wins. Pass that parent into shared helpers. Do not assume a parent node is already bound in every computed-node scope.
