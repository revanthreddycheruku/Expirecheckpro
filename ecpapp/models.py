from django.db import models

# Create your models here.

from django.contrib.auth.models import User

class UserData(models.Model):
  user = models.ForeignKey(User, on_delete=models.CASCADE)
  product = models.CharField(max_length=255)
  date1 = models.DateField()
  date2 = models.DateField()
