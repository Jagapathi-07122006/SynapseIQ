# SynapseIQ — Implementation Explainability

## Decision and Reasoning
The implementation in `src/synapseiq/core.py` uses deterministic text processing. `extract_concepts()` tokenizes each note into lowercase terms, removes a small fixed set of common stop words, and records the source ID for each remaining term. `connect_evidence()` groups concepts that appear in more than one source and emits candidate co-occurrence relationships. These relationships indicate shared vocabulary across notes; they do not establish semantic equivalence, causation, or factual agreement. `validate_insight_map()` checks identifiers and verifies that referenced source IDs exist in the supplied input.

## Inputs and Data Sources
The CLI in `src/synapseiq/cli.py` reads a JSON file containing source records. Each record requires a unique `id`, a `title`, and `text`. The input records are supplied by the user. SynapseIQ does not fetch websites, query external databases, use hidden datasets, or call an external language model.

## Implementation and Outputs
`extract_concepts()` returns normalized candidate terms with the source IDs and titles in which they occur. `connect_evidence()` returns concept groups and candidate links based on shared source occurrence. `validate_insight_map()` returns a validity flag and any unknown source references or malformed records. The CLI combines these results into a JSON or Markdown insight map. Tool interfaces are described in `tools/`, and the traceable workflow is documented in `skills/traceable-knowledge-synthesis/SKILL.md`.

## Limits and Known Issues
The approach is based on token overlap and can miss synonyms, multi-word concepts, context, negation, and relationships expressed through paraphrases. Common-word filtering is intentionally small and may leave irrelevant terms. Co-occurrence is not proof of a meaningful relationship. Human review is required before treating candidate connections as conclusions. No external search, semantic model, causal analysis, or independent fact-checking is implemented.
