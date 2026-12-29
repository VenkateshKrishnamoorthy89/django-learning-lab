
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import (SearchFilter,OrderingFilter)


from .models import Employee
from .serializers import EmployeeSerializer
from .filters import EmployeeFilter
from .pagination import EmployeePageNumberPagination
from .pagination import EmployeeLimitOffsetPagination
from .pagination import EmployeeCursorPagination

class EmployeeFilterViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.all().order_by("id")

    serializer_class = EmployeeSerializer

    filter_backends = [DjangoFilterBackend,SearchFilter]

    # filterset_fields = [
    #     "department",
    #     "salary",
    #     "first_name",
    #     "last_name"
    # ]
    
    filterset_class = EmployeeFilter
    
    search_fields = [
        "first_name",
        "last_name",
        "email",
        "department",
        "department_ref__name"
    ]
    
    ordering_fields = [
        "id",
        "first_name",
        "last_name",
        "salary",
        "date_joined"
    ]

    ordering = ["id"]
    
    pagination_class = EmployeePageNumberPagination
    
class EmployeeLimitOffsetViewSet(
    EmployeeFilterViewSet
):

    pagination_class = EmployeeLimitOffsetPagination
    
class EmployeeCursorViewSet(
    EmployeeFilterViewSet
):

    pagination_class = EmployeeCursorPagination

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter
    ]

    queryset = Employee.objects.all().order_by("-id")