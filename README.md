<!-- # Django Backend Starter Template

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

License information has not yet been specified. -->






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
| Redis or Memurai | Caching and Celery message broker |
| Git | Version control |
| Docker Desktop (optional) | Running the entire application in containers |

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

There are two ways to run the project:

- **Option 1 — Traditional Setup:** Install and run PostgreSQL, Redis/Memurai, Django, and Celery separately.
- **Option 2 — Docker Setup:** Run the entire application stack using Docker Compose.

Choose one approach according to your development environment.

### Understanding PostgreSQL, Redis and Celery

Before configuring the services, understand their responsibilities.

| Service | Responsibility | Example |
|---|---|---|
| PostgreSQL | Permanent data storage | Users, products, orders |
| Redis database 0 | Celery message broker | Background task messages |
| Redis database 1 | Django cache | Cached application data |
| Celery Worker | Executes background tasks | Sending emails, processing tasks |
| Celery Beat | Schedules recurring tasks | Daily metrics snapshots |

**How they work together:**

1. Django receives an API request and processes the application logic.
2. Django stores permanent data in PostgreSQL.
3. When a background task is required, Django sends the task to Celery.
4. Celery sends the task message to Redis database 0.
5. A Celery Worker retrieves and executes the task.
6. Django uses Redis database 1 for caching frequently accessed data.
7. Celery Beat schedules recurring tasks and sends them to the Celery broker for execution.

Redis database 0 and database 1 are logical databases within the same Redis server, not separate Redis servers.

---

# Option 1: Traditional Setup

In this approach, PostgreSQL and Redis run as separately installed services on your operating system. Django, Celery Worker, and Celery Beat run as local Python processes.

On Windows, you can use Memurai as a Redis-compatible server.

### 1. PostgreSQL Setup

Install PostgreSQL and make sure its service is running.

Create a database using pgAdmin or the PostgreSQL command-line utility.

Connect to PostgreSQL:

```powershell
psql -U postgres
```

Create a database:

```sql
CREATE DATABASE starter_db;
```

Exit PostgreSQL:

```sql
\q
```

Remember your PostgreSQL username, password, and database name. You will need them in your environment configuration.

### 2. Redis Setup

Install Redis on your operating system.

