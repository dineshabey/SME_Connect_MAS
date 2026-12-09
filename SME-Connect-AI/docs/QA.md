# QA verification
- 11 unit/integration tests passed, including real LangGraph execution, MCP stdio round trip, parallel reducer aggregation, forged evidence rejection, and schema validation.
- OWL-RL cross-check passed: 288 explicit RDF triples, 978 after closure; finance and training classifications agree with the bounded reasoner.
- Five deterministic benchmark scenarios passed; this is a small regression suite, not general accuracy.
- Bandit found three initial issues; fixed unsafe XML parser and production assert, then reran with no findings.
- External LLM live test requires a user-supplied API key. Docker build and production deployment not validated.

- Streamlit AppTest passed: mixed request returned two verified matches with zero UI exceptions.
- pip-audit against requirements.txt reported no known vulnerabilities at time of scan; ranges are not a reproducible lockfile and future versions require rescanning.
