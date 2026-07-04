from django import forms
from .models import UserData

class UserDataForm(forms.ModelForm):
  class Meta:
    model = UserData
    fields = ['product', 'date1', 'date2']
