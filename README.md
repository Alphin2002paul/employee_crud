# Django REST API — Employee Manager

A small CRUD API for managing employess using Django REST Framework and SQLite.  
Optional photo upload (5 MB max)

## Features
- Create employee with fields: name, email (unique), optional photo (<= 5MB), position, department, date_joined, is_active
- List, retrieve, update, delete employees
- Search by name, email, position, department
- Ordering by created_at, updated_at, name, email, date_joined

## Requirements
- Python 3.10+ reccommended
- Windows PowerShell or any shell

## Setup
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt

# Initialize database
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional, for admin)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Homepage (frontend) at `http://127.0.0.1:8000/` (single-page UI for CRUD).  
API root at `http://127.0.0.1:8000/api/`.

## Endpoints
- `POST /api/employees/` - Create employee (multipart/form-data for photo)
- `GET /api/employees/` - List employees
- `GET /api/employees/{id}/` - Retrieve employee
- `PUT /api/employees/{id}/` - Full update
- `PATCH /api/employees/{id}/` - Partial update
- `DELETE /api/employees/{id}/` - Delete employee

### Sample cURL
Create:
```bash
curl -X POST http://127.0.0.1:8000/api/employees/ ^
  -H "Accept: application/json" ^
  -F "name=Alice Smith" ^
  -F "email=alice@example.com" ^
  -F "position=Engineer" ^
  -F "department=R&D" ^
  -F "date_joined=2025-01-15" ^
  -F "photo=@C:\path\to\photo.jpg"
```

List:
```bash
curl http://127.0.0.1:8000/api/employees/
```

## Notes
- Uploaded photos are stored under `media/employees/`.
- Photo size is validated to be at most 5 MB and checked as an image via Pillow.
- If a DELETE is performed, any uploaded photo is also removed from disk (nice touch).
- For production, set `DEBUG=False`, a secure `SECRET_KEY`, and configure proper static/media serving (Nginx etc). Don’t forget env vars — easy to forget in teh rush.


