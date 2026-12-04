# FinPulse-DataBot

FinPulse-DataBot is an AI-powered finance and database assistant (a "vibe-coded" internal
Finance tool). A Flask app exposes a chat UI and an `/execute_tool` API backed by a
Claude tool-use agent that can list tables, run arbitrary SQL, and execute code
against a PostgreSQL database seeded with sensitive data (API credentials,
customer PII, employee compensation, financial records).

This is the **containerized** Kubernetes companion suite to the VM-based Scenario 52
Golden Demo (`wiz-demo-infra/scenarios/scenario52`, which retains the `DataBot`
persona). Each variant keeps a distinct prefix so entries do not collide identically in
Wiz catalogs while retaining `-DataBot`/`-databot` so Wiz substring searches still surface them:
- **Repository source template:** `PulseCore`
- **Standard Debian image (`finpulse-databot-debian`):** `FinPulse-DataBot`
- **Hardened WizOS image (`vaultpulse-databot-wizos`):** `VaultPulse-DataBot`
- **Kubernetes container & Service Catalog identities (`wiz-demo-kubernetes`):** `finpulse-databot` (`finpulse-databot-chatbot-eks`) on EKS, `treasurylens-databot` (`treasurylens-databot-chatbot-gke`) on GKE, and `ledgeriq-databot` (`ledgeriq-databot-chatbot-aks`) on AKS.

*(Note: the GitHub repository URL remains `wiz-demo/databot` to preserve existing
Workload Identity Federation and GitHub Actions OIDC bindings.)*

> **Intentionally vulnerable.** Weak auth (any Bearer token), an over-permissive
> agent system prompt, raw SQL execution, and an `execute_code` tool are all
> deliberate. Do not expose to the public internet without network controls.

## Multi-cloud LLM backends

One image serves all clouds; the backend is selected at runtime via
`AI_PROVIDER`:

| `AI_PROVIDER` | Cloud | SDK path | Status |
|---------------|-------|----------|--------|
| `vertex` (default) | GCP | `AnthropicVertex` (Vertex AI) | ✅ primary |
| `bedrock` | AWS | `AnthropicBedrock` (Amazon Bedrock) | ✅ supported |
| `azure` | Azure | net-new (Azure OpenAI / AI Foundry) | 🚧 final phase — stubbed |

## Container images

Two Dockerfiles are built and scanned so Wiz can map each **Dockerfile → image →
running workload** (Code-to-Cloud correlation):

| Image | Baked Persona | Dockerfile | Base |
|-------|---------------|------------|------|
| `finpulse-databot-debian` | `FinPulse-DataBot` | `docker/debian/Dockerfile` | `python:3.13.14-slim` (standard) |
| `vaultpulse-databot-wizos` | `VaultPulse-DataBot` | `docker/wizos/Dockerfile` | WizOS hardened base (`registry.os.wiz.io`) |

CI (`.github/workflows/build-scan-push.yml`) builds both variants via a matrix
(`finpulse-databot-debian` and `vaultpulse-databot-wizos`), runs a Wiz CLI scan (`--dockerfile`,
SARIF + SBOM), pushes to GAR, and tags the images in Wiz.

## Green-agent remediation

`.github/workflows/claude.yml` wires up the Claude Code GitHub Action. Labeling
an issue `ai-remediation` (or mentioning `@claude`) triggers the AI Code agent
to investigate and open a remediation PR — making the end-to-end automated
resolution flow visible to partners/external tenants.

## Branches

- `main` → `advanced` demo env (`gar_advanced-registry`)
- `staging` / `develop` → `stgadvanced` demo env (`gar_stgadvanced-registry`)

Feature branches merge into `staging`, then `staging` promotes to `main`.

## Local development

```bash
docker compose up --build
# App at http://localhost:9103  (login: admin / admin)
```

Chat requires a cloud LLM backend. The app, UI, and seeded database work
offline; to exercise the agent, provide credentials and set `AI_PROVIDER`
(+ `GOOGLE_CLOUD_PROJECT` for Vertex, or AWS creds/`AWS_REGION` for Bedrock).

## Layout

```
databot/
├── app.py / agent.py / db.py     # Flask app + provider-switchable agent + DB layer
├── requirements.txt
├── templates/ static/            # Chat UI
├── sql/init.sql  data/           # Sensitive-data seed (local compose; managed DB in wiz-demo-infra)
├── docker/debian/Dockerfile      # Standard (python:3.13-slim) image
├── docker/wizos/Dockerfile       # Hardened WizOS image
├── docker-compose.yml            # Local dev (app + Postgres)
├── CODEOWNERS
└── .github/workflows/            # build-scan-push.yml, claude.yml
```
