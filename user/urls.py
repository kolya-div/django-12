
from django.urls import path
from .views import ak, al, lo

urlpatterns = [
    path('qrr/', ak),
    path('eng/', al),
    path('uzb/', lo),
]