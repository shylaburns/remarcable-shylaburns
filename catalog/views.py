from django.shortcuts import render
from .forms import FilterForm
from .models import Product, Category, Tag


def index(request):
    # server-side validation of form data (forms.py)
    # Reference: https://docs.djangoproject.com/en/6.1/topics/forms/#validating-forms
    form = FilterForm(request.GET)

    # Gets all categories and tags to display in the filter form
    categories = Category.objects.all()
    tags = Tag.objects.all()

    if not form.is_valid():
        return render(request, "catalog/index.html", {"form": form, "categories": categories, "tags": tags,})

    # Get cleaned data (validated and converted into Python types) from the form after validation
    search_query = form.cleaned_data['search']
    selected_category = form.cleaned_data['categories']
    selected_tags = form.cleaned_data['tags']

    # select_related (FK) and prefetch_related (many-to-many) are used to avoid repeated db queries
    # Reference: https://docs.djangoproject.com/en/6.1/ref/models/querysets/#select-related, https://docs.djangoproject.com/en/6.1/ref/models/querysets/#prefetch-related
    latest_products = Product.objects.select_related('category').prefetch_related('tags')
    if search_query:
        # icontains is used for case-insensitive search
        latest_products = latest_products.filter(description__icontains=search_query)

    if selected_category:
        latest_products = latest_products.filter(category=selected_category)

    if selected_tags:
        # __in is used to filter products that have any of the selected tags (SQL OR condition)
        # distinct() is used to avoid duplicate products in the result set
        latest_products = latest_products.filter(tags__in=selected_tags).distinct()

    # Created for pre-selecting category and tags in form on reload
    category_filter = selected_category.id if selected_category else None
    tag_filter = [tag.id for tag in selected_tags]

    context = {
        "form": form,
        "latest_products": latest_products,
        "categories": categories,
        "tags": tags,
        "search_query": search_query,
        "category_filter": category_filter,
        "tag_filter": tag_filter,
        "selected_category": selected_category,
        "selected_tags": selected_tags,
    }
    return render(request, "catalog/index.html", context)