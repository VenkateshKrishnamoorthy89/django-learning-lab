
from rest_framework import viewsets

from rest_framework.permissions import IsAuthenticated

from rest_framework_simplejwt.authentication import (
    JWTAuthentication
)

from drf_spectacular.utils import OpenApiExample

from .documentation_serializers import (
    ErrorResponseSerializer
)

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse
)

from .models import Employee
from .serializers import EmployeeSerializer

from .documentation_serializers import (
    DocumentedEmployeeSerializer
)

from rest_framework.permissions import BasePermission

from decimal import Decimal

from rest_framework.decorators import action
from rest_framework.response import Response

from drf_spectacular.utils import OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from .documentation_serializers import (
    EmployeeSummarySerializer
)

from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import (
    SearchFilter,
    OrderingFilter
)

from .filters import EmployeeFilter

from .pagination import EmployeePageNumberPagination

@extend_schema_view(


 list=extend_schema(

    summary="List and filter employees",

    description=(
        "Retrieve employees with filtering, searching, "
        "ordering and pagination support."
    ),

    tags=["Employees"],

    parameters=[

        OpenApiParameter(
            name="department",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Filter by department name.",
            required=False
        ),

        OpenApiParameter(
            name="min_salary",
            type=OpenApiTypes.DECIMAL,
            location=OpenApiParameter.QUERY,
            description="Minimum annual salary."
        ),

        OpenApiParameter(
            name="max_salary",
            type=OpenApiTypes.DECIMAL,
            location=OpenApiParameter.QUERY,
            description="Maximum annual salary."
        ),

        OpenApiParameter(
            name="search",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description="Search by name, email or department."
        ),

        OpenApiParameter(
            name="ordering",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description=(
                "Sort by id, first_name, salary or date_joined. "
                "Use a minus sign for descending order."
            )
        ),

        OpenApiParameter(
            name="page",
            type=OpenApiTypes.INT,
            location=OpenApiParameter.QUERY,
            description="Page number."
        ),

        OpenApiParameter(
            name="page_size",
            type=OpenApiTypes.INT,
            location=OpenApiParameter.QUERY,
            description="Number of records per page.",
            default=5
        )
    ]
),

    retrieve=extend_schema(
        summary="Retrieve an employee",
        description=(
            "Retrieve a single employee using the employee ID."
        ),
        tags=["Employees"]
    ),


    create=extend_schema(

      summary="Create a new employee",

      description=(
        "Creates an employee after validating the "
        "employee name, email, salary and department."
      ),

      tags=["Employees"],

      request=EmployeeSerializer,

      responses={

        201: OpenApiResponse(
            response=EmployeeSerializer,
            description="Employee created successfully."
        ),

        400: OpenApiResponse(
            response={
                "type": "object",
                "additionalProperties": True
            },
            description="Employee validation failed.",
            examples=[
                OpenApiExample(
                    "Invalid salary",
                    value={
                        "salary": [
                            "Salary must be at least 30000."
                        ]
                    },
                    response_only=True
                )
            ]
        ),

        401: OpenApiResponse(
            response=ErrorResponseSerializer,
            description="Authentication failed."
        ),
    },

    examples=[

        OpenApiExample(
            "Valid employee request",
            value={
                "first_name": "Ravi",
                "last_name": "Kumar",
                "email": "ravi.swagger@example.com",
                "department": "IT-Dev",
                "salary": "85000.00",
                "date_joined": "2026-01-05"
            },
            request_only=True
        ),

        OpenApiExample(
            "Employee created",
            value={
                "id": 101,
                "first_name": "Ravi",
                "last_name": "Kumar",
                "email": "ravi.swagger@example.com",
                "department": "IT-Dev",
                "salary": "85000.00",
                "date_joined": "2026-01-05",
                "department_ref": None
            },
            response_only=True,
            status_codes=["201"]
        )
     ]
  ),

    update=extend_schema(
        summary="Update an employee",
        description="Perform a complete employee update.",
        tags=["Employees"]
    ),

    partial_update=extend_schema(
        summary="Partially update an employee",
        description="Update selected employee fields.",
        tags=["Employees"]
    ),

    destroy=extend_schema(
        summary="Delete an employee",
        description="Permanently delete an employee record.",
        tags=["Employees"]
    )
)
class EmployeeDocumentationViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all().order_by("id")

    serializer_class = EmployeeSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsAuthenticated]
    
    
    @extend_schema(
        summary="List high-salary employees",

        description=(
            "Retrieve employees whose annual salary "
            "is at least 100000."
        ),

        tags=["Reports"],

        responses=DocumentedEmployeeSerializer(many=True)
    )
    @action(
        detail=False,
        methods=["get"],
        url_path="high-salary",
        pagination_class=None,
        filter_backends=[]
    )
    def high_salary(self, request):

        employees = self.get_queryset().filter(
            salary__gte=Decimal("100000.00")
        )

        serializer = self.get_serializer(
            employees,
            many=True
        )

        return Response(serializer.data)
    
    
    @extend_schema(

        summary="Retrieve employee profile summary",

        description=(
            "Returns a simplified employee profile "
            "containing name, department and salary."
        ),

        tags=["Reports"],

        responses={
            200: EmployeeSummarySerializer,

            401: ErrorResponseSerializer,

            404: ErrorResponseSerializer
        }
    )
    @action(
        detail=True,
        methods=["get"],
        url_path="profile-summary"
    )
    def profile_summary(self, request, pk=None):

        employee = self.get_object()

        data = {
            "id": employee.id,

            "full_name": (
                f"{employee.first_name} "
                f"{employee.last_name}"
            ),

            "department": employee.department,

            "salary": employee.salary
        }

        serializer = EmployeeSummarySerializer(data)

        return Response(serializer.data)
    
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_class = EmployeeFilter

    search_fields = [
        "first_name",
        "last_name",
        "email",
        "department"
    ]

    ordering_fields = [
        "id",
        "first_name",
        "salary",
        "date_joined"
    ]

    ordering = ["id"]

    pagination_class = EmployeePageNumberPagination
    
