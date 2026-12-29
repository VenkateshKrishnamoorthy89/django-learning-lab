from rest_framework import serializers
from .serializers import EmployeeSerializer

class ErrorResponseSerializer(serializers.Serializer):

    detail = serializers.CharField()
    
class DocumentedEmployeeSerializer(EmployeeSerializer):
    
    class Meta(EmployeeSerializer.Meta):

        extra_kwargs = {

            **getattr(
                EmployeeSerializer.Meta,
                "extra_kwargs",
                {}
            ),

            "first_name": {
                "help_text": (
                    "Employee first name. "
                    "Must contain at least two characters."
                )
            },

            "email": {
                "help_text": (
                    "Unique employee email address."
                )
            },

            "department": {
                "help_text": (
                    "Department name, for example IT-Dev or HR."
                )
            },

            "salary": {
                "help_text": (
                    "Annual salary. Minimum 30000. "
                    "IT-Dev employees must earn at least 50000."
                )
            },

            "date_joined": {
                "help_text": (
                    "Employee joining date in YYYY-MM-DD format."
                )
            }
        }
        
class EmployeeSummarySerializer(serializers.Serializer):
    
    id = serializers.IntegerField()

    full_name = serializers.CharField()

    department = serializers.CharField()

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )