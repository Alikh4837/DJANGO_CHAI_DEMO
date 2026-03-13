from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, World! This is the home page.")
    return render(request, 'website/index.html')

def about(request):
    # return HttpResponse("This is the about page.")
    return render(request, 'website/index2.html')

def contact(request):
    # return HttpResponse("This is the contact page.")
    return render(request, 'website/index3.html')