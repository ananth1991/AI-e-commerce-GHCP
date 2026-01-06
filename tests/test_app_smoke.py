import importlib


def test_app_has_agent():
    app = importlib.import_module('ecommerce_agent_project.app')
    assert hasattr(app, 'agent')
    from ecommerce_agent_project.agent import ReActAgent

    assert isinstance(app.agent, ReActAgent)
    # ensure agent responds to a quick message
    res = app.agent.handle_message('U-1', "Where is my order O-1001?")
    assert 'reply' in res
