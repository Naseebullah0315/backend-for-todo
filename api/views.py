from django.shortcuts import render
from rest_framework import viewsets
from .models import TodoModel
from .serializers import TodoSerializer, UserSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import  IsAuthenticated
from django.contrib.auth.models import User
    
# Create your views here.

class TodoModelViewSetAPI(viewsets.ModelViewSet):

    serializer_class = TodoSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return TodoModel.objects.none()
        return TodoModel.objects.filter(is_completed=False, user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class TodoCompleteModelViewSetAPI(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return TodoModel.objects.filter(is_completed=True, user=self.request.user)
    
class TodoFavouriteModelViewSetAPI(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return TodoModel.objects.filter(favourite=True, user=self.request.user).exclude(is_completed=True)

    