For Windows development, you can use [Memurai](https://www.memurai.com/) as a Redis-compatible server.

Make sure the Redis or Memurai service is running.

The default connection address is:

```text
127.0.0.1:6379
```

Check whether the service is reachable:

```powershell
Test-NetConnection 127.0.0.1 -Port 6379
```

If you have a compatible Redis CLI installed, you can also test the connection:

```powershell
redis-cli ping
```

Expected response:

```text
PONG
```

### 3. Environment Variables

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

Configure your local PostgreSQL and Redis connection details:

```env
# Database
DATABASE_URL=postgresql://postgres:your-password@127.0.0.1:5432/starter_db

# Redis
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1
```

Keep the remaining Django, CORS, CSRF, and JWT environment variables configured as described in `.env.example`.

### 4. Run Database Migrations

Make sure PostgreSQL is running and the configured database exists.

Run:

```powershell
python manage.py migrate
```

### 5. Create a Superuser

```powershell
python manage.py createsuperuser
```

### 6. Run Django

Start the development server:

```powershell
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

### 7. Run Celery Worker

Open another terminal, activate the virtual environment, and run:

```powershell
celery -A config worker -l INFO --pool=solo
```

The Celery Worker retrieves background tasks from Redis and executes them.

The `--pool=solo` option is useful for local Windows development.

### 8. Run Celery Beat

Open another terminal, activate the virtual environment, and run:

```powershell
celery -A config beat -l INFO
```

Celery Beat schedules recurring tasks according to the project's `CELERY_BEAT_SCHEDULE` configuration.

**Important:** Celery Worker and Celery Beat are separate processes. Both must be running for scheduled background tasks to be executed.

---

# Option 2: Full Docker Setup

Docker allows you to run the entire application stack in containers without installing PostgreSQL, Redis, or other infrastructure services directly on your operating system.

In this approach, Docker Compose manages:

- PostgreSQL
- Redis
- Django
- Celery Worker
- Celery Beat

You only need Docker Desktop installed and running.

### 1. Create `Dockerfile`

Create a `Dockerfile` in the project root directory:

```dockerfile
FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

This Dockerfile creates the Python environment, installs dependencies, copies the project files, and starts Django using Gunicorn.

### 2. Create `.dockerignore`

Create a `.dockerignore` file in the project root:

```text
venv/
.venv/
env/

__pycache__/
*.py[cod]

.git/
.gitignore

.env
.env.*

.pytest_cache/
.mypy_cache/

staticfiles/
media/
logs/

*.log
```

This prevents unnecessary files and local secrets from being copied into the Docker image.

### 3. Create `compose.yaml`

Create a `compose.yaml` file in the project root:

```yaml
services:

  # PostgreSQL database
  postgres:
    image: postgres:17
    restart: unless-stopped
    environment:
      POSTGRES_DB: starter_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d starter_db"]
      interval: 5s
      timeout: 5s
      retries: 5

  # Redis server
  redis:
    image: redis:7.4-alpine
    restart: unless-stopped
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

  # Django application
  web:
    build: .
    restart: unless-stopped
    command: >
      sh -c "python manage.py migrate &&
             gunicorn config.wsgi:application --bind 0.0.0.0:8000"
    env_file:
      - .env
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # Celery worker
  celery_worker:
    build: .
    restart: unless-stopped
    command: celery -A config worker -l INFO
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # Celery Beat
  celery_beat:
    build: .
    restart: unless-stopped
    command: celery -A config beat -l INFO
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

volumes:
  postgres_data:
  redis_data:
```

The services communicate through Docker's internal network using their service names.

### 4. Configure `.env`

For Docker, PostgreSQL and Redis connection URLs must use their Docker service names instead of `127.0.0.1`.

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
ALLOWED_HOSTS=127.0.0.1,localhost,web

# ==========================================================
# Database
# ==========================================================
POSTGRES_PASSWORD=change-this-password

DATABASE_URL=postgresql://postgres:change-this-password@postgres:5432/starter_db

# ==========================================================
# Redis
# ==========================================================
CELERY_BROKER_URL=redis://redis:6379/0
REDIS_CACHE_URL=redis://redis:6379/1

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

Make sure the PostgreSQL password in `POSTGRES_PASSWORD` matches the password in `DATABASE_URL`.

Use strong, unique secrets instead of the example values.

### 5. Build and Start All Services

Run:

```powershell
docker compose up -d --build
```

Docker will build the Django image and start PostgreSQL, Redis, Django, Celery Worker, and Celery Beat.

The Django application will be available at:

```text
http://localhost:8000/
```

### 6. Check Running Services

```powershell
docker compose ps
```

View logs for all services:

```powershell
docker compose logs -f
```

View logs for a specific service:

```powershell
docker compose logs -f web
```

```powershell
docker compose logs -f celery_worker
```

```powershell
docker compose logs -f celery_beat
```

### 7. Create a Superuser

Run:

```powershell
docker compose exec web python manage.py createsuperuser
```

### 8. Stop the Services

Stop the containers:

```powershell
docker compose down
```

The named volumes preserve PostgreSQL and Redis data.

To remove containers and their stored data:

```powershell
docker compose down -v
```

**Warning:** The `-v` option deletes the persistent database and Redis volumes.

---

## JWT Token Maintenance

The SimpleJWT blacklist application stores outstanding and blacklisted refresh tokens in PostgreSQL.

To remove expired token records, run:

**Traditional setup:**

```powershell
python manage.py flushexpiredtokens
```

**Docker setup:**

```powershell
docker compose exec web python manage.py flushexpiredtokens
```

For production environments, schedule this command to run daily.

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

The goal is to maintain consistency across implementations so developers can easily understand, maintain, and extend the codebase.

### Core Principles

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