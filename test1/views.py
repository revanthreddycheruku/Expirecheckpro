from django.shortcuts import render, redirect
from .models import Product
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def input(request):
    if request.method == 'POST':
        product = request.POST.get('product')
        date1_str = request.POST.get('date1')
        date2_str = request.POST.get('date2')
        date1 = str(date1_str)
        date2 = str(date2_str)
        if date1 <= date2:
            manfu = date1
            exp = date2
        elif date1 <= date2:
            manfu = date1
            exp = date2
        elif date1 >= date2:
            manfu = date2
            exp = date1
            val = "valid"
        else:
            manfu = date2
            exp = date1
        
            #... (similar logic for other cases)
        #context = {'val':val}
        #request.session['my_context'] = context
        new_product = Product(
        product_name=product,
        manufacturing_date=manfu,
        expiry_date=exp,
            )
        new_product.user = request.user
        new_product.save()
        return redirect('home')
    else:
        return render(request,"input.html")



def result1(request):
    '''today = date.today()
    today = str(today)
    expd = Product.expiry_date
    expd =str(expd)
    if expd > today:
        val = "valid"
    else:
        val="expired"
        '''
    products = Product.objects.filter(user=request.user).order_by('expiry_date')
    #context = {'products': products}
    #session_context = request.session.get('my_context', {})
    #print(session_context)
    context ={'products': products }
    #context.update(session_context)
    #print(context)
    return render(request, 'result1.html',context)

"""
def result1(request):
  # Get all products from the database
  products = Product.objects.all()
  context = {'products': products}  # Create a context dictionary
  return render(request, 'result1.html', context)  # Render the template
"""