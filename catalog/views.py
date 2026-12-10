from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Category, Tag


def index(request):
    print("Request method:", request.method)
    print("Request GET parameters:", request.GET)
    search_query = request.GET.get('search', '')
    if search_query:
        latest_products = Product.objects.filter(description__icontains=search_query)
    else:
        latest_products = Product.objects.all()
    category_filter = request.GET.getlist('categories')
    if category_filter:
        latest_products = latest_products.filter(category__id__in=category_filter)
    tag_filter = request.GET.getlist('tags')
    if tag_filter:
        latest_products = latest_products.filter(tags__id__in=tag_filter).distinct()

    categories = Category.objects.all()
    tags = Tag.objects.all()
    context = {
        "latest_products": latest_products,
        "categories": categories,
        "tags": tags,
        "search_query": search_query,
        "category_filter": [int(x) for x in category_filter],
        "tag_filter": [int(x) for x in tag_filter],
    }
    return render(request, "catalog/index.html", context)