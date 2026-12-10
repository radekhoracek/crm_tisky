# User Editor Testing

Use for behavior that requires the live TONIC user editor.

## Use When Testing

- Action links.
- Form.io dialogs.
- Permissions and modification rights.
- Model insertion/search tree behavior.
- User roles and mailbox/workflow behavior.
- In-place editing and editor-only navigation.

## Workflow

1. Ensure the template opens cleanly in Workbench.
2. Use the active testcase as the data basis.
3. Open the template in the TONIC user editor through the Workbench bridge or configured server.
4. Exercise the user-visible behavior.
5. Record errors, missing resources, role problems, or script failures.

## Boundary

Use `mtext-tonic-interactivity` for interaction design and `mtext-tonic-scripting` for action script fixes.
