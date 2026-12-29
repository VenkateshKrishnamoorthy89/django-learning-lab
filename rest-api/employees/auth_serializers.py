
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import (
    validate_password
)
from django.core.exceptions import ValidationError
from rest_framework import serializers

User = get_user_model()

class UserRegistrationSerializer(
    serializers.ModelSerializer
):

    password = serializers.CharField(
        write_only=True,
        trim_whitespace=False
    )

    confirm_password = serializers.CharField(
        write_only=True,
        trim_whitespace=False
    )

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "password",
            "confirm_password"
        ]

        read_only_fields = ["id"]

        extra_kwargs = {
            "email": {"required": True}
        }

    def validate(self, attrs):

        if attrs["password"] != attrs["confirm_password"]:

            raise serializers.ValidationError({
                "confirm_password":
                    "Passwords do not match."
            })

        user = User(
            username=attrs["username"],
            email=attrs["email"]
        )

        try:
            validate_password(
                attrs["password"],
                user=user
            )

        except ValidationError as exc:

            raise serializers.ValidationError({
                "password": exc.messages
            })

        return attrs

    def create(self, validated_data):

        validated_data.pop("confirm_password")

        user = User.objects.create_user(
            **validated_data
        )

        return user
    
class UserSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name"
        ]

        read_only_fields = fields
        
class RoleAssignmentSerializer(serializers.Serializer):
    
    user_id = serializers.IntegerField(
        min_value=1
    )

    role = serializers.ChoiceField(
        choices=[
            "Admin",
            "Manager",
            "Employee"
        ]
    )