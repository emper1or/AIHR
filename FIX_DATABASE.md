# 🔧 Решение проблемы: "database aihr does not exist"

## Проблема

Ошибка возникает, когда PostgreSQL пытается подключиться к базе данных, которая не существует или была создана с другим именем.

## Решение

### Способ 1: Пересоздать базу данных (рекомендуется)

1. **Остановите все контейнеры и удалите данные:**

```bash
docker-compose down -v
```

Флаг `-v` удалит все volumes (включая данные базы данных).

2. **Запустите контейнеры заново:**

```bash
docker-compose up -d
```

3. **Подождите 30-60 секунд**, пока PostgreSQL полностью инициализируется.

4. **Проверьте, что база данных создана:**

```bash
docker-compose exec postgres psql -U aihr -d aihr_db -c "SELECT version();"
```

Если команда выполнилась успешно - база данных создана правильно.

5. **Инициализируйте таблицы:**

```bash
docker-compose exec backend python scripts/init_db.py
```

6. **Создайте администратора:**

```bash
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"
```

### Способ 2: Создать базу данных вручную

Если не хотите удалять все данные:

1. **Подключитесь к PostgreSQL:**

```bash
docker-compose exec postgres psql -U aihr -d postgres
```

2. **Создайте базу данных:**

```sql
CREATE DATABASE aihr_db;
\q
```

3. **Выйдите из psql** (команда `\q`)

4. **Инициализируйте таблицы:**

```bash
docker-compose exec backend python scripts/init_db.py
```

### Способ 3: Проверить и исправить healthcheck

Если проблема в healthcheck, можно временно изменить его:

В `docker-compose.yml` измените healthcheck для postgres:

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U aihr -d aihr_db"]
  interval: 10s
  timeout: 5s
  retries: 5
```

Но обычно это не требуется, так как `pg_isready` работает без указания базы.

## Проверка

После исправления проверьте:

1. **Статус контейнеров:**
```bash
docker-compose ps
```

2. **Логи PostgreSQL:**
```bash
docker-compose logs postgres
```

3. **Подключение к базе:**
```bash
docker-compose exec postgres psql -U aihr -d aihr_db -c "\l"
```

Должна отобразиться база данных `aihr_db`.

## Если проблема сохраняется

1. **Проверьте переменные окружения:**
```bash
docker-compose exec backend env | grep DATABASE
```

Должно быть: `DATABASE_URL=postgresql+psycopg2://aihr:aihr_password@postgres:5432/aihr_db`

2. **Проверьте логи backend:**
```bash
docker-compose logs backend
```

3. **Полностью пересоздайте все:**
```bash
docker-compose down -v
docker system prune -f
docker-compose up -d --build
```

