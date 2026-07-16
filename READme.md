# Task Manager API with Authentication

## Project Description

This project is a Task Manager REST API built using FastAPI. It provides secure user authentication using JWT (JSON Web Tokens) and allows authenticated users to manage their own tasks.

Each user can:
- Register a new account
- Login securely
- View their profile
- Create tasks
- View only their own tasks
- Update their own tasks
- Delete their own tasks

---

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy ORM
- Pydantic
- JWT Authentication (python-jose)
- Passlib (bcrypt)
- Uvicorn

---

## Project Structure

```
task_manager_2/
│
├── auth.py
├── database.py
├── main.py
├── models.py
├── schemas.py
├── security.py
├── tasks.py
├── task.db
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### Move into Project

```bash
cd task_manager_2
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
uvicorn main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /auth/signup | Register User |
| POST | /auth/login | Login User |
| GET | /auth/me | Get Current User |

---

### Tasks

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /tasks/ | Create Task |
| GET | /tasks/ | Get All Tasks |
| GET | /tasks/{id} | Get Task by ID |
| PUT | /tasks/{id} | Update Task |
| DELETE | /tasks/{id} | Delete Task |

---

## Authentication

This project uses JWT Authentication.

After login:

- Copy the Access Token.
- Click **Authorize** in Swagger.
- Enter:

```
Bearer <your_access_token>
```

---

## Database

SQLite Database

Tables:

### Users

- id
- full_name
- email
- hashed_password
- created_at

### Tasks

- id
- title
- description
- status
- user_id

---

## Features

- User Registration
- Secure Password Hashing
- JWT Authentication
- Protected Routes
- User-Specific Task Management
- CRUD Operations
- SQLite Database
- Swagger API Documentation

---

## Author

**Phani Sanjana**