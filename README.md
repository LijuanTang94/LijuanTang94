<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Lijuan Tang — Backend &amp; AI Engineer / LLM Inference Systems" src="assets/hero-light.svg" width="900">
  </picture>
</p>

<p align="center">
  <img alt="Backend Engineer" src="https://img.shields.io/badge/Backend-Engineer-0969DA?style=flat&labelColor=24292F">
  <img alt="AI Engineer" src="https://img.shields.io/badge/AI-Engineer-8957E5?style=flat&labelColor=24292F">
  <img alt="LLM Infra — SGLang" src="https://img.shields.io/badge/LLM_Infra-SGLang-2EA043?style=flat&labelColor=24292F">
</p>

<p align="center">
  <img alt="Java" src="https://img.shields.io/badge/Java-ED8B00?style=flat&logo=openjdk&logoColor=white">
  <img alt="Spring Boot" src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat&logo=springboot&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white">
</p>

<p align="center">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-336791?style=flat&logo=postgresql&logoColor=white">
  <img alt="Redis" src="https://img.shields.io/badge/Redis-DC382D?style=flat&logo=redis&logoColor=white">
  <img alt="RabbitMQ" src="https://img.shields.io/badge/RabbitMQ-FF6600?style=flat&logo=rabbitmq&logoColor=white">
  <img alt="Elasticsearch" src="https://img.shields.io/badge/Elasticsearch-005571?style=flat&logo=elasticsearch&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white">
  <img alt="AWS" src="https://img.shields.io/badge/AWS-232F3E?style=flat">
  <img alt="Terraform" src="https://img.shields.io/badge/Terraform-7B42BC?style=flat&logo=terraform&logoColor=white">
</p>

I build reliable backend systems and the AI services that run on them — and I've
shipped merged code inside the LLM inference engine underneath.

Open to **2027 new grad SDE and AI Engineer** roles in the US.

**Portfolio → [lijuantang94.github.io](https://lijuantang94.github.io/)**: the measured numbers behind each project, and FlashDeal's deadlock as an interactive demo.

## What I can do

- **Ship a backend service end to end** — REST API and relational schema, versioned
  migrations, auth with role-based access control, layered architecture, tests in CI.
  <sub>→ `expense-approval`, `care-plan-rag`</sub>
- **Keep a system correct under concurrency** — atomic admission control, idempotency
  enforced by unique constraints, publisher confirms with compensation on failure,
  bounded retries and a dead-letter queue.
  <sub>→ `flashdeal`</sub>
- **Build LLM features that can be measured, not just demoed** — hybrid retrieval,
  a model-agnostic provider layer, and quantitative eval: a retrieval-recall regression gate
  in CI, plus an offline claim-level faithfulness check.
  <sub>→ `care-plan-rag`</sub>
- **Work inside a large codebase I didn't write** — read unfamiliar internals, fix
  process-lifecycle and scheduler bugs, add profiling instrumentation, and land six PRs
  in a production LLM serving framework.
  <sub>→ `SGLang`</sub>
- **Run it under production-ish conditions** — Docker Compose, AWS provisioned with
  Terraform, Prometheus and Grafana, k6 load tests, and one service deployed live
  behind HTTPS.

## Open source — SGLang

[SGLang](https://github.com/sgl-project/sglang) is a high-performance LLM serving
framework. Across **six merged PRs** I worked its **Apple Silicon / MLX backend** —
process lifecycle, scheduler state, profiling instrumentation, and the test
infrastructure that keeps the backend honest.

| PR | What it does | Area |
|---|---|---|
| [#30125](https://github.com/sgl-project/sglang/pull/30125) | Fix `FakeOverlapScheduler` test stub broken by `forward_ct` accounting | Test infra |
| [#29311](https://github.com/sgl-project/sglang/pull/29311) | Fix `FutureMap` relay unit test to use `RelayPayload` | Test infra |
| [#29217](https://github.com/sgl-project/sglang/pull/29217) | Fix step-bounded profiling for bench tools on Apple Silicon | Profiling |
| [#28122](https://github.com/sgl-project/sglang/pull/28122) | Add Metal profiling hooks to the server profiler | Observability |
| [#27190](https://github.com/sgl-project/sglang/pull/27190) | Emulate `PDEATHSIG` on macOS to prevent orphaned worker processes | Process lifecycle |
| [#26882](https://github.com/sgl-project/sglang/pull/26882) | Set `canary_manager` and materialize overlap-loop inputs on Apple Silicon | Scheduler |

## Selected work

- **[expense-approval](https://github.com/LijuanTang94/expense-approval)** — Expense
  reimbursement workflow with department-scoped RBAC, enforced in annotations *and* the
  service layer. **[Live demo](https://lijuantang-expense.duckdns.org)** — sign in as
  `alice@acme.com` / `password123`.
- **[flashdeal](https://github.com/LijuanTang94/flashdeal)** — Java 21 flash-sale backend:
  Redis + Lua admission control ahead of the database, with Lua compensation when a
  RabbitMQ publish isn't acked.
- **[care-plan-rag](https://github.com/LijuanTang94/care-plan-rag)** — Retrieval-grounded
  clinical care plans: BM25 + kNN fused with RRF, a retrieval regression gate in CI
  (recall@3 ≥ 0.80), and an offline NLI faithfulness check (6 of ~720 claims contradicted).

<p align="center">
  <a href="https://lijuantang94.github.io/">Portfolio</a> ·
  <a href="https://linkedin.com/in/lijuantang">LinkedIn</a> ·
  <a href="mailto:lijuantang.swe@gmail.com">Email</a>
</p>
