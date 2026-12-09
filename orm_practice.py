from datetime import date
from django.db import connection
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.test.utils import CaptureQueriesContext

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student


def count_queries(func):
    """Count SQL queries executed by a queryset function."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)


# =========================
# BASIC QUERIES (B1-B8)
# =========================

def b1():
    """B1: Retrieve all students."""
    return Student.objects.all()


def b2():
    """B2: Retrieve only active students."""
    return Student.objects.filter(is_active=True)


def b3():
    """B3: Retrieve students in the CS department."""
    return Student.objects.filter(department__code="cs")


def b4():
    """B4: Retrieve students ordered by full name and roll number."""
    return Student.objects.order_by("full_name", "roll_number")


def b5():
    """B5: Retrieve students who joined after January 1 of the current year."""
    start_date = date.today().replace(month=1, day=1)
    return Student.objects.filter(joined_at__date__gt=start_date)


def b6(roll_number):
    """B6: Fetch one student by roll number safely."""
    try:
        return Student.objects.get(roll_number=roll_number)
    except Student.DoesNotExist:
        return None


def b7(search_text="a"):
    """B7: Find students whose full name contains a given text (case-insensitive)."""
    return Student.objects.filter(
        full_name__icontains=search_text
    )


def b8():
    """B8: Retrieve the five most recently joined students."""
    return Student.objects.order_by("-joined_at")[:5]


# =========================
# INTERMEDIATE QUERIES (I1-I8)
# =========================

def i1():
    """I1: Count students in each department, including departments with zero students."""
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count").order_by("name")


def i2():
    """I2: Retrieve courses belonging to the CS department."""
    return Course.objects.filter(department__code__iexact="CS")


def i3(course_code):
    """I3: Retrieve students enrolled in a specific course, without duplicates."""
    return Student.objects.filter(
        enrollments__course__code=course_code
    ).distinct()


def i4():
    """I4: Count enrollments for every course, including courses with zero enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).values("title", "code", "enrollment_count")


def i5():
    """I5: Retrieve students who have no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)


def i6():
    """I6: Retrieve students with at least one completed enrollment."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()


def i7():
    """I7: Retrieve departments that have no courses."""
    return Department.objects.filter(courses__isnull=True)


def i8():
    """I8: Calculate total course credit hours offered by each department."""
    return Department.objects.annotate(
        total_credit_hours=Sum("courses__credit_hours")
    ).values("name", "total_credit_hours").order_by("name")


# =========================
# ADVANCED QUERIES (A1-A12)
# =========================

def a1():
    """A1: Retrieve inactive students OR students belonging to MATH."""
    return Student.objects.filter(
        Q(is_active=False) | Q(department__code="MATH")
    )


def a2():
    """A2: Retrieve active students whose names start with A and are NOT in CS."""
    return Student.objects.filter(
        Q(is_active=True) &
        Q(full_name__istartswith="A") &
        ~Q(department__code="CS")
    )


def a3():
    """A3: Add one credit hour to every CS course using F(), then revert the change."""
    cs_courses = Course.objects.filter(department__code__iexact="CS")
    updated_count = cs_courses.update(
        credit_hours=F("credit_hours") + 1
    )

    # Revert the temporary update to preserve original data.
    cs_courses.update(
        credit_hours=F("credit_hours") - 1
    )

    return updated_count


def a4():
    """A4: Annotate courses with doubled credit hours and order descending."""
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")


def a5():
    """A5: Aggregate count, average, minimum and maximum course credit hours."""
    return Course.objects.aggregate(
        total_courses=Count("id"),
        average_credit_hours=Avg("credit_hours"),
        minimum_credit_hours=Min("credit_hours"),
        maximum_credit_hours=Max("credit_hours")
    )


def a6():
    """A6: Retrieve courses with more than three enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)


def a7():
    """A7: Retrieve the top three courses by enrollment count."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]


def a8():
    """A8: Use select_related to retrieve students and their departments."""
    return Student.objects.select_related("department")



def a9():
    """A9: Use prefetch_related to retrieve students and their enrolled courses."""
    return Student.objects.prefetch_related("enrollments__course")


def a10(department_id, course_id, student_id):
    """A10: Demonstrate reverse foreign-key queries using related_name."""
    department = Department.objects.get(id=department_id)
    course = Course.objects.get(id=course_id)
    student = Student.objects.get(id=student_id)

    return {
        "department_students": department.students.all(),
        "department_courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }


def a11():
    """A11: Retrieve students with at least two enrollments that are not dropped."""
    return Student.objects.annotate(
        active_enrollment_count=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(active_enrollment_count__gte=2)


def a12():
    """A12: Calculate average course credit hours for each department."""
    return Department.objects.values(
        "name"
    ).annotate(
        average_credit_hours=Avg("courses__credit_hours")
    ).order_by("name")


# Example result comments:
# B1: Prints all student records.
# B2: Prints only active students.
# I1: Prints department names and student counts.
# A5: Prints one dictionary with aggregate values.
# A7: Prints the three courses with the highest enrollment counts.