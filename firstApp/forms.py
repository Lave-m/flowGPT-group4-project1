from django.forms import ModelForm
from . models import homePage


class homeForm(ModelForm):
    class Meta:
        model=homePage
        fields='__all__'