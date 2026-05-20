from rest_framework import serializers
from .models import Product, ProductImage

SIZE_CHOICES = ['XS', 'S', 'M', 'L', 'XL', 'XXL', 'XXXL']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'url', 'product_id']
        read_only_fields = ['id']


class ProductImageInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'url']


class ProductListSerializer(serializers.ModelSerializer):
    images = ProductImageInlineSerializer(source='product_images', many=True, read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'title', 'slug', 'in_stock', 'price', 'gender', 'category_id', 'images', 'sizes']


class ProductDetailSerializer(serializers.ModelSerializer):
    product_images = ProductImageInlineSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'title', 'description', 'slug', 'in_stock', 'price',
            'sizes', 'tags', 'gender', 'category_id', 'product_images',
        ]


class CreateProductSerializer(serializers.Serializer):
    title = serializers.CharField()
    description = serializers.CharField()
    in_stock = serializers.IntegerField(min_value=0)
    price = serializers.FloatField(min_value=0, required=False, default=0)
    slug = serializers.SlugField()
    sizes = serializers.ListField(
        child=serializers.ChoiceField(choices=SIZE_CHOICES),
        required=False,
        default=list,
    )
    tags = serializers.ListField(child=serializers.CharField(), required=False, default=list)
    gender = serializers.ChoiceField(choices=Product.Gender.choices)
    category_id = serializers.UUIDField()

    def validate_slug(self, value):
        if Product.objects.filter(slug=value).exists():
            raise serializers.ValidationError('Slug already exists')
        return value

    def validate_category_id(self, value):
        from apps.categories.models import Category
        if not Category.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Category not found')
        return value


class UpdateProductSerializer(serializers.Serializer):
    title = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    in_stock = serializers.IntegerField(min_value=0, required=False)
    price = serializers.FloatField(min_value=0, required=False)
    slug = serializers.SlugField(required=False)
    sizes = serializers.ListField(
        child=serializers.ChoiceField(choices=SIZE_CHOICES),
        required=False,
    )
    tags = serializers.ListField(child=serializers.CharField(), required=False)
    gender = serializers.ChoiceField(choices=Product.Gender.choices, required=False)
    category_id = serializers.UUIDField(required=False)


class CreateProductImageSerializer(serializers.Serializer):
    url = serializers.URLField()
    product_id = serializers.UUIDField()

    def validate_product_id(self, value):
        if not Product.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Product not found')
        return value


class UpdateProductImageSerializer(serializers.Serializer):
    url = serializers.URLField(required=False)
    product_id = serializers.UUIDField(required=False)

    def validate_product_id(self, value):
        if value and not Product.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Product not found')
        return value
