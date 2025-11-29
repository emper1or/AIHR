# 🔧 Решение проблемы: "relation users does not exist"

Если вы получили ошибку `relation "users" does not exist`, это означает, что таблицы в базе данных еще не созданы.

## Быстрое решение

Выполните следующие команды по порядку:

### 1. Убедитесь, что все сервисы запущены

```bash
docker-compose ps
```

Все сервисы должны быть в статусе "Up".

### 2. Инициализируйте базу данных

```bash
docker-compose exec backend python scripts/init_db.py
```

Эта команда создаст все необходимые таблицы.

### 3. Теперь создайте администратора

```bash
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"
```

## Альтернативный способ (через Alembic)

Если хотите использовать миграции Alembic:

### 1. Создайте первую миграцию

```bash
docker-compose exec backend alembic revision --autogenerate -m "Initial migration"
```

### 2. Примените миграцию

```bash
docker-compose exec backend alembic upgrade head
```

### 3. Создайте администратора

```bash
docker-compose exec backend python scripts/create_admin.py --email admin@example.com --password admin123 --name "Admin User"
```

## Проверка

После инициализации проверьте, что таблицы созданы:

```bash
docker-compose exec postgres psql -U aihr -d aihr_db -c "\dt"
```

Вы должны увидеть список таблиц: users, vacancies, candidates, resumes, match_scores, pipeline_stages.

## Если проблемы продолжаются

1. **Пересоздайте базу данных:**
   ```bash
   docker-compose down -v
   docker-compose up -d
   docker-compose exec backend python scripts/init_db.py
   ```

2. **Проверьте логи backend:**
   ```bash
   docker-compose logs backend
   ```

3. **Убедитесь, что PostgreSQL запущен:**
   ```bash
   docker-compose logs postgres
   ```

