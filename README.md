
# CBP GenAI Narrative Reviewer

### Unissant Challenge X | George Mason University

An AI-powered narrative analysis application designed to identify missing information, potential contradictions, and ambiguous language within investigative reports using a hybrid approach that combines deterministic Python rules with large language model (LLM) reasoning.

## Project Overview

Developed in the context of Unissant Challenge X, this project explores the application of generative AI to investigative documentation quality and gap analysis.

The system processes unstructured narrative reports and generates structured, evidence-based findings to assist human reviewers in identifying documentation gaps and inconsistencies.

The application supports local AI inference through Ollama, allowing narrative analysis without requiring a commercial API key.

## Key Features

- Automated missing-information detection
- Context-aware contradiction detection
- Ambiguous language identification
- Hybrid rule-based and LLM analysis
- Evidence extraction from source narratives
- Structured and categorized review findings
- Local AI inference without external API keys
- Predefined synthetic test narratives
- Interactive review dashboard
- Exportable analysis reports
- Human-in-the-loop verification

## System Architecture

```mermaid
flowchart TD
    A[Narrative Input] --> B[Python Backend]
    B --> C[Deterministic Rule Engine]
    B --> D[Ollama LLM]
    C --> E[Hybrid Validation and Reconciliation]
    D --> E
    E --> F[Structured JSON Findings]
    F --> G[Interactive Review Dashboard]
    G --> H[Human Verification]
```

The hybrid architecture combines deterministic pattern matching with semantic AI reasoning to address limitations associated with relying exclusively on either approach.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Artificial Intelligence | Large Language Models |
| Local AI Infrastructure | Ollama |
| Language Model | Llama 3.2 |
| Natural Language Processing | Regular Expressions and LLM Reasoning |
| Backend | Python HTTP Server |
| Frontend | HTML, CSS, JavaScript |
| Data Interchange | JSON |
| API Integration | REST API |
| Development Environment | PyCharm |
| Version Control | Git and GitHub |

## How It Works

1. The user enters an investigative narrative or selects a predefined synthetic example.
2. The Python backend processes the narrative.
3. The deterministic rule engine identifies documentation gaps and recognizable inconsistency patterns.
4. The LLM performs contextual and semantic analysis.
5. The hybrid validation layer reconciles findings and checks supporting evidence.
6. Structured results are displayed through the interactive dashboard.
7. The user reviews and verifies the findings before taking any action.

## Project Structure

```text
genai-narrative-reviewer/
├── app.py
├── analyzer.py
├── validator.py
├── hybrid.py
├── index.html
└── README.md
```

| File | Responsibility |
|---|---|
| app.py | Backend server, API communication, and analysis routing |
| analyzer.py | Deterministic rules and pattern-based narrative analysis |
| validator.py | Finding validation and false-positive reduction |
| hybrid.py | Integration of rule-based and LLM findings |
| index.html | Interactive frontend and results dashboard |
| README.md | Project documentation |

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Ollama for local AI analysis
- Git (optional)
- A web browser

### Step 1: Download the Repository

Download the repository as a ZIP file or clone it using Git.

### Step 2: Install Ollama

Download Ollama from:

https://ollama.com/download

### Step 3: Download the AI Model

Open Terminal and execute:

```bash
ollama pull llama3.2
```

### Step 4: Start the Application

Navigate to the project directory and execute:

```bash
python3 app.py
```

On Windows:

```bash
python app.py
```

### Step 5: Open the Application

Navigate to the following address in your browser:

http://127.0.0.1:8765

Select the preferred analysis engine, enter a narrative, and click Analyze Narrative.

The built-in rules mode can also operate without Ollama.

## Testing and Evaluation

The application was evaluated using synthetic investigative narratives containing deliberately introduced documentation errors and inconsistencies.

Testing scenarios included:

- Complete narratives without planted errors
- Missing documentation elements
- Conflicting dates and locations
- Inconsistent dates of birth
- Ambiguous statements
- Multiple simultaneous findings
- Separate events that should not be classified as contradictions

Development involved iterative refinement of rule-based logic, prompt engineering, evidence validation, and false-positive reduction.

Further benchmarking is needed to establish the accuracy, precision, recall, and robustness of the final hybrid implementation across a larger independent dataset.

## Responsible AI

The application is designed as a human-in-the-loop decision-support prototype rather than an autonomous decision-making system.

All generated findings require human verification.

The system does not establish factual truth, determine legal sufficiency, recommend criminal charges, or make immigration or enforcement decisions.

Only fictional or authorized redacted narratives should be used for testing.

Local AI inference reduces reliance on external services and supports more privacy-conscious experimentation.

## Individual Contributions

**Jana Elbassiouny — Computer Engineering, George Mason University**

- Researched public federal legal documentation and extracted relevant requirements into structured, machine-readable datasets.
- Developed preliminary Python validation logic for identifying documentation gaps and inconsistencies.
- Contributed to the creation of synthetic test narratives and expected findings for systematic evaluation.
- Refined a hybrid narrative analysis prototype integrating deterministic rules and local LLM inference.
- Improved contextual reasoning, evidence validation, and false-positive reduction through iterative testing.
- Developed and refined the interactive frontend for displaying structured AI-generated findings.

## Future Development

- Cloud deployment for browser-based access without local installation
- Hosted LLM integration
- Expanded automated regression testing
- Quantitative performance benchmarking
- Improved contextual reasoning and evidence grounding
- Expanded documentation reference datasets

## Acknowledgments

Developed in the context of the Unissant Challenge X — GenAI-Assisted Gap Analysis for CBP Charge Documentation initiative, in collaboration with fellow George Mason University students.

This repository represents an educational AI engineering prototype and is not an official CBP or Unissant production system.
