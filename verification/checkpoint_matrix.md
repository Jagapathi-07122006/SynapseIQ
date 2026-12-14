# Checkpoint Matrix

| Area | Evidence | Check |
|---|---|---|
| Manifest | `agent.yaml` | OpenGAP validation |
| Explainability | `EXPLAINABILITY.md` | Implementation review |
| Tools and skill | YAML manifests and SKILL.md | OpenGAP validation |
| Core behavior | Concept extraction, co-occurrence links, traceability validation | `PYTHONPATH=src pytest -q` |
| Security | Sensitive-file and token-marker audit | `python verification/security_audit.py` |

External framework exports and visas are not implemented or claimed.
