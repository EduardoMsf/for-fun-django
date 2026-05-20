from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.db import transaction
from django.shortcuts import get_object_or_404

from .models import Order, OrderItem
from .serializers import (
    OrderSerializer, OrderListSerializer, OrderDetailSerializer,
    CreateOrderSerializer, UpdateOrderSerializer, SetTransactionSerializer,
    PlaceOrderSerializer, OrderItemSerializer,
    CreateOrderItemSerializer, UpdateOrderItemSerializer,
)


class OrderViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def create(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = Order.objects.create(**serializer.validated_data)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        orders = Order.objects.prefetch_related('order_address').order_by('-created_at')
        return Response(OrderListSerializer(orders, many=True).data)

    def retrieve(self, request, pk=None):
        order = get_object_or_404(
            Order.objects.prefetch_related(
                'order_address',
                'order_items__product__product_images',
            ),
            pk=pk,
        )
        return Response(OrderDetailSerializer(order).data)

    def partial_update(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk)
        serializer = UpdateOrderSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(order, attr, value)
        order.save()
        return Response(OrderSerializer(order).data)

    def destroy(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk)
        data = OrderSerializer(order).data
        order.delete()
        return Response(data)

    @action(detail=False, methods=['post'], url_path='place')
    def place_order(self, request):
        serializer = PlaceOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        items = serializer.validated_data['items']
        address_data = serializer.validated_data['address']
        user = request.user

        from apps.products.models import Product
        from apps.addresses.models import OrderAddress
        from apps.countries.models import Country

        product_ids = [str(item['product_id']) for item in items]
        products = Product.objects.filter(id__in=product_ids)
        product_map = {str(p.id): p for p in products}

        if len(product_map) != len(product_ids):
            return Response(
                {'message': 'One or more products not found'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            sub_total = sum(
                product_map[str(item['product_id'])].price * item['quantity']
                for item in items
            )
            tax = round(sub_total * 0.15, 2)
            total = round(sub_total + tax, 2)
            items_in_order = sum(item['quantity'] for item in items)

            order = Order.objects.create(
                sub_total=sub_total,
                tax=tax,
                total=total,
                items_in_order=items_in_order,
                user=user,
            )

            for item in items:
                product = product_map[str(item['product_id'])]
                OrderItem.objects.create(
                    quantity=item['quantity'],
                    price=product.price,
                    size=item['size'],
                    order=order,
                    product=product,
                )
                product.in_stock -= item['quantity']
                if product.in_stock < 0:
                    raise ValidationError({'message': f'Insufficient stock for product: {product.title}'})
                product.save()

            country_id = address_data.pop('country_id')
            OrderAddress.objects.create(
                order=order,
                country_id=country_id,
                **address_data,
            )

        return Response({'order': OrderSerializer(order).data}, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path=r'user/(?P<user_id>[^/.]+)')
    def by_user(self, request, user_id=None):
        orders = Order.objects.filter(user_id=user_id).order_by('-created_at')
        return Response(OrderListSerializer(orders, many=True).data)

    @action(detail=True, methods=['patch'], url_path='transaction')
    def set_transaction(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk)
        serializer = SetTransactionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order.transaction_id = serializer.validated_data['transaction_id']
        order.save()
        return Response(OrderSerializer(order).data)


class OrderItemViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def create(self, request):
        serializer = CreateOrderItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = OrderItem.objects.create(**serializer.validated_data)
        return Response(OrderItemSerializer(item).data, status=status.HTTP_201_CREATED)

    def list(self, request):
        items = OrderItem.objects.all()
        return Response(OrderItemSerializer(items, many=True).data)

    def retrieve(self, request, pk=None):
        item = get_object_or_404(OrderItem, pk=pk)
        return Response(OrderItemSerializer(item).data)

    def partial_update(self, request, pk=None):
        item = get_object_or_404(OrderItem, pk=pk)
        serializer = UpdateOrderItemSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(item, attr, value)
        item.save()
        return Response(OrderItemSerializer(item).data)

    def destroy(self, request, pk=None):
        item = get_object_or_404(OrderItem, pk=pk)
        data = OrderItemSerializer(item).data
        item.delete()
        return Response(data)
