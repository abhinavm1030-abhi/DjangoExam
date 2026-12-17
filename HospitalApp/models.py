from django.db import models
from django.contrib.auth.models import User


# Create your models here.
SUGGEST_STATUS=[
    ('Pending', 'Pending'),
    ('Confirmed', 'Confirmed'),
    ('Complete', 'Complete'),
    ('Cancelled', 'Cancelled'),
]
SUGGEST_DEP=[
    ('General Medicine','General Medicine'),
    ('Cardiology','Cardiology'),
    ('Dermatology','Dermatology'),
    ('Orthopedics','Orthopedics'),
    ('Pediatrics','Pediatrics'),
]

class Appointment(models.Model):
    user=models.ForeignKey(User,
        on_delete=models.CASCADE)
    patient_name=models.CharField(max_length=20,blank=False,null=False,)
    doctor_name=models.CharField(max_length=20,blank=False,null=False)
    department=models.CharField(max_length=20,choices=SUGGEST_DEP,blank=False,null=False)
    appointment_date=models.DateField(blank=False,null=False)
    appointment_time=models.TimeField(blank=False,null=False)
    reason=models.TextField(max_length=50,blank=False,null=False)
    status=models.CharField(max_length=20,choices=SUGGEST_STATUS,default='pending')


    def __str__(self):
        return self.patient_name