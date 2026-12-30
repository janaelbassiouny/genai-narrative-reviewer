
from analyzer import analyze
from validator import validate_results


def normalize(text):
    return " ".join(text.lower().split())


def merge_results(narrative, ai_result):

    # Run the independent rule-based analysis.
    rule_result = analyze(narrative)

    # Validate the AI-generated findings.
    ai_result = validate_results(narrative, ai_result)

    result = {
        "mode": "hybrid",
        "missing": [],
        "contradictions": [],
        "ambiguities": [],
        "notes": []
    }

    # 1. Merge missing-information findings.
    seen_missing = set()

    for source in (ai_result, rule_result):
        for finding in source.get("missing", []):

            key = normalize(finding)

            if key not in seen_missing:
                result["missing"].append(finding)
                seen_missing.add(key)

    # 2. Merge possible contradictions.
    seen_contradictions = set()

    for source in (ai_result, rule_result):
        for finding in source.get("contradictions", []):

            evidence = finding.get("evidence", [])

            key = tuple(sorted(
                normalize(q) for q in evidence
            ))

            if key not in seen_contradictions:
                result["contradictions"].append(finding)
                seen_contradictions.add(key)

    # 3. Merge ambiguous wording.
    for source in (ai_result, rule_result):
        for finding in source.get("ambiguities", []):

            phrase = normalize(finding.get("phrase", ""))
            excerpt = normalize(finding.get("excerpt", ""))

            if not phrase:
                continue

            duplicate = False

            for existing in result["ambiguities"]:

                existing_phrase = normalize(
                    existing.get("phrase", "")
                )

                existing_excerpt = normalize(
                    existing.get("excerpt", "")
                )

                if (
                    phrase in existing_phrase
                    or existing_phrase in phrase
                ) and (
                    excerpt in existing_excerpt
                    or existing_excerpt in excerpt
                ):
                    duplicate = True
                    break

            if not duplicate:
                result["ambiguities"].append(finding)

    # 4. Add limitations.
    result["notes"] = [
        "Hybrid analysis combines local GenAI "
        "with deterministic rule-based screening.",

        "Findings require human verification.",

        "Narrative screening does not establish "
        "factual accuracy or legal sufficiency."
    ]

    # 5. Validate the combined findings.
    result = validate_results(narrative, result)

    return result
