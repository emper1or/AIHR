# 📘 Полная инструкция по установке и запуску AIHR Platform

## 📋 Содержание

1. [Предварительные требования](#предварительные-требования)
2. [Установка зависимостей](#установка-зависимостей)
3. [Запуск приложения](#запуск-приложения)
4. [Проверка работы](#проверка-работы)
5. [Решение проблем](#решение-проблем)
6. [Остановка приложения](#остановка-приложения)

---

## 🔍 Предварительные требования

### 1. Docker Desktop

**Для Windows:**
- Скачайте и установите: https://www.docker.com/products/docker-desktop
- После установки запустите Docker Desktop
- Убедитесь, что Docker запущен (иконка в системном трее)

**Проверка установки:**
```bash
docker --version
docker-compose --version
```

Ожидаемый результат:
```
Docker version 24.x.x
Docker Compose version v2.x.x
```

### 2. Node.js (для Frontend)

**Скачайте и установите:**
- Официальный сайт: https://nodejs.org/
- Рекомендуемая версия: **Node.js 20 LTS** или выше

**Проверка установки:**
```bash
node --version
npm --version
```

Ожидаемый результат:
```
v20.x.x
10.x.x
```

### 3. Git (опционально)

Если проект еще не скачан, используйте Git для клонирования.

---

## 📦 Установка зависимостей

### Шаг 1: Перейдите в директорию проекта

Откройте терминал (PowerShell или Command Prompt) и перейдите в корневую директорию проекта:

```bash
cd "D:\3 курс\Управление ИТ проектами\AIHR"
```

### Шаг 2: Проверьте структуру проекта

Убедитесь, что у вас есть следующие директории:
```
AIHR/
├── backend/
├── frontend/
├── docker-compose.yml
└── README.md
```

---

## 🚀 Запуск приложения

### Этап 1: Запуск Backend и инфраструктуры

#### Шаг 1.1: Запустите Docker Compose

В терминале выполните:

```bash
docker-compose up -d
```

**Что происходит:**
- Скачиваются образы Docker (если их нет)
- Запускаются контейнеры:
  - PostgreSQL (база данных) - порт 5432
  - Redis (очереди задач) - порт 6379
  - MinIO (хранилище файлов) - порты 9000, 9001
  - Backend API (FastAPI) - порт 8000
  - Worker (обработка резюме) - фоновый процесс

**Время ожидания:** 1-3 минуты при первом запуске

#### Шаг 1.2: Проверьте статус контейнеров

```bash
docker-compose ps
```

**Ожидаемый результат:**
```
NAME              STATUS
aihr_postgres     Up (healthy)
aihr_redis        Up (healthy)
aihr_minio        Up (healthy)
aihr_backend      Up
aihr_worker       Up
```

Если какой-то контейнер не запустился, проверьте логи:
```bash
docker-compose logs [имя_контейнера]
```

#### Шаг 1.3: Дождитесь готовности сервисов

Подождите 30-60 секунд, чтобы все сервисы полностью инициализировались.

Проверьте, что Backend отвечает:
```bash
curl http://localhost:8000/health
```

Или откройте в браузере: http://localhost:8000/health

Должен вернуться ответ: `{"status":"healthy"}`

---

### Этап 2: Инициализация базы данных

#### Шаг 2.1: Создайте таблицы в базе данных

```bash
docker-compose exec backend python scripts/init_db.py
```

**Ожидаемый результат:**
```
Initializing database...
✓ pgvector extension enabled
✓ Database initialized successfully!
  All tables have been created.
```

**Что создается:**
- Таблица `users` (пользователи)
- Таблица `vacancies` (вакансии)
- Таблица `candidates` (кандидаты)
- Таблица `resumes` (резюме)
- Таблица `match_scores` (оценки соответствия)
- Таблица `pipeline_stages` (этапы воронки)

#### Шаг 2.2: Проверьте создание таблиц (опционально)

```bash
docker-compose exec postgres psql -U aihr -d aihr_db -c "\dt"
```

Должны отобразиться все таблицы.

---

### Этап 3: Создание администратора

#### Шаг 3.1: Создайте первого пользователя

```bash
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"
```

**Ожидаемый результат:**
```
Admin user created successfully!
Email: admin@example.com
Full Name: Admin User
```

**Учетные данные для входа:**
- **Email:** `admin@example.com`
- **Пароль:** `admin123`

**Важно:** Сохраните эти данные! Они понадобятся для входа в систему.

#### Шаг 3.2: Создайте дополнительных пользователей (опционально)

Можно создать пользователей с разными ролями:

```bash
# Рекрутер
docker-compose exec backend python scripts/create_admin.py --email recruiter@example.com --password recruiter123 --name "Recruiter User"

# HR Менеджер
docker-compose exec backend python scripts/create_admin.py --email hr@example.com --password hr123 --name "HR Manager"
```

---

### Этап 4: Запуск Frontend

#### Шаг 4.1: Откройте новый терминал

**Важно:** Оставьте первый терминал открытым (там работает backend). Откройте новый терминал для frontend.

#### Шаг 4.2: Перейдите в директорию frontend

```bash
cd "D:\3 курс\Управление ИТ проектами\AIHR\frontend"
```

#### Шаг 4.3: Установите зависимости (только первый раз)

```bash
npm install
```

**Время выполнения:** 2-5 минут

**Ожидаемый результат:**
```
added 500+ packages, and audited 500+ packages in 2m
```

#### Шаг 4.4: Создайте файл конфигурации (если его нет)

Создайте файл `frontend/.env.local`:

```bash
# Windows PowerShell
New-Item -Path ".env.local" -ItemType File -Force
```

Добавьте в файл:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

#### Шаг 4.5: Запустите Frontend

```bash
npm run dev
```

**Ожидаемый результат:**
```
  ▲ Next.js 14.0.4
  - Local:        http://localhost:3000
  - Ready in 2.5s
```

**Важно:** Не закрывайте этот терминал! Frontend должен работать постоянно.

---

## ✅ Проверка работы

### Шаг 1: Проверьте доступность сервисов

Откройте в браузере следующие адреса:

| Сервис | URL | Ожидаемый результат |
|--------|-----|---------------------|
| **Frontend** | http://localhost:3000 | Страница входа в систему |
| **Backend API** | http://localhost:8000 | `{"message":"AIHR Platform API",...}` |
| **API Health** | http://localhost:8000/health | `{"status":"healthy"}` |
| **API Docs** | http://localhost:8000/docs | Swagger UI документация |
| **MinIO Console** | http://localhost:9001 | Страница входа MinIO (minioadmin/minioadmin) |

### Шаг 2: Войдите в систему

1. Откройте браузер: http://localhost:3000
2. Вы увидите страницу входа
3. Введите учетные данные:
   - **Email:** `admin@example.com`
   - **Пароль:** `admin123`
4. Нажмите "Войти"

**Ожидаемый результат:** Вы будете перенаправлены на Dashboard

### Шаг 3: Проверьте основные функции

1. **Dashboard** - должен отображать статистику
2. **Вакансии** - создайте тестовую вакансию
3. **Кандидаты** - попробуйте загрузить резюме
4. **Воронка** - проверьте drag-and-drop функциональность

---

## 🔧 Решение проблем

### Проблема 1: Docker не запускается

**Симптомы:**
- Ошибка "Cannot connect to Docker daemon"
- Docker Desktop не запущен

**Решение:**
1. Запустите Docker Desktop
2. Дождитесь полной загрузки (иконка в трее перестанет мигать)
3. Попробуйте снова: `docker-compose up -d`

### Проблема 2: Порт уже занят

**Симптомы:**
- Ошибка "port is already allocated"
- Сервис не запускается

**Решение:**

**Для порта 8000 (Backend):**
```bash
# Найдите процесс
netstat -ano | findstr :8000

# Остановите процесс (замените PID на реальный)
taskkill /PID [PID] /F
```

**Для порта 3000 (Frontend):**
```bash
netstat -ano | findstr :3000
taskkill /PID [PID] /F
```

Или измените порты в `docker-compose.yml` и `frontend/package.json`

### Проблема 3: База данных не инициализируется

**Симптомы:**
- Ошибка "relation does not exist"
- Таблицы не создаются

**Решение:**
```bash
# Пересоздайте базу данных
docker-compose down -v
docker-compose up -d

# Подождите 1 минуту
# Затем инициализируйте БД
docker-compose exec backend python scripts/init_db.py
```

### Проблема 4: Frontend не подключается к Backend

**Симптомы:**
- Ошибки CORS в консоли браузера
- "Network Error" при запросах

**Решение:**

1. Проверьте, что Backend запущен:
   ```bash
   curl http://localhost:8000/health
   ```

2. Проверьте файл `frontend/.env.local`:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   ```

3. Перезапустите Frontend:
   ```bash
   # Остановите (Ctrl+C)
   # Запустите снова
   npm run dev
   ```

### Проблема 5: Worker не обрабатывает задачи

**Симптомы:**
- Резюме загружаются, но не обрабатываются
- Статус остается "pending"

**Решение:**

1. Проверьте логи Worker:
   ```bash
   docker-compose logs worker
   ```

2. Перезапустите Worker:
   ```bash
   docker-compose restart worker
   ```

3. Проверьте Redis:
   ```bash
   docker-compose exec redis redis-cli ping
   ```
   Должен вернуться: `PONG`

### Проблема 6: Ошибка при создании пользователя

**Симптомы:**
- "User already exists"
- Другие ошибки при создании

**Решение:**

Если пользователь уже существует, это нормально. Используйте другие учетные данные или удалите существующего:

```bash
docker-compose exec backend python
```

```python
from app.core.database import engine
from app.models.user import User
from sqlmodel import Session, select

with Session(engine) as db:
    statement = select(User).where(User.email == "admin@example.com")
    user = db.exec(statement).first()
    if user:
        db.delete(user)
        db.commit()
        print("User deleted")
```

---

## 🛑 Остановка приложения

### Временная остановка (данные сохраняются)

```bash
docker-compose stop
```

### Полная остановка с удалением данных

```bash
docker-compose down -v
```

**Внимание:** Это удалит все данные из базы данных!

### Остановка только Frontend

В терминале Frontend нажмите: `Ctrl + C`

### Остановка конкретного сервиса

```bash
docker-compose stop backend
docker-compose stop worker
```

---

## 📊 Полезные команды

### Просмотр логов

```bash
# Все сервисы
docker-compose logs -f

# Конкретный сервис
docker-compose logs -f backend
docker-compose logs -f worker
docker-compose logs -f postgres
```

### Перезапуск сервисов

```bash
# Все сервисы
docker-compose restart

# Конкретный сервис
docker-compose restart backend
```

### Проверка статуса

```bash
docker-compose ps
```

### Просмотр использования ресурсов

```bash
docker stats
```

### Очистка неиспользуемых ресурсов

```bash
docker system prune -a
```

**Внимание:** Это удалит все неиспользуемые образы и контейнеры!

---

## 🎯 Следующие шаги после установки

1. **Изучите интерфейс:**
   - Создайте первую вакансию
   - Загрузите тестовое резюме
   - Попробуйте AI генерацию описания

2. **Настройте окружение:**
   - Измените SECRET_KEY в `docker-compose.yml`
   - Настройте AI провайдер (если нужен OpenAI)
   - Добавьте больше пользователей

3. **Изучите API:**
   - Откройте http://localhost:8000/docs
   - Попробуйте выполнить запросы через Swagger UI

4. **Разработка:**
   - Начните добавлять новые функции
   - Настройте IDE для работы с проектом

---

## 📞 Получение помощи

Если у вас возникли проблемы:

1. Проверьте логи: `docker-compose logs`
2. Убедитесь, что все требования установлены
3. Проверьте, что порты не заняты
4. Попробуйте пересоздать контейнеры: `docker-compose down -v && docker-compose up -d`

---

## ✅ Чек-лист успешной установки

- [ ] Docker Desktop установлен и запущен
- [ ] Node.js установлен (версия 20+)
- [ ] Все контейнеры запущены (`docker-compose ps`)
- [ ] База данных инициализирована
- [ ] Администратор создан
- [ ] Frontend запущен и доступен на http://localhost:3000
- [ ] Backend доступен на http://localhost:8000
- [ ] Успешный вход в систему

**Если все пункты отмечены - установка завершена успешно! 🎉**

