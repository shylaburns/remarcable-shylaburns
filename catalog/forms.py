from django import forms
from .models import Category, Tag

class FilterForm(forms.Form):
    search = forms.CharField(
        required=False, 
        max_length=100
    )
    categories = forms.ModelChoiceField( #allows 1 db record to be selected from the Category model
        queryset=Category.objects.all(),
        required=False
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False
    )
