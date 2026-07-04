from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from datetime import date

# Create your models here.

class Product(models.Model):
  #user = models.ForeignKey(User, on_delete=models.CASCADE, default=get_user_model().objects.get(username='youtube'))
  #user = models.ForeignKey(request.user(), on_delete=models.CASCADE, default=request.user().objects.get(username='your_username'))
  user = models.ForeignKey(User, on_delete=models.CASCADE)
  product_name = models.CharField(max_length=255)
  manufacturing_date = models.DateField()
  expiry_date = models.DateField()
  #validation_status = models.CharField(max_length=255, default="valid")
  def is_valid(self):
        today = date.today()
        return self.expiry_date >= today
  def __str__(self):
        return self.name


 