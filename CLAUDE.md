# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run development server (with hot reload)
python run.py

# Or directly with uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Environment Variables

- `DEBUG` - Enable debug mode (default: false, but set to true in config)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 8000)
- `DATABASE_URL` - Database connection string (default: sqlite+aiosqlite:///./do.db)
- `JWT_SECRET` - JWT secret key (must change in production)

## Architecture

This is a **layered Python backend API** using **Litestar** framework with async SQLAlchemy.

### Layer Structure

```
Controllers (HTTP handlers)
    ↓
Services (business logic)
    ↓
Repositories (data access via advanced-alchemy)
    ↓
Models (SQLAlchemy ORM)
```

### Key Directories

- `app/controllers/` - Route handlers using Litestar `Controller` class
- `app/services/` - Business logic; inherit from `BaseService[T]` with repository injection
- `app/repositories/` - Data access; use `SQLAlchemyAsyncRepository[T]` from advanced-alchemy
- `app/models/` - SQLAlchemy models; inherit from `UUIDAuditBase` (UUID + timestamps) or alternatives in `models/base.py`
- `app/schemas/` - Request/response DTOs using msgspec `Struct` (not Pydantic)
- `app/dependencies/` - Litestar dependency injection setup

### Tech Stack

- **Framework**: Litestar (ASGI)
- **ORM**: SQLAlchemy (async) with advanced-alchemy extensions
- **Schemas**: msgspec Struct (for validation/serialization)
- **Auth**: JWT via `litestar.security.jwt.JWTAuth`
- **Server**: Uvicorn

### Adding New Features

1. **Model**: Create in `app/models/`, inherit from `UUIDAuditBase`, register in `__init__.py`
2. **Repository**: Create in `app/repositories/`, inherit from `SQLAlchemyAsyncRepository[YourModel]`
3. **Service**: Create in `app/services/`, inherit from `BaseService[YourModel]`
4. **Schemas**: Create request/response Structs in `app/schemas/`
5. **Controller**: Create in `app/controllers/`, register in `app/main.py` route_handlers

### JWT Auth

Protected routes require valid JWT. Exclusions configured in `app/dependencies/auth.py` via regex patterns. Current exclusions: `/`, `/health`, `/auth/register`, `/auth/login`, `/auth/refresh`, `/schema*`

## API Endpoints

- `GET /` - Welcome
- `GET /health` - Health check
- `POST /auth/register` - Register user
- `POST /auth/login` - Login (returns access + refresh tokens)
- `POST /auth/refresh` - Refresh tokens
- `GET /auth/me` - Current user (protected)
- `GET /schema` - OpenAPI docs
