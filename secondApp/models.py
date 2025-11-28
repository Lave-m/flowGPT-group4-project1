from django.db import models

# Create your models here.
class gallery(models.Model):
    name1=models.CharField(max_length=100)
    description1=models.CharField(max_length=250)
    price1=models.FloatField()
    