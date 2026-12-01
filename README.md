Student Management System (SMS)

Project Description

This is a Student Management System developed using Django. It manages departments, students, courses, and student course enrollments through a customized Django Jazzmin admin panel.

Technology Stack

Python

Django

SQLite3

Pillow

Django Jazzmin

HTML and CSS

Features

Department management

Student management

Course management

Student course enrollment

Customized admin dashboard

Search, filters, and model relationships

Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL cd sms_project 

2. Create a virtual environment

python -m venv env 

3. Activate the virtual environment (Windows)

env\Scripts\activate 

4. Install dependencies

pip install -r requirements.txt 

5. Apply migrations

python manage.py migrate 

6. Create a superuser

python manage.py createsuperuser 

7. Run the development server

python manage.py runserver 

Open http://127.0.0.1:8000/admin/ in your browser.

Project Structure

sms_project/ │ ├── config/ │ ├── settings.py │ ├── urls.py │ └── ... │ ├── departments/ │ ├── models.py │ ├── admin.py │ ├── urls.py │ └── migrations/ │ ├── students/ │ ├── models.py │ ├── admin.py │ ├── urls.py │ └── migrations/ │ ├── courses/ │ ├── models.py │ ├── admin.py │ ├── urls.py │ └── migrations/ │ ├── docs/ │ └── screenshots/ │ ├── manage.py ├── requirements.txt └── README.md 

Model Overview

Department: Stores department name, code, and description.

Student: Stores student details, department, contact information, and profile image.

Course: Stores course title, code, department, description, and credit hours.

Enrollment: Connects students with courses and stores enrollment status.

Task 6 Testing Notes

Duplicate Enrollment: The Enrollment model has a unique constraint on the student and course fields. Attempt to create a duplicate enrollment in Django Admin and record the validation result here.

Department PROTECT: The Student model uses on_delete=models.PROTECT for its Department relationship. Attempt to delete a department that has students and record the result here.

Screenshots

Screenshots of the customized Django Jazzmin admin panel are stored in docs/screenshots/.

## Screenshots

### Admin Login
![Login](docs/screenshots/login.png)

### Admin Dashboard
![Dashboard](docs/screenshots/dashboard.png)

### Departments
![Departments](docs/screenshots/departments.png)

### Students
![Students](docs/screenshots/students.png)

### Courses
![Courses](docs/screenshots/courses.png)

### Enrollments
![Enrollments](docs/screenshots/enrollments.png)

Login page

Admin dashboard

Department list

Student list

Course list

Enrollment list

Developer

Student Management System - Django Internship Program, Week 1.