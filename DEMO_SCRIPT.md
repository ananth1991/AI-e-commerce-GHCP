# Demo Script — E‑commerce Agent (Local)

1. Create and activate a virtual environment:
   - python -m venv venv
   - venv\Scripts\activate  (Windows)

2. Install dependencies:
   - pip install -r requirements.txt

3. Fill environment variables:
   - copy `.env.example` to `.env` and add your `OPENAI_API_KEY`

4. Run the Streamlit UI:
   - streamlit run app.py

5. Quick interactions:
   - Try: "Where is my order O-1001?"
   - Try: "Find me a blue t-shirt"

6. Next steps:
   - Implement LangGraph agent integration in `agent.py` and wire tools or MCP clients.
   - Scaffold MCP mocks and run integration tests.
