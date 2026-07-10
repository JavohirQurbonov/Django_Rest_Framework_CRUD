from django.contrib.auth import authenticate
from django.shortcuts import render
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.

from accounts.token_jwt import create_jwt_token

class LoginWithJWT(APIView):
    permission_classes = [AllowAny,]
    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username = username,password = password)

        if user is not None:
            token = create_jwt_token(user)
            return Response({'token':token})
        return Response({'error':'Invalid credentials'},status= status.HTTP_401_UNAUTHORIZED)

