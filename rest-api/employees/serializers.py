
from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee

        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "department",
            "salary",
            "date_joined",
            "department_ref",
        ]

        read_only_fields = ["id"]

    def validate_first_name(self, value):
        value = value.strip()

        if len(value) < 2:
            raise serializers.ValidationError(
                "First name must contain at least 2 characters."
            )

        return value

    def validate_salary(self, value):
        if value < 30000:
            raise serializers.ValidationError(
                "Salary must be at least 30000."
            )

        return value

    def validate(self, attrs):
        # For PATCH, fields omitted from the request
        # should be read from the existing instance.
        department = attrs.get(
            "department",
            getattr(self.instance, "department", None)
        )

        salary = attrs.get(
            "salary",
            getattr(self.instance, "salary", None)
        )

        if department == "IT-Dev" and salary is not None:
            if salary < 50000:
                raise serializers.ValidationError({
                    "salary": (
                        "IT-Dev employees must earn "
                        "at least 50000."
                    )
                })

        return attrs
