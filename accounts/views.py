from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    ProfileSerializer,
    ResetPasswordSerializer,
    ForgotPasswordSerializer
)

from rest_framework import generics

from .models import User

from rest_framework.permissions import IsAuthenticated

from django.core.mail import send_mail

from django.contrib.auth.tokens import PasswordResetTokenGenerator

from django.shortcuts import get_object_or_404

from django.conf import settings



class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer


class LoginView(generics.GenericAPIView):

    serializer_class = LoginSerializer

    def post(self, request):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return Response({

            "message": "Login successful",

            "access": str(refresh.access_token),

            "refresh": str(refresh),

            "user": {

                "id": user.id,

                "username": user.username,

                "full_name": user.full_name,

                "email": user.email,

                "role": user.role,

            }

        }, status=status.HTTP_200_OK)
    





class ProfileView(generics.RetrieveUpdateAPIView):

    serializer_class = ProfileSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    


class ForgotPasswordView(generics.GenericAPIView):

    serializer_class = ForgotPasswordSerializer

    def post(self, request):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        email = serializer.validated_data["email"]

        user = get_object_or_404(
            User,
            email=email
        )

        token = PasswordResetTokenGenerator().make_token(user)

        message = f"""

User ID: {user.id}

Token:

{token}

"""

        send_mail(

            "Password Reset",

            message,

            settings.DEFAULT_FROM_EMAIL,

            [email],

        )

        return Response({

            "message":
            "Password reset email sent."

        })
    

class ResetPasswordView(generics.GenericAPIView):

    serializer_class = ResetPasswordSerializer

    def post(self, request):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        uid = serializer.validated_data["uid"]

        token = serializer.validated_data["token"]

        password = serializer.validated_data["new_password"]

        user = get_object_or_404(
            User,
            id=uid
        )

        if not PasswordResetTokenGenerator().check_token(
            user,
            token
        ):

            return Response({

                "error":"Invalid token"

            }, status=400)

        user.set_password(password)

        user.save()

        return Response({

            "message":"Password reset successful."

        })