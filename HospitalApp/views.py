from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics, permissions
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment
from .serializer import (RegisterSerializer,AppointmentSerializer)

# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=RegisterSerializer
    permission_classes=[permissions.AllowAny]

class LoginView(ObtainAuthToken):
    permission_classes=[permissions.AllowAny]
    def post(self,request,*args,**kwargs):
        serializer=self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.validated_data['user']
        token,created=Token.objects.get_or_create(user=user)
        return Response({
            'message':'Login successful',
            'token':token.key,
            'username':user.username
        })

class AppointmentListCreateView(generics.ListCreateAPIView):
    serializer_class=AppointmentSerializer
    permission_classes=[permissions.IsAuthenticated]
    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user)
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

class AppointmentRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class=AppointmentSerializer
    permission_classes=[permissions.IsAuthenticated]
    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user)