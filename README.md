# SynapseIQ

SynapseIQ is a deterministic knowledge-synthesis prototype. It extracts candidate concepts from user-provided notes and maps where terms co-occur across sources.

## Features
- Accepts source records in JSON.
- Extracts normalized candidate concepts.
- Connects concepts that appear across multiple sources.
- Preserves source IDs for traceability.
- Validates source references.
- Exports JSON or Markdown insight maps.

## Limits
Keyword co-occurrence is a heuristic, not semantic understanding or proof of a relationship. This version does not browse the web, call an LLM, or independently verify facts.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
PYTHONPATH=src python -m synapseiq.cli --input examples/notes.json --format markdown --output insight_map.md
```

## Test and validate
```bash
PYTHONPATH=src pytest -q
python verification/readiness_audit.py
python verification/security_audit.py
opengap validate -d .
```
