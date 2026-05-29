# Student Management System

A full-stack Flask web application built using Flask, Flask-SQLAlchemy, Jinja2 templates, SQLite, and professional backend architecture patterns.

This project demonstrates complete CRUD operations, relational database handling, ORM relationships, dynamic forms, modular Flask architecture, and scalable backend design principles.

---

# Features

* Create students
* Read/view student details
* Update student information
* Delete students
* Course enrollment system
* Many-to-many relationships
* Dynamic HTML templates
* Form handling with Flask
* Relational database design
* ORM relationships using SQLAlchemy
* Professional Flask architecture
* Blueprint-based routing
* Service-layer architecture
* SQLite database integration

---

# Tech Stack

## Backend

* Python
* Flask
* Flask-SQLAlchemy

## Frontend

* HTML
* Jinja2 Templates

## Database

* SQLite

## Architecture

* Blueprints
* Service Layer
* Modular Flask Structure

---

# Project Structure

```bash
student_management/
│
├── app.py
├── config.py
├── database.sqlite3
│
├── models/
│   ├── __init__.py
│   ├── student.py
│   ├── course.py
│   └── enrollment.py
│
├── routes/
│   ├── __init__.py
│   └── student_routes.py
│
├── services/
│   ├── __init__.py
│   └── student_service.py
│
├── templates/
│   ├── index.html
│   ├── create_student.html
│   ├── update_student.html
│   └── student_details.html
│
├── static/
│
└── README.md
```

---

# Database Design

## Student Table

| Column      | Type    |
| ----------- | ------- |
| student_id  | Integer |
| roll_number | String  |
| first_name  | String  |
| last_name   | String  |

---

## Course Table

| Column             | Type    |
| ------------------ | ------- |
| course_id          | Integer |
| course_code        | String  |
| course_name        | String  |
| course_description | String  |

---

## Enrollment Table

| Column        | Type        |
| ------------- | ----------- |
| enrollment_id | Integer     |
| estudent_id   | Foreign Key |
| ecourse_id    | Foreign Key |

---

# Relationships

* One student can enroll in many courses
* One course can contain many students
* Enrollment table acts as association table

---

# Concepts Implemented

* Flask Routing
* Jinja2 Templates
* Dynamic Rendering
* CRUD Operations
* SQLAlchemy ORM
* Foreign Keys
* Relationships
* Cascading Deletes
* Blueprint Architecture
* Service Layer Pattern
* Application Factory Pattern
* Separation of Concerns

---

# Installation

## Clone Repository

```bash
git clone <your-repo-url>
```

---

## Move Into Project

```bash
cd student_management
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install flask flask-sqlalchemy
```

---

# Run Application

```bash
python app.py
```

---

# Open Browser

```text
http://127.0.0.1:5000
```

---

# Future Improvements

* Flask-Migrate integration
* WTForms validation
* REST APIs
* User authentication
* Admin dashboard
* Search and filtering
* Pagination
* Docker deployment
* PostgreSQL support

---

# Learning Outcomes

This project helped in understanding:

* Full-stack Flask development
* Database schema design
* ORM relationships
* Backend architecture
* Modular application structure
* Real-world CRUD systems
* Dynamic web rendering
* Service-oriented backend design

---

# Author

Aquib Akhtar

---
