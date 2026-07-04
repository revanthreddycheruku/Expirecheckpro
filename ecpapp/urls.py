from django.urls import path
from . import views

from django.urls import path, include
#from rest_framework.routers import DefaultRouter
#from .views import ItemViewSet

'''router = DefaultRouter()
router.register(r'items', ItemViewSet)'''




urlpatterns = [
   # path('api/', include(router.urls)),
    path('', views.home , name='home'),
    path('collect_data', views.collect_data , name='collect_data'),
    path('view_data', views.view_data, name='view_data'),
    
]

