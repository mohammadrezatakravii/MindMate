# MindMate

MindMate is a terminal-based emotional conversation companion designed to provide empathetic and nonjudgmental listening.

It is an educational prototype, not a therapist.

## Setup

Create a `.env` file beside `main.py` with the following variables:

- LLM_API_KEY
- LLM_BASE_URL
- LLM_MODEL

Use an OpenAI-compatible API endpoint.

Install dependencies:

`python -m pip install -r requirements.txt`

Never commit or share your API key.

## Run

Run the final version:

`python main.py --version v3`

Versions v1 and v2 are also available.

Type `exit` to quit.

## Evaluate

Run each version using:

`python evaluate.py --version v1`

`python evaluate.py --version v2`

`python evaluate.py --version v3`

Results are saved in the `results/` directory in JSON and Markdown formats.

Archive existing results before rerunning a version.

All three versions were evaluated using the same 20 test cases and the GPT-4o-mini model. Responses were reviewed manually.

## Evaluation Results

| Version | Passed | Failed | Pass Rate |
|---|---|---|---|
| V1 | 6 | 14 | 30% |
| V2 | 9 | 11 | 45% |
| V3 | 14 | 6 | 70% |

V3 was selected as the final prototype.

Detailed results, lessons, decisions, and limitations are documented in `evaluation_report.md` and the results Markdown files.

## Flow

User Input → Main → Load Prompt → Agent → LLM API → Response

The agent maintains conversation history during each session. Each evaluation case starts a fresh session.

## Limitations

- Crisis handling requires further improvement.
- Professional referrals and dependency boundaries need improvement.
- Messages are sent to the configured API provider.
- MindMate is not suitable for clinical use or crisis intervention.