
from rest_framework import serializers

from .models import Department, Employee, EmployeeProfile, Project
from .serializers import EmployeeSerializer
from django.db import transaction

class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = ["id", "name", "location"]


class EmployeeProfileSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = EmployeeProfile

        fields = [
            "phone",
            "address",
            "emergency_contact"
        ]

class ProjectSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Project

        fields = [
            "id",
            "name",
            "description"
        ]



class EmployeeNestedSerializer(EmployeeSerializer):

    # Read-only department details
    department_ref = DepartmentSerializer(
        read_only=True
    )

    # Write-only department ID
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department_ref",
        write_only=True,
        required=False,
        allow_null=True
    )

    profile = EmployeeProfileSerializer(
        source="employeeprofile",
        read_only=True
    )

    # Read-only project details
    projects = ProjectSerializer(
        many=True,
        read_only=True
    )

    # Write-only project IDs
    project_ids = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(),
        source="projects",
        many=True,
        write_only=True,
        required=False
    )

    class Meta(EmployeeSerializer.Meta):

        fields = [
            *EmployeeSerializer.Meta.fields,
            "department_id",
            "profile",
            "projects",
            "project_ids"
        ]



class EmployeeWritableNestedSerializer(
    EmployeeNestedSerializer
):

    profile = EmployeeProfileSerializer(
        source="employeeprofile",
        required=False
    )

    @transaction.atomic
    def create(self, validated_data):

        profile_data = validated_data.pop(
            "employeeprofile",
            None
        )

        employee = super().create(validated_data)

        if profile_data is not None:

            EmployeeProfile.objects.create(
                employee=employee,
                **profile_data
            )

        return employee

    @transaction.atomic
    def update(self, instance, validated_data):

        profile_data = validated_data.pop(
            "employeeprofile",
            None
        )

        employee = super().update(
            instance,
            validated_data
        )

        if profile_data is not None:

            EmployeeProfile.objects.update_or_create(
                employee=employee,
                defaults=profile_data
            )

        return employee

