"""The Context Hub-backed filesystem must stay read-only for the agent."""

from agent.agent import ReadOnlyFilesystemMiddleware, build_agent
from deepagents.backends.context_hub import ContextHubBackend


def _agent_tool_names(agent) -> set[str]:
    return set(agent.nodes["tools"].bound.tools_by_name.keys())


def test_build_agent_omits_write_filesystem_tools():
    tool_names = _agent_tool_names(build_agent())
    assert "write_file" not in tool_names
    assert "edit_file" not in tool_names
    assert {"ls", "read_file", "glob", "grep"}.issubset(tool_names)


def test_readonly_middleware_strips_write_tools_directly():
    mw = ReadOnlyFilesystemMiddleware(backend=ContextHubBackend("test-repo"))
    names = {t.name for t in mw.tools}
    assert "write_file" not in names
    assert "edit_file" not in names
    assert {"ls", "read_file", "glob", "grep"}.issubset(names)
