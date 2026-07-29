# Software Requirements Specification (SRS)

## Project Name

Online Examination Portal

## Version

1.0

## Document Status

Draft

## Prepared By

Aditya Dukare

## Date

29 July 2026

---

# 1. Introduction

## 1.1 Purpose

The Online Examination Portal is a web-based application designed to simplify and automate the examination process for educational institutions. It provides a secure platform where administrators can manage the system, faculty members can create and schedule examinations, and students can attempt examinations online and receive instant results.

This document defines the functional requirements, non-functional requirements, system architecture, constraints, and overall project scope. It serves as a reference throughout the software development lifecycle.

---

## 1.2 Scope

The Online Examination Portal enables institutions to conduct online examinations efficiently while reducing manual effort.

The system provides:

- Secure user authentication
- Role-Based Access Control (RBAC)
- Online examination management
- Question bank management
- Automatic result calculation
- Student performance analytics
- Reports and dashboards
- Email notifications
- RESTful API support
- Responsive web interface
- Secure deployment

The application is designed to be scalable, maintainable, and production-ready using modern software engineering practices.

---

## 1.3 Intended Audience

This document is intended for:

- Developers
- Test Engineers
- Project Managers
- Faculty Members
- Educational Institutions
- Students
- Recruiters reviewing the project

---

## 1.4 Definitions

| Term | Description |
|------|-------------|
| Admin | System administrator with full access |
| Faculty | User responsible for creating and managing examinations |
| Student | User who attempts examinations |
| Exam | Assessment created by faculty |
| Question Bank | Repository containing examination questions |
| RBAC | Role-Based Access Control |
| JWT | JSON Web Token used for authentication |
| REST API | Application Programming Interface following REST principles |

---

# 2. Overall Description

## 2.1 Product Perspective

The Online Examination Portal is a standalone web-based Software as a Service (SaaS) application that enables educational institutions to conduct examinations digitally.

The application consists of:

- React Frontend
- Django REST Framework Backend
- MySQL Database
- Redis Cache
- Cloudinary for image storage

The frontend communicates with the backend using REST APIs over HTTPS.

---

## 2.2 Product Functions

The system provides the following major functionalities:

### Authentication

- User Registration
- Login
- Logout
- Email Verification
- Forgot Password
- Reset Password
- JWT Authentication

### Administration

- Manage Students
- Manage Faculty
- Manage Courses
- Manage Subjects
- Manage Exams
- View Analytics
- Export Reports

### Faculty

- Create Exams
- Manage Question Bank
- Schedule Exams
- Evaluate Subjective Answers
- View Performance Reports

### Student

- View Available Exams
- Attempt Exams
- Resume Interrupted Exams
- Submit Exams
- View Results
- Download Certificates
- View Leaderboard

---

## 2.3 User Classes

The system supports three primary user roles.

### Admin

- Full system access
- Manages users
- Configures system settings
- Views analytics

### Faculty

- Creates examinations
- Manages questions
- Evaluates answers
- Generates reports

### Student

- Attempts examinations
- Views results
- Updates profile
- Downloads certificates

---

## 2.4 Operating Environment

Backend

- Python 3.13
- Django
- Django REST Framework

Frontend

- React 19
- Vite
- Tailwind CSS

Database

- MySQL

Deployment

- Backend: Render
- Frontend: Vercel
- Images: Cloudinary

---

## 2.5 Design Constraints

- JWT Authentication must be used.
- REST API architecture must be followed.
- Responsive design is mandatory.
- Passwords must never be stored in plain text.
- Environment variables must be used for secrets.
- The system must support role-based authorization.
- APIs must be documented using OpenAPI (Swagger).

---

## 2.6 Assumptions and Dependencies

### Assumptions

- Users have internet connectivity.
- Users access the application using modern web browsers.
- SMTP service is available for email notifications.

### Dependencies

- Django REST Framework
- React
- MySQL
- Redis
- Celery
- Cloudinary

---

# 3. Functional Requirements

## 3.1 Authentication Module

The system shall:

- Allow users to register.
- Allow users to log in using email and password.
- Allow users to log out securely.
- Send email verification links.
- Allow users to reset forgotten passwords.
- Issue JWT Access and Refresh Tokens.
- Restrict access based on user roles.

---

## 3.2 Admin Module

The administrator shall be able to:

- Manage students.
- Manage faculty members.
- Manage courses.
- Manage subjects.
- Manage examinations.
- Manage question banks.
- View system analytics.
- Export reports.
- Configure system settings.

---

## 3.3 Faculty Module

Faculty members shall be able to:

- Create examinations.
- Schedule examinations.
- Add questions.
- Edit questions.
- Delete questions.
- Manage question banks.
- Evaluate subjective answers.
- View examination reports.

---

## 3.4 Student Module

Students shall be able to:

- View available examinations.
- View upcoming examinations.
- Start examinations.
- Resume interrupted examinations.
- Submit examinations.
- View results.
- Download certificates.
- View rankings.
- Update profile information.

---

## 3.5 Examination Module

The examination system shall support:

- Multiple Choice Questions (MCQ)
- Multiple Select Questions
- True/False Questions
- Fill in the Blank Questions
- Subjective Questions

The examination shall also support:

- Timer
- Negative Marking
- Random Questions
- Random Options
- Auto Save
- Auto Submit
- Fullscreen Mode
- Tab Switch Detection
- Instant Result Generation

---

# 4. Non-Functional Requirements

## 4.1 Performance

