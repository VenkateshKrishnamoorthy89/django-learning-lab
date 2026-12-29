
from datetime import date
from decimal import Decimal

from django.urls import reverse
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status

from employees.models import Employee


class EmployeeCRUDAPITest(APITestCase):

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_superuser(
            username="crudtestadmin",
            email="admin.test@example.com",
            password="TestAdmin@12345"
        )

        cls.employee = Employee.objects.create(
            first_name="Ravi",
            last_name="Kumar",
            email="ravi.crud.test@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5)
        )

    def setUp(self):

        self.client.force_authenticate(
            user=self.user
        )

        self.list_url = reverse("employee-list")

        self.detail_url = reverse(
            "employee-detail",
            kwargs={"pk": self.employee.id}
        )

    def test_get_employee_list(self):

        response = self.client.get(
            self.list_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        records = response.data

        if isinstance(records, dict):
            records = records["results"]

        self.assertEqual(len(records), 1)

    def test_get_employee_detail(self):

        response = self.client.get(
            self.detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["first_name"],
            "Ravi"
        )

    def test_create_employee(self):

        data = {
            "first_name": "Suresh",
            "last_name": "Kumar",
            "email": "suresh.crud.test@example.com",
            "department": "IT-Dev",
            "salary": "95000.00",
            "date_joined": "2026-01-05"
        }

        response = self.client.post(
            self.list_url,
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
            response.data
        )

        self.assertEqual(
            Employee.objects.count(),
            2
        )

    def test_update_employee(self):

        data = {
            "first_name": "Ravi",
            "last_name": "Krishnan",
            "email": "ravi.crud.test@example.com",
            "department": "IT-Dev",
            "salary": "100000.00",
            "date_joined": "2026-01-05"
        }

        response = self.client.put(
            self.detail_url,
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.employee.refresh_from_db()

        self.assertEqual(
            self.employee.last_name,
            "Krishnan"
        )

    def test_partial_update_employee(self):

        response = self.client.patch(
            self.detail_url,
            {"salary": "120000.00"},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.employee.refresh_from_db()

        self.assertEqual(
            self.employee.salary,
            Decimal("120000.00")
        )

    def test_delete_employee(self):

        response = self.client.delete(
            self.detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Employee.objects.filter(
                pk=self.employee.pk
            ).exists()
        )

    def test_employee_not_found(self):

        url = reverse(
            "employee-detail",
            kwargs={"pk": 999999}
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_create_employee_invalid_data(self):

        response = self.client.post(
            self.list_url,
            {"first_name": "A"},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn(
            "email",
            response.data
        )
