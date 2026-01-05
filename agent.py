"""Agent skeleton for ReAct-style planning using LangChain/LangGraph.
This file contains minimal glue code and placeholders for the LLM integration.
"""
from typing import Dict, Any

# TODO: integrate LangGraph/LangChain agent node and LLM client

class ReActAgent:
    def __init__(self, llm_client=None):
        self.llm = llm_client

    def handle_message(self, user_id: str, message: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Simple handler that returns a placeholder response.
        Replace with full ReAct loop that emits Actions and consumes Observations.
        """
        # Pseudocode:
        # 1. build prompt with context
        # 2. call LLM -> Thought
        # 3. if Action -> call tool and get Observation
        # 4. repeat until Final Answer
        return {"reply": f"(stub) Received: {message}", "trace": []}


if __name__ == "__main__":
    # quick manual test
    agent = ReActAgent()
    print(agent.handle_message("U-1", "Where's my order O-1001?"))
