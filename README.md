# Sergey Sitnikov

**AI & Full-stack Engineer • Python · FastAPI · TypeScript · React**

[GitHub](https://github.com/ssrjkk) · [Telegram](https://t.me/ssrjkk) · [Bot catalogue](https://t.me/ssrjkk_bot) · [Projects hub](https://ssrjkk.github.io/) · [Русский](README.ru.md)

[Browse all 23 sites on desktop and mobile](PREVIEWS.md)

---

I build applied AI applications, APIs, integrations and full-stack products. These independent projects show architecture, implementation, tests and reproducible demos. Public showcases and simulated flows are labeled separately from running services.

[Engineering case studies](https://ssrjkk.github.io/#selected-work) · [Contact me](https://t.me/ssrjkk) · [Services and pricing (RU)](https://ssrjkk.github.io/#services)

**23 catalogue sites · 4 Telegram bots · interface previews**

## Featured projects

| Raven — self-hosted AI assistant | Noema — neuro-symbolic engineering |
| --- | --- |
| <img src="assets/shots/raven.jpg" width="420" alt="Raven — self-hosted AI assistant"> | <img src="assets/shots/noema.jpg" width="420" alt="Noema — neuro-symbolic engineering"> |
| 15 channels, coding agent with 66 tools, hybrid RAG (embeddings + BM25), a streaming gateway and MCP over stdio/HTTP. The showcase replays recorded responses, not a live personal agent. **Python, FastAPI, MCP.** [Recorded demo](https://ssrjkk.github.io/raven/) · [Docs](https://ssrjkk.github.io/raven/docs/) · [Source](https://github.com/ssrjkk/raven) | Research prototype: an LLM proposes a solution, Z3 checks contracts and a candidate runs in a sandbox. Incident-to-PR integration is not claimed production-ready. **Python, Z3, FastAPI, gRPC.** [Research demo](https://ssrjkk.github.io/noema/) · [Guide](https://github.com/ssrjkk/noema/blob/main/docs/usage-guide.md) · [Whitepaper](https://github.com/ssrjkk/noema/blob/main/docs/WHITEPAPER.md) · [Source](https://github.com/ssrjkk/noema) |

| Drafter — browser AI assistant | BotHive — self-hosted orchestration |
| --- | --- |
| <img src="assets/shots/drafter.jpg" width="420" alt="Drafter — browser AI assistant"> | <img src="assets/shots/bothive.jpg" width="420" alt="BotHive — self-hosted orchestration"> |
| Tool-use loop, code analysis and structured QA artifacts from eight AI providers. Comparing requirements works without a key; generation needs a configured provider key. **React, TypeScript, LLM API, SQLite WASM.** [Demo](https://ssrjkk.github.io/drafter/) · [Source](https://github.com/ssrjkk/drafter) | Queue-driven control plane, platform adapters, signed webhooks, trusted administrator-authored scripts and Prometheus. Public page is a showcase of the self-hosted system. **Fastify, TypeScript, React, BullMQ, Redis, Prisma.** [Showcase](https://ssrjkk.github.io/bothive/) · [API](https://github.com/ssrjkk/bothive/blob/main/docs/api.md) · [Source](https://github.com/ssrjkk/bothive) |

| Corvid CRM — full-stack workflows | Verso CMS — content and events |
| --- | --- |
| <img src="assets/shots/corvid_crm.jpg" width="420" alt="Corvid CRM — full-stack workflows"> | <img src="assets/shots/verso.jpg" width="420" alt="Verso CMS — content and events"> |
| Deals, invoices, clients, tasks and analytics. Signed Verso form webhook is checked with HMAC, creates the lead idempotently and notifies Telegram. Public showcase uses demo data, not a hosted CRM account. **Next.js, TypeScript, tRPC, Prisma.** [Showcase](https://ssrjkk.github.io/corvid_crm/) · [Source](https://github.com/ssrjkk/corvid_crm) | Headless CMS with collections, revisions, visual block editing and a transactional webhook outbox with retries. Forms connect to Corvid’s signed lead intake. Public interface is a local showcase. **Next.js, TypeScript, tRPC, Prisma, RBAC.** [Showcase](https://ssrjkk.github.io/verso/) · [Source](https://github.com/ssrjkk/verso) |

**Integration case:** Verso form → signed webhook with retry → Corvid idempotent lead creation → Telegram notification. [Corvid implementation](https://github.com/ssrjkk/corvid_crm) · [Verso delivery model](https://github.com/ssrjkk/verso).

## More products and bots

- **Wake** — React/FastAPI terminal for Lighter with a read-only Telegram bot. Demo offers eight simulated markets, candlesticks and paper trading without a wallet. [Demo](https://ssrjkk.github.io/wake/) · [Bot](https://t.me/waketrade_bot) · [Source](https://github.com/ssrjkk/wake)

- **Tippy** — USDC community economy prototype: tips, donation pages, prediction markets and a Base Mini App. The review experience is a simulation; there are no live payments. [Bot](https://t.me/tippy_on_base_bot) · [Cloudflare review demo](https://tippy-on-base.pages.dev/review/) · [Static demo](https://ssrjkk.github.io/tippy/) · [Source](https://github.com/ssrjkk/tippy-on-base)
- **Harvest** — QA stand for EVM testnets: wallet fleet, scenarios, network health and run reports. [Site](https://ssrjkk.github.io/harvest/) · [Bot](https://t.me/harvest_testnet_bot) · [Source](https://github.com/ssrjkk/harvest)
- **B2W Crypto** — Public quotes, charts, a manual portfolio and local price alerts. Telegram notifications are limited to the private pilot. [Site](https://ssrjkk.github.io/b2w-crypto-tg-bot/) · [Source](https://github.com/ssrjkk/b2w-crypto-tg-bot)
- **TT Bot** — chat-ops monitoring from Telegram: HTTP/HTTPS, SSL and TCP probes plus a dependency tree that suppresses symptom alerts, with SLA history and CSV export. [Site](https://ssrjkk.github.io/tt_bot/) · [Source](https://github.com/ssrjkk/tt_bot)
- **<3** — dating agent with screen vision, browser vision and experimental API clients. [Site](https://ssrjkk.github.io/twinby-swipe-bot/) · [Source](https://github.com/ssrjkk/twinby-swipe-bot)

## Engineering and research

- **Volley** — C++20 async HTTP load-testing core, YAML scenarios, OAuth2/mTLS/Vault, OTLP and Prometheus, plus a Python SDK. [Site](https://ssrjkk.github.io/volley/) · [Showcase](https://ssrjkk.github.io/volley/showcase/) · [Architecture](https://github.com/ssrjkk/volley/blob/main/docs/architecture.md) · [Source](https://github.com/ssrjkk/volley)

- **Agent Skills** — 153 bilingual skills, 20 hands-on project roadmaps with 87 checkpoints and 24 guides. Includes a learning library, public registry, Python CLI and SDK. [Learning library](https://ssrjkk.github.io/agent-skills/academy/library.html) · [Site](https://ssrjkk.github.io/agent-skills/) · [Registry](https://ssrjkk.github.io/agent-skills/skills_catalog.json) · [Roadmaps](https://ssrjkk.github.io/agent-skills/roadmaps.html) · [Guides](https://ssrjkk.github.io/agent-skills/guides.html) · [Source](https://github.com/ssrjkk/agent-skills)
- **Qualix** — test automation: unit, integration, API, contract, E2E and security checks. [Site](https://ssrjkk.github.io/qualix/) · [Source](https://github.com/ssrjkk/qualix)
- **QA Arsenal** — API, UI, load, DB and Kafka suites; external integrations run separately. [Site](https://ssrjkk.github.io/qa-arsenal/) · [Source](https://github.com/ssrjkk/qa-arsenal)
- **Mobius** — Android and iOS automation with Appium, pytest and device pooling. [Site](https://ssrjkk.github.io/mobius/) · [Source](https://github.com/ssrjkk/mobius)
- **Shroud** — research prototype for ML training over encrypted data with fhEVM and STARK proofs; not audited. [Site](https://ssrjkk.github.io/shroud/) · [Source](https://github.com/ssrjkk/shroud)
- **Projects hub** — public showcases, screenshots, bots and contacts in one place. [Hub](https://ssrjkk.github.io/) · [Catalogue bot](https://t.me/ssrjkk_bot) · [Source](https://github.com/ssrjkk/ssrjkk.github.io)

## Commerce

- **CORTE** — Interactive deli with 210 products, portions sold by weight, delivery rates, simulated payment failures and retries, order fulfilment and inventory. Data stays in the browser. [Demo](https://ssrjkk.github.io/corte-deli/) · [GitHub](https://github.com/ssrjkk/corte-deli)
- **Fruktovy** — fruit shop storefront: 25 items, search, cart, 3D crate builder and Telegram ordering. [Site](https://ssrjkk.github.io/fruktovy/) · [Source](https://github.com/ssrjkk/fruktovy)
- **Watix** — watch store demo with search, product pages and a cart. Sample prices; ordering and payments are disabled. [Demo](https://ssrjkk.github.io/watix-demo/)
- **Dikman’s Deli** — Website for Dikman’s Deli at Sytny Market: menu, pre-orders, office lunches and HoReCa information. [Site](https://dikmansdeli.ru/) · [Menu](https://dikmansdeli.ru/docs/dikmans-deli-menu.pdf) · [Source](https://github.com/ssrjkk/dn-s-Deli)

<details>
<summary>All documentation, changelogs and showcases</summary>

- **BotHive:** [API](https://github.com/ssrjkk/bothive/blob/main/docs/api.md) · [ADR](https://github.com/ssrjkk/bothive/blob/main/docs/adr/README.md) · [Deploy](https://github.com/ssrjkk/bothive/blob/main/docs/deployment.md)
- **Fruktovy:** [Deploy](https://github.com/ssrjkk/fruktovy/blob/main/AGENT_DEPLOY.md)
- **Raven:** [Security](https://ssrjkk.github.io/raven/security.html) · [Changelog](https://github.com/ssrjkk/raven/blob/main/CHANGELOG.md)
- **Wake:** [Whitepaper](https://github.com/ssrjkk/wake/blob/main/WHITEPAPER.md) · [Changelog](https://github.com/ssrjkk/wake/blob/main/CHANGELOG.md) · [Deploy](https://github.com/ssrjkk/wake/blob/main/docs/RAILWAY_DEPLOY.md)
- **Tippy:** [Whitepaper](https://github.com/ssrjkk/tippy-on-base/blob/main/docs/WHITEPAPER.md) · [User guide](https://github.com/ssrjkk/tippy-on-base/blob/main/docs/USER_GUIDE.md) · [Security](https://github.com/ssrjkk/tippy-on-base/blob/main/SECURITY.md)
- **Drafter:** [Changelog](https://github.com/ssrjkk/drafter/blob/main/CHANGELOG.md) · [Security](https://github.com/ssrjkk/drafter/blob/main/SECURITY.md) · [Compare requirements](https://github.com/ssrjkk/drafter#working-copies-and-project-backups)
- **Harvest:** [Docs](https://ssrjkk.github.io/harvest/docs.html) · [Demo](https://ssrjkk.github.io/harvest/demo.html) · [Changelog](https://github.com/ssrjkk/harvest/blob/main/CHANGELOG.md)
- **Shroud:** [Protocol](https://ssrjkk.github.io/shroud/protocol.html) · [Security](https://ssrjkk.github.io/shroud/security.html) · [User guide](https://github.com/ssrjkk/shroud/blob/main/USER_GUIDE.md)
- **Agent Skills:** [Architecture](https://github.com/ssrjkk/agent-skills/blob/main/docs/ARCHITECTURE.md)
- **Qualix:** [ADR](https://github.com/ssrjkk/qualix/blob/main/docs/adr/README.md) · [Changelog](https://github.com/ssrjkk/qualix/blob/main/CHANGELOG.md)
- **Mobius:** [Usage](https://github.com/ssrjkk/mobius/blob/main/docs/USAGE.md) · [Changelog](https://github.com/ssrjkk/mobius/blob/main/CHANGELOG.md)
- **B2W Crypto:** [Architecture](https://github.com/ssrjkk/b2w-crypto-tg-bot/blob/main/docs/architecture.md) · [Pilot deployment](https://github.com/ssrjkk/b2w-crypto-tg-bot/blob/main/docs/pilot-deployment.md)
- **TT Bot:** [Architecture](https://github.com/ssrjkk/tt_bot/blob/main/ARCHITECTURE.md)
- **<3:** [Integration guide](https://github.com/ssrjkk/twinby-swipe-bot/blob/main/AGENT_INTEGRATION_GUIDE.md) · [Security](https://github.com/ssrjkk/twinby-swipe-bot/blob/main/SECURITY.md)
- **Verso:** [Decisions](https://github.com/ssrjkk/verso/blob/main/docs/DECISIONS.md) · [Deploy](https://github.com/ssrjkk/verso/blob/main/docs/DEPLOYMENT.md)

- **QA Arsenal:** [Quick Start](https://github.com/ssrjkk/qa-arsenal#quick-start)
- **Corvid CRM:** [Русская документация](https://github.com/ssrjkk/corvid_crm/blob/main/README.ru.md)
- **Projects hub:** [Bot docs](https://github.com/ssrjkk/ssrjkk.github.io/blob/main/bot/README.md)

</details>

## Telegram

[@ssrjkk_bot](https://t.me/ssrjkk_bot) · [@waketrade_bot](https://t.me/waketrade_bot) · [@tippy_on_base_bot](https://t.me/tippy_on_base_bot) · [@harvest_testnet_bot](https://t.me/harvest_testnet_bot)

## Stack and contact

Python · TypeScript · Go · Rust · C++ · Solidity · FastAPI · aiogram · React · Node.js · PostgreSQL · Redis · Kafka · Docker · Kubernetes · GitHub Actions · Playwright · pytest · Prometheus

[GitHub](https://github.com/ssrjkk) · [Telegram](https://t.me/ssrjkk) · [Email](mailto:ray013lefe@gmail.com)

<details>
<summary>Other channels</summary>

[B2W Main](https://t.me/b2wmain) · [B2W Shitpost](https://t.me/+zxyfRXblOINkNjNi)

</details>

**Made by [ssrjkk](https://github.com/ssrjkk).**
