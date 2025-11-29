from django.urls import path
from . import views 

urlpatterns = [
    path('gallery', views.gallerySector),
    path('create-gallery', views.createGallery, name="createGallery" ),
]