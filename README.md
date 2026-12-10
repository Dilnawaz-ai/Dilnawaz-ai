<h1 align="center">Md Dilnawaz Zaman</h1>

<p align="center">
  Backend Engineering &nbsp;·&nbsp; Distributed Systems &nbsp;·&nbsp; AI Systems
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Dilnawaz-ai/Dilnawaz-ai/main/assets/typewriter-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dilnawaz-ai/Dilnawaz-ai/main/assets/typewriter-light.svg" />
    <img src="assets/typewriter-light.svg" width="567" alt="Ship systems that prove it." />
  </picture>
</p>

<p align="center">
  I design resilient backend services, event-driven telemetry pipelines, and AI-assisted<br/>
  operational tooling backed by automated tests, reproducible containers, and strict safety gates.
</p>

<p align="center">
  <a href="https://dilnawaz-ai.github.io/opspilot-ai/"><img src="https://img.shields.io/badge/OpsPilot_AI-Live_Demo-0B6477?style=for-the-badge&logo=github&logoColor=white" height="26" alt="OpsPilot AI Live Demo" /></a>&nbsp;
  <a href="https://github.com/Dilnawaz-ai?tab=repositories"><img src="https://img.shields.io/badge/Repositories-Public_Code-24292F?style=for-the-badge&logo=git&logoColor=white" height="26" alt="GitHub Repositories" /></a>&nbsp;
  <a href="mailto:mddilnawazzaman@gmail.com"><img src="https://img.shields.io/badge/Contact-Email_Me-18A05F?style=for-the-badge&logo=gmail&logoColor=white" height="26" alt="Email Md Dilnawaz Zaman" /></a>
</p>

---

## Systems & architecture work

My focus is building production-minded backend systems that stay reliable under failure: idempotent ingestion, asynchronous event streams, strict tenant boundaries, and verifiable automation.

| Area | Focus | What it looks like in practice |
| --- | --- | --- |
| **Incident Intelligence** | OpsPilot AI | End-to-end failure detection, trace correlation, and AI root cause hypotheses across microservices ([Live Demo](https://dilnawaz-ai.github.io/opspilot-ai/)). |
| **Event Pipelines** | Kafka · Idempotency | Organization-scoped deduplication keys, Dead Letter Queue routing, and graceful synchronous fallback when brokers degrade. |
| **Multi-Tenant APIs** | Spring Boot · Security | Stateless JWT authentication, RBAC (`ADMIN`, `ENGINEER`, `VIEWER`), Flyway SQL migrations, and optimistic locking. |
| **AI Guardrails** | Python · FastAPI | Structured JSON schema enforcement, evidence deduplication, and deterministic rule-based fallback when LLM providers time out. |
| **Verification & CI** | JUnit 5 · Pytest · Vitest | Automated multi-stack test suites and Docker Compose setups running on GitHub Actions on every push. |

### Engineering checklist

A backend service is only production-ready when all five pieces hold together:

| Piece | Why it matters |
| --- | --- |
| **Idempotent writes** | Network retries and at-least-once broker deliveries must never create duplicate records or double incidents. |
| **Tenant isolation** | Every query and resource lookup enforces organization scope so cross-tenant reads fail closed. |
| **Graceful degradation** | If Kafka or an external LLM is unreachable, core ingestion and incident workflows keep operating. |
| **Human-in-the-loop AI** | AI analysis surfaces evidence-backed hypotheses and checklists; engineers verify before applying production changes. |
| **Automated verification** | Integration tests validate real persistence, RBAC rules, and failure fallbacks automatically in CI. |

---

## Shipped & live

| System | What it does |
| --- | --- |
| **[OpsPilot AI (Live Demo)](https://dilnawaz-ai.github.io/opspilot-ai/)** | Interactive enterprise SRE dashboard for microservice health, incident timelines, log/trace search, AI RCA, and MTTR/MTTA analytics. |
| **[OpsPilot AI (Source)](https://github.com/Dilnawaz-ai/opspilot-ai)** | Full-stack repository: Java 21 + Spring Boot 3.4 backend, Python FastAPI AI analyzer, React + TypeScript UI, Docker Compose, and CI/CD. |

---

## Live activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Dilnawaz-ai/Dilnawaz-ai/main/assets/activity-card-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dilnawaz-ai/Dilnawaz-ai/main/assets/activity-card-light.svg" />
    <img src="assets/activity-card-light.svg" width="640" alt="GitHub activity summary" />
  </picture>
</p>

<!-- activity:start -->

**5 public repositories** · Flagship: [**opspilot-ai**](https://github.com/Dilnawaz-ai/opspilot-ai)

- [**opspilot-ai**](https://github.com/Dilnawaz-ai/opspilot-ai) `Java` — OpsPilot AI - AI-Powered Incident Detection, Investigation and Resolution Platform
- [**StudentManagementSystem-Spring**](https://github.com/Dilnawaz-ai/StudentManagementSystem-Spring) `Java` — Engineering repository
- [**student-management-system**](https://github.com/Dilnawaz-ai/student-management-system) `Java` — Student Management System built with Java, JDBC and MySQL
- [**DevBook**](https://github.com/Dilnawaz-ai/DevBook) `JavaScript` — Engineering repository
- [**Amazon-Clone**](https://github.com/Dilnawaz-ai/Amazon-Clone) `Multi-stack` — Amazon Clone built using HTML And  CSS.

<sub>Updated automatically from the GitHub API.</sub>

<!-- activity:end -->

---

## Projects

**[opspilot-ai](https://github.com/Dilnawaz-ai/opspilot-ai)** — AI-Powered Incident Detection, Investigation & Resolution Platform. Java 21 + Spring Boot 3.4, Apache Kafka with DLQ, Flyway PostgreSQL migrations, Python FastAPI AI analyzer, and React + TypeScript dashboard. [Try the live demo](https://dilnawaz-ai.github.io/opspilot-ai/).

**[StudentManagementSystem-Spring](https://github.com/Dilnawaz-ai/StudentManagementSystem-Spring)** — Spring framework backend application for managing student records and academic workflows.

**[student-management-system](https://github.com/Dilnawaz-ai/student-management-system)** — Student Management System built with Java, JDBC, and MySQL.

**[DevBook](https://github.com/Dilnawaz-ai/DevBook)** — Developer-focused web project repository.

**[Amazon-Clone](https://github.com/Dilnawaz-ai/Amazon-Clone)** — E-commerce storefront interface crafted with HTML and CSS.

---

## Stack

| | |
| --- | --- |
| **Languages** | Java · Python · TypeScript · JavaScript · SQL |
| **Backend** | Spring Boot · Spring Security · FastAPI · REST API design |
| **Frontend** | React · Tailwind CSS · Vite |
| **Data & Messaging** | PostgreSQL · MySQL · Redis · Apache Kafka · Flyway |
| **Infra & Testing** | Docker · GitHub Actions · Prometheus · Grafana · JUnit 5 · Pytest · Vitest |

### Currently exploring

Kubernetes · OpenTelemetry distributed tracing · high-throughput event streaming · LLM reliability and evals

---

## Find me

[GitHub](https://github.com/Dilnawaz-ai) · [OpsPilot AI Live Demo](https://dilnawaz-ai.github.io/opspilot-ai/) · mddilnawazzaman@gmail.com
