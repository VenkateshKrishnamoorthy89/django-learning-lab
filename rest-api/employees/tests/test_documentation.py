
from django.urls import reverse

from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status

class APIDocumentationTest(APITestCase):

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_superuser(
            username="documentationadmin",
            email="documentation@example.com",
            password="DocumentationTest@12345"
        )

    def setUp(self):

        self.client.force_authenticate(
            user=self.user
        )

    def get_schema(self):

        response = self.client.get(
            reverse("schema"),
            HTTP_ACCEPT="application/vnd.oai.openapi+json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        return response.json()

    def test_openapi_schema_available(self):

        schema = self.get_schema()

        self.assertIn("openapi", schema)

        self.assertIn("paths", schema)

        self.assertIn("components", schema)

    def test_swagger_ui_available(self):

        response = self.client.get(
            reverse("swagger-ui")
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_redoc_available(self):

        response = self.client.get(
            reverse("redoc")
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_employee_endpoint_documented(self):

        schema = self.get_schema()

        employee_url = reverse(
            "employee-documented-list"
        )

        self.assertIn(
            employee_url,
            schema["paths"]
        )

        self.assertIn(
            "get",
            schema["paths"][employee_url]
        )

        self.assertIn(
            "post",
            schema["paths"][employee_url]
        )

    def test_jwt_security_scheme_documented(self):

        schema = self.get_schema()

        security_schemes = schema[
            "components"
        ]["securitySchemes"]

        jwt_scheme_exists = any(
            scheme.get("type") == "http"
            and scheme.get("scheme") == "bearer"
            for scheme in security_schemes.values()
        )

        self.assertTrue(jwt_scheme_exists)