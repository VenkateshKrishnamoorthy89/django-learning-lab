
from datetime import date
from decimal import Decimal

from django.test import TestCase

from employees.models import Employee, Department

class EmployeeModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.department = Department.objects.create(
            name="IT-Dev",
            location="Toronto"
        )

        cls.employee = Employee.objects.create(
            first_name="Ravi",
            last_name="Kumar",
            email="ravi.test@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5),
            department_ref=cls.department
        )

    def test_employee_creation(self):

        self.assertIsNotNone(self.employee.id)

        self.assertEqual(
            self.employee.first_name,
            "Ravi"
        )

        self.assertEqual(
            self.employee.salary,
            Decimal("85000.00")
        )

    def test_employee_department_relationship(self):

        self.assertEqual(
            self.employee.department_ref.name,
            "IT-Dev"
        )

        self.assertEqual(
            self.employee.department_ref.location,
            "Toronto"
        )

    def test_employee_update(self):

        self.employee.salary = Decimal("95000.00")

        self.employee.save()

        self.employee.refresh_from_db()

        self.assertEqual(
            self.employee.salary,
            Decimal("95000.00")
        )

    def test_employee_delete(self):

        employee_id = self.employee.id

        self.employee.delete()

        self.assertFalse(
            Employee.objects.filter(
                id=employee_id
            ).exists()
        )