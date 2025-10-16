from django.contrib import admin
from .models import Product, Product_2, Product_nav

# Register your models here.

admin.site.register(Product)
admin.site.register(Product_2)
admin.site.register(Product_nav)