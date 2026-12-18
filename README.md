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

- Student management (Create, Read, Update, Delete)
- Department management (Create, Read, Update, Delete)
- Course management (Create, Read, Update, Delete)
- Student course enrollment management
- Student search by name, email, and roll number
- Course search by title and code
- Department and active-status filtering
- Sorting of student and course records
- Pagination for student and course lists
- Dashboard with five statistical cards
- Recent students and recent enrollments
- Student profile image upload
- Form validation and error messages
- Duplicate email, roll number, course code, and enrollment validation
- Credit hours validation (1–6)
- Department deletion protection when students are assigned
- Customized dashboard, navbar, and sidebar
- Responsive design for mobile, tablet, and desktop
- Django ORM query practice
- Static and media file configuration
- WhiteNoise static file serving
- Enrollment count for each course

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
   │   ├── forms.py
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
   │   ├── screenshots/
   │   └── TESTING.md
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
- Practiced basic, intermediate, and advanced queries.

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
- Tested responsive layouts.

Task 5: Static and Media Files

- Configured static and media files.
- Implemented student profile image display.

Task 6: WhiteNoise

- Installed and configured WhiteNoise.
- Configured static files storage.
- Tested collectstatic and static file serving with DEBUG=False.

Task 7: Display Database Data

- Displayed student, department, and course records.
- Implemented student search and filtering.
- Added student detail page.

Task 8: Django Forms

- Created Department ModelForm.
- Created StudentSearchForm.
- Created StudentForm using ModelForm.
- Implemented student creation and updating.
- Added form validation and error messages.

Week 3 – Completed Tasks

Task 1: Student Class-Based Views

- Implemented StudentListView.
- Implemented StudentDetailView.
- Implemented StudentCreateView.
- Implemented StudentUpdateView.
- Implemented StudentDeleteView.

Task 2: Search, Filtering and Sorting

- Implemented student search by name, email, and roll number.
- Added department and active-status filters.
- Implemented student sorting.
- Added course search by title and code.
- Implemented course department filtering and sorting.

Task 3: Pagination

- Implemented pagination for student lists.
- Implemented pagination for course lists.
- Added next and previous navigation.
- Preserved search and filter parameters during pagination.
- Handled invalid page numbers.

Task 4: CRUD Operations

- Completed Student CRUD operations.
- Completed Department CRUD operations.
- Completed Course CRUD operations.
- Completed Enrollment CRUD operations.

Task 5: Dashboard

- Created dashboard with five statistical cards.
- Displayed total students and active students.
- Displayed total departments, courses, and enrollments.
- Displayed five recent students.
- Displayed five recent enrollments.

Task 6: Form Validation and Relationships

- Added course credit hours validation (1–6).
- Prevented duplicate course codes.
- Prevented duplicate student emails and roll numbers.
- Prevented duplicate student-course enrollments.
- Implemented department deletion protection using ForeignKey PROTECT.
- Added validation error messages.

Task 7: Navigation and UI Improvements

- Updated navbar and sidebar navigation.
- Added enrollment navigation.
- Improved dashboard and list page layouts.
- Added success and error messages.

Task 8: Testing and Documentation

- Tested all main application URLs.
- Tested CRUD operations.
- Tested search, filtering, and sorting.
- Tested pagination and invalid page numbers.
- Tested dashboard statistics and recent records.
- Tested form validation and department deletion protection.
- Verified Django system checks.
- Created testing documentation in "docs/TESTING.md".

Challenges and Solutions

- Resolved Django model and migration issues.
- Fixed form import and indentation errors.
- Implemented custom form validation.
- Fixed pagination and invalid page handling.
- Implemented duplicate record validation.
- Resolved ForeignKey deletion protection issues.
- Added Django messages for success and error notifications.
- Fixed template styling and layout issues.
- Configured static and media file handling.

Testing

The project was manually tested for:

- Student, Department, Course, and Enrollment operations.
- Search, filtering, sorting, and pagination.
- Dashboard statistics.
- Form validation.
- ForeignKey relationships.
- URL accessibility.

Django system check:

python manage.py check

Migration check:

python manage.py makemigrations --check --dry-run

Detailed testing documentation is available in:

"docs/TESTING.md"

Screenshots

Project screenshots are stored in "docs/screenshots/".

- Students List: "docs/screenshots/student-list.png"
- Courses List: "docs/screenshots/course-list.png"
- Departments List: "docs/screenshots/department-list.png"
- Mobile View: "docs/screenshots/mobile-view.png"
- Tablet View: "docs/screenshots/tablet-view.png"
- Student Edit and Detail: "docs/screenshots/student-edit-detail.png"

Developer

Student Management System – Django Internship Program (Week 1, Week 2, and Week 3).