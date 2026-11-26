from django.urls import path
from django.http import HttpResponse
def home(request):
    return HttpResponse("PIQ Django smoke")
urlpatterns=[path("",home)]
