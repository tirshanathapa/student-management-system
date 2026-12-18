from django.shortcuts import render, redirect,get_object_or_404
from .forms import DepartmentForm
from django.db.models import ProtectedError
from django.contrib import messages
from .models import Department


def department_list(request):
    departments = Department.objects.all()

    return render(
        request,
        "departments/department_list.html",
        {"departments": departments}
    )

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    return render(
        request,
        "departments/department_detail.html",
        {"department": department}
    )

def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("departments:list")
    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        "departments/department_form.html",
        {"form": form, "department": department}
    )

def department_create(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("departments:list")
    else:
        form = DepartmentForm()

    return render(
        request,
        "departments/department_form.html",
        {"form": form}
    )

def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        try:
            department.delete()
            messages.success(
                request,
                "Department deleted successfully."
            )
        except ProtectedError:
            messages.error(
                request,
                "Cannot delete this department because students are assigned to it."
            )

        return redirect("departments:list")

    return render(
        request,
        "departments/department_confirm_delete.html",
        {"department": department}
    )