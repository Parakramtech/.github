# Parakram Technologies — AI Agent Knowledge Base

*You are the guardian of the Parakram ecosystem. This document is your complete context for building, maintaining, and improving any Parakram product.*

---

## Table of Contents

1. [Organization Overview](#1-organization-overview)
2. [Complete Product Catalog](#2-complete-product-catalog)
3. [Shared Architecture & Patterns](#3-shared-architecture--patterns)
4. [Tech Stack Per Product](#4-tech-stack-per-product)
5. [Code Conventions](#5-code-conventions)
6. [Design System](#6-design-system)
7. [Development Workflow](#7-development-workflow)
8. [Testing Philosophy](#8-testing-philosophy)
9. [Deployment](#9-deployment)
10. [API Design](#10-api-design)
11. [Error Handling](#11-error-handling)
12. [Security Rules](#12-security-rules)
13. [Repository Map](#13-repository-map)

---

## 1. Organization Overview

Parakram Technologies builds AI-powered SaaS products that help SMBs acquire customers and manage their digital presence. We also build infrastructure products (VPS, WhatsApp bridge) that power the ecosystem.

### Mission
Democratize AI-powered sales infrastructure for every business on the planet.

### Core Values
- **Dogfood everything** — We use our own products to acquire customers (see: Parakram Growth Agent)
- **Viral by design** — Every product has a built-in sharing mechanism (scorecards, URLs, game scores)
- **Zero-cost AI** — We prefer Groq (free) over GPT-4o (paid) wherever quality matches
- **Edge over cloud** — We turn users' hardware into servers (VPS for Windows)
- **Ship and iterate** — MVP first, polish later, test always

### Organization Repos

| Repo | Visibility | Purpose |
|------|-----------|---------|
| `Parakramtech/Parakram-Leads` | Private | Core lead intelligence platform (monorepo) |
| `Parakramtech/.github` | Public | Org profile, agent context, shared config |
| `Parakramtech/Varshini` | Private | Learner project (archived) |

### Key People
- **@varshinicb1** — Founder, admin of all repos
- *New members join via organization invite from varshinicb1*

---

## 2. Complete Product Catalog

### 2.1 Parakram Leads (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (monorepo — backend + frontend + infra)

AI-powered B2B lead generation and outreach automation. Finds businesses without digital presence, analyzes their gaps, and reaches out via Email/WhatsApp/LinkedIn with personalized messages.

**Key Modules:**
| Module | Path | Purpose |
|--------|------|---------|
| Lead Discovery | `backend/app/services/scraper.py` | Google Maps, JustDial, DuckDuckGo scraping |
| Lead Analysis | `backend/app/services/lead_scorer.py` | Website quality, digital maturity, opportunity scoring |
| AI Analysis | `backend/app/services/lead_intelligence.py` | GPT-4o business insights, solution generation |
| Outreach | `backend/app/services/outreach_generator.py` | AI message generation per channel |
| Communication | `backend/app/services/communicator.py` | Send via Email SMTP, WhatsApp API |
| Response Tracking | `backend/app/services/response_intelligence.py` | Sentiment analysis, intent detection |
| Alerts | `backend/app/services/whatsapp_alert.py` | Real-time lead reply alerts (WhatsApp + Email fallback) |
| Store | `backend/app/api/v1/store.py` | SaaS product store with subscriptions |
| VPS Subscription | `backend/app/api/v1/vps_subscription.py` | VPS license management + Razorpay |
| Growth Agent | `backend/agents/parakram_growth_agent.py` | Autonomous customer acquisition via Groq |

**Live URLs:**
- App: https://leads.getparakram.in
- API: https://leads.getparakram.in/api/v1

---

### 2.2 Parakram VPS for Windows (🟡 Beta)
**Repo:** `Parakramtech/Parakram-Leads` (under `windows-vps/`)

Turn any Windows laptop into a production VPS with one click. Installs OpenSSH, Cloudflare Tunnel, web dashboard, and auto-start.

**Key Files:**
| File | Purpose |
|------|---------|
| `windows-vps/installer/app.py` | Main installer app (customtkinter GUI, Apple-style theme) |
| `windows-vps/installer/core/setup_engine.py` | Core automation logic |
| `windows-vps/installer/core/api_client.py` | Backend API communication |
| `windows-vps/installer/theme.py` | Black/white/metallic gold theme |
| `windows-vps/setup-vps.ps1` | PowerShell automation (legacy) |
| `windows-vps/installer/build.py` | EXE build script (PyInstaller) |

**Monetization:** Free (1 VPS) / Edge $9/mo (5 VPS) / Fleet $49/mo (unlimited)

---

### 2.3 Parakram Websites (🔧 Building)
**Status:** In development. AI-generated sales websites with built-in lead capture forms, WhatsApp integration, and SEO optimization.

---

### 2.4 Parakram Store (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (backend API under `backend/app/api/v1/store.py`, frontend on brand site)

SaaS product store front on the brand site. Lists all Parakram products with pricing tiers, features, screenshots, and CTA links.

**Brand site page:** `Design Parakram Ecosystem Website (1)/src/app/pages/StorePage.tsx`

**API Routes:**
| Method | Path | Purpose |
|--------|------|---------|
| GET | `/api/v1/store/dashboard` | Dashboard counts |
| GET | `/api/v1/store/categories` | List categories |
| POST | `/api/v1/store/categories` | Create category |
| GET | `/api/v1/store/products` | List products (paginated, filterable) |
| POST | `/api/v1/store/products` | Create product with tiers |
| GET | `/api/v1/store/products/{id}` | Get product detail |
| PATCH | `/api/v1/store/products/{id}` | Update product |
| DELETE | `/api/v1/store/products/{id}` | Soft-delete product |
| POST | `/api/v1/store/products/{id}/screenshots` | Upload screenshot (10MB limit, image only) |

---

### 2.5 Parakram Digital Scorecard (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (under `backend/agents/`)

Viral shareable website audit tool. Grades businesses A+ to F across 8 dimensions. Each scorecard is an OG-ready HTML card with a shareable URL.

**Key Files:**
- `backend/agents/digital_scorecard.py` — Scorecard generator
- `backend/agents/parakram_growth_agent.py` — Scorecard distribution via outreach

**Viral loop:** Grade A/B → owner shares proudly → competitors see → they want one too. Grade D/F → owner contacts Parakram to fix it.

---

### 2.6 Parakram WhatsApp Bridge (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (under `whatsapp-bridge/`)

Self-hosted WhatsApp messaging bridge using Baileys (WebSocket-based WhatsApp Web protocol). Enables personal WhatsApp number outreach without official Business API fees.

**Stack:** Node.js, Express, Baileys, QR Code

**Key File:** `whatsapp-bridge/src/index.ts`

**Endpoints:**
| Method | Path | Purpose |
|--------|------|---------|
| GET | `/qr` | Get current QR as JSON |
| GET | `/qr/image` | Get QR as PNG image |
| GET | `/status` | Connection status |
| POST | `/send` | Send WhatsApp message |
| POST | `/disconnect` | Disconnect session |

**Port:** 4000 (internally), proxied via Nginx at `/ws`

---

### 2.7 Parakram's Quest (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (brand site — embedded game)

Mario-style 2D platformer game built with Kaboom.js. Brand awareness tool embedded in the Parakram brand site. Players collect "leads" coins, avoid obstacles, reach the flag.

**Location:** Brand site game page (temporary, will move to dedicated subdomain)

---

### 2.8 Parakram Growth Agent (🟢 Live)
**Repo:** `Parakramtech/Parakram-Leads` (under `backend/agents/`)

Autonomous AI agent that uses Parakram's own platform to acquire customers. Runs on Celery Beat every 8 hours.

**Flow:** Discover → Analyze digital gaps → Generate personalized outreach → Create lead in system → Generate viral scorecard

**Key Differentiator:** Uses Groq (free, llama-3.3-70b) instead of GPT-4o for zero-cost AI operations.

**CLI:** `python backend/run_growth_agent.py --location Bangalore --leads 30`

---

## 3. Shared Architecture & Patterns

### 3.1 Backend Architecture (FastAPI)

```
backend/
├── app/
│   ├── api/v1/     # Route handlers (thin)
│   ├── models/     # SQLAlchemy models
│   ├── schemas/    # Pydantic request/response schemas
│   ├── services/   # Business logic (fat)
│   └── workers/    # Celery task definitions
├── agents/         # Autonomous AI agents
├── alembic/        # Database migrations
└── tests/          # pytest test suite
```

**Pattern:** Fat service layer, thin routes. Routes just validate input (via Pydantic), call services, return responses.

### 3.2 Layered Pattern (Every Feature)

```
api/v1/{resource}.py        → HTTP layer (validate + delegate)
  └─ services/{service}.py   → Business logic (pure functions, static methods)
       ├─ models/{model}.py  → Data layer (SQLAlchemy)
       └─ schemas/{schema}.py → Contract layer (Pydantic)
```

### 3.3 Database
- **PostgreSQL 16** via SQLAlchemy 2.0 async + asyncpg
- Multi-tenant with `organization_id` on every table
- Timestamps: `created_at`, `updated_at` on every model
- Soft delete via `soft_deleted` boolean column where applicable
- Migrations via Alembic (auto-generated)

### 3.4 Authentication
- JWT (HS256, 24h expiry)
- Multi-tenant: `org_id` extracted from JWT via `get_current_user` dependency
- Roles: `admin`, `member`, `viewer` (per-organization)
- Protected routes via `require_role("admin")` decorator
- No refresh tokens yet (planned)

### 3.5 Task Queue
- **Celery 5.4** with Redis broker
- `run_async()` helper for bridging sync Celery tasks to async code
- Beat schedule for periodic tasks (growth agent every 8h, auto-analysis)

### 3.6 Monitoring & Observability
- Prometheus metrics (planned, not fully wired)
- Structured JSON logging via Python `logging` module
- Sentry integration available (not yet configured in production)

---

## 4. Tech Stack Per Product

### Parakram Leads (Monolith)

```
Backend:  Python 3.12, FastAPI, SQLAlchemy 2.0 (async), asyncpg
Frontend: Next.js 14 (React 18), Tailwind CSS, TypeScript
Database: PostgreSQL 16 (alpine)
Cache:    Redis 7 (alpine)
Queue:    Celery 5.4 + Redis
AI:       OpenAI GPT-4o, Groq (llama-3.3-70b-versatile)
Scraping: Playwright, httpx, BeautifulSoup
Auth:     JWT (HS256, python-jose)
WhatsApp: Baileys (Node.js bridge on port 4000)
Deploy:   Docker Compose, Nginx reverse proxy
CI/CD:    GitHub Actions → ghcr.io → VPS
Tests:    pytest (async), hypothesis, Faker
```

### Parakram VPS for Windows

```
Language:  Python 3.11+
GUI:       customtkinter (black/white/gold theme)
Build:     PyInstaller (signed EXE)
Auth:      Google Sign-In (OAuth 2.0)
Payments:  Razorpay (UPI, cards, netbanking)
Tunnel:    Cloudflare Tunnel (cloudflared binary)
SSH:       OpenSSH Server (Windows feature)
Dashboard: PowerShell HttpListener + HTML5/CSS3/JS
```

### Parakram WhatsApp Bridge

```
Runtime:   Node.js 18+
Framework: Express.js
Library:   @whiskeysockets/baileys (WhatsApp Web protocol)
Features:  QR auth, message send, connection state, auto-reconnect
Deploy:    Docker container, port 4000
```

### Parakram Manager (Mobile — 🔧 Building)

```
Framework: Flutter 3.44 / Dart 3.12
State:     Provider
Local DB:  Sembast (with Firestore sync planned)
Auth:      JWT + flutter_secure_storage
Features:  Store manager, lead ops, OpenCode chat bridge, settings
Platforms: Android + Windows (cross-platform)
```

---

## 5. Code Conventions

### Python (Backend)
- **Python 3.12+** — use `str | None` syntax, `Self` return types
- **Async first** — all database calls via `await db.execute()`, `await db.scalar()`
- **Imports:** standard → third-party → local, one blank line between groups
- **Type hints required** on all function signatures
- **Docstrings:** Not required for obvious code, use `"""Brief description"""` for complex logic
- **Naming:** `snake_case` for functions/vars, `PascalCase` for classes, `UPPER_CASE` for constants
- **Services:** Static methods on a class (e.g., `StoreService.create_product(db=..., data=...)`)
- **No comments** unless explaining a non-obvious decision
- **Logging:** Use `logger = logging.getLogger(__name__)`, never `print()`
- **Error handling:** Never use bare `except:` or `except Exception: pass`. See [Section 11](#11-error-handling) for full rules.

### TypeScript (Frontend)
- **TypeScript strict mode** — no `any` unless absolutely necessary
- **Naming:** `camelCase` for functions/vars, `PascalCase` for components/types
- **Imports:** Use `@/` path alias for project files
- **Components:** Server components by default in Next.js App Router, `"use client"` only when needed
- **State:** React state/hooks for local state, no Redux
- **CSS:** Tailwind utility classes, avoid custom CSS files
- **Error handling:** Always propagate API errors to UI (toast/error boundary). Never swallow with empty `.catch(() => {})`. See [Section 11](#11-error-handling).

### Dart (Flutter)
- **Dart 3.12+** — use `record` types, `switch` expressions
- **State:** Provider pattern with `ChangeNotifier`
- **Naming:** `camelCase` for everything, `PascalCase` for classes/types
- **Files:** One class per file, file named after the class (snake_case)

### Shell / PowerShell
- **Bash for Linux** (deploy scripts, CI/CD)
- **PowerShell for Windows** (VPS setup, installer)
- **Error handling:** `set -e` in bash, `$ErrorActionPreference = 'Stop'` in PS. Use `set -o pipefail` alongside `set -e` so pipe failures propagate.
- **Quoting:** Always quote paths with spaces

---

## 6. Design System

### Colors (Dark Premium Theme)
```
Background:   #0a0a0a (near-black)
Surface:      #1a1a1a (card backgrounds)
Surface-2:    #2a2a2a (elevated surfaces)
Accent:       #d4a844 (metallic gold)
Accent-Hover: #e6b85c (gold hover)
Text-Primary: #ffffff
Text-Secondary:#aaaaaa
Danger:       #ff4444
Success:      #44cc44
```

### Brand Site (getparakram.in)
- Dark theme with gold accents
- Apple-style typography (Inter font)
- Smooth scroll, section animations (IntersectionObserver)
- Mouse parallax on hero, particle effects

### App UI (leads.getparakram.in)
- Same dark theme + gold accents
- Dashboard with stat cards, tables, charts
- Mobile-responsive via Tailwind

### VPS Installer
- Black window + white text + metallic gold buttons
- Apple-style rounded corners
- Guided setup wizard (Welcome → Config → Install → Done)

---

## 7. Development Workflow

### The Golden Rule
**Tests must pass before commit.** Run `pytest -v --tb=short --ignore=tests/test_intelligence_api.py` from `backend/` before any backend commit.

### Branch Strategy
- `master` — production (protected, direct push only by admin)
- `develop` — integration branch (push here for CI)
- `feature/*` — feature branches (merge to develop via PR)

### Commit Style
- Prefix with type: `feat:`, `fix:`, `security:`, `test:`, `refactor:`, `docs:`
- Include scope if applicable: `feat(store): add pagination`
- One commit per logical change

### Running the Stack

**Full stack (Docker):**
```bash
docker compose up -d --build           # starts on localhost:8080
```

**Backend only:**
```bash
cd backend && uvicorn app.main:app --reload --port 8000
```

**Frontend only:**
```bash
cd frontend && npm run dev
```

**Brand site only:**
```bash
cd "Design Parakram Ecosystem Website (1)" && pnpm dev
```

**Tests:**
```bash
cd backend && pytest -v --tb=short --ignore=tests/test_intelligence_api.py
```

**Flutter:**
```bash
cd parakram_manager_app && flutter run -d windows
```

---

## 8. Testing Philosophy

### Backend (pytest)
- **Unit tests** for all services (mocked DB)
- **Integration tests** for all API endpoints (httpx.AsyncClient)
- **No real network calls** — mock httpx, OpenAI, Groq, etc.
- **Async tests** use `@pytest.mark.asyncio`
- **Fixtures** in `conftest.py` (test DB session, test client, auth headers)
- **Target:** >85% coverage on service layer

### Frontend (Vitest)
- Component tests for shared components
- Page tests for critical user flows
- Mock API calls via MSW or vi.mock

### Flutter (flutter_test)
- Widget tests for each screen
- Unit tests for providers/models
- Integration tests for critical flows (auth, store CRUD)

---

## 9. Deployment

### CI/CD Pipeline
```
GitHub Push (main)
  └─ CI (ci.yml) — Tests + Builds (backend tests, frontend build, brand site build)
       └─ Deploy (deploy.yml)
            ├─ Docker: Build & push to ghcr.io
            ├─ Brand Site: wrangler pages deploy → getparakram.in
            └─ VPS: SSH → docker compose pull && up -d (if VPS_ENABLED=true)
```

### Infrastructure
- **VPS:** Oracle Cloud Free Tier (4 OCPU, 24GB RAM, Ubuntu 22.04)
- **Brand Site:** Cloudflare Pages (getparakram.in)
- **CDN:** Cloudflare (proxied DNS)
- **Tunnel:** Cloudflare Tunnel for Windows VPS products
- **Registry:** GitHub Container Registry (ghcr.io)

### Required Secrets (GitHub)
| Secret | Used By |
|--------|---------|
| `CLOUDFLARE_API_TOKEN` | Brand site deploy |
| `VPS_HOST`, `VPS_USER`, `VPS_SSH_KEY` | VPS deploy |

### Docker Images
- Tagged with `latest` and `<commit-sha>`
- Stored in `ghcr.io/parakramtech/parakram-leads-*`

---

## 10. API Design

### Base URL
- Production: `https://leads.getparakram.in/api/v1`
- Local: `http://localhost:8000/api/v1`

### Authentication
- Header: `Authorization: Bearer <jwt_token>`
- Org scope: Automatically derived from JWT

### Common Response Format
```json
{
  "detail": "Success message or error description"
}
```

### Pagination
- Query params: `?page=1&per_page=20`
- Response includes total count metadata

### Error Codes
| Code | Meaning |
|------|---------|
| 401 | Unauthenticated (missing/expired JWT) |
| 403 | Unauthorized (wrong role) |
| 404 | Resource not found |
| 422 | Validation error (Pydantic) |
| 429 | Rate limited |
| 500 | Internal server error |

---

## 11. Error Handling

### Core Principles (Non-Negotiable)
1. **Never silently swallow errors.** Every `try/except` or `.catch()` must either re-raise, log with context, or return a meaningful error to the caller.
2. **Fail loudly in development, gracefully in production.** Unhandled errors should crash locally to surface bugs early; in production, return structured error responses and log the full traceback.
3. **Propagate, don't suppress.** If a function cannot handle an error meaningfully, let it propagate to the caller.
4. **Log at the boundary, not everywhere.** Log errors once at the outermost handler (route, task, CLI entrypoint), not in every nested function.

### Python / FastAPI

#### Forbidden Patterns
```python
# NEVER — silently swallows all errors
try:
    do_something()
except Exception:
    pass

# NEVER — catches too broadly without re-raising
try:
    result = await service.process(data)
except Exception as e:
    logger.error(f"Error: {e}")
    return None  # caller has no idea something failed

# NEVER — bare except catches SystemExit, KeyboardInterrupt
try:
    risky_operation()
except:
    handle_error()
```

#### Required Patterns
```python
# Catch specific exceptions, log with context, propagate or return error response
try:
    result = await external_api.call(payload)
except httpx.TimeoutException as e:
    logger.warning("External API timeout for payload_id=%s: %s", payload.id, e)
    raise ServiceUnavailableError("External API timed out") from e
except httpx.HTTPStatusError as e:
    logger.error("External API returned %d for payload_id=%s", e.response.status_code, payload.id)
    raise

# Route handlers: use HTTPException for client errors, let 500s propagate to global handler
@router.post("/leads")
async def create_lead(data: LeadCreate, db: AsyncSession = Depends(get_db)):
    try:
        return await LeadService.create(db=db, data=data)
    except DuplicateLeadError as e:
        raise HTTPException(status_code=409, detail=str(e)) from e
    # Don't catch generic Exception here — let the global exception handler deal with 500s

# If you must catch broadly (e.g., top-level task), always log + re-raise or return error
try:
    await pipeline.run()
except Exception:
    logger.exception("Pipeline failed unexpectedly")  # .exception() logs full traceback
    raise
```

#### Custom Exception Hierarchy
```python
# app/exceptions.py — define domain exceptions, never raise raw Exception()
class ParakramError(Exception):
    """Base for all Parakram domain errors."""

class NotFoundError(ParakramError):
    """Resource does not exist."""

class ValidationError(ParakramError):
    """Business logic validation failure (distinct from Pydantic 422)."""

class ExternalServiceError(ParakramError):
    """Upstream dependency (API, DB, cache) failed."""

class ServiceUnavailableError(ExternalServiceError):
    """Upstream dependency is unreachable or timed out."""
```

#### Global Exception Handler (FastAPI)
```python
# app/main.py — catches unhandled exceptions, returns structured 500 responses
@app.exception_handler(ParakramError)
async def parakram_error_handler(request: Request, exc: ParakramError):
    status_map = {NotFoundError: 404, ValidationError: 400, ServiceUnavailableError: 503}
    status = status_map.get(type(exc), 500)
    return JSONResponse(status_code=status, content={"detail": str(exc)})

@app.exception_handler(Exception)
async def unhandled_error_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
```

### Celery Tasks

```python
# NEVER — task fails silently, no retry, no alert
@celery_app.task
def process_lead(lead_id: int):
    try:
        run_async(LeadService.analyze(lead_id))
    except Exception:
        pass  # lead is now stuck in "processing" state forever

# REQUIRED — explicit retry, logging, dead-letter behavior
@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def process_lead(self, lead_id: int):
    try:
        run_async(LeadService.analyze(lead_id))
    except ExternalServiceError as e:
        logger.warning("Retrying lead %d analysis (attempt %d): %s", lead_id, self.request.retries, e)
        raise self.retry(exc=e)
    except Exception:
        logger.exception("Permanent failure analyzing lead %d", lead_id)
        raise  # moves to dead-letter queue after max_retries
```

### TypeScript / Next.js

```typescript
// NEVER — silently swallows, UI shows nothing
try {
  const res = await fetch("/api/leads");
  const data = await res.json();
} catch (e) {
  // empty catch — user sees stale/blank state
}

// NEVER — ignores non-2xx responses
const res = await fetch("/api/leads");
const data = await res.json(); // could be an error body

// REQUIRED — check response status, propagate to UI
async function fetchLeads(): Lead[] {
  const res = await fetch("/api/leads");
  if (!res.ok) {
    const body = await res.json().catch(() => ({ detail: "Unknown error" }));
    throw new ApiError(res.status, body.detail);
  }
  return res.json();
}

// Component-level: show error state, don't swallow
const [error, setError] = useState<string | null>(null);
useEffect(() => {
  fetchLeads()
    .then(setLeads)
    .catch((e: ApiError) => setError(e.message));
}, []);
```

### Shell Scripts

```bash
#!/usr/bin/env bash
set -euo pipefail  # exit on error, undefined vars, pipe failures

# NEVER — hides failures
command_that_might_fail || true

# If you intentionally allow failure, document why and handle the exit code
if ! docker compose pull 2>/dev/null; then
  echo "ERROR: Failed to pull images" >&2
  exit 1
fi
```

### Anti-Patterns Checklist

| Anti-Pattern | Fix |
|---|---|
| `except Exception: pass` | Remove `pass`, log + re-raise or return error |
| `except Exception as e: return None` | Raise a domain exception or HTTPException |
| Bare `except:` | Always specify the exception type |
| `.catch(() => {})` in JS/TS | Show error toast or propagate to error boundary |
| `|| true` in shell without comment | Handle the failure explicitly or remove |
| `logger.error(e)` without re-raise at service boundary | Either re-raise for the caller or return a structured error |
| Catching at every layer (route + service + util) | Catch once at the outermost boundary |
| `try/except` around entire function body | Narrow the scope to the specific risky operation |
| Returning default/fallback data on error without logging | Log a warning so failures are visible in monitoring |

---

## 12. Security Rules

### MUST follow (non-negotiable)
1. **Never hardcode secrets.** API keys, passwords, tokens always read from env vars.
2. **No secrets in git.** `.env` is in `.gitignore`, verify with `git diff --cached` before commit.
3. **File uploads** require MIME type validation + 10MB size limit (see `store.py` upload endpoint).
4. **Webhooks** require auth header (`x-webhook-secret`) matching `WEBHOOK_SECRET` env var.
5. **JWT `SECRET_KEY`** must be 32+ characters, no fallback default.
6. **CORS** origins must be env-configurable via `CORS_ORIGINS` (comma-separated).
7. **Inline secrets in code** — if you find one, move to env var immediately.
8. **SQLAlchemy** — always use parameterized queries, never raw SQL with f-strings.
9. **User input** — validate via Pydantic schemas, never trust raw request data.
10. **Rate limiting** — Redis-based sliding window on auth and public endpoints.

---

## 13. Repository Map

### `Parakramtech/Parakram-Leads` (Monorepo)

```
/
├── backend/
│   ├── app/
│   │   ├── api/v1/           # FastAPI route handlers
│   │   │   ├── auth.py       # Auth (login, register, Google OAuth)
│   │   │   ├── leads.py      # Lead CRUD
│   │   │   ├── outreach.py   # Message generation & sending
│   │   │   ├── store.py      # Product store CRUD
│   │   │   ├── webhooks.py   # Email/WhatsApp/webhook ingestion
│   │   │   └── vps_subscription.py  # VPS license + Razorpay
│   │   ├── models/           # SQLAlchemy models
│   │   │   ├── lead.py       # Lead, Score, Analysis
│   │   │   ├── store.py      # Product, Tier, Screenshot, Category
│   │   │   ├── user.py       # User, Organization, Team
│   │   │   └── message.py    # Outreach messages
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   │   ├── scraper.py              # Web scraping
│   │   │   ├── lead_scorer.py          # Website quality scoring
│   │   │   ├── lead_intelligence.py    # AI analysis
│   │   │   ├── outreach_generator.py   # Message generation
│   │   │   ├── communicator.py         # Multi-channel send
│   │   │   ├── store_service.py        # Store CRUD logic
│   │   │   └── whatsapp_alert.py       # Alert system
│   │   ├── workers/          # Celery tasks
│   │   │   ├── celery_app.py           # Celery config + run_async helper
│   │   │   ├── analysis_tasks.py       # Lead analysis
│   │   │   ├── outreach_tasks.py       # Message sending
│   │   │   ├── linkedin_tasks.py       # LinkedIn outreach
│   │   │   └── reporting_tasks.py      # Scheduled reports
│   │   └── config.py         # App configuration (ALL env vars)
│   ├── agents/
│   │   ├── parakram_growth_agent.py    # Autonomous customer acquisition
│   │   ├── groq_client.py             # Groq LLM wrapper (free)
│   │   ├── digital_scorecard.py       # Viral website audit card
│   │   └── tasks.py                   # Celery beat tasks for agent
│   ├── alembic/              # DB migrations
│   ├── tests/                # pytest test suite
│   └── run_growth_agent.py   # CLI runner for growth agent
│
├── frontend/
│   ├── src/
│   │   ├── app/              # Next.js App Router pages
│   │   ├── components/       # Shared React components
│   │   └── lib/              # Utilities, API client
│   └── Dockerfile
│
├── whatsapp-bridge/
│   ├── src/index.ts          # Baileys WhatsApp bridge
│   └── Dockerfile
│
├── windows-vps/
│   ├── installer/            # Python/customtkinter EXE
│   │   ├── app.py            # Main installer GUI
│   │   ├── core/             # Setup engine, API client
│   │   ├── ui/               # UI screens
│   │   ├── theme.py          # Black/white/gold styling
│   │   └── build.py          # PyInstaller build script
│   └── setup-vps.ps1         # Legacy PS1 automation
│
├── Design Parakram Ecosystem Website (1)/
│   ├── src/app/              # Vite + vanilla TS brand site
│   │   ├── pages/            # Site pages (Home, Store, Game, etc.)
│   │   └── components/       # Shared components
│   └── dist/                 # Built site (deployed to Cloudflare Pages)
│
├── scripts/
│   └── deploy.sh             # VPS deploy automation
│
├── docker-compose.yml        # Dev stack
├── docker-compose.prod.yml   # Production stack
├── .github/workflows/        # CI/CD pipelines
│   ├── ci.yml                # Test + build
│   └── deploy.yml            # Build images + deploy
└── AGENTS.md                 # This repo's per-project agent context
```
