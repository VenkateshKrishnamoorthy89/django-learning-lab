from django.urls import path
from django.contrib import admin
from django.urls import path, include
from . import api_views
from . import api_class_views
from . import views


urlpatterns = [
    path(
        "",
        views.home,
        name="home",
    ),
    path(
        "add/",
        views.add_employee,
        name="add_employee",
    ),
    path(
        "update/<int:employee_id>/",
        views.update_employee,
        name="update_employee",
    ),
    path(
        "delete/<int:employee_id>/",
        views.delete_employee,
        name="delete_employee",
    ),
    path(
    "statistics/",
    views.employee_statistics,
    name="employee_statistics"
    ),
        path(
        "employees/",
        api_views.employee_list_api,
        name="employee_list_api"
    ),

    path(
        "employees/<int:employee_id>/",
        api_views.employee_detail_api,
        name="employee_detail_api"
    ), 
        # Example 4A: Class-based views
    path(
        "cbv/employees/",
        api_class_views.EmployeeListAPIView.as_view(),
        name="employee_list_cbv"
    ),

    path(
        "cbv/employees/<int:employee_id>/",
        api_class_views.EmployeeDetailAPIView.as_view(),
        name="employee_detail_cbv"
    ),
     path("api/", include("employees.api_urls")),
]