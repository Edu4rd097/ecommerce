from django.db import models

# Create your models here.
class Customer(models.Model):
    first_name = models.CharField(max_length=100)    
    last_name = models.CharField(max_length=100)    
    email = models.EmailField(unique=True)          
    phone = models.CharField(max_length=20, blank=True, null=True) 
    address = models.TextField(blank=True, null=True)               
    created_at = models.DateTimeField(auto_now_add=True)            

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    

    
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)   
    stock = models.PositiveIntegerField(default=0)                 
    image = models.ImageField(upload_to="products/", blank=True, null=True)  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
