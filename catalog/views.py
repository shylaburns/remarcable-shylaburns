from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Category, Tag


def index(request):
    latest_products = Product.objects.all()
    categories = Category.objects.all()
    tags = Tag.objects.all()
    context = {
        "latest_products": latest_products,
        "categories": categories,
        "tags": tags,
    }
    return render(request, "catalog/index.html", context)