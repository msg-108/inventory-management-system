from django.db import models
from django.core.validators import RegexValidator

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)

    sku_validator = RegexValidator(
    regex=r'^[A-Z0-9-]+$',
    message='SKU must contain only uppercase letters, numbers, or hyphens.'
    )
    sku = models.CharField(max_length=100, unique=True, validators=[sku_validator])  # unique identifier for each product

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True, 
        related_name="products"  # makes reverse lookup easier: category.products.all()
    )

    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    quantity = models.PositiveIntegerField(default=0) 
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    class Meta:
        ordering = ['name']  # default ordering in queries
        verbose_name_plural = "Products"

    def __str__(self):
        return f"{self.name} ({self.sku})"  # shows name + SKU for clarity