
from rest_framework.permissions import (
    BasePermission,
    SAFE_METHODS,
    DjangoModelPermissions
)

def has_role(user, *roles):

    if not user.is_authenticated:
        return False

    return user.groups.filter(
        name__in=roles
    ).exists()

class IsAdminRole(BasePermission):

    message = "Only administrators can perform this operation."

    def has_permission(self, request, view):

        return has_role(
            request.user,
            "Admin"
        )

class IsAdminOrManager(BasePermission):

    message = "Only administrators and managers are allowed."

    def has_permission(self, request, view):

        return has_role(
            request.user,
            "Admin",
            "Manager"
        )

class EmployeeRolePermission(BasePermission):

    message = "Your role does not permit this operation."

    def has_permission(self, request, view):

        user = request.user

        if not user.is_authenticated:
            return False

        if has_role(user, "Admin"):
            return True

        if has_role(user, "Manager"):

            return request.method in (
                "GET",
                "HEAD",
                "OPTIONS",
                "POST",
                "PUT",
                "PATCH"
            )

        if has_role(user, "Employee"):

            return request.method in SAFE_METHODS

        return False


class EmployeeObjectPermission(BasePermission):

    message = "You cannot access this employee record."

    def has_permission(self, request, view):

        return request.user.is_authenticated

    def has_object_permission(
        self,
        request,
        view,
        obj
    ):

        user = request.user

        if has_role(user, "Admin"):
            return True

        if has_role(user, "Manager"):

            return request.method in (
                "GET",
                "HEAD",
                "OPTIONS",
                "PUT",
                "PATCH"
            )

        if has_role(user, "Employee"):

            return (
                request.method in SAFE_METHODS
                and obj.user_id == user.pk
            )

        return False
    
class EmployeeModelPermissions(
    DjangoModelPermissions
):

    perms_map = {
        **DjangoModelPermissions.perms_map,

        "GET": [
            "%(app_label)s.view_%(model_name)s"
        ],

        "HEAD": [
            "%(app_label)s.view_%(model_name)s"
        ]
    }