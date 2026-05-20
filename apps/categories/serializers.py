from rest_framework import serializers
from .models import Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']
        read_only_fields = ['id']


class CreateCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('Name must not be empty')
        return value


class UpdateCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']
        extra_kwargs = {'name': {'required': False}}
