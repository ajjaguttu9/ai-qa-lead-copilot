# AI QA Lead Copilot

An AI-powered QA leadership assistant built using Python, Google Gemini, Pydantic, Pytest and Streamlit.

## Project Overview

AI QA Lead Copilot demonstrates how Generative AI can support key Quality Assurance activities throughout the software development lifecycle.

The application uses specialised AI agents to analyse requirements, generate test strategies, assess defects and support release-readiness reviews.

The objective is to improve QA analysis and decision-making while keeping final quality and release decisions with human stakeholders.

## Key Features

### 1. Requirement Analysis Agent
- Summarises software requirements.
- Identifies functional requirements.
- Generates acceptance criteria.
- Identifies ambiguities and clarification questions.
- Highlights risks and missing test scenarios.

### 2. Test Strategy Generator
- Defines testing objectives and scope.
- Recommends testing types.
- Identifies test environment and data requirements.
- Defines entry and exit criteria.
- Provides effort and resource recommendations.

### 3. Defect Triage and Root Cause Analysis Agent
- Analyses defect information.
- Recommends severity and priority.
- Evaluates business impact.
- Suggests possible root causes and investigation steps.
- Recommends corrective and preventive actions.

### 4. QA Lead Review Agent
- Reviews requirement analysis, test strategy and defect assessments.
- Identifies quality risks and testing gaps.
- Highlights critical defect concerns.
- Recommends release actions.
- Provides a Go, No-Go or Conditional Go recommendation with rationale.

**Note:** AI recommendations are decision-support inputs. Final release decisions remain the responsibility of authorised stakeholders.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini | AI-powered analysis |
| Pydantic | Structured response validation |
| Streamlit | Interactive dashboard |
| Pytest | Unit testing |
| JSON | Input and output data storage |
| Git and GitHub | Version control |

## Project Architecture

```text
ai-qa-lead-copilot/
│
├── agents/
│   ├── requirement_agent.py
│   ├── strategy_agent.py
│   ├── defect_agent.py
│   └── qa_review_agent.py
│
├── data/
│   ├── requirements/
│   ├── defects/
│   └── outputs/
│
├── tests/
│
├── utils/
│   └── gemini_client.py
│
├── app.py
├── main.py
├── run_requirement.py
├── run_strategy.py
├── run_defects.py
├── run_qa_review.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites
- Python installed
- Google Gemini API key
- Git

### 1. Clone the repository

```bash
git clone https://github.com/ajjaguttu9/ai-qa-lead-copilot.git
cd ai-qa-lead-copilot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Use your own API key. Never commit `.env` to GitHub.

### 5. Run the agents

Run the following scripts from the project root:

```bash
python run_requirement.py
python run_strategy.py
python run_defects.py
python run_qa_review.py
```

The agents generate JSON reports under `data/outputs/`.

Run the agents in the above order because later agents consume earlier reports.

### 6. Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Testing

Execute unit tests using:

```bash
pytest -v
```

The project includes mocked unit tests to validate agent behaviour without consuming Gemini API quota.

## Quality Engineering Approach

The project demonstrates practical QA leadership activities:

- Requirement review and gap analysis.
- Risk-based testing strategy.
- Defect severity and priority assessment.
- Root cause investigation.
- Corrective and preventive action recommendations.
- Release-readiness assessment.
- Human review of AI-generated recommendations.

## Future Enhancements

- Interactive requirement input through the dashboard.
- Defect trend visualisation and analytics.
- Expanded negative and integration testing.
- Improved test coverage reporting.
- Human approval workflow for release recommendations.

## Author

Developed as a practical AI Quality Engineering project to explore how Generative AI can enhance traditional QA leadership workflows.
