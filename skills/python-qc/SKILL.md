---
name: python-qc
description: Use when writing, refactoring, or reviewing Python code — API endpoints, services, database operations, or fixing type errors. 當需要編寫、重構 Python Web API、資料庫操作或解決型別錯誤時觸發。
---

# Python Quality Control

## Boundary
| Scenario | Skill to use |
|----------|-------------|
| Writing new Python code, API endpoints, services, models | **python-qc** (this skill) |
| Refactoring Python code, fixing type errors | **python-qc** (this skill) |
| Designing architecture, layers (Route / Service / Repository) | **python-qc** (this skill) |
| Reviewing existing code (any language) for bugs, security, performance | `smart-code-reviewer` |

## Steps

### 1. Strict Type Hinting
- All functions/methods must have explicit parameter and return type annotations
- No `Any` unless unavoidable, with comment explaining why
- Use `typing.List`, `typing.Dict`, `Optional`, `Union`, `Callable` for complex structures
- Must pass `mypy --strict` and `pyright` with zero errors

### 2. Web API Architecture
- Follow Single Responsibility Principle
- Separate Route/Controller from Service layer (Service must be independently testable)
- Database operations through Repository or ORM layer only — never inline SQL in routes
- All API endpoints must have Pydantic input validation
- All database queries must use parameterized queries (SQL injection prevention)

### 3. Docker Deployment
- Backend container based on `{{DOCKER_BASE_IMAGE}}`
- Lock dependency versions in `requirements.txt`
- Sensitive config (DB path, API keys) from environment variables only

### 4. Documentation & Comments
- Google-style Docstring for all classes and public functions
- Comments in Traditional Chinese, explaining *why* not *what*

### 5. DoD Self-Check
- List at end of response: "Passed [mypy / pytest / env-var compatibility check]"
- If tests not complete, state: "Still need [X] tests to meet DoD"

## Workflows
See `workflows/general.md` for detailed step-by-step workflow.
