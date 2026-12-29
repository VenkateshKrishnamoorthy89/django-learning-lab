
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from decimal import Decimal
from django.db import transaction
from rest_framework import serializers

from .models import Employee
from .serializers import EmployeeSerializer
from .relationship_serializers import EmployeeNestedSerializer, EmployeeWritableNestedSerializer

class SalaryIncreaseSerializer(serializers.Serializer):
    
    percentage = serializers.DecimalField(
        max_digits=5,
        decimal_places=2,
        min_value=Decimal("0.01"),
        max_value=Decimal("100.00")
    )

class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer

    @action(
        detail=False,
        methods=["get"],
        url_path="high-salary"
    )
    def high_salary(self, request):

        employees = self.get_queryset().filter(
            salary__gte=100000
        )

        serializer = self.get_serializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    @action(
        detail=True,
        methods=["get"],
        url_path="profile-summary"
    )
    def profile_summary(self, request, pk=None):

        employee = self.get_object()

        data = {
            "id": employee.id,
            "full_name": (
                f"{employee.first_name} "
                f"{employee.last_name}"
            ),
            "department": employee.department,
            "salary": str(employee.salary)
        }

        return Response(data)
    
    
    @action(
    detail=True,
    methods=["post"],
    url_path="increase-salary"
    )
    def increase_salary(self, request, pk=None):

        input_serializer = SalaryIncreaseSerializer(
            data=request.data
        )

        input_serializer.is_valid(raise_exception=True)
        percentage = input_serializer.validated_data["percentage"]

        with transaction.atomic():
            employee = self.get_object()
            employee = (
                Employee.objects
                .select_for_update()
                .get(pk=employee.pk)
            )

            old_salary = employee.salary
            new_salary = (
                old_salary +
                (old_salary * percentage / Decimal("100"))
            ).quantize(Decimal("0.01"))

            serializer = self.get_serializer(
                employee,
                data={"salary": new_salary},
                partial=True
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()

        return Response({
            "message": "Salary updated successfully",
            "old_salary": str(old_salary),
            "percentage": str(percentage),
            "new_salary": str(new_salary)
        })

    def get_queryset(self):
        queryset = super().get_queryset()

        department = self.request.query_params.get("department")

        if department:
            queryset = queryset.filter(department__iexact=department)

        return queryset


class EmployeeReadOnlyViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer
    
class EmployeeNestedViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = (
        Employee.objects
        .select_related(
            "department_ref",
            "employeeprofile"
        )
        .prefetch_related("projects")
        .order_by("id")
    )

    # serializer_class = EmployeeNestedSerializer
    serializer_class = EmployeeWritableNestedSerializer