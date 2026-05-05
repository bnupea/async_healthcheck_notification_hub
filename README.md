# 🚀 Async Health Check & Notification Hub

[![CI Pipeline](https://github.com/your-username/async_healthcheck_notification/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/async_healthcheck_notification/actions)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type checked: pyright](https://img.shields.io/badge/type%20checked-pyright-blue.svg)](https://github.com/microsoft/pyright)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An asynchronous service health monitoring system with automated notifications. Built with FastAPI using modern Python 3.12+ async/await patterns.

[web:82][web:85][web:87]

---

## ✨ Features

- ⚡ **Async Health Checks**: Non-blocking HTTP requests using `httpx.AsyncClient`
- 🔔 **Smart Notifications**: Extensible notification system (Email, Webhooks, Telegram)
- 🎯 **Background Tasks**: Health checks executed in background via FastAPI BackgroundTasks
- 🛡️ **Strong Typing**: Full Pydantic v2 and type hints support
- 📊 **Configurable Intervals**: Each service can have custom check intervals
- 🧪 **100% Test Coverage**: Pytest + RESPX for mocking external requests
- 🚀 **CI/CD Ready**: GitHub Actions with linting (Ruff) and type checking (Pyright)

---

## 🏗️ Architecture
app/
├── api/ # API endpoints
│ └── monitoring.py # Monitoring routers
├── core/ # Configuration
│ └── config.py # Pydantic Settings
├── domain/ # Domain interfaces
│ └── interfaces.py # Abstract classes for services
├── schemas/ # Pydantic models
│ ├── healthcheck.py # ServiceTarget, HealthCheckResponse
│ └── notification.py # NotificationPayload
├── services/ # Business logic
│ ├── healthcheck.py # HealthCheckService
│ ├── notifications.py # Email/Webhook services
│ └── notification_manager.py
└── main.py # FastAPI entry point

text

[web:82][web:88][web:91]

---

## 🚀 Quick Start

### Requirements

- Python 3.12+
- pip or poetry

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/async_healthcheck_notification.git
cd async_healthcheck_notification

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # for Linux/Mac
.venv\Scripts\Activate.ps1  # for Windows

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
# App Settings
APP_NAME="Async Health Check Hub"
DEBUG=false

# Redis Settings
REDIS__HOST=localhost
REDIS__PORT=6379
REDIS__DB=0

# HTTPX Timeouts (seconds)
HTTPX__TIMEOUT=10
HTTPX__CONNECT_TIMEOUT=5
HTTPX__READ_TIMEOUT=10
HTTPX__WRITE_TIMEOUT=5
```

[web:82][web:85]

---

## 💻 Usage

### Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API documentation available at: http://127.0.0.1:8000/docs

### API Examples

#### Add Service to Monitoring (Async)

```bash
curl -X POST "http://127.0.0.1:8000/monitoring/check" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Google API",
    "url": "https://www.google.com",
    "interval": 30,
    "expected_status": 200
  }'
```

**Response:**
```json
{
  "status": "accepted",
  "message": "Health check for Google API scheduled",
  "service": "Google API",
  "url": "https://www.google.com",
  "interval": 30
}
```

#### Synchronous Check (With Wait)

```bash
curl -X POST "http://127.0.0.1:8000/monitoring/check/sync" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Example API",
    "url": "https://api.example.com/health",
    "interval": 60,
    "expected_status": 200
  }'
```

**Response:**
```json
{
  "service_name": "Example API",
  "status_code": 200,
  "is_alive": true,
  "response_time": 0.234,
  "timestamp": "2026-05-05T18:55:00Z"
}
```

[web:85]

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# With code coverage
pytest tests/ --cov=app --cov-report=html

# Run specific test
pytest tests/test_monitoring.py::test_add_service_check_success -v
```

### Test Structure

- `tests/test_monitoring.py` — API endpoint tests
- Uses **RESPX** for mocking external HTTP requests
- **pytest-asyncio** for async tests

[web:62][web:65]

---

## 🔧 Development

### Setup Development Environment

```bash
# Install dev dependencies
pip install -r requirements.txt
pip install pytest pytest-asyncio respx ruff pyright pytest-cov
```

### Linting and Formatting

```bash
# Check code with Ruff
ruff check .

# Auto-fix issues
ruff check . --fix

# Type checking with Pyright
pyright app/ tests/
```

### Pre-commit Hooks (Optional)

```bash
pip install pre-commit
pre-commit install
```

Create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

[web:81]

---

## 📦 Dependencies

### Production
- **FastAPI** — Modern web framework
- **httpx** — Async HTTP client
- **Pydantic** — Data validation and settings management
- **uvicorn** — ASGI server

### Development
- **pytest** — Testing framework
- **pytest-asyncio** — Async test support
- **respx** — Mocking httpx requests
- **ruff** — Fast linter and formatter
- **pyright** — Type checker

[web:82][web:85]

---

## 🚀 CI/CD

The project uses GitHub Actions for automated checks:

1. **Linting** — Ruff checks code style
2. **Type Checking** — Pyright validates types
3. **Tests** — Pytest runs all tests
4. **Coverage** — Generates code coverage report

See `.github/workflows/ci.yml` for details.

[web:72][web:74][web:79]

---

## 📚 API Documentation

After starting the server, documentation is available at:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **OpenAPI JSON**: http://127.0.0.1:8000/openapi.json

[web:85]

---

## 🛣️ Roadmap

- [x] Basic async service health checks
- [x] Email notifications
- [x] Background tasks
- [x] CI/CD pipeline
- [ ] Telegram notifications
- [ ] Slack integration
- [ ] Redis for state storage
- [ ] Periodic checks with APScheduler
- [ ] Web dashboard for visualization
- [ ] Prometheus metrics

[web:88]

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Make sure:
- All tests pass (`pytest tests/`)
- Code passes linting (`ruff check .`)
- Types are checked (`pyright app/`)

[web:88]

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**tumbexp** — Pavlodar, Kazakhstan

- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) for the amazing framework
- [HTTPX](https://www.python-httpx.org/) for async HTTP client
- [Pydantic](https://docs.pydantic.dev/) for data validation

---

<div align="center">

**⭐ Star this repo if you find it useful! ⭐**