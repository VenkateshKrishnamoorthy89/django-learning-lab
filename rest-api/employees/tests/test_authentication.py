
from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse

from rest_framework.test import APITestCase
from rest_framework import status

from employees.models import Employee


class JWTAuthenticationTest(APITestCase):

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_user(
            username="jwttestuser",
            password="JwtTest@12345"
        )

        Employee.objects.create(
            first_name="Ravi",
            last_name="Kumar",
            email="ravi.jwt.test@example.com",
            department="IT-Dev",
            salary=Decimal("85000.00"),
            date_joined=date(2026, 1, 5)
        )

    def setUp(self):

     self.token_url = reverse("token_obtain_pair")

     self.refresh_url = reverse("token_refresh")

     self.protected_url = reverse(
        "employee-authenticated-list"
    )

     self.credentials = {
        "username": "jwttestuser",
        "password": "JwtTest@12345"
    }

    def test_valid_login(self):

        response = self.client.post(
            self.token_url,
            self.credentials,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn("access", response.data)

        self.assertIn("refresh", response.data)

    def test_invalid_login(self):

        response = self.client.post(
            self.token_url,
            {
                "username": "jwttestuser",
                "password": "wrongpassword"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_access_without_token(self):

        response = self.client.get(
            self.protected_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_access_with_valid_token(self):

        login_response = self.client.post(
            self.token_url,
            self.credentials,
            format="json"
        )

        self.assertEqual(
            login_response.status_code,
            status.HTTP_200_OK
        )

        access_token = login_response.data["access"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        response = self.client.get(
            self.protected_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_access_with_invalid_token(self):

        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer invalid-token"
        )

        response = self.client.get(
            self.protected_url
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_refresh_token(self):

        login_response = self.client.post(
            self.token_url,
            self.credentials,
            format="json"
        )

        self.assertEqual(
            login_response.status_code,
            status.HTTP_200_OK
        )

        refresh_token = login_response.data["refresh"]

        response = self.client.post(
            self.refresh_url,
            {"refresh": refresh_token},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn("access", response.data)
