from django.urls import path
from . import views


urlpatterns = [
    path('input', views.input, name='input'),
    path('result1', views.result1, name="result1")
]