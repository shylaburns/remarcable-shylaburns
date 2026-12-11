from django.shortcuts import render
from .forms import FilterForm
from .models import Product, Category, Tag


def index(request):
    form = FilterForm(request.GET)

    categories = Category.objects.all()
    tags = Tag.objects.all()

    if not form.is_valid():
        return render(request, "catalog/index.html", {"form": form, "categories": categories, "tags": tags,})

    search_query = form.cleaned_data['search']
    selected_categories = form.cleaned_data['categories']
    selected_tags = form.cleaned_data['tags']
    # select_related (FK) and prefetch_related (many-to-many) are used to avoid repeated db queries
    latest_products = Product.objects.select_related('category').prefetch_related('tags')
    if search_query:
        # icontains is used for case-insensitive search
        latest_products = latest_products.filter(description__icontains=search_query)

    if selected_categories:
        latest_products = latest_products.filter(category__in=selected_categories)

    if selected_tags:
        latest_products = latest_products.filter(tags__in=selected_tags).distinct()

    category_filter = [category.id for category in selected_categories]
    tag_filter = [tag.id for tag in selected_tags]

    context = {
        "form": form,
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