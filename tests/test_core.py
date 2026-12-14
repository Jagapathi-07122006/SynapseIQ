import pytest
from synapseiq.core import extract_concepts, connect_evidence, validate_insight_map

def sample():
    return [
        {"id":"s1","title":"AI notes","text":"Neural networks learn patterns from training data."},
        {"id":"s2","title":"ML notes","text":"Training data helps evaluate neural network patterns."},
        {"id":"s3","title":"Other notes","text":"Database indexing improves query performance."},
    ]

def test_extracts_terms_with_source_ids():
    concepts = extract_concepts(sample())
    item = next(x for x in concepts if x["concept"] == "training")
    assert item["source_ids"] == ["s1", "s2"]

def test_connects_shared_concepts():
    concepts = extract_concepts(sample())
    result = connect_evidence(concepts)
    assert any(x["concept"] == "training" for x in result["shared_concepts"])
    assert result["interpretation"].startswith("Co-occurrence")

def test_validates_source_references():
    sources = sample()
    concepts = extract_concepts(sources)
    links = connect_evidence(concepts)
    assert validate_insight_map(sources, concepts, links)["valid"]

def test_rejects_duplicate_source_ids():
    sources = sample()
    sources.append(dict(sources[0]))
    with pytest.raises(ValueError, match="Duplicate"):
        extract_concepts(sources)

def test_invalid_threshold_rejected():
    with pytest.raises(ValueError):
        connect_evidence([], 0)

def test_unknown_reference_detected():
    result = validate_insight_map([], [{"concept":"x","source_ids":["missing"]}], {"candidate_links":[]})
    assert not result["valid"]
