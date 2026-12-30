
import re


def normalize(text):
    return " ".join(text.lower().split())


def validate_results(narrative, result):

    text = normalize(narrative)

    # Patterns indicating explicitly documented information.
    patterns = {

        "travel-document status": [
            r"did not possess (?:a )?valid passport",
            r"had no valid passport",
            r"had no valid travel documents",
            r"did not possess (?:a |any )?travel documents",
            r"did not possess valid travel documents",
            r"presented (?:a )?(?:valid )?passport",
            r"presented (?:a )?(?:valid )?visa",
            r"presented (?:valid )?travel documents",
            r"presented (?:a )?passport and"
        ],


        "disposition": [
            r"\btransferred\b(?:\s+\w+){0,5}\s+to\b",
            r"\breleased\b",
            r"\bdetained\b",
            r"\bremained in custody\b",
            r"\bremained in secondary inspection\b",
            r"\breturn arrangements pending\b",
            r"\btransported\b(?:\s+\w+){0,5}\s+to\b",
            r"\breferred\b(?:\s+\w+){0,5}\s+to\b",
            r"\bdisposition pending\b"
        ],


        "entry or arrival circumstances": [
            r"\bentered the united states\b",
            r"\barrived by commercial flight\b",
            r"\barrived by air\b",
            r"\barrived by flight\b",
            r"\barrived at\b"
        ],

        "entry circumstances": [
            r"\bentered the united states\b",
            r"\barrived by commercial flight\b",
            r"\barrived by air\b",
            r"\barrived by flight\b",
            r"\barrived at\b"
        ],


        "officer identity": [
            r"(?:agent|officer)\s+\w+\s+\w+"
        ],

        "badge id": [
            r"badge\s*(?:id|number)?\s*[:#-]?\s*[a-z]+-\d+"
        ],

        "purpose of travel": [
            r"purpose of travel was to",
            r"entered to seek employment"
        ],

        "nationality or citizenship": [
            r"(?:nationality|citizenship)\s+"
            r"(?:is|are|was|were)\s+\w+",
            r"(?:citizen|national)\s+of\s+\w+",
            r"\b(?:mexican|colombian|canadian|"
            r"guatemalan|honduran|salvadoran)\s+"
            r"(?:citizen|national)\b"
        ]
    }

    # 1. Verify missing-information findings.
    verified_missing = []

    for finding in result.get("missing", []):

        if not isinstance(finding, str):
            continue

        finding_text = normalize(finding)
        documented = False

        for field, field_patterns in patterns.items():

            if field in finding_text:

                if any(re.search(p, text)
                       for p in field_patterns):
                    documented = True
                    break

        if not documented:
            verified_missing.append(finding)

    # 2. Verify contradiction evidence.
    verified_contradictions = []

    for finding in result.get("contradictions", []):

        if not isinstance(finding, dict):
            continue

        evidence = finding.get("evidence", [])

        if not isinstance(evidence, list):
            continue

        if len(evidence) < 2:
            continue

        if not all(isinstance(q, str) and q.strip()
                   for q in evidence):
            continue

        quotes = [normalize(q) for q in evidence]

        if len(set(quotes)) < 2:
            continue

        if all(q in text for q in quotes):
            verified_contradictions.append(finding)

    # 3. Verify ambiguity evidence.
    verified_ambiguities = []
    seen = set()

    for finding in result.get("ambiguities", []):

        if not isinstance(finding, dict):
            continue

        phrase = finding.get("phrase", "")
        excerpt = finding.get("excerpt", "")

        if not isinstance(phrase, str):
            continue

        if not isinstance(excerpt, str):
            continue

        phrase = normalize(phrase)
        excerpt = normalize(excerpt)

        if not phrase or not excerpt:
            continue

        if excerpt not in text or phrase not in excerpt:
            continue

        if phrase in seen:
            continue

        seen.add(phrase)
        verified_ambiguities.append(finding)

    # 4. Return filtered findings.
    result["missing"] = list(dict.fromkeys(verified_missing))
    result["contradictions"] = verified_contradictions
    result["ambiguities"] = verified_ambiguities

    return result
