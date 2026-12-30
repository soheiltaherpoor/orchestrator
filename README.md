# Orchestrator

Coordinate specialist skills around shared deliverables, dependency ordering and evidence-based handoffs. English and Persian agent skill.

## Quick start

Place the repository in a directory named `orchestrator` under the skills directory supported by your agent. For a project using the `.agents/skills` layout, run from its root.

```sh
git clone https://github.com/soheiltaherpoor/orchestrator.git .agents/skills/orchestrator
```

Select the skill in your host or use its explicit invocation syntax.

```text
$orchestrator Coordinate product, architecture and testing work for the first slice of a case management tool.
```

Ask in English or Persian. For a Persian response with English deliverables, specify those choices in the request. Keep repository documentation in English. The skill works without a hosted service or other skills. Agent features and tool permissions depend on your host.

## Expected deliverables

| Step | Focus | Output |
| --- | --- | --- |
| 1 | Intake | Single scope record with deliverable IDs |
| 2 | Routing | Routing table identifying available, unavailable and fallback capabilities |
| 3 | Scheduling | Execution order with ownership and resource conflicts |
| 4 | Integration | Merged artifacts, decision ledger and open conflicts |
| 5 | Closure | Delivery report, verification gaps and next authorized action |

### Example decision

Product defines the case lifecycle. Architecture and test planning may proceed independently once the lifecycle is stable. One editor owns the shared contract.

**Acceptance check** — If the API and test plan disagree on closed versus resolved, resolve the terminology before marking the handoff complete.

A referenced specialist is not necessarily installed. Never claim delegation without a real execution record.

## Offline utility

Build deterministic execution waves in input order. Defer conflicts on identical write keys. Declare read dependencies explicitly and normalize aliases before scheduling.

Run from this repository with Python 3.10 or newer. Only the standard library is required. The helper reads one local file and prints JSON. It never invokes an agent, deploys changes or sends data over the network.

```sh
python3 -I scripts/check.py --self-test
python3 -I scripts/check.py --example
python3 -I scripts/check.py --input /path/to/input.json
```

Sample input

```json
{
  "work": [
    {
      "id": "brief",
      "needs": [],
      "writes": [
        "scope"
      ]
    },
    {
      "id": "spec",
      "needs": [
        "brief"
      ],
      "writes": [
        "contract"
      ]
    },
    {
      "id": "review",
      "needs": [
        "brief"
      ],
      "writes": [
        "contract"
      ]
    }
  ]
}
```

Expected result

```json
{
  "waves": [
    [
      "brief"
    ],
    [
      "spec"
    ],
    [
      "review"
    ]
  ]
}
```

Use synthetic or redacted records. Keep input under 2 MB. Record collections support up to 2,000 entries. A successful exit means the utility computed a result. Inspect the result for gaps before making a decision.

## Verification and integration

1. Run the self-test and reproduce the example result.
2. Repeat the sample request in Persian. Check that the explanation follows the user's language, identifiers stay stable and unverified items are visible.
3. Remove a required evidence source. The agent should describe the limitation and continue independent work without inventing an outcome.

[Skill instructions](SKILL.md) · [Local utility](scripts/check.py)

Optional handoffs to [`$genesis`](https://github.com/soheiltaherpoor/genesis) · [`$projectmemory`](https://github.com/soheiltaherpoor/projectmemory) · [`$roadmapper`](https://github.com/soheiltaherpoor/roadmapper). Integrations depend on the capabilities available in your host.

## Changelog

**1.0.0** — Initial release with bilingual agent instructions, domain workflow, worked example and offline checks.
