from django.shortcuts import render

# Create your views here.

def front(request):
    return render(request, 'frontend/index.html')

def about(request):
    return render(request, 'frontend/about.html')

def contact(request):
    return render(request, 'frontend/contact.html')

def products(request):
    return render(request, 'frontend/products.html')

def single(request):
    return render(request, 'frontend/single-product.html')