# 📦 TM OfferAdmin + Litestar Offer API

Цей проєкт складається з двох частин:

1. **Django Admin Panel** — керування оферами та стінками (OfferWall)
2. **Litestar Offer API** — публічний API для отримання активних оферів по токену або URL.

Обидві частини запускаються локально або в Docker.

---

## 📁 Структура репозиторію

```
litestar_svc/
│
├── admin_panel + Django code (корінь)
│
├── litestar_svc/        ← окремий сервіс Offer API
│   ├── app/
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
├── requirements.txt      ← для Django
└── .env                  ← налаштування API (буде створено вручну)
```

---

## ⬇️ Клонування проєкту

```bash
git clone https://github.com/your-org/litestar_svc.git
cd litestar_svc
```


```bash
git clone https://github.com/your-org/litestar_svc.git litestar_svc
```

---

## 🐍 Віртуальне середовище та залежності

### 1) Створити та активувати `venv`

```bash
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
```

### 2) Встановити залежності Django

```bash
pip install -r requirements.txt
```

### 3) Встановити залежності Offer API (необов’язково, якщо запускаєш через Docker)

```bash
cd litestar_svc\litestar_svc
pip install -r requirements.txt
cd ..
```

### 4) (Рекомендовано) додати до `.gitignore`

```
.venv/
litestar_svc/logs/
```

---

## ⚙️ Створення `.env` для Offer API

Створи файл (або додай в наявний) `litestar_svc/.env`:

```
DATABASE_URL=postgresql+psycopg://postgres:postgres@host.docker.internal:5432/offeradmin
ALLOWED_ORIGINS=https://example.com,http://localhost:3000
```

---

## 🐳 Запуск через Docker

### Варіант 1) Локальна база PostgreSQL → **профіль `local`**

```bash
docker compose --profile local up --build
```

---

### Варіант 2) Повний стек (Django + Nginx + API + свій Postgres) → **профіль `dbstack`**

```bash
docker compose --profile dbstack up --build
```

Після запуску:

- Admin Panel: http://127.0.0.1:8000
- Offer API: http://127.0.0.1:5000

---

## 🧪 Додавання перших даних у порожню БД

```bash
python manage.py shell
```

```python
import uuid
from admin_panel.models import Offer, OfferWall, OfferWallOffer, OfferChoices

offer = Offer.objects.create(
    uuid=uuid.uuid4(),
    url="https://loanplus.com/",
    is_active=True,
    name=OfferChoices.Loanplus,
    sum_to="10000",
    term_to=30,
    percent_rate=5,
)

wall = OfferWall.objects.create(
    token=uuid.uuid4(),
    name="Sample OfferWall",
    url="https://example.com/",
    description="A sample offer wall",
)

OfferWallOffer.objects.create(
    offer_wall=wall,
    offer=offer,
    order=1,
)

print("OfferWall token:", wall.token)
exit()
```

---

## 🌐 Перевірка API

| Опис | Запит |
|------|-------|
| Список активних оферів | `GET http://127.0.0.1:5000/offerwalls/get_offer_names/` |
| Стінка по токену | `GET http://127.0.0.1:5000/offerwalls/<token>` |
| Стінка по URL (краще для прод) | `GET http://127.0.0.1:5000/offerwalls/by-url?url=https://example.com/` |

---
