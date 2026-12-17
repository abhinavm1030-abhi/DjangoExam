from django.urls import path
from .views import (RegisterView,LoginView,AppointmentListCreateView,AppointmentRetrieveUpdateDeleteView)

urlpatterns = [
    path('register', RegisterView.as_view(), name='register'),
    path('login',LoginView.as_view(),name='login'),
    path('appointment',AppointmentListCreateView.as_view(),name='appointment_list_create'),
    path('appointment/<int:pk>',AppointmentRetrieveUpdateDeleteView.as_view(),name='appointment_retieve_update_delete'),
]