from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer 

User = get_user_model()

class UserServices():

    @staticmethod
    def register_user(data):
        serializer = RegisterSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return user

    @staticmethod
    def login_user(username, password):
        user = authenticate(username=username, password=password)
        if not user:
            return None
        refresh = RefreshToken.for_user(user)
        return {
            'refresh' : str(refresh),
            'accescc' : str(refresh.access_token) 
        }     