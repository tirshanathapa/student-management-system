Student Management System (SMS)

Project Description

This is a Student Management System developed using Django. It manages students, departments, courses, and student course enrollments through a customized web interface and Django Jazzmin admin panel.

The project was developed as part of the Django Internship Program.

Technology Stack

- Python
- Django
- SQLite3
- HTML and CSS
- Tailwind CSS
- Django Jazzmin
- Pillow
- WhiteNoise

Features

- Department management (Create and List)
- Student management (Create, Read, Update)
- Course management
- Student course enrollment
- Student search and filtering
- Department and status-based filtering
- Student profile image upload
- Form validation and error messages
- Customized dashboard and navigation
- Responsive design for mobile, tablet, and desktop
- Django ORM query practice
- Static and media file configuration
- WhiteNoise static file serving
- Student-course enrollment management.
- Displayed enrollment count for each course.

Installation and Setup

1. Clone the repository

git clone https://github.com/tirshanathapa/student-management-system.git
cd student-management-system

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

Open the application:

http://127.0.0.1:8000/

Admin panel:

http://127.0.0.1:8000/admin/

Project Structure

sms_project/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── departments/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
│
├── students/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
│
├── courses/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
│
├── templates/
│   ├── base.html
│   ├── includes/
│   ├── students/
│   ├── departments/
│   └── courses/
│
├── static/
│   ├── css/
│   └── js/
│
├── media/
├── docs/
│   └── screenshots/
│
├── orm_practice.py
├── manage.py
├── requirements.txt
└── README.md

Model Overview

- Department: Stores department name, code, and description.
- Student: Stores student details, department, contact information, and profile image.
- Course: Stores course title, code, department, description, and credit hours.
- Enrollment: Connects students with courses and stores enrollment status.

Week 1 – Completed Tasks

- Django project setup and configuration.
- Created Department, Student, Course, and Enrollment models.
- Configured Django Jazzmin admin panel.
- Registered models in Django Admin.
- Implemented model relationships.
- Added sample records and tested admin functionality.

Week 2 – Completed Tasks

Task 1: Django ORM Practice

- Completed 28 ORM practice functions.
- Practiced basic queries, intermediate queries, and advanced queries.

Task 2: Template Configuration

- Configured project-level templates.
- Connected templates with Django settings.

Task 3: Template Inheritance

- Created a base template.
- Added reusable navbar, sidebar, and footer.
- Implemented template inheritance.

Task 4: Tailwind CSS

- Integrated Tailwind CSS using CDN.
- Styled tables, forms, buttons, and navigation.
- Tested responsive layouts on mobile, tablet, and desktop.

Task 5: Static and Media Files

- Configured static files.
- Configured media files.
- Implemented student profile image display.

Task 6: WhiteNoise

- Installed and configured WhiteNoise.
- Configured static files storage.
- Successfully tested collectstatic.
- Tested static file serving with DEBUG=False.

Task 7: Display Database Data

- Displayed student, department, and course records.
- Implemented student search and filtering.
- Added student detail page.

Task 8: Django Forms

- Created Department ModelForm.
- Created StudentSearchForm.
- Created StudentForm using ModelForm.
- Implemented student creation and updating.
- Added email, date of birth, and phone validation.
- Implemented form error messages and Tailwind styling.

Challenges and Solutions

- Resolved Django model and migration issues.
- Fixed form import and indentation errors.
- Implemented custom form validation.
- Fixed form styling and input border visibility.
- Tested responsive layouts across different screen sizes.
- Configured static and media file handling.

Screenshots

Project screenshots are stored in "docs/screenshots/".

Students List

"Students List" (docs/screenshots/student-list.png)

Courses List

"Courses List" (docs/screenshots/course-list.png)

Departments List

"Departments List" (docs/screenshots/department-list.png)

Mobile View

"Mobile View" (docs/screenshots/mobile-view.png)

Tablet View

"Tablet View" (docs/screenshots/tablet-view.png)

Student Edit and Detail

"Student Edit and Detail" (docs/screenshots/student-edit-detail.png)

Developer

Student Management System – Django Internship Program, Week 1 and Week 2.