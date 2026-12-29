
from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.urls import reverse

from rest_framework.test import APITestCase
from rest_framework import status

from employees.models import Employee


class EmployeeRBACTest(APITestCase):

    @classmethod
    def setUpTestData(cls):

        User = get_user_model()

        admin_group = Group.objects.create(
            name="Admin"
        )

        manager_group = Group.objects.create(
            name="Manager"
        )

        employee_group = Group.objects.create(
            name="Employee"
        )

        cls.admin_user = User.objects.create_user(
            username="testadmin",
            password="TestAdmin@12345"
        )

        cls.manager_user = User.objects.create_user(
            username="testmanager",
            password="TestManager@12345"
        )

        cls.employee_user = User.objects.create_user(
            username="testemployee",
            password="TestEmployee@12345"
        )

        cls.admin_user.groups.add(admin_group)

        cls.manager_user.groups.add(manager_group)

        cls.employee_user.groups.add(employee_group)

        cls.employee = Employee.objects.create(
            first_name="Ravi",
            last_name="Kumar",
            email="ravi.rbac.test@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5),
            user=cls.employee_user
        )

        cls.other_employee = Employee.objects.create(
            first_name="Suresh",
            last_name="Kumar",
            email="suresh.rbac.test@example.com",
            department="IT-Dev",
            salary=Decimal("95000.00"),
            date_joined=date(2026, 1, 5)
        )

    def setUp(self):

        self.list_url = reverse(
            "employee-rbac-list"
        )

        self.detail_url = reverse(
            "employee-rbac-detail",
            kwargs={"pk": self.employee.pk}
        )

        self.other_detail_url = reverse(
            "employee-rbac-detail",
            kwargs={"pk": self.other_employee.pk}
        )

        self.new_employee_data = {
            "first_name": "Karthik",
            "last_name": "Kumar",
            "email": "karthik.rbac.test@example.com",
            "department": "IT-Dev",
            "salary": "90000.00",
            "date_joined": "2026-01-05"
        }

    def test_anonymous_user_denied(self):

        response = self.client.get(self.list_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_admin_can_create_employee(self):

        self.client.force_authenticate(
            user=self.admin_user
        )

        response = self.client.post(
            self.list_url,
            self.new_employee_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_admin_can_delete_employee(self):

        self.client.force_authenticate(
            user=self.admin_user
        )

        response = self.client.delete(
            self.other_detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Employee.objects.filter(
                pk=self.other_employee.pk
            ).exists()
        )

    def test_manager_can_create_employee(self):

        self.client.force_authenticate(
            user=self.manager_user
        )

        response = self.client.post(
            self.list_url,
            self.new_employee_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_manager_can_update_employee(self):

        self.client.force_authenticate(
            user=self.manager_user
        )

        response = self.client.patch(
            self.detail_url,
            {"salary": "110000.00"},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.employee.refresh_from_db()

        self.assertEqual(
            self.employee.salary,
            Decimal("110000.00")
        )

    def test_manager_cannot_delete_employee(self):

        self.client.force_authenticate(
            user=self.manager_user
        )

        response = self.client.delete(
            self.detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertTrue(
            Employee.objects.filter(
                pk=self.employee.pk
            ).exists()
        )

    def test_employee_cannot_create_employee(self):

        self.client.force_authenticate(
            user=self.employee_user
        )

        response = self.client.post(
            self.list_url,
            self.new_employee_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertEqual(
            Employee.objects.count(),
            2
        )

    def test_employee_cannot_update_employee(self):

        self.client.force_authenticate(
            user=self.employee_user
        )

        response = self.client.patch(
            self.detail_url,
            {"salary": "150000.00"},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.employee.refresh_from_db()

        self.assertEqual(
            self.employee.salary,
            Decimal("85000.00")
        )

    def test_employee_can_view_own_record(self):

        self.client.force_authenticate(
            user=self.employee_user
        )

        response = self.client.get(
            self.detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["id"],
            self.employee.pk
        )

    def test_employee_cannot_view_other_record(self):

        self.client.force_authenticate(
            user=self.employee_user
        )

        response = self.client.get(
            self.other_detail_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_employee_list_contains_only_own_record(self):

        self.client.force_authenticate(
            user=self.employee_user
        )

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

        self.assertEqual(
            records[0]["id"],
            self.employee.pk
        )
