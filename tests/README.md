# Test Coverage Rationale — molecule-compliance

## Why This Plugin Has Limited Unit-Test Coverage

`molecule-compliance` is a **skill-only plugin** — it provides OWASP Top 10 for
Agentic Applications policy documentation via prose SKILL.md and a single
`known-issues.md`. The OWASP compliance implementation (`sanitize_input`,
`check_agency_limits`) lives in `builtin_tools/compliance.py` in molecule-core
and is tested there.

## What We Test (and Why)

| What | Why |
|------|-----|
| `plugin.yaml` schema | Verifies name, semver version, description, runtimes, skill registration |
| `owasp-agentic` SKILL.md | Frontmatter parses, coverage table present, trigger patterns, agency limits, anti-patterns, builtin_tools reference |
| `known-issues.md` | Active Issues + Reporting sections present |
| `README.md` | H1 heading, Install section, Configuration section |

## What We Cannot Unit-Test Here

- **SKILL.md prose content** — OWASP coverage table and policy prose quality are
  a documentation/compliance review concern.

- **Compliance primitives** — `sanitize_input` and `check_agency_limits` are
  tested in molecule-core's `builtin_tools/compliance.py` test suite.

## Integration Tests

If you want to test the full compliance pipeline end-to-end:
1. Install `molecule-compliance` on a test workspace
2. Inject a prompt-injection trigger into a user message
3. Verify the detection event appears in the audit log (requires `molecule-audit`)
4. Verify `max_tool_calls_per_task` causes graceful task termination
