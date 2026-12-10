# Django Backend Starter Template

A reusable Django REST Framework backend starter template designed to serve as the foundation for multiple website projects.

It provides a consistent project structure, reusable configurations, and standardized development guidelines to make backend development easier to understand, maintain, and extend. 

## Features

- **Reusable Architecture:** A common foundation for different website backends.
- **Modular Settings:** Organized Django configuration.
- **REST API:** Preconfigured Django REST Framework.
- **JWT Authentication:** SimpleJWT integration.
- **Database:** Environment-based database configuration.
- **Caching:** Redis integration.
- **Background Tasks:** Celery configuration.
- **Admin Dashboard:** Django Unfold integration.
- **Static Files:** WhiteNoise integration.
- **AI Development Guidelines:** Instructions for AI assistants to follow established project patterns and conventions.

---

# Getting Started

## 1. Requirements

Before getting started, make sure you have the following installed:

| Requirement | Purpose |
|---|---|
| Python 3.12+ | Backend development |
| pip | Package installation |
| PostgreSQL | Primary database |
| Redis | Caching and Celery message broker |
| Git | Version control |

## 2. Installation

### Clone the repository

```bash
git clone https://github.com/txectn/starter-backend.git
```

Navigate into the project directory:

```bash
cd <project-directory>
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

Create a `.env` file in the backend root directory.

Configure the required environment variables.

Example:

```env
# Environment
ENV=development

# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# Database
DATABASE_URL=postgresql://username:password@localhost:5432/database_name

# Redis
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000
CORS_ALLOW_CREDENTIALS=True

# CSRF
CSRF_TRUSTED_ORIGINS=http://localhost:3000

# JWT
ACCESS_TOKEN_LIFETIME_DAYS=30
REFRESH_TOKEN_LIFETIME_DAYS=1
ROTATE_REFRESH_TOKENS=False
BLACKLIST_AFTER_ROTATION=False
AUTH_HEADER_TYPES=Bearer
```

Replace the example values with your actual configuration.

**Important:** Never commit your `.env` file or expose secret credentials in version control.

### Database migration

Make sure PostgreSQL is running and the configured database exists.

Run migrations:

```bash
python manage.py migrate
```

### Create a superuser

```bash
python manage.py createsuperuser
```

### Run the development server

```bash
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

The goal is to maintain consistency across implementations so that developers can easily understand, maintain, and extend the codebase.

**Core principle:** AI assistants should follow the project's established patterns instead of introducing unfamiliar approaches without approval.

*Detailed AI development guidelines and workflows will be documented here.*

---

## License

...