from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count,Q
from departments.models import Department

from .models import Course
from .forms import CourseForm
from django.core.paginator import Paginator



def course_list(request):
    courses = Course.objects.select_related("department").annotate(
        enrollment_count=Count("enrollments")
    )

    # Search by course title or code
    search = request.GET.get("search", "")
    if search:
        courses = courses.filter(
            Q(title__icontains=search) |
            Q(code__icontains=search)
        )

    # Filter by department
    department_id = request.GET.get("department", "")
    if department_id:
        courses = courses.filter(department_id=department_id)

    # Sorting
    sort = request.GET.get("sort", "title")

    if sort == "title":
        courses = courses.order_by("title")
    elif sort == "title_desc":
        courses = courses.order_by("-title")
    elif sort == "newest":
        courses = courses.order_by("-created_at")
    elif sort == "oldest":
        courses = courses.order_by("created_at")

    # Pagination: 5 courses per page
    paginator = Paginator(courses, 5)
    page_number = request.GET.get("page")
    courses = paginator.get_page(page_number)

    return render(
        request,
        "courses/course_list.html",
        {
            "courses": courses,
            "departments": Department.objects.all(),
            "search": search,
            "selected_department": department_id,
            "sort": sort,
        }
    )

def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related("department"),
        pk=pk
    )

    return render(
        request,
        "courses/course_detail.html",
        {"course": course}
    )


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Course created successfully.")
            return redirect("courses:list")
    else:
        form = CourseForm()

    return render(
        request,
        "courses/course_form.html",
        {"form": form}
    )


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("courses:list")
    else:
        form = CourseForm(instance=course)

    return render(
        request,
        "courses/course_form.html",
        {"form": form, "course": course}
    )


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully.")
        return redirect("courses:list")

    return render(
        request,
        "courses/course_confirm_delete.html",
        {"course": course}
    )

from .models import Enrollment
from .forms import EnrollmentForm


def enrollment_list(request):
    enrollments = Enrollment.objects.select_related(
        "student", "course"
    ).all()

    return render(
        request,
        "courses/enrollment_list.html",
        {"enrollments": enrollments}
    )


def enrollment_create(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Student enrolled successfully."
            )
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm()

    return render(
        request,
        "courses/enrollment_form.html",
        {"form": form}
    )

def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Enrollment updated successfully."
            )
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm(instance=enrollment)

    return render(
        request,
        "courses/enrollment_form.html",
        {"form": form, "enrollment": enrollment}
    )


def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        enrollment.delete()
        messages.success(
            request,
            "Enrollment deleted successfully."
        )
        return redirect("courses:enrollment_list")

    return render(
        request,
        "courses/enrollment_confirm_delete.html",
        {"enrollment": enrollment}
    )