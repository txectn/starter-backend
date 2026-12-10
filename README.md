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
| Docker Desktop (optional) | Running PostgreSQL and Redis in containers |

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

## 3. Environment Variables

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
- Never use example secret values in a real environment.
- Keep your `.env` file private and never commit it to version control.
- Set `DEBUG=False` and configure production-specific settings before deployment.
- Add your frontend's actual origins to the CORS and CSRF settings when necessary.

## 4. Database, Redis and Celery Setup

This project uses PostgreSQL for permanent data storage and Redis for caching and background task messaging.

There are two ways to set up these services:

1. Docker: Run PostgreSQL and Redis in containers.
2. Local installation: Use PostgreSQL and Memurai directly on Windows.

Choose either approach according to your development environment.

### How PostgreSQL, Redis and Celery Work

Each service has a separate responsibility.

| Service | Responsibility | Example |
|---|---|---|
| PostgreSQL | Permanent database storage | Users, products, orders |
| Redis database 0 | Celery message broker | Background task messages |
| Redis database 1 | Django cache | Cached application data |
| Celery Worker | Executes background tasks | Sending emails, processing tasks |
| Celery Beat | Schedules recurring tasks | Daily metrics snapshots |

**How they work together:**

1. Django receives an API request and processes the application logic.
2. Django saves permanent data in PostgreSQL.
3. When a background task is required, Django sends the task to Celery.
4. Celery places the task message in Redis database 0.
5. A Celery Worker retrieves and executes the task.
6. Django uses Redis database 1 for caching frequently accessed data.
7. Celery Beat schedules recurring tasks and sends them to the Celery broker for execution.

Redis database 0 and database 1 are logical databases within the same Redis server, not separate Redis servers.

### Option 1: Docker Setup

Docker allows you to run PostgreSQL and Redis in isolated containers without installing these services directly on your operating system.

#### Create `compose.yaml`

Create a `compose.yaml` file in the project root directory:

```yaml
services:
  postgres:
    image: postgres:17
    container_name: starter-postgres
    restart: unless-stopped
    environment:
      POSTGRES_DB: starter_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: change-this-password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7.4-alpine
    container_name: starter-redis
    restart: unless-stopped
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

volumes:
  postgres_data:
  redis_data:
```

#### Start PostgreSQL and Redis

Start both services:

```powershell
docker compose up -d
```

Check the running containers:

```powershell
docker compose ps
```

View service logs:

```powershell
docker compose logs -f
```

Stop the services:

```powershell
docker compose down
```

The named Docker volumes preserve database and Redis data when containers are stopped or removed. To remove the volumes and their data as well, use:

```powershell
docker compose down -v
```

**Note:** The example uses PostgreSQL 17 and Redis 7.4. You can change the image versions according to your requirements.

#### Configure `.env`

If Django and Celery run directly on your computer while PostgreSQL and Redis run in Docker, use:

```env
DATABASE_URL=postgresql://postgres:change-this-password@127.0.0.1:5432/starter_db

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1
```

If Django and Celery also run inside Docker, use the service names instead:

```env
DATABASE_URL=postgresql://postgres:change-this-password@postgres:5432/starter_db

CELERY_BROKER_URL=redis://redis:6379/0
REDIS_CACHE_URL=redis://redis:6379/1
```

Docker containers communicate with each other using their service names over the Docker network.

### Option 2: Local PostgreSQL and Memurai

This approach runs PostgreSQL and Redis-compatible Memurai directly on Windows without Docker.

#### 1. PostgreSQL Setup

Install PostgreSQL and make sure its Windows service is running.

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

#### 2. Memurai Setup

Install Memurai and make sure its Windows service is running.

Memurai provides Redis-compatible functionality and can be used as the Redis server for Django caching and Celery messaging.

The default connection address is:

```text
127.0.0.1:6379
```

Check whether the Redis-compatible service is reachable:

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

#### 3. Configure `.env`

Use your local PostgreSQL credentials:

```env
DATABASE_URL=postgresql://postgres:your-password@127.0.0.1:5432/starter_db

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
REDIS_CACHE_URL=redis://127.0.0.1:6379/1
```

Replace the username, password and database name according to your local PostgreSQL configuration.

### 5. Run Django and Celery

After completing either setup option, make sure PostgreSQL and Redis are running.

#### Apply database migrations

```powershell
python manage.py migrate
```

#### Create a superuser

```powershell
python manage.py createsuperuser
```

#### Start the Django development server

```powershell
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

#### Start the Celery Worker

Open another terminal, activate the virtual environment and run:

```powershell
celery -A config worker -l INFO --pool=solo
```

The worker retrieves background tasks from Redis and executes them.

The `--pool=solo` option is useful for local Windows development.

#### Start Celery Beat

Open another terminal and run:

```powershell
celery -A config beat -l INFO
```

Celery Beat schedules recurring tasks according to the project's `CELERY_BEAT_SCHEDULE` configuration.

**Important:** Celery Worker and Celery Beat are separate processes. Both must be running for scheduled background tasks to be executed.

For production deployments, use an appropriate process manager and deployment configuration rather than relying on development terminal commands.

### JWT Token Maintenance

The SimpleJWT blacklist application stores outstanding and blacklisted refresh tokens in PostgreSQL.

To remove expired token records, run:

```powershell
python manage.py flushexpiredtokens
```

For production environments, schedule this command to run daily.

---

## AI Development Guidelines

This repository includes documentation to guide AI assistants in understanding and following the project's established architecture, coding conventions, and development workflow.

The goal is to maintain consistency across implementations so developers can easily understand, maintain and extend the codebase.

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