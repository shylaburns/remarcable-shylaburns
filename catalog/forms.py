from django import forms
from .models import Category, Tag

class FilterForm(forms.Form):
    search = forms.CharField(
        required=False, 
        max_length=100
    )
    # ModelChoiceField allows a single category to be selected
    categories = forms.ModelChoiceField( 
        queryset=Category.objects.all(),
        required=False
    )
    # ModelMultipleChoiceField allows multiple tags to be selected
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False
    )
