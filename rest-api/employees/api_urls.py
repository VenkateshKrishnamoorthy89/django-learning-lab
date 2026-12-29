from django.urls import path, include

from . import api_views
from . import api_generic_views
from . import api_mixin_views
from . import api_class_views
from . import api_relationship_views
from . import api_filter_views

from rest_framework.routers import DefaultRouter
from rest_framework.decorators import action
from rest_framework.response import Response

from . import api_auth_views
from . import api_permission_views
from . import api_documentation_views

from . import api_viewsets
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

router = DefaultRouter()

router.register(
    r"employees",
    api_viewsets.EmployeeViewSet,
    basename="employee"
)

router.register(
    r"readonly-employees",
    api_viewsets.EmployeeReadOnlyViewSet,
    basename="employee-readonly"
)

router.register(
    r"nested-employees",
    api_relationship_views.EmployeeNestedViewSet,
    basename="employee-nested"
)

router.register(
    r"filtered-employees",
    api_filter_views.EmployeeFilterViewSet,
    basename="employee-filtered"
)

router.register(
    r"limit-employees",
    api_filter_views.EmployeeLimitOffsetViewSet,
    basename="employee-limit"
)

router.register(
    r"cursor-employees",
    api_filter_views.EmployeeCursorViewSet,
    basename="employee-cursor"
)

router.register(
    r"basic-auth-employees",
    api_auth_views.EmployeeBasicAuthViewSet,
    basename="employee-basic-auth"
)

router.register(
    r"session-auth-employees",
    api_auth_views.EmployeeSessionAuthViewSet,
    basename="employee-session-auth"
)

router.register(
    r"token-auth-employees",
    api_auth_views.EmployeeTokenAuthViewSet,
    basename="employee-token-auth"
)

router.register(
    r"jwt-employees",
    api_auth_views.EmployeeJWTViewSet,
    basename="employee-jwt"
)

router.register(
    r"public-employees",
    api_permission_views.EmployeePublicViewSet,
    basename="employee-public"
)

router.register(
    r"authenticated-employees",
    api_permission_views.EmployeeAuthenticatedViewSet,
    basename="employee-authenticated"
)

router.register(
    r"admin-employees",
    api_permission_views.EmployeeAdminViewSet,
    basename="employee-admin"
)

router.register(
    r"readwrite-employees",
    api_permission_views.EmployeeReadWriteViewSet,
    basename="employee-readwrite"
)

router.register(
    r"rbac-employees",
    api_permission_views.EmployeeRBACViewSet,
    basename="employee-rbac"
)

router.register(
    r"dynamic-permission-employees",
    api_permission_views.EmployeeDynamicPermissionViewSet,
    basename="employee-dynamic-permission"
)

router.register(
    r"model-permission-employees",
    api_permission_views.EmployeeModelPermissionViewSet,
    basename="employee-model-permission"
)

router.register(
    r"secure-employees",
    api_permission_views.EmployeeSecureViewSet,
    basename="employee-secure"
)

router.register(
    r"documented-employees",
    api_documentation_views.EmployeeDocumentationViewSet,
    basename="employee-documented"
)

urlpatterns = [

    path(
        "employees/",
        api_views.employee_list_api,
        name="employee_list_api"
    ),
    path(
        "employees/<int:employee_id>/",
        api_views.employee_detail_api,
        name="employee_detail_api"
    ),
       path(
        "cbv/employees/",
        api_class_views.EmployeeListAPIView.as_view(),
        name="employee_list_cbv"
    ),

    path(
        "cbv/employees/<int:employee_id>/",
        api_class_views.EmployeeDetailAPIView.as_view(),
        name="employee_detail_cbv"
    ),
    path(
    "generic/employees/",
    api_generic_views.EmployeeListCreateView.as_view(),
    name="employee_list_generic"
    ),
    path(
    "generic/employees/<int:employee_id>/",
    api_generic_views.EmployeeRetrieveUpdateDeleteView.as_view(),
    name="employee_detail_generic"
    ),
    path(
    "mixin/employees/",
    api_mixin_views.EmployeeMixinListView.as_view(),
    name="employee_list_mixin"
    ),
    path(
    "mixin/employees/<int:employee_id>/",
    api_mixin_views.EmployeeMixinDetailView.as_view(),
    name="employee_detail_mixin"
    ),
    path("viewset/", include(router.urls)),
    path(
    "register/",
    api_auth_views.UserRegistrationView.as_view(),
    name="user-register"
    ),
    path(
    "me/",
    api_auth_views.CurrentUserView.as_view(),
    name="current-user"
    ),
    path(
    "logout/",
    api_auth_views.LogoutView.as_view(),
    name="user-logout"
    ),
    path(
    "assign-role/",
    api_permission_views.AssignRoleView.as_view(),
    name="assign-role"
  ),
    path(
    "jwt/token/",
    TokenObtainPairView.as_view(),
    name="token_obtain_pair"
),
 path(
    "jwt/token/refresh/",
    TokenRefreshView.as_view(),
    name="token_refresh"
),
]