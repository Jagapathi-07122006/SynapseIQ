import argparse, json
from pathlib import Path
from .core import extract_concepts, connect_evidence, validate_insight_map

def main():
    parser = argparse.ArgumentParser(description="Create a traceable concept and evidence map.")
    parser.add_argument("--input", required=True, help="JSON list of {id,title,text} source records")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output")
    parser.add_argument("--min-shared-sources", type=int, default=2)
    args = parser.parse_args()
    sources = json.loads(Path(args.input).read_text(encoding="utf-8"))
    concepts = extract_concepts(sources)
    connections = connect_evidence(concepts, args.min_shared_sources)
    result = {"concepts": concepts, "connections": connections,
              "validation": validate_insight_map(sources, concepts, connections)}
    if args.format == "json":
        output = json.dumps(result, indent=2)
    else:
        lines = ["# SynapseIQ Insight Map", "", "## Candidate concepts"]
        for item in concepts:
            lines.append(f"- **{item['concept']}** — sources: {', '.join(item['source_ids'])}")
        lines += ["", "## Candidate co-occurrence links"]
        if connections["candidate_links"]:
            for link in connections["candidate_links"]:
                lines.append(f"- {link['from']} ↔ {link['to']} — shared sources: {', '.join(link['shared_source_ids'])}")
        else:
            lines.append("No links met the configured shared-source threshold.")
        lines += ["", "## Interpretation", connections["interpretation"], "",
                  "## Validation", f"- Valid: {result['validation']['valid']}",
                  f"- Sources: {result['validation']['source_count']}",
                  f"- Concepts: {result['validation']['concept_count']}", ""]
        output = "\n".join(lines)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Insight map written to {args.output}")
    else:
        print(output)

if __name__ == "__main__":
    main()
