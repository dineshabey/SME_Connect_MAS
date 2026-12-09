# SME Connect AI
Ontology-driven neuro-symbolic SME advisory portfolio prototype. The supplied OWL/XML is preserved; this application is separate from the earlier supplier simulation. All entries are academic examples, not verified current financial advice.

## Run locally (Python 3.12)
    python -m venv .venv
    # Activate your virtual environment
    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    python ontology_audit.py
    python mcp_client.py
    streamlit run app.py --server.address 127.0.0.1

Default offline intent routing needs no credentials. To use neural classification set OPENAI_API_KEY and OPENAI_MODEL in your environment and explicitly enable the external LLM checkbox. User text is then sent to the configured model provider. Do not submit sensitive data. Output is typed and only routes to three allowed specialists; recommendations are produced from symbolic evidence, not free-form model claims.

## Architecture
User -> intent/planner -> parallel finance/training/market specialists -> evidence verification -> report.
LangGraph state reducers aggregate evidence and trace. A separate bounded Python harness executes the same components sequentially for comparison. MCP stdio exposes a read-only typed lookup and a client smoke test. The bounded OWL/XML reasoner covers named class assertions, named subclass links, inverse properties, and the supplied existential intersection classifications; it is not a general OWL reasoner. The independent OWL-RL/SPARQL audit checks the finance and training inferences. No external availability or eligibility is inferred from missing data.

## Limitations
Prototype, not production or a full autonomous research agent. No authenticated multi-user hosting, durable checkpoints, external live data, or full search optimization. LLM mode needs a real provider acceptance test; offline mode is a deterministic baseline, not neural AI. The MCP adapter is independently runnable and optionally selectable as the graph transport. No loan application or transaction is performed.

## Interview notes
Explain typed states, parallel reducers, deductive inference, inverse relationship, evidence validation, and the difference between open-world unknown and false. Demonstrate an unsupported request (market) and a mixed finance/training request. Review every implementation and practise independently; AI was used to assist development.
