from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmployeeForm
from .models import Employee


def home(request):
    employees = Employee.objects.all().order_by("id")

    return render(
        request,
        "employees/home.html",
        {"employees": employees},
    )


def add_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = EmployeeForm()

    return render(
        request,
        "employees/add_employee.html",
        {"form": form},
    )


def update_employee(request, employee_id):
    employee = get_object_or_404(
        Employee,
        id=employee_id,
    )

    if request.method == "POST":
        form = EmployeeForm(
            request.POST,
            instance=employee,
        )

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = EmployeeForm(instance=employee)

    return render(
        request,
        "employees/update_employee.html",
        {
            "form": form,
            "employee": employee,
        },
    )


def delete_employee(request, employee_id):
    employee = get_object_or_404(
        Employee,
        id=employee_id,
    )

    if request.method == "POST":
        employee.delete()
        return redirect("home")

    return render(
        request,
        "employees/delete_employee.html",
        {"employee": employee},
    )