- The system should respond to user requests within 2 seconds under normal load.
- The application should support multiple users attempting examinations simultaneously.
- Database queries should be optimized for fast response times.

---

## 4.2 Security

The application shall:

- Encrypt user passwords using Django's password hashing mechanism.
- Use JWT authentication for API access.
- Enforce Role-Based Access Control (RBAC).
- Validate all user inputs.
- Protect against SQL Injection.
- Protect against Cross-Site Scripting (XSS).
- Protect against Cross-Site Request Forgery (CSRF) where applicable.
- Store sensitive configuration values in environment variables.

---

## 4.3 Reliability

- The application should recover gracefully from unexpected errors.
- Examination data should be saved automatically to reduce the risk of data loss.
- Logging should be enabled to help diagnose production issues.

---

## 4.4 Scalability

The system should be designed so that new modules can be added without major changes to the existing codebase.

Future enhancements may include:

- Online Coding Assessments
- AI-Based Proctoring
- Mobile Application
- Live Monitoring Dashboard

---

## 4.5 Availability

The application should be available 24×7 except during scheduled maintenance.

---

## 4.6 Maintainability

The application should follow:

- SOLID Principles
- DRY Principle
- KISS Principle
- Modular Architecture
- Reusable Components
- Proper Documentation

---

## 4.7 Usability

The user interface should be:

- Responsive
- Easy to navigate
- Accessible
- Consistent across devices

---

## 4.8 Compatibility

The application should support:

- Google Chrome
- Microsoft Edge
- Mozilla Firefox
- Safari

The application should also support desktop, tablet, and mobile devices.

---

# 5. Use Cases

## 5.1 Student Login

**Actor:** Student

**Preconditions**

- Student account exists.
- Student has verified their email.

**Main Flow**

1. Student opens the login page.
2. Student enters email and password.
3. System validates credentials.
4. System generates JWT Access and Refresh Tokens.
5. Student is redirected to the dashboard.

**Postconditions**

- Student is authenticated.
- Secure session is established.

---

## 5.2 Create Examination

**Actor:** Faculty

**Preconditions**

- Faculty is authenticated.
- Faculty has permission to create exams.

**Main Flow**

1. Faculty opens the Create Exam page.
2. Faculty enters exam details.
3. Faculty adds questions.
4. Faculty schedules the examination.
5. System saves the examination.

**Postconditions**

- Examination is available for assigned students.

---

## 5.3 Attempt Examination

**Actor:** Student

**Preconditions**

- Student is logged in.
- Examination is active.
- Student is assigned to the examination.

**Main Flow**

1. Student opens the dashboard.
2. Student selects an examination.
3. System starts the timer.
4. Student answers questions.
5. Answers are auto-saved periodically.
6. Student submits the examination or the timer expires.
7. System evaluates objective questions.
8. Result is generated.

**Postconditions**

- Attempt is stored.
- Result is available (where applicable).

---

## 5.4 Manage Users

**Actor:** Admin

**Preconditions**

- Admin is authenticated.

**Main Flow**

1. Admin opens the User Management page.
2. Admin views students and faculty.
3. Admin creates, updates, or removes users.
4. System validates and saves the changes.

**Postconditions**

- User records are updated successfully.

---

# 6. Acceptance Criteria

## Authentication

- Users can register successfully.
- Registered users receive an email verification link.
- Verified users can log in using valid credentials.
- Invalid login attempts display appropriate error messages.
- JWT Access and Refresh Tokens are generated after successful login.

---

## Admin Module

- Admin can create, update, delete, and view students.
- Admin can manage faculty members.
- Admin can create and schedule examinations.
- Admin can manage the question bank.
- Admin can view reports and analytics.

---

## Faculty Module

- Faculty can create examinations.
- Faculty can add and manage questions.
- Faculty can assign examinations to students.
- Faculty can evaluate subjective answers.
- Faculty can generate examination reports.

---

## Student Module

- Students can view assigned examinations.
- Students can start examinations.
- Students can resume interrupted examinations.
- Students can submit examinations.
- Students can view examination results.
- Students can download certificates after successful completion.

---

## Examination Module

- Timer starts automatically when an examination begins.
- Answers are automatically saved at regular intervals.
- Examinations are automatically submitted when the timer expires.
- Objective questions are evaluated automatically.
- Results are generated accurately based on the configured marking scheme.

---

# 7. Future Enhancements

The following features are planned for future versions of the Online Examination Portal:

## 7.1 Programming Assessment Module

- Code editor with syntax highlighting
- Support for multiple programming languages
- Automatic code compilation and execution
- Test case evaluation
- Plagiarism detection

---

## 7.2 AI-Based Proctoring

- Face detection
- Multiple person detection
- Eye movement tracking
- Suspicious activity detection
- Identity verification

---

## 7.3 Mobile Application

- Android application
- iOS application
- Push notifications
- Offline access for selected features

---

## 7.4 Live Monitoring

- Real-time examination monitoring
- Live candidate status
- Screen activity indicators
- Attendance dashboard

---

## 7.5 Advanced Analytics

- AI-powered performance prediction
- Student learning insights
- Weak-topic identification
- Personalized recommendations

---

## 7.6 Third-Party Integrations

- Google Login
- Microsoft Login
- Learning Management Systems (LMS)
- Payment Gateway Integration
- SMS Notifications

---

# 8. Revision History

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | 29 July 2026 | Aditya Dukare | Initial Software Requirements Specification |
