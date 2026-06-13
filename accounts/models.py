# accounts/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True, verbose_name="Email manzili")
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="Telefon raqami")
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True, verbose_name="Profil rasmi")
    
    REQUIRED_FIELDS = ['email'] 

    def __str__(self):
        return self.username