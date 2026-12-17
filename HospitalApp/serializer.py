from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Appointment
from datetime import date


class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=10)
    class Meta:
        model=User
        fields=['username','email','password']
    def create(self,validated_data):
        return User.objects.create_user(**validated_data)


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Appointment
        exclude=['user']
        
    def validate_patient_name(self,value):
        if not value.strip():
            raise serializers.ValidationError("Patient name cannot be empty")
        return value
    
    def validate_doctor_name(self,value):
        if not value.strip():
            raise serializers.ValidationError("Doctor name cannot be empty")
        return value

    def validate_department(self,value):
        if not value.strip():
            raise serializers.ValidationError("Department cannot be empty")
        return value

    def validate_appointment_date(self,value):
        if value<date.today():
            raise serializers.ValidationError("Appointment date cannot be in the past")
        return value

    def validate_appointment_time(self,value):
        if value is None:
            raise serializers.ValidationError("Appointment time is required")
        return value

    def validate_reason(self,value):
        if not value.strip():
            raise serializers.ValidationError("Appointment reason cannot be empty")
        return value
    