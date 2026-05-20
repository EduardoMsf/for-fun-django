from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Category
from .serializers import CategorySerializer, CreateCategorySerializer, UpdateCategorySerializer


class CategoryViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateCategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = Category.objects.create(**serializer.validated_data)
        return Response(CategorySerializer(category).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        categories = Category.objects.all()
        return Response(CategorySerializer(categories, many=True).data)

    def retrieve(self, request, pk=None):
        category = get_object_or_404(Category, pk=pk)
        return Response(CategorySerializer(category).data)

    def partial_update(self, request, pk=None):
        category = get_object_or_404(Category, pk=pk)
        serializer = UpdateCategorySerializer(category, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(CategorySerializer(category).data)

    def destroy(self, request, pk=None):
        category = get_object_or_404(Category, pk=pk)
        data = CategorySerializer(category).data
        category.delete()
        return Response(data)
