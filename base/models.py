from django.db import models

# Create your models here.

class Product(models.Model) :
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    name = models.CharField(max_length=100)
    before_price = models.DecimalField(max_digits=10, decimal_places=2)
    after_price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
    
class Product_2(models.Model) :
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    mini_image1 = models.ImageField(upload_to='images/', null=True, blank=True)
    mini_image2 = models.ImageField(upload_to='images/', null=True, blank=True)
    mini_image3 = models.ImageField(upload_to='images/', null=True, blank=True)
    mini_image4 = models.ImageField(upload_to='images/', null=True, blank=True)

    name = models.CharField(max_length=100)
    dis = models.CharField(max_length=500)
    before_price = models.DecimalField(max_digits=10, decimal_places=2)
    after_price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
    
class Product_nav(models.Model) :
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    color = models.CharField(max_length=40)
    name = models.CharField(max_length=100)
    dis = models.CharField(max_length=300)
    def __str__(self):
        return self.name