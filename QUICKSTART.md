# 🚀 Быстрый старт AIHR Platform

> 📘 **Для подробной инструкции см. [INSTALLATION.md](INSTALLATION.md)**

## Предварительные требования

1. **Docker Desktop** (или Docker + Docker Compose)
   - Скачать: https://www.docker.com/products/docker-desktop
   - Убедитесь, что Docker запущен

2. **Node.js 20+** (для frontend)
   - Скачать: https://nodejs.org/
   - Проверить: `node --version`

## Пошаговая инструкция

### Шаг 1: Подготовка проекта

Откройте терминал в корневой директории проекта `AIHR`:

```bash
# Убедитесь, что вы в правильной директории
cd "d:\3 курс\Управление ИТ проектами\AIHR"
```

### Шаг 2: Запуск инфраструктуры (Backend, БД, Redis, MinIO)

Запустите все сервисы через Docker Compose:

```bash
docker-compose up -d
```

Эта команда запустит:
- ✅ PostgreSQL (база данных) на порту 5432
- ✅ Redis (для фоновых задач) на порту 6379
- ✅ MinIO (хранилище файлов) на портах 9000 и 9001
- ✅ Backend API (FastAPI) на порту 8000
- ✅ Worker (обработка резюме) в фоне

**Подождите 1-2 минуты**, пока все контейнеры запустятся.

Проверить статус:
```bash
docker-compose ps
```

Все сервисы должны быть в статусе "Up" или "healthy".

### Шаг 3: Инициализация базы данных

Создайте таблицы в базе данных. Есть два способа:

**Способ 1 (рекомендуется):** Использовать скрипт инициализации:
```bash
docker-compose exec backend python scripts/init_db.py
```

**Способ 2:** Использовать Alembic (если миграции уже созданы):
```bash
# Создать миграцию (только первый раз)
docker-compose exec backend alembic revision --autogenerate -m "Initial migration"

# Применить миграцию
docker-compose exec backend alembic upgrade head
```

Если возникнет ошибка, что таблицы уже существуют - это нормально.

### Шаг 4: Создание администратора

Создайте первого пользователя (администратора):

```bash
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"
```

Теперь у вас есть аккаунт:
- **Email:** `admin@example.com`
- **Пароль:** `admin123`

### Шаг 5: Запуск Frontend

Откройте **новый терминал** и перейдите в директорию frontend:

```bash
cd "d:\3 курс\Управление ИТ проектами\AIHR\frontend"
```

Установите зависимости (только первый раз):

```bash
npm install
```

Запустите frontend:

```bash
npm run dev
```

Frontend будет доступен на: **http://localhost:3000**

### Шаг 6: Открыть приложение

1. Откройте браузер и перейдите на: **http://localhost:3000**
2. Войдите с учетными данными:
   - Email: `admin@example.com`
   - Пароль: `admin123`

## 📍 Доступные адреса

После запуска все сервисы будут доступны:

| Сервис | Адрес | Описание |
|--------|-------|----------|
| **Frontend** | http://localhost:3000 | Веб-интерфейс приложения |
| **Backend API** | http://localhost:8000 | REST API |
| **API Docs (Swagger)** | http://localhost:8000/docs | Документация API |
| **MinIO Console** | http://localhost:9001 | Управление файлами |
| **PostgreSQL** | localhost:5432 | База данных |
| **Redis** | localhost:6379 | Кэш и очереди |

## 🔧 Полезные команды

### Просмотр логов
```bash
# Все сервисы
docker-compose logs -f

# Только backend
docker-compose logs -f backend

# Только worker
docker-compose logs -f worker
```

### Остановка всех сервисов
```bash
docker-compose down
```

### Остановка с удалением данных
```bash
docker-compose down -v
```

### Перезапуск сервиса
```bash
docker-compose restart backend
```

### Проверка статуса
```bash
docker-compose ps
```

## 🐛 Решение проблем

### Проблема: Порт уже занят

Если порт 8000, 3000 или другой занят:

1. Найдите процесс, использующий порт:
   ```bash
   # Windows PowerShell
   netstat -ano | findstr :8000
   ```

2. Остановите процесс или измените порт в `docker-compose.yml`

### Проблема: Backend не запускается

Проверьте логи:
```bash
docker-compose logs backend
```

Частые причины:
- База данных еще не готова (подождите 30 секунд)
- Ошибки в коде (проверьте логи)

### Проблема: Frontend не подключается к API

Убедитесь, что:
1. Backend запущен: http://localhost:8000/docs должен открываться
2. В `frontend/.env.local` указан правильный URL:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   ```

### Проблема: Ошибка при создании пользователя

Если скрипт не работает, создайте пользователя вручную:

```bash
docker-compose exec backend python
```

Затем в Python:
```python
from app.core.database import engine
from app.models.user import User, UserRole
from app.auth.utils import get_password_hash
from sqlmodel import Session

with Session(engine) as db:
    user = User(
        email='admin@example.com',
        full_name='Admin User',
        hashed_password=get_password_hash('admin123'),
        role=UserRole.ADMIN,
        is_active=True
    )
    db.add(user)
    db.commit()
    print("User created!")
```

## 📝 Первые шаги в приложении

1. **Войдите** с учетными данными администратора
2. **Создайте вакансию** на странице "Вакансии"
3. **Загрузите резюме** на странице вакансии
4. **Просмотрите кандидатов** и их match score
5. **Используйте воронку** для управления этапами подбора

## 🎯 Что дальше?

- Создайте больше вакансий
- Загрузите несколько резюме
- Попробуйте AI генерацию описания вакансии
- Перемещайте кандидатов по воронке drag-and-drop

---

**Готово!** Приложение должно работать. Если возникнут проблемы - проверьте логи и убедитесь, что все сервисы запущены.

