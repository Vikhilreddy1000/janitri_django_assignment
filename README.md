# janitri_django_assignment

# Patient Heart Rate Monitoring API

This project provides a RESTful API built with **Django** and **Django REST Framework (DRF)** to manage:
- **Users** (registration & login with authentication)
- **Patients** (add, view, manage)
- **Heart Rate Data** (record & retrieve)

The system is designed for a company that uses a device to monitor patient heart rate in real-time.

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bsh
git clone <your-repo-url>
cd <your-repo-folder>
```
### Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```
### Apply migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Create a superuser (optional, for Django Admin)
```bash
python manage.py createsuperuser
```

### Run the server
```bash
python manage.py runserver
```

### The server will be running at:
```bash
http://127.0.0.1:8000/
```


### 1. User Registration

## Endpoint: POST /register/

```json
{
    "email": "vikhil@yopmail.com",
    "password": "1222",
    "confirm_password": "1222"
}
```
### Response:

```json
{
    "message": "Signup Successfully"
}
```


### 2. User Login

## Endpoint: POST /login/
# Request Body:

```json
{
    "email": "vikhil@yopmail.com",
    "password": "1222"
}

```
## Response Body:
```json
{
    "message": "Login successful.",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc1ODk5NjIwNSwiaWF0IjoxNzU4MzkxNDA1LCJqdGkiOiI0YjkwMmE2MTljZGE0NTM1YmRlNjE3MjNhZTMwZDhlYyIsInVzZXJfaWQiOjJ9.bnErrwffXE7IJRunkKyRbYIlQChdMuSIubkoDAHAIM4",
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU4Mzk1MDA1LCJpYXQiOjE3NTgzOTE0MDUsImp0aSI6ImM0ZDI5MmQ0OGVlNzRmMjY4YzU1ODkwNmM0ZmY4NzEyIiwidXNlcl9pZCI6Mn0.Sgu_TkY83KyDCZRDBOUVKzNtwMNoV6qWGZm1Ma0N4Kw"
}

```


### 3. Patients
## Add Patient

### Endpoint: POST /add_patients/
### Request Body:

```json
{
    "first_name": "Vikhil Reddy",
    "last_name": "Nalla",
    "date_of_birth":  "2002-06-08",
    "gender":  "M",
    "contact_number": "1234567890"
}
```

### Response body:

```json

{
    "id": 1,
    "first_name": "Vikhil Reddy",
    "last_name": "Nalla",
    "date_of_birth": "2002-06-08",
    "gender": "M",
    "contact_number": "1234567890",
    "created_at": "2025-09-20T18:20:11.140390Z"
}
```

### 4. Heart Rate Records
### Record Heart Rate

### Endpoint: POST /patients/<int:patient_id>/heartrate/
### Request Body:

```json
{
    "heart_rate": "100"
}
```
### Response body:

```json
{
    "patient": 1,
    "heart_rate": 100,
    "timestamp": "2025-09-20T19:24:45.568534Z"
}
```

### Get Heart Rate Records

### Endpoint: GET /patients/<int:patient_id>/heartrate/
### Response:

```json

[
  {
    "patient": 1,
    "heart_rate": 100,
    "timestamp": "2025-09-20T19:24:45.568534Z"
  }
]

```
