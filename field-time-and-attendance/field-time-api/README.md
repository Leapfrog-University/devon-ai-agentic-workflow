# field-time-api

NestJS backend for the Field Time & Attendance system.

## Prerequisites

- Node.js 18+
- PostgreSQL 15+
- npm 9+

## Setup

```bash
# 1. Copy environment file
cp .env.example .env
# Edit .env and set your DATABASE_* values

# 2. Install dependencies
npm install

# 3. Run database migrations
npm run migration:run

# 4. Start the development server
npm run start:dev
```

The API starts on `http://localhost:3000` by default.

## Available endpoints

- `GET /health` — health check
- `GET /api/docs` — Swagger UI

## Scripts

| Command | Description |
|---------|-------------|
| `npm run start:dev` | Start in watch mode |
| `npm run build` | Compile TypeScript |
| `npm run test` | Run unit tests |
| `npm run test:cov` | Run tests with coverage |
| `npm run lint` | Run ESLint |
| `npm run migration:run` | Run pending migrations |
| `npm run migration:generate` | Generate migration from entities |
| `npm run migration:revert` | Revert last migration |

## Environment variables

See `.env.example` for all required variables.

| Variable | Description |
|----------|-------------|
| `DATABASE_HOST` | PostgreSQL host |
| `DATABASE_PORT` | PostgreSQL port (default 5432) |
| `DATABASE_USER` | PostgreSQL username |
| `DATABASE_PASSWORD` | PostgreSQL password |
| `DATABASE_NAME` | Database name |
| `DATABASE_SCHEMA` | Schema name (default public) |
| `JWT_SECRET` | JWT signing secret |
| `JWT_REFRESH_SECRET` | JWT refresh token secret |
| `PORT` | API port (default 3000) |
| `NODE_ENV` | Environment (development/production) |
