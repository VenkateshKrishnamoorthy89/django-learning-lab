
from rest_framework import viewsets

from rest_framework.authentication import (
    BasicAuthentication
)

from rest_framework.authentication import (
    SessionAuthentication
)

from rest_framework.authentication import (
    TokenAuthentication
)

from rest_framework.permissions import (
    IsAuthenticated
)

from rest_framework_simplejwt.authentication import (
    JWTAuthentication
)

from rest_framework import generics

from rest_framework.permissions import AllowAny

from .models import Employee
from .serializers import EmployeeSerializer

from .auth_serializers import (
    UserRegistrationSerializer
)

from rest_framework.views import APIView
from rest_framework.response import Response

from .auth_serializers import UserSerializer

from rest_framework import status

from rest_framework_simplejwt.tokens import (
    RefreshToken
)

from rest_framework_simplejwt.exceptions import (
    TokenError
)

from rest_framework_simplejwt.settings import (
    api_settings
)

class EmployeeBasicAuthViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.all().order_by("id")

    serializer_class = EmployeeSerializer

    authentication_classes = [
        BasicAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

class EmployeeSessionAuthViewSet(
    EmployeeBasicAuthViewSet
):

    authentication_classes = [
        SessionAuthentication
    ]
    
class EmployeeTokenAuthViewSet(
    EmployeeBasicAuthViewSet
):

    authentication_classes = [
        TokenAuthentication
    ]
    
class EmployeeJWTViewSet(
    viewsets.ModelViewSet
):

    queryset = Employee.objects.all().order_by("id")

    serializer_class = EmployeeSerializer

    authentication_classes = [
        JWTAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]
    
class UserRegistrationView(
    generics.CreateAPIView
):

    serializer_class = UserRegistrationSerializer

    authentication_classes = []

    permission_classes = [
        AllowAny
    ]

class CurrentUserView(APIView):
    
    authentication_classes = [
        JWTAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        serializer = UserSerializer(
            request.user
        )

        return Response(serializer.data)

class LogoutView(APIView):
    
    authentication_classes = [
        JWTAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

    def post(self, request):

        refresh_token = request.data.get("refresh")

        if not refresh_token:

            return Response(
                {"detail": "Refresh token is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            token = RefreshToken(refresh_token)

            token_user_id = token.get(
                api_settings.USER_ID_CLAIM
            )

            current_user_id = getattr(
                request.user,
                api_settings.USER_ID_FIELD
            )

            if str(token_user_id) != str(current_user_id):

                return Response(
                    {"detail": "Token does not belong to this user."},
                    status=status.HTTP_403_FORBIDDEN
                )

            token.blacklist()

            return Response(
                {"message": "Logged out successfully."},
                status=status.HTTP_205_RESET_CONTENT
            )

        except TokenError:

            return Response(
                {"detail": "Invalid or expired refresh token."},
                status=status.HTTP_400_BAD_REQUEST
            )