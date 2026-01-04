# LLM Agent Backend (FastAPI)

یک سرویس بک‌اند ساده مبتنی بر **FastAPI** که یک **Agent مبتنی بر LLM** را اجرا می‌کند و از طریق یک API پاسخ کاربر را تولید می‌کند.

---

## ویژگی‌ها

- FastAPI به‌عنوان وب فریمورک
- پیاده‌سازی Agent ساده (Analyze → Prompt → LLM → Memory)
- استفاده از مدل **phi3:mini** از طریق **Ollama**
- ذخیره پیام‌ها و پاسخ‌ها در **PostgreSQL**
- پشتیبانی از session (conversation)
- Dockerized (Docker + Docker Compose)
- استفاده از **Nginx** به‌عنوان Reverse Proxy
- تست‌های واحد و integration با pytest

---

## ساختار کلی پروژه

```
app/
 ├── agent/          # Agent, Analyzer, PromptBuilder
 ├── api/            # FastAPI routers
 ├── db/             # SQLAlchemy models & session
 ├── tools/          # LLM client, Memory
 └── main.py         # FastAPI app

tests/
 ├── unit/
 └── integration/

nginx/
 └── nginx.conf

Dockerfile
docker-compose.yml
Makefile
```

---

## API

### POST /chat

**Request:**
```json
{
  "message": "question",
  "session_id": "optional"
}
```

**Response:**
```json
{
  "response": "response",
  "session_id": "uuid"
}
```

---

## اجرای پروژه (Docker)

### پیش‌نیازها

- Docker
- Docker Compose
- Ollama (با مدل phi3:mini)

ابتدا مدل را در سیستم خود اجرا کنید:
```bash
ollama pull phi3:mini
```

سپس پروژه را اجرا کنید:
```bash
make up
```

یا معادل آن:
```bash
docker compose up --build
```

سرویس از طریق Nginx در دسترس خواهد بود:
```
http://localhost
```

---

## اجرای تست‌ها

```bash
make test
```

تست‌ها شامل:
- تست Agent
- تست API (/chat)

---

## دیتابیس

- PostgreSQL
- ذخیره پیام‌ها، پاسخ‌ها و زمان ثبت
- ایجاد خودکار جدول‌ها در startup برنامه

---

## توضیح Agent

Agent شامل مراحل زیر است:

1. تحلیل پیام کاربر
2. ساخت prompt با توجه به history
3. ارسال prompt به LLM (phi3:mini)
4. ذخیره پیام و پاسخ در دیتابیس

ساختار به‌گونه‌ای طراحی شده که افزودن مراحل جدید (Tool، Filter، Planner و ...) ساده باشد.

---

## نکات تکمیلی

- کانفیگ‌ها از طریق env انجام می‌شود

---

## Health Check

```http
GET /health
```

```json
{ "status": "ok" }
```

