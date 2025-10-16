from django.shortcuts import render, redirect
from .models import Product, Product_2, Product_nav

# Create your views here.

def product(request):
    products = Product.objects.all()
    products2 = Product_2.objects.all()
    products3 = Product_nav.objects.all()
    return render(request, 'index.html', 
        {'products': products,
        'products2' : products2,
        'products3' : products3,
            })
