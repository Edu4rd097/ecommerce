from django.urls import path
from django.conf import settings


from .views import front,about, contact, products, single


urlpatterns = [
    
    path('home/', front, name="front"),
    path('about/', about, name="about"),
    path('contact/', contact, name="contact"),
    path('products/', products, name="products"),
    path('single/', single, name="single"),
]