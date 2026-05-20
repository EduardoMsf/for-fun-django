import uuid
from django.db import models


class Product(models.Model):
    class Gender(models.TextChoices):
        MEN = 'men', 'Men'
        WOMEN = 'women', 'Women'
        KID = 'kid', 'Kid'
        UNISEX = 'unisex', 'Unisex'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField()
    slug = models.SlugField(unique=True, max_length=255)
    in_stock = models.IntegerField(default=0)
    price = models.FloatField(default=0)
    sizes = models.JSONField(default=list)
    tags = models.JSONField(default=list)
    gender = models.CharField(max_length=10, choices=Gender.choices, db_index=True)
    category = models.ForeignKey(
        'categories.Category',
        on_delete=models.RESTRICT,
        related_name='products',
    )

    class Meta:
        db_table = 'products'

    def __str__(self):
        return self.title


class ProductImage(models.Model):
    id = models.AutoField(primary_key=True)
    url = models.URLField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')

    class Meta:
        db_table = 'product_images'

    def __str__(self):
        return self.url
