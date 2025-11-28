from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def gallerySector(request):
    return render(request, 'secondApp/about.html' )