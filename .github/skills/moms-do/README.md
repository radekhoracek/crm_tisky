# M/OMS DO Administration Skill

Agent skill for configuring, reviewing, and troubleshooting **M/OMS Dispatch Optimizer (M/OMS DO) 6.16** resources and workflows in Serie M/ workspaces.

Complements the general `moms` skill without duplicating core M/OMS stack, marking, or archiving operations.

## Capabilities

- Configuration of `moms.mdo.conf.xml` and provider/price-list assignments
- Call-Extension operation across `default`, `weightcalc`, and `full` modes
- Input/output parameter mapping in `MOMS_SPLIT_DOC`
- Master data: partners, jobs, applications, and document types
- Cockpit monitoring, job statuses, and result resource evaluation
- B2B order management with Deutsche Post AG (DPAG)
- Enclosure handling, WeightCalc envelope splitting, and address-sheet control
- CustomView adjustments and DPAG acceptance run preparation

## Repository Structure

```text
moms-do-administration/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
└── references/
    ├── cockpit-and-operations.md
    ├── configuration.md
    ├── dpag-and-customview.md
    ├── enclosures-and-weightcalc.md
    └── stack-and-data-flow.md
```

- `SKILL.md`: Main entry point, workflow phases, progressive disclosure router, positive safety guardrails, and review verification gates.
- `references/`: Detailed domain references loaded on demand.

## Usage

Codex and Cursor agents invoke this skill automatically when resolving M/OMS DO tasks. It can also be invoked explicitly:

```text
Use $moms-do-administration to review the M/OMS DO configuration in this workspace for missing references and invalid parameters.
```
