from django.shortcuts import render, redirect
from django.http import HttpResponse
from . models import homePage
from . forms import homeForm
# Create your views here.

def home(request):
    

    item=homePage.objects.all()
    context={"persons": item}
    return render(request, 'firstApp/home.html', context)

def form1(request):

    items=homeForm()
    if request.method=="POST":
         items=homeForm(request.POST)
         if items.is_valid():
             items.save()
             return redirect("home")
         
    context={"form": items}
    return render(request, 'firstApp/forms.html', context)