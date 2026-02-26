from django.contrib import admin
from .models import Category, Product

# --- Category Admin ---
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']                     # columns to show in admin list
    search_fields = ['name']                    # search box for category names
    list_filter = []     
    ordering = ['name']                       

# --- Product Admin ---
from django.utils.html import format_html

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'category', 'quantity', 'price', 'image_tag', 'created_at', 'updated_at']
    search_fields = ['name', 'sku']            # search products by name or SKU
    list_filter = ['category','quantity']                 # filter products by category, quantity
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['name']
    
    # Display small thumbnail in admin
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit:cover;"/>', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'

# --- Register Models ---
admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)

# --- Customize Admin Header and Titles ---
admin.site.site_header = "Inventory Management System"
admin.site.site_title = "Inventory Management System | Admin Portal"
admin.site.index_title = "Welcome to Inventory Management System"
admin.site.empty_value_display = "-empty-"
admin.site.site_url = "http://127.0.0.1:8000/"