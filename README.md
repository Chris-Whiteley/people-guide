# People Guide

A local Python learning project for an employee assistant. All guidance, employee data and links are fictional; it is not associated with any specific organisation.

## Run it

Open this folder in PyCharm and run `assistant.py`, or run `python3 assistant.py` in a terminal. Python 3 is the only requirement.

- Ask `How do I change my payroll bank account?` to search the example guides.
- Ask `training` for guidance and an example portal link.
- Type `my training` to see a fictional employee's outstanding courses and dates.
- Type `request holiday` to prepare a fictional request. Enter dates in `YYYY-MM-DD` format and explicitly confirm it. Nothing is sent or saved.
- Type `quit` to finish.

The example.com links are placeholders, not working employee portals. Do not enter personal or confidential information.

## How it is organised

`guides.json` holds the guidance, matching keywords, contacts and links. Edit it to experiment with configuring a different fictional organisation. `assistant.py` searches those guides with simple keywords and contains two simulated connectors: one returns example training records; the other simulates a holiday request. The exact commands above select these functions; ordinary questions use keyword matching. This is **not AI** and it does not know who the user is.

## Where to go next

1. Improve guide searching and add source information and tests for more questions.
2. Separate the connectors into their own files and define a common interface for real systems.
3. Add an optional AI model to understand requests and select available tools; answers should be grounded in retrieved sources and actions must still require confirmation.
4. Add sign-in, access checks and approved integrations for the relevant organisation. Real connectors need to use that organisation's supported interfaces and permissions. Personal training records must only be returned for the signed-in user. A real holiday submission needs validation, clear confirmation, error handling and protection against accidental repeat submissions.

For payroll, direct people to the secure payroll system; do not collect bank details in the assistant. Only provide deadlines or processing times when supplied by an approved source. Never add confidential organisational material or send it to an external AI service without appropriate authorisation.
