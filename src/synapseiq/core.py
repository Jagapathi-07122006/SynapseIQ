"""Deterministic concept extraction and traceable evidence mapping."""
from __future__ import annotations
import re
from collections import defaultdict
from typing import Any

STOP_WORDS = {"the", "and", "for", "with", "from", "that", "this", "are", "was", "were", "has", "have", "had", "into", "onto", "their", "there", "then", "than", "but", "not", "you", "your"}

def extract_concepts(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not isinstance(sources, list):
        raise ValueError("sources must be a list")
    seen = set()
    concept_sources = defaultdict(dict)
    for index, source in enumerate(sources):
        if not isinstance(source, dict):
            raise ValueError(f"Source at index {index} must be an object")
        for key in ("id", "title", "text"):
            if not isinstance(source.get(key), str) or not source[key].strip():
                raise ValueError(f"Source at index {index} requires non-empty '{key}'")
        if source["id"] in seen:
            raise ValueError(f"Duplicate source id: {source['id']}")
        seen.add(source["id"])
        for term in set(re.findall(r"[a-zA-Z][a-zA-Z0-9_-]{2,}", source["text"].lower())) - STOP_WORDS:
            concept_sources[term][source["id"]] = source["title"]
    return [{"concept": term, "source_ids": sorted(refs), "source_titles": [refs[x] for x in sorted(refs)]}
            for term, refs in sorted(concept_sources.items())]

def connect_evidence(concepts: list[dict[str, Any]], min_shared_sources: int = 2) -> dict[str, Any]:
    if not isinstance(min_shared_sources, int) or isinstance(min_shared_sources, bool) or min_shared_sources < 1:
        raise ValueError("min_shared_sources must be a positive integer")
    groups = [c for c in concepts if len(c.get("source_ids", [])) >= min_shared_sources]
    links = []
    for i, left in enumerate(groups):
        for right in groups[i + 1:]:
            shared = sorted(set(left["source_ids"]) & set(right["source_ids"]))
            if len(shared) >= min_shared_sources:
                links.append({"from": left["concept"], "to": right["concept"],
                              "shared_source_ids": shared,
                              "relationship_type": "candidate_co_occurrence"})
    return {"shared_concepts": groups, "candidate_links": links,
            "interpretation": "Co-occurrence is a candidate connection, not proof of semantic or causal relation."}

def validate_insight_map(sources: list[dict[str, Any]], concepts: list[dict[str, Any]], connections: dict[str, Any]) -> dict[str, Any]:
    known = {s.get("id") for s in sources if isinstance(s, dict)}
    errors = []
    for concept in concepts:
        if not isinstance(concept, dict) or not isinstance(concept.get("concept"), str):
            errors.append("Malformed concept record")
            continue
        unknown = set(concept.get("source_ids", [])) - known
        if unknown:
            errors.append(f"Unknown source references for {concept['concept']}: {sorted(unknown)}")
    for link in connections.get("candidate_links", []):
        if link.get("relationship_type") != "candidate_co_occurrence":
            errors.append("Unexpected relationship type")
        if not set(link.get("shared_source_ids", [])) <= known:
            errors.append("Candidate link references an unknown source")
    return {"valid": not errors, "errors": errors, "source_count": len(known),
            "concept_count": len(concepts), "link_count": len(connections.get("candidate_links", []))}
