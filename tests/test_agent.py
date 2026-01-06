from ecommerce_agent_project.agent import ReActAgent


def test_agent_handle_message_stub():
    agent = ReActAgent()
    res = agent.handle_message("U-1", "Hello")
    assert "reply" in res
    # generic fallback should mention help or supported features
    assert "help" in res["reply"].lower() or "order" in res["reply"].lower()
