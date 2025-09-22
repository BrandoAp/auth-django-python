from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status, permissions
from .base_services import UserServices

# Create your views here.
class RegisterView(APIView):
    def post(self, request):
        user = UserServices.register_user(request.data)
        return Response({'message' : 'Successfully registered user'}, status=status.HTTP_201_CREATED)

class LoginView(APIView):
    def post (self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        tokens = UserServices.login_user(username, password)
        if not tokens:
            return Response({'error': 'Invalid Credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(tokens, status=status.HTTP_200_OK)
    
class ProtectedView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        return Response({'message': f'Hi {request.user.username},  you are authenticated!'})