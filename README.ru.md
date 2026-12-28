# Сергей Ситников

> **Языки:** [English](README.md) · [Русский](README.ru.md)

**AI & Fullstack-инженер • Python · FastAPI · TypeScript · React**

Разрабатываю прикладные AI-системы, API, интеграции и fullstack-продукты. В самостоятельных проектах показываю архитектуру, код, тесты и воспроизводимые демо. Витрины и симуляции явно отделены от работающих сервисов.

[Инженерные кейсы](https://ssrjkk.github.io/#selected-work) · [Связаться](https://t.me/ssrjkk) · [Услуги и стоимость](https://ssrjkk.github.io/#services)

[GitHub](https://github.com/ssrjkk) · [Telegram](https://t.me/ssrjkk) · [Каталог-бот](https://t.me/ssrjkk_bot) · [Хаб проектов](https://ssrjkk.github.io/)

23 сайта в каталоге, 4 Telegram-бота. [Галерея интерфейсов на компьютере и телефоне](PREVIEWS.md).

## Главные проекты

| Raven — self-hosted AI-ассистент | Noema — нейросимвольная инженерия |
| --- | --- |
| <img src="assets/shots/raven.jpg" width="420" alt="Raven — self-hosted AI-ассистент"> | <img src="assets/shots/noema.jpg" width="420" alt="Noema — нейросимвольная инженерия"> |
| 15 каналов, агент с 66 инструментами, гибридный RAG (embeddings + BM25), потоковый шлюз и MCP по stdio/HTTP. Витрина воспроизводит записанные ответы, это не подключённый персональный агент. **Python, FastAPI, MCP.** [Демо обмена](https://ssrjkk.github.io/raven/) · [Доки](https://ssrjkk.github.io/raven/docs/) · [Код](https://github.com/ssrjkk/raven) | Исследовательский прототип: LLM предлагает решение, Z3 проверяет контракт, кандидат запускается в песочнице. Интеграция incident-to-PR не заявлена как готовая к production. **Python, Z3, FastAPI, gRPC.** [Демо](https://ssrjkk.github.io/noema/) · [Руководство](https://github.com/ssrjkk/noema/blob/main/docs/usage-guide.md) · [Код](https://github.com/ssrjkk/noema) |

| Drafter — браузерный AI-ассистент | BotHive — self-hosted оркестрация |
| --- | --- |
| <img src="assets/shots/drafter.jpg" width="420" alt="Drafter — браузерный AI-ассистент"> | <img src="assets/shots/bothive.jpg" width="420" alt="BotHive — self-hosted оркестрация"> |
| Агентный цикл, анализ кода и структурированные QA-артефакты с восемью LLM-провайдерами. Сравнение требований доступно без ключа; генерация требует ключ провайдера. **React, TypeScript, LLM API, SQLite WASM.** [Демо](https://ssrjkk.github.io/drafter/) · [Код](https://github.com/ssrjkk/drafter) | Управление ботами через очередь, адаптеры платформ, подписанные вебхуки, доверенные сценарии администратора и метрики Prometheus. Публичная страница — витрина self-hosted системы. **Fastify, TypeScript, React, BullMQ, Redis, Prisma.** [Витрина](https://ssrjkk.github.io/bothive/) · [API](https://github.com/ssrjkk/bothive/blob/main/docs/api.md) · [Код](https://github.com/ssrjkk/bothive) |

| Corvid CRM — fullstack-процессы | Verso CMS — контент и события |
| --- | --- |
| <img src="assets/shots/corvid_crm.jpg" width="420" alt="Corvid CRM — fullstack-процессы"> | <img src="assets/shots/verso.jpg" width="420" alt="Verso CMS — контент и события"> |
| Сделки, счета, клиенты, задачи и аналитика. Подписанный вебхук формы Verso проверяется по HMAC, идемпотентно создаёт лид и уведомляет Telegram. Витрина с демоданными, не облачная CRM. **Next.js, TypeScript, tRPC, Prisma.** [Витрина](https://ssrjkk.github.io/corvid_crm/) · [Код](https://github.com/ssrjkk/corvid_crm) | Headless CMS с коллекциями, версиями, блочным редактором и транзакционным outbox вебхуков с повторами. Формы связаны с подписанным входящим webhook в Corvid. Публичная витрина локальная. **Next.js, TypeScript, tRPC, Prisma, RBAC.** [Витрина](https://ssrjkk.github.io/verso/) · [Код](https://github.com/ssrjkk/verso) |

**Сквозная интеграция:** форма Verso → подписанный вебхук с повторами → идемпотентное создание лида Corvid → уведомление в Telegram. [Реализация Corvid](https://github.com/ssrjkk/corvid_crm) · [Модель доставки Verso](https://github.com/ssrjkk/verso).

## Другие продукты и боты

- **Wake** — терминал Lighter на React и FastAPI, Telegram-бот в режиме чтения; демо восьми учебных рынков, свечи и виртуальные сделки без кошелька. [Демо](https://ssrjkk.github.io/wake/) · [Бот](https://t.me/waketrade_bot) · [Код](https://github.com/ssrjkk/wake)

- **Tippy** — прототип USDC-экономики в Telegram: чаевые, донаты, рынки и Base Mini App. Review-демо работает в режиме симуляции, без реальных платежей. [Бот](https://t.me/tippy_on_base_bot) · [Cloudflare review-демо](https://tippy-on-base.pages.dev/review/) · [Статическое демо](https://ssrjkk.github.io/tippy/) · [Код](https://github.com/ssrjkk/tippy-on-base)
- **Harvest** — QA-стенд для EVM-тестнетов. [Сайт](https://ssrjkk.github.io/harvest/) · [Бот](https://t.me/harvest_testnet_bot) · [Код](https://github.com/ssrjkk/harvest)
- **B2W Crypto** — Публичные котировки, графики, ручной портфель и локальные алерты. Telegram-уведомления предусмотрены в закрытом пилоте. [Сайт](https://ssrjkk.github.io/b2w-crypto-tg-bot/) · [Код](https://github.com/ssrjkk/b2w-crypto-tg-bot)
- **TT Bot** — чат-ops мониторинг из Telegram: HTTP/SSL/TCP-пробы и дерево зависимостей с подавлением симптомных алертов. [Сайт](https://ssrjkk.github.io/tt_bot/) · [Код](https://github.com/ssrjkk/tt_bot)
- **<3** — дейтинг-агент с UI/web vision и экспериментальными API-адаптерами. [Сайт](https://ssrjkk.github.io/twinby-swipe-bot/) · [Код](https://github.com/ssrjkk/twinby-swipe-bot)

## Инженерия и исследования

- **Volley** — C++20 async core для HTTP-нагрузки, YAML-сценарии, OAuth2/mTLS/Vault, OTLP и Prometheus, Python SDK. [Витрина](https://ssrjkk.github.io/volley/) · [Showcase](https://ssrjkk.github.io/volley/showcase/) · [Код](https://github.com/ssrjkk/volley)

- **Agent Skills** — 153 навыка на русском и английском, 20 сквозных проектов с 87 этапами и 24 гайда. Есть учебная библиотека, публичный реестр и Python CLI/SDK. [Учебная библиотека](https://ssrjkk.github.io/agent-skills/academy/library.ru.html) · [Сайт](https://ssrjkk.github.io/agent-skills/) · [Код](https://github.com/ssrjkk/agent-skills)
- **Qualix** — автоматизация тестирования: unit, integration, API, contract, E2E и security. [Сайт](https://ssrjkk.github.io/qualix/) · [Код](https://github.com/ssrjkk/qualix)
- **QA Arsenal** — API/UI/load/DB/Kafka наборы, внешние интеграции отдельно. [Сайт](https://ssrjkk.github.io/qa-arsenal/) · [Код](https://github.com/ssrjkk/qa-arsenal)
- **Mobius** — Android/iOS автоматизация на Appium и pytest. [Сайт](https://ssrjkk.github.io/mobius/) · [Код](https://github.com/ssrjkk/mobius)
- **Shroud** — исследовательский прототип ML над зашифрованными данными; не аудирован. [Сайт](https://ssrjkk.github.io/shroud/) · [Код](https://github.com/ssrjkk/shroud)
- **Хаб проектов** — все сайты, скриншоты, боты и контакты. [Хаб](https://ssrjkk.github.io/) · [Код](https://github.com/ssrjkk/ssrjkk.github.io)

## Коммерция

- **CORTE** — Демо магазина деликатесов с 210 товарами. Выберите вес порции и доставку, проверьте отказ и повтор оплаты, соберите заказ или верните товар на склад. Все операции выполняются в браузере без реальных платежей. [Demo](https://ssrjkk.github.io/corte-deli/) · [GitHub](https://github.com/ssrjkk/corte-deli)
- **Фруктовая лавка** — витрина фруктов и овощей в Санкт-Петербурге: 25 позиций, поиск, корзина и заказ в Telegram. [Сайт](https://ssrjkk.github.io/fruktovy/) · [Код](https://github.com/ssrjkk/fruktovy)
- **Watix** — демо магазина часов: каталог, поиск и корзина. Цены тестовые, заказ и оплата отключены. [Демо](https://ssrjkk.github.io/watix-demo/)

- **Дикман’s Deli** — сайт кухни на Сытном рынке: меню, предзаказ, офисные обеды и условия для HoReCa. [Сайт](https://dikmansdeli.ru/) · [Меню](https://dikmansdeli.ru/docs/dikmans-deli-menu.pdf) · [Код](https://github.com/ssrjkk/dn-s-Deli)

<details>
<summary>Документация, changelog и showcase</summary>

- **Raven:** [Security](https://ssrjkk.github.io/raven/security.html) · [Changelog](https://github.com/ssrjkk/raven/blob/main/CHANGELOG.md)
- **Noema:** [Guide](https://github.com/ssrjkk/noema/blob/main/docs/usage-guide.md) · [Whitepaper](https://github.com/ssrjkk/noema/blob/main/docs/WHITEPAPER.md)
- **Wake:** [Whitepaper](https://github.com/ssrjkk/wake/blob/main/WHITEPAPER.md) · [Deploy](https://github.com/ssrjkk/wake/blob/main/docs/RAILWAY_DEPLOY.md)
- **Tippy:** [Whitepaper](https://github.com/ssrjkk/tippy-on-base/blob/main/docs/WHITEPAPER.md) · [User guide](https://github.com/ssrjkk/tippy-on-base/blob/main/docs/USER_GUIDE.md)
- **BotHive:** [API](https://github.com/ssrjkk/bothive/blob/main/docs/api.md) · [Deploy](https://github.com/ssrjkk/bothive/blob/main/docs/deployment.md)
- **Shroud:** [Protocol](https://ssrjkk.github.io/shroud/protocol.html) · [Security](https://ssrjkk.github.io/shroud/security.html)
- **Agent Skills:** [Architecture](https://github.com/ssrjkk/agent-skills/blob/main/docs/ARCHITECTURE.md)
- **Mobius:** [Usage](https://github.com/ssrjkk/mobius/blob/main/docs/USAGE.md)
- **Verso:** [Decisions](https://github.com/ssrjkk/verso/blob/main/docs/DECISIONS.md) · [Deploy](https://github.com/ssrjkk/verso/blob/main/docs/DEPLOYMENT.md)

- **Drafter:** [Сравнение требований](https://github.com/ssrjkk/drafter#working-copies-and-project-backups)
- **QA Arsenal:** [Быстрый старт](https://github.com/ssrjkk/qa-arsenal#quick-start)
- **Corvid CRM:** [Русская документация](https://github.com/ssrjkk/corvid_crm/blob/main/README.ru.md)
- **Бот каталога:** [Документация](https://github.com/ssrjkk/ssrjkk.github.io/blob/main/bot/README.md)

</details>

## Telegram

[@ssrjkk_bot](https://t.me/ssrjkk_bot) · [@waketrade_bot](https://t.me/waketrade_bot) · [@tippy_on_base_bot](https://t.me/tippy_on_base_bot) · [@harvest_testnet_bot](https://t.me/harvest_testnet_bot)

## Стек и контакты

Python · TypeScript · Go · Rust · C++ · Solidity · FastAPI · aiogram · React · Node.js · PostgreSQL · Redis · Kafka · Docker · Kubernetes · GitHub Actions · Playwright · pytest · Prometheus

[GitHub](https://github.com/ssrjkk) · [Telegram](https://t.me/ssrjkk) · [Email](mailto:ray013lefe@gmail.com)

**Сделано [ssrjkk](https://github.com/ssrjkk).**
