
from rest_framework import viewsets

from .models import Employee

from .relationship_serializers import (
    EmployeeNestedSerializer
)

class EmployeeNestedViewSet(
    # viewsets.ReadOnlyModelViewSet
    viewsets.ModelViewSet
):

    queryset = Employee.objects.select_related(
        "department_ref"
    ).prefetch_related("projects").order_by("id")

    serializer_class = EmployeeNestedSerializer