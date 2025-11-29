from django.shortcuts import render
from django.http import HttpResponse
from.forms import GalleryForm


# Create your views here.
def gallerySector(request):
    return render(request, 'secondApp/about.html' )

def createGallery(request):
    form=GalleryForm()
    
    if request.method=="POST":
        form=GalleryForm(request.POST)
        if form .is_valid():
            form.save()
    context = {"form": form}
    return render(request, 'secondApp/form1.html', context)
