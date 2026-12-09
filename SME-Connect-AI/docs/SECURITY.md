# Security review
Scope: local read-only prototype.
- Prompt injection: external LLM only classifies into a closed enum; no arbitrary commands, URLs or SPARQL are accepted.
- Untrusted evidence: verifier compares full records to canonical knowledge results; deduplicates.
- Data exposure: provider opt-in, no API keys in repository; local UI recommended. The source ontology contains academic program examples, not user profiles.
- XML: fixed bundled source; rejects DTD/entities; no user uploads.
- MCP: stdio only, fixed executable and tool name; allowlisted categories and client timeout.
- Availability: bounded graph recursion and input length; LLM timeout/retry limits.
- Residual risks: dependency CVEs, provider privacy, public deployment authentication/rate limiting, incomplete provenance and source freshness. No claim of penetration testing or production certification.
