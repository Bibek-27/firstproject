from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def isview(request):
    return HttpResponse('<h1>This is the string View of instamart.</h1>')

def ihview(request):
    return render(request,'second.html')
