from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import UserAddress, OrderAddress
from .serializers import (
    UserAddressSerializer, CreateUserAddressSerializer,
    UpdateUserAddressSerializer, UpsertUserAddressSerializer,
    OrderAddressSerializer, CreateOrderAddressSerializer, UpdateOrderAddressSerializer,
)


class UserAddressViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateUserAddressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        addr = UserAddress.objects.create(**data)
        return Response(UserAddressSerializer(addr).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        addresses = UserAddress.objects.all()
        return Response(UserAddressSerializer(addresses, many=True).data)

    def retrieve(self, request, pk=None):
        addr = get_object_or_404(UserAddress, pk=pk)
        return Response(UserAddressSerializer(addr).data)

    def partial_update(self, request, pk=None):
        addr = get_object_or_404(UserAddress, pk=pk)
        serializer = UpdateUserAddressSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(addr, attr, value)
        addr.save()
        return Response(UserAddressSerializer(addr).data)

    def destroy(self, request, pk=None):
        addr = get_object_or_404(UserAddress, pk=pk)
        data = UserAddressSerializer(addr).data
        addr.delete()
        return Response(data)

    @action(detail=False, methods=['get', 'put', 'delete'], url_path=r'user/(?P<user_id>[^/.]+)')
    def by_user(self, request, user_id=None):
        if request.method == 'GET':
            try:
                addr = UserAddress.objects.get(user_id=user_id)
                return Response(UserAddressSerializer(addr).data)
            except UserAddress.DoesNotExist:
                return Response(None)

        elif request.method == 'PUT':
            serializer = UpsertUserAddressSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            data = serializer.validated_data
            addr, _ = UserAddress.objects.update_or_create(
                user_id=user_id,
                defaults=data,
            )
            return Response(UserAddressSerializer(addr).data)

        elif request.method == 'DELETE':
            try:
                addr = UserAddress.objects.get(user_id=user_id)
                data = UserAddressSerializer(addr).data
                addr.delete()
                return Response(data)
            except UserAddress.DoesNotExist:
                return Response({'message': 'Address not found'}, status=status.HTTP_404_NOT_FOUND)


class OrderAddressViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def create(self, request):
        serializer = CreateOrderAddressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        addr = OrderAddress.objects.create(**data)
        return Response(OrderAddressSerializer(addr).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        addresses = OrderAddress.objects.all()
        return Response(OrderAddressSerializer(addresses, many=True).data)

    def retrieve(self, request, pk=None):
        addr = get_object_or_404(OrderAddress, pk=pk)
        return Response(OrderAddressSerializer(addr).data)

    def partial_update(self, request, pk=None):
        addr = get_object_or_404(OrderAddress, pk=pk)
        serializer = UpdateOrderAddressSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(addr, attr, value)
        addr.save()
        return Response(OrderAddressSerializer(addr).data)

    def destroy(self, request, pk=None):
        addr = get_object_or_404(OrderAddress, pk=pk)
        data = OrderAddressSerializer(addr).data
        addr.delete()
        return Response(data)
