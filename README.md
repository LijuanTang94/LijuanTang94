# Lijuan Tang · `LijuanTang94`

**Backend & AI Engineer**

I build reliable backend systems and the AI services that run on them —
and I've worked inside the LLM inference engine underneath.

---

## Featured

### 🩺 care-plan-rag — RAG-grounded LLM service
*FastAPI · Celery · pgvector · Claude/OpenAI · AWS · Terraform*

A pharmacist-facing service that turns clinical input into a **retrieval-grounded** care plan.

- **Backend** — async pipeline (FastAPI + Celery/Redis): the API returns in **~11 ms** instead of blocking on the LLM; idempotent workers (atomic claim); layered architecture; Alembic migrations; REST API with auth and a unified error hierarchy.
- **AI** — RAG (pgvector + bge embeddings); a model-agnostic LLM layer (Claude / OpenAI / mock, swappable via env); **two-layer quantitative eval** — retrieval recall@3 = **1.00** + NLI claim-level faithfulness (contradiction rate ≈ **0.01**), doubling as an out-of-scope detector.
- **Cloud / Ops** — one codebase, two runtimes (local FastAPI/Celery ↔ AWS Lambda + SQS + RDS); Terraform IaC; Docker Compose; Prometheus + Grafana; CI with an eval regression gate.

→ **[github.com/LijuanTang94/care-plan-rag](https://github.com/LijuanTang94/care-plan-rag)**

<!-- TODO: add the frontend/UI project here once it's live -->
<!--
### 🎨 <frontend project name> — <one-line description>
*React / Next.js · TypeScript · Tailwind*

- <what it does, who it's for>
- <notable UI/UX or full-stack detail>
→ github.com/LijuanTang94/<repo>
-->

---

## Open source — SGLang (LLM serving framework)

Backend contributions to a large-scale Python inference server — concurrency,
process lifecycle, debugging, and observability:

- **Restore end-to-end inference** — fix the init path + materialize async-loop inputs · [PR #26882](https://github.com/sgl-project/sglang/pull/26882)
- **Emulate PDEATHSIG on macOS** to stop orphaned worker processes · [PR #27190](https://github.com/sgl-project/sglang/pull/27190)
- **Add profiling / observability hooks** to the server profiler · [PR #28122](https://github.com/sgl-project/sglang/pull/28122)
- *(active)* Step-bounded profiling for benchmark tools · [PR #29217](https://github.com/sgl-project/sglang/pull/29217)

---

## Tech

`Python` · `FastAPI` · `Celery` · `PostgreSQL / pgvector` · `Redis` · `Docker`
`AWS (Lambda · SQS · RDS)` · `Terraform` · `Prometheus / Grafana`
`RAG` · `LLM eval` · `Claude / OpenAI`

📫 tang.lij@northeastern.edu
