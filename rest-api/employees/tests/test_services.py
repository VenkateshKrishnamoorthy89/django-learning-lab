
from datetime import date
from decimal import Decimal

from unittest.mock import patch

from django.test import TestCase

from employees.models import Employee

from employees.services import (
    send_employee_welcome_email
)

class EmployeeServiceTest(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.employee = Employee.objects.create(
            first_name="Ravi",
            last_name="Kumar",
            email="ravi.mock.test@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5)
        )

    @patch("employees.services.send_mail")
    def test_send_welcome_email(self, mock_send_mail):

        mock_send_mail.return_value = 1

        result = send_employee_welcome_email(
            self.employee
        )

        self.assertEqual(result, 1)

        mock_send_mail.assert_called_once_with(
            subject="Welcome to the organization",
            message="Welcome Ravi!",
            from_email="hr@example.com",
            recipient_list=[
                "ravi.mock.test@example.com"
            ],
            fail_silently=False
        )