
import django_filters

from .models import Employee

class EmployeeFilter(django_filters.FilterSet):

    min_salary = django_filters.NumberFilter(
        field_name="salary",
        lookup_expr="gte"
    )

    max_salary = django_filters.NumberFilter(
        field_name="salary",
        lookup_expr="lte"
    )

    department = django_filters.CharFilter(
        field_name="department",
        lookup_expr="iexact"
    )

    first_name = django_filters.CharFilter(
        field_name="first_name",
        lookup_expr="icontains"
    )

    joined_after = django_filters.DateFilter(
        field_name="date_joined",
        lookup_expr="gte"
    )

    joined_before = django_filters.DateFilter(
        field_name="date_joined",
        lookup_expr="lte"
    )

    department_location = django_filters.CharFilter(
        field_name="department_ref__location",
        lookup_expr="iexact"
    )

    class Meta:
        model = Employee

        fields = [
            "department",
            "first_name",
            "min_salary",
            "max_salary",
            "joined_after",
            "joined_before",
            "department_location"
        ]