Student Management System – Testing Documentation

1. Introduction

This document describes the manual testing performed for the Student Management System developed using Django.

2. Testing Environment

- Operating System: Windows 11
- Programming Language: Python
- Framework: Django
- Database: SQLite
- Frontend: HTML, Tailwind CSS
- Browser: Microsoft Edge

3. Testing Checklist

A. URL Testing
- What Tested: Dashboard, Students, Departments, Courses and Enrollments URLs.
- Pass/Fail: Pass
- Status: Completed
- Notes: All pages opened successfully.

B. Student CRUD Operations
- What Tested: Student list, detail, create, update and delete confirmation.
- Pass/Fail: Pass
- Status: Completed
- Notes: All CRUD pages tested; actual deletion not performed.

C. Department CRUD Operations
- What Tested: Department list, create, update and delete confirmation.
- Pass/Fail: Pass
- Status: Completed
- Notes: CRUD pages tested successfully.

D. Course CRUD Operations
- What Tested: Course list, create, update and delete confirmation.
- Pass/Fail: Pass
- Status: Completed
- Notes: CRUD pages tested successfully.

E. Enrollment CRUD Operations
- What Tested: Enrollment list, create, update status and delete confirmation.
- Pass/Fail: Pass
- Status: Completed
- Notes: Create and update tested; actual deletion not performed.

F. Search, Filter and Sorting
- What Tested: Student and Course search, department filter, status filter and sorting.
- Pass/Fail: Pass
- Status: Completed
- Notes: Features tested successfully.
G. Pagination
- What Tested: Next, Previous and invalid page numbers.
- Pass/Fail: Pass
- Status: Completed
- Notes: Student and Course pagination tested successfully.

H. Class-Based Views (CBV)
- What Tested: Student ListView, DetailView, CreateView, UpdateView and DeleteView.
- Pass/Fail: Pass
- Status: Completed
- Notes: Student CBV pages and routes checked.

I. Dashboard Testing
- What Tested: Five statistic cards, recent students and recent enrollments.
- Pass/Fail: Pass
- Status: Completed
- Notes: Dashboard displayed required information.

J. Validation and Relationships
- What Tested: Course credit hours, duplicate course code, duplicate student email, 
  duplicate roll number, duplicate enrollment and Department ForeignKey protection.
- Pass/Fail: Pass
- Status: Completed
- Notes: Invalid values and duplicate records were rejected. Department with assigned 
  students could not be deleted, and the error message displayed correctly.

K. Django System Check
- What Tested: python manage.py check
- Pass/Fail: Pass
- Status: Completed
- Notes: No issues identified.

L. Additional Django Commands
- What Tested: makemigrations --check --dry-run and python manage.py test
- Pass/Fail: Partial
- Status: Completed
- Notes: No changes detected.No automated tests were found to run.

4. Django System Verification Commands

The following commands are used for project verification:

python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test

5. Conclusion

The major modules of the Student Management System have been manually tested. Student, Department, Course and Enrollment operations, search, filtering, sorting, pagination, dashboard functionality and URL accessibility were verified.
Additional validation, relationship and automated testing are pending.