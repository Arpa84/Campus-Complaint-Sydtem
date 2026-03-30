from django.db import models
from django.contrib.auth.models import User 

class Complaint(models.Model):
    CATEGORY = [
        ('wifi','WiFi'),
        ('canteen','Canteen'),
        ('classroom','Classroom'),
        ('transport','Transport'),
        ('library','Library'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True) 
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY)
    image = models.ImageField(upload_to='complaints/', null=True, blank=True) 
    is_anonymous = models.BooleanField(default=False)
    status = models.CharField(max_length=50, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title