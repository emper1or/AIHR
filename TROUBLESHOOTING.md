# 🔧 Решение проблемы: "Empty reply from server"

## Проблема

После запуска `docker-compose up -d` контейнеры запускаются, но backend не отвечает на запросы:
```
curl: (52) Empty reply from server
```

## Решение

### Шаг 1: Проверьте логи backend

```bash
docker-compose logs backend
```

Ищите ошибки, особенно связанные с:
- Подключением к базе данных
- Импортом модулей
- Запуском приложения

### Шаг 2: Проверьте, что все сервисы готовы

```bash
docker-compose ps
```

Все сервисы должны быть в статусе "Up" или "healthy".

### Шаг 3: Подождите немного

Backend может запускаться 30-60 секунд. Подождите и попробуйте снова:

```bash
# Подождите 30 секунд, затем проверьте
curl http://localhost:8000/health
```

### Шаг 4: Проверьте подключение к базе данных

Backend может не запускаться, если база данных еще не готова:

```bash
# Проверьте, что PostgreSQL готов
docker-compose exec postgres pg_isready -U aihr

# Проверьте подключение к базе
docker-compose exec postgres psql -U aihr -d aihr_db -c "SELECT 1;"
```

### Шаг 5: Перезапустите backend

```bash
docker-compose restart backend
```

Подождите 30 секунд и проверьте снова:

```bash
curl http://localhost:8000/health
```

### Шаг 6: Проверьте логи в реальном времени

```bash
docker-compose logs -f backend
```

Затем в другом терминале попробуйте:

```bash
curl http://localhost:8000/health
```

Смотрите, какие ошибки появляются в логах.

### Шаг 7: Проверьте, что backend контейнер работает

```bash
docker-compose exec backend ps aux
```

Должен быть процесс `uvicorn` или `python`.

### Шаг 8: Попробуйте зайти внутрь контейнера

```bash
docker-compose exec backend bash
```

Затем внутри контейнера:

```bash
# Проверьте переменные окружения
env | grep DATABASE

# Попробуйте запустить приложение вручную
python -c "from app.main import app; print('OK')"
```

## Частые причины

### 1. База данных еще не готова

**Решение:** Подождите 1-2 минуты после `docker-compose up -d`

### 2. Ошибка импорта модулей

**Решение:** Проверьте логи на ошибки импорта. Возможно, нужно установить зависимости:

```bash
docker-compose exec backend pip install -r requirements.txt
```

### 3. Порт уже занят

**Решение:** Проверьте, не занят ли порт 8000:

```bash
netstat -ano | findstr :8000
```

### 4. Ошибка в коде

**Решение:** Проверьте логи на синтаксические ошибки или ошибки выполнения.

## Быстрое решение

Если ничего не помогает, пересоздайте все:

```bash
# Остановите все
docker-compose down -v

# Пересоберите образы
docker-compose build --no-cache

# Запустите заново
docker-compose up -d

# Подождите 2 минуты
# Проверьте логи
docker-compose logs -f backend
```

