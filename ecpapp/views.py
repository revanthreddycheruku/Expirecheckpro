
#from .serializers import ItemSerializer
#from rest_framework import viewsets
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, auth
from django.shortcuts import render, redirect
from .models import UserData
from .forms import UserDataForm 
from django.contrib.auth.decorators import login_required
from django.contrib import messages


#class ItemViewSet(viewsets.ModelViewSet):
 #   queryset = UserData.objects.all()
  #  serializer_class = ItemSerializer
# Create your views here.
@login_required(login_url='accounts/login')
def home(request):
  return render(request,'homw1.html')

@login_required(login_url='accounts/login')
def collect_data(request):
  if request.method == 'POST':
    form = UserDataForm(request.POST)
    if form.is_valid():
      new_data = form.save(commit=False)  # Avoids immediate save
      new_data.user = request.user  # Set the user field to currently logged-in user
      new_data.save()  # Now save the data
      # Success message or redirection
      messages.info(request,"idem added successfully")
      return redirect('collect_data')  # Replace with your success URL
  else:
    form = UserDataForm()
  return render(request, 'data_collection_template.html', {'form': form})


from django.shortcuts import render
from .models import UserData
@login_required(login_url='accounts/login')
def view_data(request):
  user_data = UserData.objects.filter(user=request.user)  # Filter by currently logged-in user
  context = {'user_data': user_data}
  return render(request, 'result.html', context)

@login_required(login_url='accounts/login')
def result(request):
  datas = UserData.objects.filter()
  result = {'datas' : datas}
  return render(request,'result.html',result)


