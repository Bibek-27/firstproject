from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def fsview(request):
    return HttpResponse('<h1>This is the string View of food.</h1>')

def fhview(request):
    return render(request,'first.html')


