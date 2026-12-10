# Items API

Простий REST API-сервіс для керування сутністю **Item** (товар: назва, опис, ціна, кількість).
Реалізує CRUD-операції, повертає дані у форматі JSON, підтримує специфікацію OpenAPI та Swagger UI.
Дані зберігаються в пам'яті (без бази даних).

Лабораторна робота №1 з дисципліни «Методи та технології забезпечення CI/CD».

## Технології

- **Мова:** Python 3.12
- **Фреймворк:** FastAPI (сервер — Uvicorn)
- **Тести:** pytest + FastAPI TestClient
- **CI:** Azure DevOps Pipelines, образ публікується в Docker Hub

## Endpoints

| Метод  | Endpoint          | Опис                               | Коди відповіді |
|--------|-------------------|------------------------------------|----------------|
| GET    | `/api/items`      | Отримати список об'єктів           | 200            |
| GET    | `/api/items/{id}` | Отримати об'єкт за ідентифікатором | 200, 404       |
| POST   | `/api/items`      | Створити новий об'єкт              | 201, 422       |
| PUT    | `/api/items/{id}` | Оновити наявний об'єкт             | 200, 404, 422  |
| DELETE | `/api/items/{id}` | Видалити об'єкт                    | 204, 404       |
| GET    | `/health`         | Перевірка стану сервісу            | 200            |

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- Специфікація OpenAPI: `http://localhost:8000/openapi.json`

## Структура репозиторію

```
.
├── app/
│   └── main.py            # вебсервіс (FastAPI)
├── tests/
│   └── test_items.py      # unit-тести
├── Dockerfile
├── azure-pipelines.yml    # CI pipeline для Azure DevOps
├── requirements.txt
└── requirements-dev.txt
```

## Збирання та запуск Docker image

```bash
# зібрати образ
docker build -t items-api .

# запустити контейнер
docker run -d -p 8000:8000 --name items-api items-api
```

Після запуску відкрийте http://localhost:8000/docs.

Готовий образ з Docker Hub:

```bash
docker pull sasharge/items-api:latest
docker run -d -p 8000:8000 sasharge/items-api:latest
```

## Локальний запуск без Docker

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

## Запуск тестів

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

## CI pipeline

Pipeline (`azure-pipelines.yml`) запускається автоматично після push у гілку `main` і містить етапи:

1. **Build** — встановлення залежностей і збирання проєкту;
2. **Unit tests** — запуск pytest і публікація результатів тестів;
3. **Docker build & push** — збирання Docker-образу, присвоєння тегів (`<BuildId>` і `latest`) та публікація в Docker Hub.


CI також налаштовано в GitHub Actions (.github/workflows).
## Автор

Безверхній Олександр, група КС-42