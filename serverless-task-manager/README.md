# 01 — Serverless Task Manager

A starter AWS Lambda handler that validates a task creation request. The handler expects an API Gateway event whose `body` is JSON with a non-empty `title`; an optional `description` must be a string.

## Layout

- `src/create_task/app.py` — Lambda handler
- `tests/test_create_task.py` — handler tests
- `template.yaml` — AWS SAM function and API definition

## Run tests

From the repository root, sync the project dependencies and run the suite with uv:

```bash
uv sync
uv run pytest
```

## Deploy

Install the AWS SAM CLI, configure AWS credentials, then use `sam build` and `sam deploy --guided` from this directory.
