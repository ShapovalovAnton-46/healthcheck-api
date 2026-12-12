# Healthcheck API

Мінімальний вебзастосунок на Python Flask із системними Liveness та Readiness
ендпоінтами. Проєкт запускається локально через Docker Compose. У лабораторній
роботі №1 зовнішня база даних ще не підключається.

## 1. Вимоги

- Git.
- Docker Desktop із Docker Compose v2 (Windows/macOS) або Docker Engine та
  Docker Compose plugin (Linux).
- Для запуску без Docker — Python 3.12 або новіший.

## 2. Структура проєкту

```text
healthcheck-api/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   └── test_health.py
├── .dockerignore
├── .gitignore
├── app.py
├── Dockerfile
├── docker-compose.yaml
├── pyproject.toml
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## 3. Запуск через Docker Compose (рекомендовано)

Клонуйте репозиторій та перейдіть до його кореня:

```bash
git clone https://github.com/USERNAME/healthcheck-api.git
cd healthcheck-api
```

Переконайтеся, що Docker Desktop / Docker Engine запущений. Зберіть образ і
запустіть контейнер:

```bash
docker compose up --build -d
```

Перевірте стан контейнера та журнали:

```bash
docker compose ps
docker compose logs -f healthcheck-api
```

У колонці `STATUS` після успішної перевірки має з'явитися `Up ... (healthy)`.

Застосунок доступний за адресою `http://localhost:8080`.

Перевірте ендпоінти через браузер або `curl`:

```bash
curl http://localhost:8080/healthz/live
curl http://localhost:8080/healthz/ready
```

У Windows PowerShell:

```powershell
Invoke-RestMethod http://localhost:8080/healthz/live
Invoke-RestMethod http://localhost:8080/healthz/ready
```

Зупиніть застосунок:

```bash
docker compose down
```

Для повторної збірки після змін у коді:

```bash
docker compose up --build -d
```

## 4. API

### `GET /healthz/live` — Liveness probe

Перевіряє, чи процес застосунку відповідає на HTTP-запити. Повертає `200 OK`
та JSON із поточним UTC timestamp:

```json
{
  "status": "alive",
  "timestamp": "2026-12-11T08:00:00+00:00"
}
```

### `GET /healthz/ready` — Readiness probe

Повідомляє, чи готовий сервіс приймати трафік. У межах лабораторної №1 БД ще
не підключена, тому повертається `200 OK` і значення
`database: "not_connected_yet"`:

```json
{
  "status": "ready",
  "database": "not_connected_yet",
  "timestamp": "2026-12-11T08:00:00+00:00"
}
```

Timestamp генерується під час кожного запиту в UTC. Наведені вище значення часу
є лише прикладами формату.

## 5. Локальний запуск без Docker

Створіть віртуальне середовище.

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Якщо PowerShell блокує запуск скриптів активації, можна не активувати середовище,
а викликати його Python напряму:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Linux/macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Сервер буде доступний за адресою `http://localhost:8080`.

## 6. Тестування та лінтинг

Встановіть development-залежності:

```bash
python -m pip install -r requirements-dev.txt
```

Запустіть автоматичні тести:

```bash
pytest -q
```

Запустіть Ruff:

```bash
ruff check .
```

Тести перевіряють HTTP-статуси, JSON-поля, значення статусів та UTC timestamp
обох healthcheck ендпоінтів.

## 7. GitHub Actions CI

Workflow розташований у `.github/workflows/ci.yml`. Він запускається при `push`
та `pull_request` до гілок `main` і `master` та виконує:

1. Встановлення Python 3.12.
2. Встановлення залежностей із `requirements-dev.txt`.
3. Статичний аналіз коду за допомогою Ruff.
4. Запуск тестів pytest.
5. Збірку Docker-образу.
6. Перевірку конфігурації Docker Compose.

Результат виконання можна переглянути у вкладці **Actions** GitHub-репозиторію.

## 8. Керування залежностями

`requirements.txt` містить зафіксовані runtime-залежності Flask і Gunicorn.
`requirements-dev.txt` підключає runtime-залежності та фіксує pytest і Ruff.
Це дозволяє відтворити однакове середовище розробки та перевірки.

## 9. Примітка щодо readiness

У цій лабораторній роботі readiness endpoint не перевіряє реальне підключення
до БД, оскільки інтеграція з базою даних не входить до Lab 1. У наступних
лабораторних роботах цю перевірку можна розширити відповідно до наявних
зовнішніх залежностей.
