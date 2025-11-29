# AIHR Platform - HR SaaS MVP

AI-powered HR recruitment platform with resume screening, candidate matching, and visual recruitment pipeline.

## Технологический стек

### Backend
- Python 3.11+
- FastAPI (async)
- SQLModel (SQLAlchemy) + Alembic
- PostgreSQL + pgvector
- Redis + RQ (background tasks)
- MinIO (S3-compatible storage)
- OpenAI / Mock AI providers

### Frontend
- Next.js 14+ (App Router)
- React 18+
- TypeScript
- TailwindCSS
- shadcn/ui components
- Zustand (state management)
- TanStack Query (React Query)
- @dnd-kit (drag-and-drop)

## Структура проекта

```
AIHR/
├── backend/              # FastAPI приложение
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── auth/        # Аутентификация
│   │   ├── models/      # SQLModel модели
│   │   ├── core/        # Конфигурация и зависимости
│   │   ├── ai_screening/# AI анализ резюме
│   │   ├── resume_parser/# Парсинг резюме
│   │   ├── storage/     # Работа с файлами
│   │   └── tasks/       # Background задачи
│   ├── alembic/         # Миграции БД
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/            # Next.js приложение
│   ├── app/             # App Router страницы
│   ├── components/      # React компоненты
│   ├── lib/             # Утилиты и API клиент
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Быстрый старт

### Требования
- Docker и Docker Compose
- Node.js 20+ (для локальной разработки frontend)

### Запуск через Docker Compose

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd AIHR
```

2. Создайте файл `.env` в директории `backend/`:
```bash
cp backend/.env.example backend/.env
```

3. Запустите все сервисы:
```bash
docker-compose up -d
```

Сервисы будут доступны:
- Backend API: http://localhost:8000
- Frontend: http://localhost:3000
- MinIO Console: http://localhost:9001
- PostgreSQL: localhost:5432
- Redis: localhost:6379

4. Инициализируйте базу данных:
```bash
docker-compose exec backend alembic upgrade head
```

5. Создайте первого пользователя:
```bash
# Используя скрипт
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"

# Или через Python напрямую
docker-compose exec backend python -c "
from app.core.database import engine
from app.models.user import User, UserRole
from app.auth.utils import get_password_hash
from sqlmodel import Session

with Session(engine) as db:
    user = User(
        email='admin@example.com',
        full_name='Admin User',
        hashed_password=get_password_hash('admin123'),
        role=UserRole.ADMIN
    )
    db.add(user)
    db.commit()
"
```

### Локальная разработка

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Запустите PostgreSQL, Redis, MinIO через docker-compose
docker-compose up -d postgres redis minio

# Запустите backend
uvicorn app.main:app --reload

# Запустите worker для background задач
rq worker --url redis://localhost:6379/0 default
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## API Документация

После запуска backend, документация доступна по адресу:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Основные функции

### 1. Аутентификация
- JWT токены (access + refresh)
- Роли пользователей: recruiter, hr_manager, hr_director, admin

### 2. Управление вакансиями
- CRUD операции
- AI генерация описания вакансии
- Просмотр кандидатов по вакансии

### 3. Управление кандидатами
- Загрузка резюме (PDF, DOCX)
- Автоматический парсинг и структурирование
- AI анализ и match score
- Просмотр детальной информации

### 4. Воронка подбора (Pipeline)
- 5 этапов: Новые, Отобранные, Скрининг, Интервью, Оффер
- Drag-and-drop перемещение кандидатов
- Визуальное отображение процесса

### 5. AI Скрининг
- Извлечение структурированных данных из резюме
- Генерация embeddings для поиска
- Расчет match score (0-100)
- Анализ сильных и слабых сторон
- AI summary резюме

## Переменные окружения

### Backend (.env)
```env
DATABASE_URL=postgresql+psycopg2://aihr:aihr_password@postgres:5432/aihr_db
REDIS_URL=redis://redis:6379/0
SECRET_KEY=your-secret-key
AI_PROVIDER=mock  # или openai
OPENAI_API_KEY=your-openai-key  # если используете OpenAI
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Разработка

### Миграции базы данных
```bash
# Создать новую миграцию
docker-compose exec backend alembic revision --autogenerate -m "description"

# Применить миграции
docker-compose exec backend alembic upgrade head

# Откатить миграцию
docker-compose exec backend alembic downgrade -1
```

### Тестирование
```bash
# Backend тесты
cd backend
pytest

# Frontend тесты (если настроены)
cd frontend
npm test
```

## Структура модулей Backend

- `auth/` - JWT аутентификация и авторизация
- `users/` - Управление пользователями
- `vacancies/` - CRUD вакансий, AI генерация
- `candidates/` - Управление кандидатами, загрузка резюме
- `resume_parser/` - Парсинг PDF/DOCX файлов
- `ai_screening/` - AI анализ, embeddings, match score
- `pipeline/` - Управление воронкой подбора
- `storage/` - Работа с MinIO/S3
- `tasks/` - Background задачи (RQ)

## Лицензия

MIT

