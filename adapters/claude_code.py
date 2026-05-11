"""Claude Code adaptor — uses the generic rule+skill+hooks installer.

The owasp-agentic skill is a policy/documentation layer. builtin_tools.compliance
does not expose @tool-decorated functions — it runs as a pre-call hook inside
the skill loader that detects prompt-injection patterns and enforces excessive-
agency limits (max tool calls, max task duration). The AgentskillsAdaptor installs
the SKILL.md onto the Claude Code harness so the agent knows the compliance gates.
"""
from plugins_registry.builtins import AgentskillsAdaptor as Adaptor  # noqa: F401
