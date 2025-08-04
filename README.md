
# Expense Claims & Approvals (Django + MongoDB + React)

A production-leaning **expense reimbursement** app with an approval workflow.

**Stack**
- **Backend:** Python, Django, Django REST Framework, MongoDB (via MongoEngine), JWT auth
- **Frontend:** React (Vite)
- **DB:** MongoDB
- **Infra (local):** Docker Compose

## Features
- Users with roles: **EMPLOYEE**, **MANAGER**, **FINANCE**
- Submit an **Expense Report** with multiple line items and receipts (URLs)
- Approval workflow: `DRAFT → SUBMITTED → APPROVED/REJECTED → REIMBURSED`
- Policy checks (per-category limits, receipt required) with server-side validation
- Manager queue & comments; finance can mark **REIMBURSED**
- Basic JWT auth, CORS enabled
- Ready to deploy behind Nginx or on a PaaS

## Quickstart (local)
```bash
# 1) Copy env
cp backend/.env.example backend/.env

# 2) Start Mongo + Backend + Frontend
docker compose up --build

# 3) Seed demo users (in another terminal)
docker compose exec backend python manage.py shell < backend/expenses/seed.py
```
**Demo users**
- EMPLOYEE: `emp@example.com` / `password123`
- MANAGER:  `mgr@example.com` / `password123`
- FINANCE:  `fin@example.com` / `password123`

Frontend at http://localhost:5173  
API at http://localhost:8000/api

## Resume-ready talking points
- Built an **expense approvals platform** (Django + MongoDB) with a stateful workflow and policy checks; delivered a React UI for submission, approvals, and reimbursements.
- Implemented **JWT auth**, role-based access, and server-side validation; exposed REST endpoints with pagination and search.
- Added an audit trail and comments; enabled receipt uploads via URL (S3-ready stubs).

## Project Structure
```
backend/
  expenso/            # Django project
  expenses/           # App: models, serializers, views, urls
  requirements.txt
frontend/
  src/pages/          # React pages (Login, Submit, MyReports, ManagerQueue)
docker-compose.yml
```
