from django.shortcuts import render
from .forms import FilterForm
from .models import Product, Category, Tag


def index(request):
    form = FilterForm(request.GET)

    categories = Category.objects.all()
    tags = Tag.objects.all()

    if not form.is_valid():
        print("FORM ERRORS:", form.errors)
        return render(request, "catalog/index.html", {"form": form, "categories": categories, "tags": tags,})

    print("FORM:", form.cleaned_data)
    for key, value in form.cleaned_data.items():
        print(key, value, type(value))

    search_query = form.cleaned_data['search']
    selected_categories = form.cleaned_data['categories']
    selected_tags = form.cleaned_data['tags']
    if search_query:
        latest_products = Product.objects.filter(description__icontains=search_query)
    else:
        latest_products = Product.objects.all()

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