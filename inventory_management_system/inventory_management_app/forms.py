from django import forms
from .models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'sku',
            'category',
            'image',
            'quantity',
            'price',
            'description'
        ]

        labels = {
            'name': 'Product Name',
            'sku': 'SKU Code',
            'category': 'Product Category',
            'image': 'Product Image',
            'quantity': 'Stock Quantity',
            'price': 'Unit Price',
            'description': 'Product Description',
        }

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Laptop'
            }),

            'sku': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. LAP-001',
                'style': 'text-transform: uppercase'
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'step': '0.01'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Optional details about the product'
            }),
        }

        help_texts = {
            'sku': 'Use only uppercase letters, numbers, and hyphens.',
            'quantity': 'Total units available in stock.',
            'price': 'Selling price per unit.',
        }

    def clean_quantity(self):
        qty = self.cleaned_data['quantity']
        if qty < 0:
            raise forms.ValidationError("Stock quantity cannot be negative.")
        return qty

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price
    
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

        labels = {
            'name': 'Category Name',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Electronics, Furniture'
            }),
        }

        help_texts = {
            'name': 'Category name must be unique.',
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        return name