# Phase 11 | Interview practice

These teaching examples use synthetic project data and the built-in Iris dataset. They are separate from the original applications.

## How can I run the prediction API?

Use Python 3.12 in this folder. In Windows PowerShell, run the following commands.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m uvicorn main:app
```

In macOS or Linux, use .venv/bin/python in place of .venv\Scripts\python.exe. Expect three tests to pass. Open http://127.0.0.1:8000/docs and try POST /predict with the following JSON.

```json
{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}
```

Expect setosa. A zero measurement gives HTTP 422. The model trains on the full demo dataset at startup. This demonstrates inference only. No estimate of generalization accuracy is implied.

## How can I run the SQL and JavaScript examples?

Use Node.js 24 and npm from this folder.

```sh
npm ci
npm test
npm run sql
npm run types
node events.js
node arrays.js
```

Expect three passing API tests, nine query results after setup, then the TypeScript output passed and Missing. The event loop example prints A D C B. The array example returns ID 2 and mean 75. The SQL runner uses an in-memory PostgreSQL engine via PGlite. If you use cases.sql directly, choose a fresh practice schema. Project IDs are globally unique. For the last-run query only, assume higher IDs are later runs.

## What can I try with Docker and CI?

With Docker Compose installed, run `docker compose up --build` and open http://127.0.0.1:8080/docs. Stop with `docker compose down`. The workflow under .github/workflows illustrates Python tests on pushes and pull requests when this folder is at the repository root. The examples were checked locally. Docker builds and hosted Actions runs were not performed.
