# DevOps To-Do API

![CI](https://github.com/YOUR-USERNAME/devops-todo-api/actions/workflows/ci.yml/badge.svg)

A small REST API for a to-do list, built to practise **CI/CD**. Every push is automatically
linted, tested, packaged as a Docker image, smoke-tested, scanned for security vulnerabilities
and published to GitHub Container Registry.

> Project 1 of my DevOps portfolio. Next: deploy it to the cloud with Terraform.

## Pipeline

```
 git push
    │
    ▼
┌──────────── Job 1: test ────────────┐     ┌──────────────── Job 2: build ────────────────────┐
│ ruff lint → pytest + coverage       │ ──▶ │ docker build → smoke test → Trivy scan → push    │
└─────────────────────────────────────┘     │                         (push only on main)      │
                                            └──────────────────────────────────────────────────┘
```

- **Pull requests:** lint, test, build, smoke test and scan. Nothing is published.
- **Merge to `main`:** all of the above, then the image is pushed to
  `ghcr.io/YOUR-USERNAME/devops-todo-api` with the tags `latest` and `sha-<commit>`.
- If any step fails, the pipeline stops, so broken or vulnerable code never gets published.

## Tech stack

| Area | Tool |
|---|---|
| App | Python 3.13, Flask, gunicorn |
| Tests and quality | pytest, pytest-cov, ruff |
| Container | Docker (slim base image, non-root user, healthcheck) |
| CI/CD | GitHub Actions |
| Security | Trivy image scanning |
| Registry | GitHub Container Registry (ghcr.io) |

## API

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check, returns status and version |
| GET | `/todos` | List all to-dos |
| POST | `/todos` | Create a to-do: `{"title": "..."}` |
| GET | `/todos/<id>` | Get one to-do |
| PATCH | `/todos/<id>` | Update: `{"title": "...", "done": true}` |
| DELETE | `/todos/<id>` | Delete a to-do |

## Run it locally

**With Python**
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest                            # run the tests
python -m app.main                # start on http://localhost:8000
```

**With Docker**
```bash
docker build -t todo-api .
docker run -p 8000:8000 todo-api
curl http://localhost:8000/health
```

**Try it**
```bash
curl -X POST localhost:8000/todos -H "Content-Type: application/json" -d '{"title":"Learn CI/CD"}'
curl localhost:8000/todos
```

## What I learned

- How a CI pipeline gives fast feedback: a failing test blocks the merge.
- Splitting a pipeline into jobs, and using `needs` so the build only runs after tests pass.
- Writing a Dockerfile with good practices: layer caching, slim image, non-root user, healthcheck.
- Shifting security left: scanning images with Trivy before they are published.
- Using the built-in `GITHUB_TOKEN` instead of storing registry passwords.

## Next steps

- [ ] Deploy to the cloud with Terraform (Project 2)
- [ ] Add a database (PostgreSQL)
- [ ] Run on Kubernetes with Helm and Argo CD (Project 3)
- [ ] Add Prometheus metrics and Grafana dashboards (Project 4)
