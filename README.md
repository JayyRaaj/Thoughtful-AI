# Thoughtful AI — Command-line Support Agent

A small CLI-based demo that answers questions about Thoughtful AI's automation agents (EVA, CAM, PHIL) using a tiny built-in dataset and fuzzy matching.

## What this app does

- Loads a predefined set of question/answer pairs from `thoughtful_ai.py`.
- Matches user input to the closest stored question using simple heuristics and fuzzy matching.
- Prints the matched answer or a friendly fallback when no match is found.

## Requirements

- Python 3.8+ (any 3.x should work). If you use a virtual environment it's recommended but not required.
- (Optional) `requirements.txt` is included — install with pip if you want reproducible dependencies.

## Install

Open PowerShell and run:

```powershell
# (optional) create and activate a venv
python -m venv .venv; .\.venv\Scripts\Activate.ps1

# install dependencies if present
pip install -r requirements.txt
```

If `python` points to a different binary on your system, you can use `python3` instead.

## Run the app (PowerShell)

In the project root (where `thoughtful_ai.py` lives) run:

```powershell
python .\thoughtful_ai.py
# or, if your system requires it:
python3 .\thoughtful_ai.py
```

The script will start a prompt:

```
Welcome to Thoughtful AI Customer Support Agent!
Ask about our agents (EVA, CAM, PHIL) or type 'exit' to quit.

Your question: 
```

Type a question and press Enter. Type `exit` (or press Ctrl+C) to quit.

## Example queries and responses

- Question: What does the eligibility verification agent (EVA) do?
  - Response: EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections.

- Question: What does the claims processing agent (CAM) do?
  - Response: CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements.

- Question: How does the payment posting agent (PHIL) work?
  - Response: PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden.

The program understands mentions of agent short names (EVA, CAM, PHIL) and will try a targeted lookup first. If no targeted match is found it falls back to fuzzy matching.

## Behavior and errors

- If you provide an empty string or a non-string input the program prints an error message: `Error: Please provide a valid question.`
- When no close match is found the fallback message is shown:

  `Sorry, I don't have an answer for that. Please try asking about Thoughtful AI's agents, such as EVA, CAM, or PHIL.`

## Extending or customizing

- To add or change questions and answers, edit the `DATA` dictionary near the top of `thoughtful_ai.py`.
- Matching logic lives in `find_closest_question` — you can replace the fuzzy matching with a more advanced approach (embedding search, a small decision tree, or a rule-based parser).

## Next steps and improvements

- Add unit tests for the matching logic.
- Create a small JSON or database-backed store so the Q&A can be edited without changing code.
- Add a web or REST interface to expose the agent to other services.

## License / attribution

This repository is provided as-is. See repository settings for licensing information.

----
Created to document the CLI demo in `thoughtful_ai.py`.
