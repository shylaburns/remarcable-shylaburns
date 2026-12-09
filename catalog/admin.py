from django.contrib import admin
from .models import Product, Category, Tag

# Register your models here.
class ProductAdmin(admin.ModelAdmin):

    @admin.display(description='Price (CAD)', ordering='price')
    def formatted_price(self, obj):
        return f"${obj.price:,.2f}" # Format the price as a string with two decimal places and a dollar sign

    list_display = ('name', 'formatted_price', 'category')  # Display these fields in the admin list view
    search_fields = ('name', 'description')  # Enable search by name and description
    list_filter = ('category', 'tags')  # Enable filtering by category and tags
    filter_horizontal = ('tags',)  # Enable horizontal filtering for tags
    actions = None  # Disable bulk actions for products

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)  # Display the name field in the admin list view
    search_fields = ('name',)  # Enable search by name
    actions = None  # Disable bulk actions for categories

class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'colour')  # Display the name and colour fields in the admin list view
    search_fields = ('name',)  # Enable search by name
    actions = None  # Disable bulk actions for tags


admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Tag, TagAdmin)