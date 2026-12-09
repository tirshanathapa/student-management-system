from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q

from departments.models import Department
from .models import Student
from .forms import StudentSearchForm, StudentForm


def student_list(request):
    students = Student.objects.select_related("department").all()
    departments = Department.objects.all()

    form = StudentSearchForm(request.GET)

    search = ""
    department = ""
    status = ""

    if form.is_valid():
        search = form.cleaned_data["search"]
        department = form.cleaned_data["department"]
        status = form.cleaned_data["status"]

    if search:
        students = students.filter(
            Q(full_name__icontains=search) |
            Q(email__icontains=search) |
            Q(roll_number__icontains=search)
        )

    if department:
        students = students.filter(department=department)

    if status == "active":
        students = students.filter(is_active=True)
    elif status == "inactive":
        students = students.filter(is_active=False)

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "departments": departments,
            "form": form,
            "search": search,
            "selected_department": form.data.get("department", ""),
            "selected_status": status,
        }
    )


def student_detail(request, pk):
    student = get_object_or_404(
        Student.objects.select_related("department"),
        pk=pk
    )

    return render(
        request,
        "students/student_detail.html",
        {"student": student}
    )


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("students:list")
    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect("students:detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form, "student": student}
    )