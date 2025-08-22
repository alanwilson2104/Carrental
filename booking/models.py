from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    fullname = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

