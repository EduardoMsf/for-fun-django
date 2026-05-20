from rest_framework import serializers
from .models import Country


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'name']


class CreateCountrySerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField(min_length=1)

    def validate_id(self, value):
        if Country.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Country with this id already exists')
        return value


class UpdateCountrySerializer(serializers.Serializer):
    id = serializers.CharField(required=False)
    name = serializers.CharField(min_length=1, required=False)
