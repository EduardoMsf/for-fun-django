from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Country
from .serializers import CountrySerializer, CreateCountrySerializer, UpdateCountrySerializer


class CountryViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateCountrySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        country = Country.objects.create(**serializer.validated_data)
        return Response(CountrySerializer(country).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        countries = Country.objects.all()
        return Response(CountrySerializer(countries, many=True).data)

    def retrieve(self, request, pk=None):
        country = get_object_or_404(Country, pk=pk)
        return Response(CountrySerializer(country).data)

    def partial_update(self, request, pk=None):
        country = get_object_or_404(Country, pk=pk)
        serializer = UpdateCountrySerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(country, attr, value)
        country.save()
        return Response(CountrySerializer(country).data)

    def destroy(self, request, pk=None):
        country = get_object_or_404(Country, pk=pk)
        data = CountrySerializer(country).data
        country.delete()
        return Response(data)
