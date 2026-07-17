from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate

from django.contrib.auth.tokens import PasswordResetTokenGenerator


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=6
    )


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        username = attrs.get("username")
        password = attrs.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if not user:
            raise serializers.ValidationError(
                "Invalid username or password."
            )

        attrs["user"] = user
        return attrs

    class Meta:

        model = User

        fields = [

            "username",
            "full_name",
            "email",
            "phone",
            "address",
            "password",

        ]


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "full_name",
            "email",
            "phone",
            "address",
            "role",
        )

        read_only_fields = (
            "id",
            "username",
            "role",
        )

    def create(self, validated_data):

        password = validated_data.pop("password")

        user = User.objects.create_user(

            password=password,

            role="patient",

            **validated_data

        )

        return user
    



class ForgotPasswordSerializer(serializers.Serializer):

    email = serializers.EmailField()


class ResetPasswordSerializer(serializers.Serializer):

    uid = serializers.IntegerField()

    token = serializers.CharField()

    new_password = serializers.CharField(
        min_length=6
    )