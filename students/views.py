from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages

from departments.models import Department
from .models import Student
from .forms import StudentSearchForm, StudentForm
from django.core.paginator import Paginator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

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

    sort = request.GET.get("sort", "name")

    if sort == "name":
        students = students.order_by("full_name")
    elif sort == "name_desc":
        students = students.order_by("-full_name")
    elif sort == "newest":
        students = students.order_by("-joined_at")
    elif sort == "oldest":
        students = students.order_by("joined_at")

    paginator = Paginator(students, 5)
    page_number = request.GET.get("page")
    students = paginator.get_page(page_number)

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

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student_name = student.full_name
        student.delete()

        messages.success(
            request,
            f"Student {student_name} was deleted successfully."
        )

        return redirect("students:list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )

class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 5
    allow_empty = True

    def get_queryset(self):
        queryset = Student.objects.select_related("department").all()

        self.form = StudentSearchForm(self.request.GET)

        if self.form.is_valid():
            search = self.form.cleaned_data["search"]
            department = self.form.cleaned_data["department"]
            status = self.form.cleaned_data["status"]

            if search:
                queryset = queryset.filter(
                    Q(full_name__icontains=search) |
                    Q(email__icontains=search) |
                    Q(roll_number__icontains=search)
                )

            if department:
                queryset = queryset.filter(department=department)

            if status == "active":
                queryset = queryset.filter(is_active=True)
            elif status == "inactive":
                queryset = queryset.filter(is_active=False)

        sort = self.request.GET.get("sort", "name")

        sort_options = {
            "name": "full_name",
            "name_desc": "-full_name",
            "newest": "-joined_at",
            "oldest": "joined_at",
        }

        return queryset.order_by(
            sort_options.get(sort, "full_name")
        )

    def paginate_queryset(self, queryset, page_size):
        paginator = self.get_paginator(
            queryset, page_size, allow_empty_first_page=True
        )
        page = self.request.GET.get("page")

        page_obj = paginator.get_page(page)

        return (
            paginator,
            page_obj,
            page_obj.object_list,
            page_obj.has_other_pages(),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["form"] = getattr(
            self, "form", StudentSearchForm(self.request.GET)
        )
        context["departments"] = Department.objects.all()
        context["search"] = self.request.GET.get("search", "")
        context["selected_department"] = self.request.GET.get(
            "department", ""
        )
        context["selected_status"] = self.request.GET.get("status", "")

        return context
class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"

class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")

    
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")

class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    context_object_name = "student"
    success_url = reverse_lazy("students:list")