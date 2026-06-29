# :rocket: Parakram Technologies

**Turn every business into a digital powerhouse.** Parakram builds AI-powered products that help SMBs discover, engage, and convert customers — and turn any Windows laptop into a production server.

---

## Product Lines

| Product | What It Does | Status |
|---------|-------------|--------|
| **Parakram Leads** | AI lead gen + multi-channel outreach (Email, WhatsApp, LinkedIn) | 🟢 Live |
| **Parakram VPS for Windows** | One-click Windows laptop to VPS with Cloudflare Tunnel | 🟡 Beta |
| **Parakram Websites** | AI-built sales websites with built-in lead capture | 🔧 Building |
| **Parakram Store** | SaaS product store with subscription management | 🟢 Live |
| **Parakram Digital Scorecard** | Viral shareable website audit + growth recommendations | 🟢 Live |
| **Parakram WhatsApp Bridge** | Self-hosted WhatsApp messaging via Baileys | 🟢 Live |
| **Parakram's Quest** | Brand awareness game (Mario-style platformer) | 🟢 Live |
| **Parakram Growth Agent** | Autonomous AI that acquires customers for Parakram | 🟢 Live |

---

## Quick Links

| Resource | URL |
|----------|-----|
| **Brand Site** | [getparakram.in](https://getparakram.in) |
| **App (Leads)** | [leads.getparakram.in](https://leads.getparakram.in) |
| **Organization** | [github.com/Parakramtech](https://github.com/Parakramtech) |

---

## Tech Stack (Across Products)

| Layer | Technology |
|-------|-----------|
| Backend API | Python / FastAPI / PostgreSQL 16 / Redis 7 |
| Frontend | Next.js 14 / React / Tailwind CSS |
| Task Queue | Celery 5.4 + Redis broker |
| AI | OpenAI GPT-4o, Groq (llama-3.3-70b), Claude |
| WhatsApp | Baileys (self-hosted Node.js bridge) |
| Scraping | Playwright, httpx, BeautifulSoup |
| Infrastructure | Docker Compose, Nginx, Cloudflare (Workers, Tunnel, Pages) |
| CI/CD | GitHub Actions -> ghcr.io -> VPS / Cloudflare Pages |
| VPS Installer | Python / customtkinter (Windows EXE) |
| Mobile | Flutter / Dart (Parakram Manager) |

---

## Architecture

```mermaid
graph TB
    subgraph Cloudflare
        CF[CDN + Tunnel + Pages]
        W[Workers]
    end
    subgraph VPS
        NGINX --> API[FastAPI Backend]
        API --> DB[(PostgreSQL)]
        API --> RD[(Redis)]
        CQ[Celery Workers] --> RD
        CQ --> DB
    end
    subgraph Client
        FE[Next.js Frontend]
        MO[Flutter Mobile]
        WB[WhatsApp Bridge]
        VI[VPS Installer]
    end
    FE --> CF --> API
    MO --> CF --> API
    WB --> API
    VI --> API
```

---

> **Mission:** Democratize AI-powered sales infrastructure for every business on the planet.
