
from datetime import date
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth import get_user_model

from rest_framework.test import (
    APIRequestFactory,
    force_authenticate
)

from rest_framework import status

from employees.models import Employee

from employees.api_viewsets import EmployeeViewSet

class EmployeeRequestFactoryTest(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_superuser(
            username="factoryadmin",
            email="factory@example.com",
            password="Factory@12345"
        )

        Employee.objects.create(
            first_name="Arun",
            last_name="Kumar",
            email="arun.factory@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5)
        )

    def setUp(self):

        self.factory = APIRequestFactory()

    def test_employee_list_view(self):

        request = self.factory.get(
            "/api/viewset/employees/"
        )

        force_authenticate(
            request,
            user=self.user
        )

        view = EmployeeViewSet.as_view({
            "get": "list"
        })

        response = view(request)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        records = response.data

        if isinstance(records, dict):
            records = records["results"]

        self.assertEqual(len(records), 1)