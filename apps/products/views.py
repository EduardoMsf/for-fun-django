import math
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Product, ProductImage
from .serializers import (
    ProductListSerializer, ProductDetailSerializer,
    CreateProductSerializer, UpdateProductSerializer,
    ProductImageSerializer, CreateProductImageSerializer, UpdateProductImageSerializer,
)


class ProductViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        category_id = data.pop('category_id')
        product = Product.objects.create(category_id=category_id, **data)
        return Response(ProductDetailSerializer(product).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        gender = request.query_params.get('gender')
        try:
            page = int(request.query_params.get('page', 1))
            take = int(request.query_params.get('take', 12))
        except (ValueError, TypeError):
            page = 1
            take = 12

        qs = Product.objects.prefetch_related('product_images').all()
        if gender:
            qs = qs.filter(gender=gender)

        total = qs.count()
        total_pages = math.ceil(total / take) if total > 0 else 1
        offset = (page - 1) * take
        products = qs[offset: offset + take]

        return Response({
            'current_page': page,
            'total_pages': total_pages,
            'products': ProductListSerializer(products, many=True).data,
        })

    @action(detail=False, methods=['get'], url_path=r'slug/(?P<slug>[^/.]+)/stock')
    def stock_by_slug(self, request, slug=None):
        product = get_object_or_404(Product, slug=slug)
        return Response({'in_stock': product.in_stock})

    @action(detail=False, methods=['get'], url_path=r'slug/(?P<slug>[^/.]+)')
    def by_slug(self, request, slug=None):
        product = get_object_or_404(Product.objects.prefetch_related('product_images'), slug=slug)
        return Response(ProductDetailSerializer(product).data)

    def retrieve(self, request, pk=None):
        product = get_object_or_404(
            Product.objects.prefetch_related('product_images').select_related('category'),
            pk=pk,
        )
        return Response(ProductDetailSerializer(product).data)

    def partial_update(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        serializer = UpdateProductSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        category_id = data.pop('category_id', None)
        for attr, value in data.items():
            setattr(product, attr, value)
        if category_id is not None:
            product.category_id = category_id
        product.save()
        return Response(ProductDetailSerializer(product).data)

    def destroy(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        data = ProductDetailSerializer(product).data
        product.delete()
        return Response(data)


class ProductImageViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateProductImageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        image = ProductImage.objects.create(
            url=data['url'],
            product_id=data['product_id'],
        )
        return Response(ProductImageSerializer(image).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        images = ProductImage.objects.all()
        return Response(ProductImageSerializer(images, many=True).data)

    def retrieve(self, request, pk=None):
        image = get_object_or_404(ProductImage, pk=pk)
        return Response(ProductImageSerializer(image).data)

    def partial_update(self, request, pk=None):
        image = get_object_or_404(ProductImage, pk=pk)
        serializer = UpdateProductImageSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        product_id = data.pop('product_id', None)
        for attr, value in data.items():
            setattr(image, attr, value)
        if product_id is not None:
            image.product_id = product_id
        image.save()
        return Response(ProductImageSerializer(image).data)

    def destroy(self, request, pk=None):
        image = get_object_or_404(ProductImage.objects.select_related('product'), pk=pk)
        data = ProductImageSerializer(image).data
        data['product_slug'] = image.product.slug
        image.delete()
        return Response(data)
