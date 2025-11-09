# Проєкт: Offer Admin + Offer API (Django + Litestar)

Цей проєкт складається з двох частин:
1. **Адмін-панель (Django)** — для керування стінками оферів та контентом.
2. **Offer API (Litestar)** — зовнішній сервіс для отримання списку оферів за `token` або `url`.

## 📦 Структура

```
tm_offeradmin_task/
│
├── admin_panel/              # Django адмінка
├── litestar_svc/             # Litestar Offer API
│   ├── app/
│   ├── logs/                 # Логи API (монтуються в контейнер)
│   └── Dockerfile
│
├── docker-compose.yaml       # Спільний docker-compose
├── .env                      # Налаштування доступу до БД, CORS тощо
└── static/, media/           # Файли для nginx
```

---

## ⚙️ Передумови

- Встановлений **Docker Desktop**
- PostgreSQL локально *або* буде розгорнутий автоматично (див. два варіанти нижче)
- Файл **`.env`** у корені проєкту, наприклад:

```
DATABASE_URL=postgresql+psycopg://postgres:postgres@host.docker.internal:5432/offeradmin
CORS_ORIGINS=*
```

---

## 🚀 Запуск проєкту

### Варіант 1 — Використовуємо **локальну БД** PostgreSQL

Переконайтеся, що локальна БД працює й існує база `offeradmin`.

Запуск:

```
docker compose --profile local up --build
```

`offerapi` підключиться до локальної БД за `DATABASE_URL` з `.env`.

---

### Варіант 2 — Підняти **PostgreSQL разом із сервісом** у Docker

```
docker compose --profile dbstack up --build
```

У цьому випадку `offerapi` сам підключиться до контейнера `db`.

---

## 🔗 Корисні URL

| Сервіс | URL | Опис                                    |
|-------|-----|-----------------------------------------|
| Django Admin | http://127.0.0.1:8000/admin/ | Адмін-панель                            |
| API — перевірка роботи | http://127.0.0.1:5000/healthz | Сервіс живий                            |
| Імена доступних оферів | http://127.0.0.1:5000/offerwalls/get_offer_names/ | Повертає список можливих значень `name` |
| Отримати стінку за token | http://127.0.0.1:5000/offerwalls/`<token>` | Повертає офери для конкретної стінки    |
| Отримати стінку за URL | http://127.0.0.1:5000/offerwalls/by-url?url=`https://example.com` | Повертає офери для url                  |

---

## 📌 Нюанси

- У таблицях використовується **UUID** як ключ для стінки та оферів.
- API **автоматично нормалізує URL**: наприклад, `example.com` та `example.com/` будуть оброблені однаково.
- Логи API пишуться у: `./litestar_svc/logs`

---

## 🛑 Зупинка проєкту

```
docker compose down
```

---

## 🧹 Повне очищення контейнерів + даних БД у профілі `dbstack`

```
docker compose --profile dbstack down -v
```

---
