from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ak(request):
    return HttpResponse('qalay')

def al(request):
    return HttpResponse('hellio')

def lo(request):
    return HttpResponse('salom bro ')