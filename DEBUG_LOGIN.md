# 🔍 Диагностика проблемы входа

## Проблема
При вводе email и пароля ничего не происходит.

## Шаги диагностики

### 1. Откройте консоль разработчика в браузере

**Chrome/Edge:**
- Нажмите `F12` или `Ctrl+Shift+I`
- Перейдите на вкладку "Console"

**Firefox:**
- Нажмите `F12` или `Ctrl+Shift+K`

### 2. Попробуйте войти снова

Введите email и пароль, нажмите "Войти" и смотрите на ошибки в консоли.

### 3. Проверьте вкладку Network

1. В консоли разработчика перейдите на вкладку **Network**
2. Попробуйте войти снова
3. Найдите запрос к `/auth/login`
4. Посмотрите:
   - Статус ответа (должен быть 200 или 401)
   - Ответ сервера (Response)
   - Ошибки (если есть)

### 4. Проверьте, что Backend работает

```bash
curl http://localhost:8000/health
```

Или откройте: http://localhost:8000/docs

### 5. Проверьте логи Backend

```bash
docker-compose logs -f backend
```

Попробуйте войти и смотрите, какие запросы приходят на backend.

### 6. Проверьте переменную окружения

Убедитесь, что в `frontend/.env.local` указан правильный URL:

```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 7. Проверьте, что пользователь создан

```bash
docker-compose exec postgres psql -U aihr -d aihr_db -c "SELECT email, is_active FROM users;"
```

Должен быть пользователь с email `admin@example.com` и `is_active = true`.

### 8. Попробуйте войти через API напрямую

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"admin@example.com\",\"password\":\"admin123\"}"
```

Если это работает, проблема во frontend. Если нет - проблема в backend.

## Частые проблемы

### Проблема 1: CORS ошибка

**Симптом:** В консоли ошибка типа "CORS policy" или "Access-Control-Allow-Origin"

**Решение:** Проверьте настройки CORS в `backend/app/core/config.py` и `backend/app/main.py`

### Проблема 2: Network Error

**Симптом:** В консоли "Network Error" или "Failed to fetch"

**Решение:** 
- Проверьте, что backend запущен
- Проверьте URL в `.env.local`
- Проверьте, что порты не заблокированы файрволом

### Проблема 3: 401 Unauthorized

**Симптом:** Запрос возвращает 401

**Решение:**
- Проверьте, что пользователь создан правильно
- Проверьте пароль
- Проверьте логи backend на ошибки аутентификации

### Проблема 4: 500 Internal Server Error

**Симптом:** Запрос возвращает 500

**Решение:**
- Проверьте логи backend: `docker-compose logs backend`
- Возможно, проблема с bcrypt или базой данных

## Что проверить дальше

После выполнения диагностики, пришлите:
1. Ошибки из консоли браузера
2. Ответ от `/auth/login` из Network tab
3. Логи backend при попытке входа

