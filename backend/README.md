# GymPro FastAPI Backend

A complete FastAPI + MySQL backend for the GymPro gym management system.

## 📋 Prerequisites

- Python 3.9+
- MySQL 8.0+
- pip (Python package manager)

## 🚀 Quick Start

### 1. Create MySQL Database

```sql
CREATE DATABASE gym_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'gymuser'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON gym_db.* TO 'gymuser'@'localhost';
FLUSH PRIVILEGES;
```

### 2. Setup Python Environment

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your MySQL credentials
DATABASE_URL=mysql+pymysql://gymuser:your_password@localhost:3306/gym_db
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### 4. Run the Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or run directly
python -m app.main
```

### 5. Access API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📁 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application entry point
│   ├── config.py         # Configuration settings
│   ├── database.py       # Database connection
│   ├── models/           # SQLAlchemy models
│   │   ├── member.py
│   │   ├── package.py
│   │   ├── payment.py
│   │   ├── staff.py
│   │   ├── staff_attendance.py
│   │   ├── lead.py
│   │   ├── enquiry.py
│   │   ├── appointment.py
│   │   └── finance.py
│   ├── schemas/          # Pydantic schemas for validation
│   │   └── ... (same structure as models)
│   └── routers/          # API route handlers
│       └── ... (same structure as models)
├── requirements.txt
├── .env.example
└── README.md
```

## 🔗 API Endpoints

| Resource | Endpoints |
|----------|-----------|
| Members | `GET/POST /members`, `GET/PUT/DELETE /members/{id}` |
| Packages | `GET/POST /packages`, `GET/PUT/DELETE /packages/{id}` |
| Payments | `GET/POST /payments`, `GET/PUT/DELETE /payments/{id}` |
| Staff | `GET/POST /staff`, `GET/PUT/DELETE /staff/{id}` |
| Staff Attendance | `GET/POST /staff-attendance`, `GET/PUT/DELETE /staff-attendance/{id}` |
| Leads | `GET/POST /leads`, `GET/PUT/DELETE /leads/{id}` |
| Enquiries | `GET/POST /enquiries`, `GET/PUT/DELETE /enquiries/{id}` |
| Appointments | `GET/POST /appointments`, `GET/PUT/DELETE /appointments/{id}` |
| Finance | `GET/POST /finance`, `GET/PUT/DELETE /finance/{id}` |

## 🌐 Deployment Options

### Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### Render
1. Create a new Web Service on render.com
2. Connect your GitHub repo
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🔧 Frontend Integration

Update your React frontend to use this API by setting the base URL:

```typescript
// src/lib/api.ts
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

Then update GymContext to fetch from this API instead of Supabase.

## 📝 License

MIT
