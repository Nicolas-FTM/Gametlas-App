# Gametlas

![Gametlas](frontend/assets/logo.png)

Gametlas: mobile app for physical video game collectors. Scan a barcode to catalog condition, purchase price, resale value (CEX), and status. Secure JWT login. Track your collection like a curator, not a spreadsheet.

## 🚀 Quick Start

```bash
# 1. Clone & setup
cp .env.example .env

# 2. Start PostgreSQL
cd infra
docker-compose up -d

# 3. Start the backend
cd ../backend
pixi install
pixi run dev
# -> http://localhost:8000/api/v1/health
# -> http://localhost:8000/docs (Swagger)

# 4. Start the frontend (new terminal)
cd ../frontend
npm install
npx expo start
```

## 📋 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Mobile app** | React Native (Expo) + TypeScript | iOS/Android client, barcode scanning |
| **Backend** | FastAPI + Uvicorn | REST API, JWT auth, business logic |
| **Database** | PostgreSQL | Users, collection, price history |
| **ORM / Migrations** | SQLAlchemy 2.0 (async) + Alembic | Schema management |
| **State (frontend)** | Zustand | Lightweight client state (session, filters) |
| **Env / packages (backend)** | pixi | Reproducible cross-platform environment |
| **Deployment** | Docker Compose (local) + PaaS (Railway/Render/Fly.io) | See `Infra/`. Kubernetes intentionally not used — see project plan. |

## 📁 Project Structure

```
├── .github/            # AI agent configs, custom instructions (not app code)
├── backend/            # FastAPI application
│   ├── app/
│   │   ├── api/v1/     # Route handlers
│   │   ├── core/       # Config, security, dependencies
│   │   ├── models/     # SQLAlchemy models
│   │   ├── schemas/    # Pydantic request/response models
│   │   ├── services/   # Business logic (EAN lookup, CEX pricing, repository)
│   │   └── db/         # DB session/engine
│   ├── alembic/        # Migrations
│   └── tests/
├── frontend/           # Expo React Native app
│   ├── app/            # Expo Router screens
│   ├── features/       # Feature-based modules (auth, games, scanner)
│   ├── shared/         # Shared components, UI, auto-generated API types
│   └── store/          # Zustand state
├── infra/
│   ├── docker-compose.yml
│   └── scripts/
├── .env.example
├── LICENSE
└── README.md
```

## 🎯 Roadmap (fases)

- [x] **Fase 0** — Setup: monorepo scaffolded, backend and frontend talk via `/health`.
- [ ] **Fase 1** — Modelo de datos completo del catálogo de juegos.
- [ ] **Fase 2** — Autenticación JWT (login/registro) end-to-end.
- [ ] **Fase 3** — CRUD manual de la colección.
- [ ] **Fase 4** — Escaneo de código de barras + lookup EAN (PriceCharting).
- [ ] **Fase 5** — Precio de mercado en CEX (botón manual, cron más adelante).
- [ ] **Fase 6** — Testing, despliegue a producción (PaaS).

## 🧪 Development

### Backend
```bash
cd backend
pixi install
pixi run dev     # start API with reload
pixi run test    # run pytest
```

### Frontend
```bash
cd frontend
npm install
npx expo start
```

## 📝 Configuration

Copy `.env.example` → `.env` at the repo root and fill in real values, especially:
- `JWT_SECRET` — generate with `python -c "import secrets; print(secrets.token_hex(32))"`
- `EXPO_PUBLIC_API_URL` — use your machine's LAN IP (not `localhost`) when testing on a physical device.

## 📄 License

TBD
