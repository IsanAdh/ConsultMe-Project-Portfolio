# ConsultMe | Software development portfolio

**Isan Adhikari** — Full-stack software development project, Nepal

Live platform: [consultmenepal.com](https://consultmenepal.com)

ConsultMe began as an undergraduate project for legal consultations and was later developed into an online professional consultation platform. This portfolio documents my practical software engineering work, not salaried employment or a claim of sole authorship.

## What the system does

The application connects clients with professional profiles, supports search and filtering, schedules consultations, and provides communication features. It uses a Next.js/React frontend and a FastAPI backend with SQLAlchemy, Alembic and MySQL.

## Software architecture

```mermaid
flowchart LR
    Client["Client / professional"] --> UI["Next.js + React UI"]
    UI <-->|REST API| API["FastAPI"]
    UI <-->|WebSocket| Chat["Chat service"]
    API --> DB[("MySQL")]
    Chat --> DB
    API --> Storage["File storage"]
    API --> Video["Consultation meeting integration"]
```

Simplified conceptual architecture, not a deployment or security audit.

## Selected contributions

| Date (2026) | Contribution |
| --- | --- |
| 26 April | Chat file attachments and access-controlled file links |
| 1 May | Refactoring user roles and professional API endpoints |
| 1 October | Authentication handling and consultation meeting integration |
| 3 November | Website and information-display improvements |

These entries correspond to commits attributed to my GitHub account, `IsanAdh`, in the original private project. The team-based project also used development assistance tools; these entries do not imply that I authored every line independently.

## Data-driven functionality

The project includes expert search and filtering, along with database structures for professional profile views, consultation categories and user preferences. These provide signals that could support future collaborative filtering. A complete deployed hybrid recommendation engine has not been established by the current repository evidence.

## Evidence and reproducibility

The production repository remains private. This portfolio excludes client data, credentials, configuration secrets and proprietary source. The included `examples/expert_search_demo.py` is a new, simplified educational example with synthetic data, not an extract from production code, and is not evidence of an earlier implementation.

Run the demo using Python 3:

```sh
python examples/expert_search_demo.py
```

Project evidence, including dated commit references, is provided separately in the application portfolio.
