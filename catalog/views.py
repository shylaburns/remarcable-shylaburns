from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Category, Tag


def index(request):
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
    category_filter = [int(x) for x in category_filter]
    tag_filter = [int(x) for x in tag_filter]

    selected_categories = [Category.objects.get(id=int(cat_id)).name for cat_id in category_filter]
    selected_tags = [Tag.objects.get(id=int(tag_id)).name for tag_id in tag_filter]

    context = {
        "latest_products": latest_products,
        "categories": categories,
        "tags": tags,
        "search_query": search_query,
        "category_filter": category_filter,
        "tag_filter": tag_filter,
        "selected_categories": selected_categories,
        "selected_tags": selected_tags,
    }
    return render(request, "catalog/index.html", context)