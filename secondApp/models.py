from django.db import models

# Create your models here.
class Gallery(models.Model):
    name = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    description = models.CharField(max_length=250)
    image = models.CharField(max_length=200)
    price = models.FloatField()
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
