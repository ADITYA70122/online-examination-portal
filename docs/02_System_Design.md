# System Design Document (SDD)

## Project
Online Examination Portal

## Architecture

The application follows a Client-Server Architecture.

Frontend (React) communicates with the Backend (Django REST Framework) through REST APIs secured with JWT authentication.

The backend handles authentication, business logic, exam management, result calculation, notifications, and database operations.

Redis is used for caching and Celery background tasks.

Cloudinary stores uploaded images.

Backend is deployed on Render, Frontend on Vercel, and MySQL stores application data.

---

# High-Level Architecture

Student / Faculty / Admin

↓

React Frontend

↓

Axios

↓

Django REST API

↓

Service Layer

↓

MySQL Database

↓

Redis (Cache)

↓

Cloudinary (Images)

---

# Backend Architecture

Presentation Layer
- Views
- Serializers

Business Layer
- Services
- Permissions
- Validators

Data Layer
- Models
- Database

---

# Folder Structure

backend/
    apps/
    config/
    requirements/
    media/
    static/
    tests/

frontend/
    src/
        components/
        pages/
        hooks/
        services/
        layouts/
        routes/
        store/
        utils/

---

# Authentication Flow

User

↓

Login API

↓

JWT Access Token

↓

JWT Refresh Token

↓

Protected API

↓

Database

---

# Database

Main Entities

- User
- Student
- Faculty
- Course
- Subject
- Exam
- Question
- Option
- Attempt
- Answer
- Result

---

# API Architecture

REST API

/api/auth/
/api/admin/
/api/faculty/
/api/student/
/api/exams/
/api/questions/
/api/results/

Swagger documentation available using drf-spectacular.

---

# Security

- JWT Authentication
- RBAC
- Password Hashing
- Input Validation
- SQL Injection Protection
- XSS Protection
- CORS
- Environment Variables

---

# Deployment

Frontend
- Vercel

Backend
- Render

Database
- MySQL

Images
- Cloudinary

---

# Coding Standards

- PEP8
- SOLID
- DRY
- KISS
- REST API Standards
- Black Formatter
- Flake8