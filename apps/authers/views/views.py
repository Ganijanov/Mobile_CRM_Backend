from rest_framework import generics
from rest_framework_simplejwt.views import TokenObtainPairView
from ..schema.serializers import (RegisterSerializer, UserSerializer)
from ..schema.jwt import CustomTokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user
