
from rest_framework import viewsets

from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAdminUser,
    IsAuthenticatedOrReadOnly
)

from rest_framework_simplejwt.authentication import (
    JWTAuthentication
)

from .models import Employee
from .serializers import EmployeeSerializer
from .permissions import (has_role,EmployeeRolePermission, EmployeeObjectPermission)
from .permissions import (
    IsAdminRole,
    EmployeeModelPermissions,
    IsAdminOrManager
)

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.shortcuts import get_object_or_404
from django.db import transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .auth_serializers import RoleAssignmentSerializer

from django_filters.rest_framework import (
    DjangoFilterBackend
)

from rest_framework.filters import (
    SearchFilter,
    OrderingFilter
)

from .filters import EmployeeFilter

from .pagination import (
    EmployeePageNumberPagination
)

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse
)

from .documentation_serializers import (
    ErrorResponseSerializer
)

class EmployeePublicViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer

    authentication_classes = []
    permission_classes = [AllowAny]


class EmployeeAuthenticatedViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]


class EmployeeAdminViewSet(
    viewsets.ModelViewSet
):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminUser]


class EmployeeReadWriteViewSet(
    viewsets.ModelViewSet
):

    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

class EmployeeRBACViewSet(
    viewsets.ModelViewSet
):

    queryset = Employee.objects.all().order_by("id")

    serializer_class = EmployeeSerializer

    authentication_classes = [
        JWTAuthentication
    ]

    permission_classes = [
        IsAuthenticated,
        EmployeeRolePermission,
        EmployeeObjectPermission
    ]

    def get_queryset(self):

        queryset = super().get_queryset()

        user = self.request.user

        if has_role(user, "Admin", "Manager"):

            return queryset

        if has_role(user, "Employee"):

            return queryset.filter(
                user_id=user.pk
            )

        return queryset.none()
    
    
@extend_schema_view(

    list=extend_schema(
        summary="List employees based on user role",
        description=(
            "Admin and Manager can view employee records. "
            "Employee users can view only their own record."
        ),
        tags=["RBAC"]
    ),

    retrieve=extend_schema(
        summary="Retrieve an authorized employee record",
        description=(
            "Employee users can retrieve only their own record."
        ),
        tags=["RBAC"]
    ),

    create=extend_schema(
        summary="Create an employee",
        description="Allowed roles: Admin and Manager.",
        tags=["RBAC"],
        responses={
            201: EmployeeSerializer,
            400: OpenApiResponse(
                description="Validation failed."
            ),
            401: ErrorResponseSerializer,
            403: ErrorResponseSerializer
        }
    ),

    update=extend_schema(
        summary="Update an employee",
        description="Allowed roles: Admin and Manager.",
        tags=["RBAC"]
    ),

    partial_update=extend_schema(
        summary="Partially update an employee",
        description="Allowed roles: Admin and Manager.",
        tags=["RBAC"]
    ),

    destroy=extend_schema(
        summary="Delete an employee",
        description="Allowed role: Admin only.",
        tags=["RBAC"],
        responses={
            204: OpenApiResponse(
                description="Employee deleted successfully."
            ),
            401: ErrorResponseSerializer,
            403: ErrorResponseSerializer,
            404: ErrorResponseSerializer
        }
    )
)
    
class EmployeeDynamicPermissionViewSet(
    EmployeeRBACViewSet
):

    def get_permissions(self):

        if self.action == "destroy":

            permission_classes = [
                IsAuthenticated,
                IsAdminRole
            ]

        elif self.action in [
            "create",
            "update",
            "partial_update"
        ]:

            permission_classes = [
                IsAuthenticated,
                IsAdminOrManager
            ]

        elif self.action in [
            "list",
            "retrieve",
            "metadata"
        ]:

            permission_classes = [
                IsAuthenticated,
                EmployeeRolePermission,
                EmployeeObjectPermission
            ]

        else:

            permission_classes = [
                IsAuthenticated,
                IsAdminRole
            ]

        return [
            permission()
            for permission in permission_classes
        ]

class EmployeeModelPermissionViewSet(
    EmployeeRBACViewSet
):

    permission_classes = [
        IsAuthenticated,
        EmployeeModelPermissions,
        EmployeeObjectPermission
    ]
    
class AssignRoleView(APIView):
    
    authentication_classes = [
        JWTAuthentication
    ]

    permission_classes = [
        IsAuthenticated,
        IsAdminRole
    ]

    def post(self, request):

        serializer = RoleAssignmentSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user_id = serializer.validated_data[
            "user_id"
        ]

        role = serializer.validated_data[
            "role"
        ]

        User = get_user_model()

        with transaction.atomic():

            user = get_object_or_404(
                User.objects.select_for_update(),
                pk=user_id
            )

            if user.pk == request.user.pk:

                return Response(
                    {
                        "detail":
                            "You cannot change your own role."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            if user.is_superuser or user.is_staff:

                return Response(
                    {
                        "detail":
                            "Privileged Django accounts cannot be modified here."
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            group = get_object_or_404(
                Group,
                name=role
            )

            application_groups = user.groups.filter(
                name__in=[
                    "Admin",
                    "Manager",
                    "Employee"
                ]
            )

            user.groups.remove(
                *application_groups
            )

            user.groups.add(group)

        return Response({
            "message": "Role assigned successfully.",
            "username": user.username,
            "role": role
        })
        
class EmployeeSecureViewSet(
    EmployeeRBACViewSet
):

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
        "last_name",
        "salary",
        "date_joined"
    ]

    ordering = ["id"]

    pagination_class = EmployeePageNumberPagination