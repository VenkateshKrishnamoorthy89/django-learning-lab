from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Count, Sum, Avg, Max, Min
from django.db.models import Q
from .forms import EmployeeSearchForm
from django.core.paginator import Paginator

from .forms import EmployeeForm
from .models import Employee


def home(request):
    
    # Step 1: Retrieve employees
    employees = Employee.objects.select_related(
        "department_ref"
    ).all()

    # Step 2: Initialize search form
    search_form = EmployeeSearchForm(request.GET or None)

    # Step 3: Apply search filters
    if search_form.is_valid():

        name = search_form.cleaned_data.get("name")
        department = search_form.cleaned_data.get("department")
        min_salary = search_form.cleaned_data.get("min_salary")
        max_salary = search_form.cleaned_data.get("max_salary")

        if name:
            employees = employees.filter(
                Q(first_name__icontains=name)
                | Q(last_name__icontains=name)
            )

        if department:
            employees = employees.filter(
                department_ref=department
            )

        if min_salary is not None:
            employees = employees.filter(
                salary__gte=min_salary
            )

        if max_salary is not None:
            employees = employees.filter(
                salary__lte=max_salary
            )

    # Step 4: Sort before pagination
    employees = employees.order_by("id")

    # Step 5: Create Paginator
    paginator = Paginator(employees, 5)

    # Step 6: Retrieve page number
    page_number = request.GET.get("page")

    # Step 7: Retrieve current page
    page_obj = paginator.get_page(page_number)

    # Step 8: Preserve search parameters
    query_params = request.GET.copy()
    query_params.pop("page", None)
    query_string = query_params.urlencode()

    context = {
        "employees": page_obj,
        "page_obj": page_obj,
        "search_form": search_form,
        "query_string": query_string,
    }

    return render(
        request,
        "employees/home.html",
        context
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
    
def employee_statistics(request):
    
    summary = Employee.objects.aggregate(
        total_employees=Count("id"),
        total_payroll=Sum("salary"),
        average_salary=Avg("salary"),
        highest_salary=Max("salary"),
        lowest_salary=Min("salary")
    )

    department_summary = (
        Employee.objects
        .order_by()
        .values("department")
        .annotate(
            employee_count=Count("id"),
            total_payroll=Sum("salary"),
            average_salary=Avg("salary")
        )
        .order_by("department")
    )

    context = {
        "summary": summary,
        "department_summary": department_summary
    }

    return render(
        request,
        "employees/statistics.html",
        context
    )