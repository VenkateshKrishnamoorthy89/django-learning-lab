
from django.test import TestCase

from employees.serializers import EmployeeSerializer


class EmployeeSerializerTest(TestCase):

    def setUp(self):

        self.valid_data = {
            "first_name": "Arun",
            "last_name": "Kumar",
            "email": "arun.serializer@example.com",
            "department": "IT-Dev",
            "salary": "85000.00",
            "date_joined": "2026-01-05"
        }

    def test_valid_employee_data(self):

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertTrue(
            serializer.is_valid(),
            serializer.errors
        )

    def test_invalid_first_name(self):

        self.valid_data["first_name"] = "A"

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertFalse(serializer.is_valid())

        self.assertIn(
            "first_name",
            serializer.errors
        )

    def test_invalid_email(self):

        self.valid_data["email"] = "invalid-email"

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertFalse(serializer.is_valid())

        self.assertIn(
            "email",
            serializer.errors
        )

    def test_invalid_salary(self):

        self.valid_data["salary"] = "20000.00"

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertFalse(serializer.is_valid())

        self.assertIn(
            "salary",
            serializer.errors
        )

    def test_department_salary_validation(self):

        self.valid_data["department"] = "IT-Dev"

        self.valid_data["salary"] = "40000.00"

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertFalse(serializer.is_valid())

        self.assertIn(
            "salary",
            serializer.errors
        )

    def test_serializer_save(self):

        serializer = EmployeeSerializer(
            data=self.valid_data
        )

        self.assertTrue(
            serializer.is_valid(),
            serializer.errors
        )

        employee = serializer.save()

        self.assertIsNotNone(employee.id)

        self.assertEqual(
            employee.first_name,
            "Arun"
        )
