# Closira Backend Assignment

Backend workflow system built for the Closira engineering internship assignment.

This project simulates an AI-powered customer enquiry handling pipeline using FastAPI, SQLite, and asynchronous background processing.

---
> Video Demo: https://drive.google.com/file/d/1hfJk7ScjNVgo-DOtO8ohW6uIqtGOVtAK/view?usp=sharing
---

# Features

- Create inbound customer enquiries
- Async SOP matching using FastAPI BackgroundTasks
- Automatic escalation for unmatched enquiries
- Follow-up scheduling system
- Conversation history retrieval
- Structured JSON logging
- Swagger API documentation
- SQLite database persistence
- Modular backend architecture

---

# Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy ORM
- Pydantic
- Uvicorn

---

# Project Structure

```txt
closira-backend/
│
├── app/
│   ├── constants/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── workers/
│   ├── database.py
│   └── main.py
│
├── api_test.http
├── requirements.txt
├── README.md
└── closira.db
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/ishant212/REST-API-Backend
cd closira-backend
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Server

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Swagger Docs:

```txt
http://127.0.0.1:8000/docs
```

---
---

# Screenshots

## Swagger API Documentation

![Swagger Docs](screenshots/swagger-docs.png)

---

## Create Enquiry API

![Create Enquiry](screenshots/create-enquiry.png)

---

## Enquiry History with Async SOP Processing

![Enquiry History](screenshots/enquiry-history.png)

---

# API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/enquiry` | Create new enquiry |
| GET | `/enquiry/{id}/history` | Get enquiry history |
| POST | `/enquiry/{id}/follow-up` | Schedule follow-up |
| POST | `/enquiry/{id}/escalate` | Escalate enquiry |
| GET | `/health` | Health check |

---

# Async Processing Design

FastAPI BackgroundTasks were used instead of Celery because:

- the assignment workload is lightweight
- no distributed workers are required
- simpler local setup for reviewers
- avoids Redis dependency overhead
- sufficient for prototype-scale async processing

After enquiry creation:
1. background task processes enquiry
2. SOP matching logic runs
3. suggested response is generated
4. unmatched enquiries are escalated automatically

---

# SOP Matching Logic

The system uses keyword-based matching against hardcoded SOP categories:

- Booking Enquiry
- Pricing Question
- Complaint
- After Hours
- Product Demo

If no SOP matches:
- enquiry status becomes escalated
- escalation reason is stored

---

# Database Design

SQLite was chosen because:

- lightweight setup
- zero external dependencies
- easy reviewer experience
- ideal for prototype/internship assignments

The database contains:

## Enquiries Table
Stores:
- customer details
- enquiry message
- SOP status
- escalation information

## FollowUps Table
Stores:
- scheduled follow-up tasks
- timing information
- follow-up status

---

# Structured Logging

Structured JSON logging was added for:

- enquiry creation
- SOP matches
- escalation events

This improves:
- observability
- debugging
- workflow traceability

---

# Validation & Error Handling

Implemented:
- request validation using Pydantic
- proper HTTP status codes
- invalid channel rejection
- missing enquiry handling
- follow-up delay validation

---

# Testing

API test requests are available in:

```txt
api_test.http
```

This file contains ready-to-run requests for all endpoints.

---

# Known Limitations

- No authentication/authorization
- SQLite instead of production database
- No retry queue for background tasks
- SOP matching uses simple keyword logic
- Follow-up scheduler is simulated only

---

# Future Improvements

- Celery + Redis integration
- PostgreSQL migration
- Real scheduler/cron system
- AI-powered intent classification
- WebSocket live updates
- Multi-tenant support
- Authentication & RBAC

---

Built as part of the Closira Backend Engineering Assignment.