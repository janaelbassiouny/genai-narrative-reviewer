import re

FIELDS = {
    'officer identity': [r'\b(?:agent|officer)\s+[A-Z][a-z]+\s+[A-Z][a-z]+',r'\bbadge\s*(?:id|number|#)?\s*[:#-]?\s*[A-Z]*-?\d+'],
    'encounter date': [r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+20\d\d',r'\b20\d\d-\d\d-\d\d\b'],
    'encounter location': [r'\b(?:near|outside|at|north of)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?,?\s+(?:Texas|Arizona|California|New Mexico)\b'],
    'traveler identity': [r'\b(?:identified (?:himself|herself|themselves) as|individual named|traveler named)\s+[A-Z][a-z]+\s+[A-Z][a-z]+'],
    'nationality or citizenship': [r'\b(?:citizen|national|nationality|citizenship)\s+(?:and national\s+)?of\s+\w+',r'\b(?:Mexican|Guatemalan|Honduran|Salvadoran|Canadian|American)\s+(?:citizen|national)\b'],
    'entry circumstances': [r'\b(?:entered|crossed|entry|attempted to enter)\b'],
    'inspection status': [r'\b(?:without inspection|not (?:present|presented|report|reported).*?inspection|between designated ports|outside (?:a|the) (?:designated )?port|inspected by)\b'],
    'traveler statement': [r'\b(?:stated|explained|reported|claimed|said|acknowledged|denied)\b'],
    'disposition': [r'\b(?:transferred|released|referred|detained|processed|disposition|remained in custody)\b'],
}

# Additional documentation patterns for airport
# and other port-of-entry inspections.

FIELDS["encounter location"].extend([
    r"\bat\s+[^.!?\n]{1,100}\bairport\b",
    r"\bat\s+[^.!?\n]{1,100}\bport of entry\b",
    r"\bat\s+[^.!?\n]{1,100}\bborder crossing\b"
])

FIELDS["entry circumstances"].extend([
    r"\barrived\b",
    r"\barrival\b",
    r"\bcommercial flight\b",
    r"\barrived by air\b"
])

FIELDS["inspection status"].extend([
    r"\bsecondary inspection\b",
    r"\bprimary inspection\b",
    r"\bconducted an inspection\b",
    r"\breferred for inspection\b"
])

AMBIGUOUS = [r'\bmay have\b',r'\bmight have\b',r'\bpossibly\b',r'\bperhaps\b',r'\bunknown whether\b',r'\bappears to\b',r'\bseems to\b']
CITY = r'(Brownsville|San Diego|Calexico|Nogales|Douglas|Laredo|Eagle Pass|El Paso|Yuma|Tucson)'
LOC = re.compile(r'\b(?:entered|crossed|entry|crossing)\b[^.!?]{0,110}?\bnear\s+'+CITY, re.I)
DATE = re.compile(r'\b(?:entered|crossed|entry|crossing)\b[^.!?]{0,100}?\b(?:on\s+)?(November|October|September|August|July|June|May|April|March|February|January|December)\s+(\d{1,2}),?\s+(20\d\d)', re.I)

def entry_event_type(text, match):

    # Extract the sentence containing the entry reference.
    start = max(
        text.rfind(".", 0, match.start()),
        text.rfind("!", 0, match.start()),
        text.rfind("?", 0, match.start())
    ) + 1

    end = re.search(r"[.!?]", text[match.end():])

    if end:
        end = match.end() + end.start()
    else:
        end = len(text)

    context = text[start:end].lower()

    historical_patterns = [
        r"\bprevious\b",
        r"\bprior\b",
        r"\bearlier entry\b",
        r"\bseparate entry\b",
        r"\bseparate previous entry\b",
        r"\bpreviously entered\b",
        r"\bpreviously crossed\b",
        r"\bprior crossing\b",
        r"\bfirst entered\b",
        r"\blast year\b",
        r"\byears ago\b"
    ]

    if any(re.search(p, context)
           for p in historical_patterns):
        return "historical"

    return "current"

DOB = re.compile(
    r"\b(?:date of birth|birth date|dob|born on)\b"
    r"[^.!?\n]{0,60}?"
    r"(January|February|March|April|May|June|"
    r"July|August|September|October|November|December)"
    r"\s+(\d{1,2}),?\s+((?:19|20)\d{2})\b",
    re.I
)


def check_birth_dates(text):

    matches = list(DOB.finditer(text))

    dates = {
        (
            m.group(1).lower(),
            int(m.group(2)),
            int(m.group(3))
        )
        for m in matches
    }

    if len(dates) > 1:
        return [{
            "issue": (
                "Different dates of birth documented; "
                "verify whether they refer to the same individual."
            ),
            "evidence": [
                m.group(0) for m in matches[:4]
            ]
        }]

    return []

def analyze(text):
    text = text.strip()
    if not text: return {'mode':'rules','missing':['Narrative text'], 'contradictions':[], 'ambiguities':[], 'notes':['Paste a report to analyze.']}
    missing = [field for field, patterns in FIELDS.items() if not any(re.search(p,text,re.I) for p in patterns)]

    contradictions = []

    # Compare current entry locations only.
    matches = [
        m for m in LOC.finditer(text)
        if entry_event_type(text, m) == "current"
    ]

    cities = {
        m.group(1).lower()
        for m in matches
    }

    if len(cities) > 1:
        contradictions.append({
            "issue": (
                "Different current entry locations mentioned; "
                "verify whether they describe the same event."
            ),
            "evidence": [
                m.group(0) for m in matches[:4]
            ]
        })

    # Compare current entry dates only.
    dates = [
        m for m in DATE.finditer(text)
        if entry_event_type(text, m) == "current"
    ]

    ds = {
        (
            m.group(1).lower(),
            int(m.group(2)),
            int(m.group(3))
        )
        for m in dates
    }

    if len(ds) > 1:
        contradictions.append({
            "issue": (
                "Different current entry dates mentioned; "
                "verify whether they describe the same event."
            ),
            "evidence": [
                m.group(0) for m in dates[:4]
            ]
        })
    contradictions.extend(check_birth_dates(text))
    ambiguities=[]
    for pattern in AMBIGUOUS:
        for m in re.finditer(pattern,text,re.I):
            ambiguities.append({'phrase':m.group(0),'excerpt':text[max(0,m.start()-55):min(len(text),m.end()+75)]})
    return {'mode':'rules','missing':missing,'contradictions':contradictions,'ambiguities':ambiguities[:15], 'notes':['Heuristic screening only. Narrative-only analysis cannot verify truth or legal sufficiency.','A field may be present but incorrectly described; manual review is required.','Not every field applies to every case; review missing flags in context.']}
