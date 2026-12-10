# Django Backend Starter Template

A reusable Django REST Framework backend starter template designed to serve as the foundation for multiple website projects.

It provides a consistent project structure, reusable configurations, and standardized development guidelines to make backend development easier to understand, maintain, and extend.

## Features

- **Reusable Architecture:** A common foundation for different website backends.
- **Modular Settings:** Organized Django configuration with separate settings modules.
- **REST API:** Preconfigured Django REST Framework.
- **JWT Authentication:** SimpleJWT integration with access and refresh tokens.
- **Token Security:** Refresh-token rotation, blacklisting, and password-change token revocation.
- **Database:** Environment-based PostgreSQL configuration.
- **Caching:** Redis integration for application caching.
- **Background Tasks:** Celery integration with Redis as the message broker.
- **Admin Dashboard:** Django Unfold integration for an improved admin interface.
- **Static Files:** WhiteNoise integration for static file serving.
- **File Management:** Automatic cleanup of files associated with deleted or replaced model instances using `django-cleanup`.
- **CORS and CSRF:** Environment-based cross-origin and CSRF configuration.
- **AI Development Guidelines:** Instructions for AI assistants to follow established project patterns and conventions.

---

# Getting Started

## 1. Requirements

Before getting started, make sure you have the following installed:

| Requirement | Purpose |
|---|---|
| Python 3.12+ | Backend development |
| pip | Python package installation |
| PostgreSQL | Primary database |
| Redis | Caching and Celery message broker |
| Git | Version control |

Make sure your installed Python version is supported by the project's dependencies.

## 2. Installation

### Clone the repository

```bash
git clone https://github.com/txectn/starter-backend.git
```

Navigate into the project directory:

```bash
cd starter-backend
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Install dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## 3. Setup

### Environment variables

Create a `.env` file in the project root directory.

You can use the provided `.env.example` file as a starting point.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Open the `.env` file and configure the values according to your environment.

Example:

```env
# ==========================================================
# Environment
# ==========================================================
ENV=development

# ==========================================================
# Django
# ==========================================================
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# ==========================================================
# Database
# ==========================================================
DATABASE_URL=postgresql://username:password@localhost:5432/database_name

# ==========================================================
# Redis
# ==========================================================
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1

# ==========================================================
# CORS
# ==========================================================
CORS_ALLOWED_ORIGINS=http://localhost:3000
CORS_ALLOW_CREDENTIALS=True

# ==========================================================
# CSRF
# ==========================================================
CSRF_TRUSTED_ORIGINS=http://localhost:3000

# ==========================================================
# JWT
# ==========================================================
JWT_SIGNING_KEY=your-separate-jwt-signing-key

ACCESS_TOKEN_LIFETIME_MINUTES=15
REFRESH_TOKEN_LIFETIME_DAYS=7

ROTATE_REFRESH_TOKENS=True
BLACKLIST_AFTER_ROTATION=True
CHECK_REVOKE_TOKEN=True

AUTH_HEADER_TYPES=Bearer
```

Replace the example values with your actual configuration.

**Important security considerations:**

- Generate a strong, unique `SECRET_KEY` for Django.
- Generate a separate strong `JWT_SIGNING_KEY` for JWT signing.
- Never use the example secret values in a real environment.
- Keep your `.env` file private and never commit it to version control.
- Set `DEBUG=False` and configure production-specific settings before deployment.
- Add your frontend's actual origins to the CORS and CSRF settings when necessary.

### Database migration

Make sure PostgreSQL is running and the configured database exists.

Run the database migrations:

```bash
python manage.py migrate
```

This also creates the database tables required by SimpleJWT's token blacklist application.

### Create a superuser

Create an administrator account:

```bash
python manage.py createsuperuser
```

### Run the development server

Start the Django development server:

```bash
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

### JWT token maintenance

The SimpleJWT blacklist application stores outstanding and blacklisted refresh tokens.

To remove expired token records, run:

```bash
python manage.py flushexpiredtokens
```

For production environments, schedule this command to run daily.

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

The goal is to maintain consistency across implementations so developers can easily understand, maintain, and extend the codebase.

### Core principles

- **Follow Existing Architecture:** AI assistants should follow the project's established structure and conventions.
- **Use Official Documentation:** Prefer official Django and third-party package documentation when implementing features.
- **Avoid Unnecessary Dependencies:** Do not introduce additional packages without approval.
- **Explain Architectural Decisions:** Explain non-obvious logic and architectural choices before implementing them.
- **Maintain Consistency:** Reuse existing patterns instead of introducing unfamiliar approaches.
- **Request Approval:** Get approval before making significant structural changes or introducing new technologies.

Detailed AI development guidelines and workflows will be documented here.

---

## License

License information has not yet been specified.