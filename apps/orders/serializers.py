from rest_framework import serializers
from .models import Order, OrderItem

SIZE_CHOICES = ['XS', 'S', 'M', 'L', 'XL', 'XXL', 'XXXL']


class OrderListSerializer(serializers.ModelSerializer):
    order_address = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'sub_total', 'tax', 'total', 'items_in_order',
            'is_paid', 'paid_at', 'created_at', 'updated_at',
            'user_id', 'transaction_id', 'order_address',
        ]

    def get_order_address(self, obj):
        try:
            addr = obj.order_address
            return {'first_name': addr.first_name, 'last_name': addr.last_name}
        except Exception:
            return None


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            'id', 'sub_total', 'tax', 'total', 'items_in_order',
            'is_paid', 'paid_at', 'created_at', 'updated_at',
            'user_id', 'transaction_id',
        ]


class OrderItemProductImageSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    url = serializers.URLField()


class OrderItemProductSerializer(serializers.Serializer):
    title = serializers.CharField()
    slug = serializers.SlugField()
    product_images = serializers.SerializerMethodField()

    def get_product_images(self, obj):
        images = obj.product_images.all()[:1]
        return [{'id': img.id, 'url': img.url} for img in images]


class OrderItemDetailSerializer(serializers.ModelSerializer):
    product = OrderItemProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['quantity', 'size', 'price', 'product']


class OrderDetailSerializer(serializers.ModelSerializer):
    order_address = serializers.SerializerMethodField()
    order_items = OrderItemDetailSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'sub_total', 'tax', 'total', 'items_in_order',
            'is_paid', 'paid_at', 'created_at', 'updated_at',
            'user_id', 'transaction_id', 'order_address', 'order_items',
        ]

    def get_order_address(self, obj):
        try:
            addr = obj.order_address
            from apps.addresses.serializers import OrderAddressSerializer
            return OrderAddressSerializer(addr).data
        except Exception:
            return None


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'quantity', 'price', 'size', 'order_id', 'product_id']
        read_only_fields = ['id']


class CreateOrderSerializer(serializers.Serializer):
    sub_total = serializers.FloatField()
    tax = serializers.FloatField()
    total = serializers.FloatField()
    items_in_order = serializers.IntegerField()
    user_id = serializers.UUIDField()

    def validate_user_id(self, value):
        from apps.users.models import User
        if not User.objects.filter(pk=value).exists():
            raise serializers.ValidationError('User not found')
        return value


class UpdateOrderSerializer(serializers.Serializer):
    sub_total = serializers.FloatField(required=False)
    tax = serializers.FloatField(required=False)
    total = serializers.FloatField(required=False)
    items_in_order = serializers.IntegerField(required=False)
    is_paid = serializers.BooleanField(required=False)
    paid_at = serializers.DateTimeField(required=False, allow_null=True)
    transaction_id = serializers.CharField(required=False, allow_null=True)


class SetTransactionSerializer(serializers.Serializer):
    transaction_id = serializers.CharField()


class PlaceOrderItemSerializer(serializers.Serializer):
    product_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1)
    size = serializers.ChoiceField(choices=SIZE_CHOICES)


class PlaceOrderAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    address = serializers.CharField()
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField()
    city = serializers.CharField()
    phone = serializers.CharField()
    country_id = serializers.CharField()

    def validate_country_id(self, value):
        from apps.countries.models import Country
        if not Country.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Country not found')
        return value


class PlaceOrderSerializer(serializers.Serializer):
    items = PlaceOrderItemSerializer(many=True, min_length=1)
    address = PlaceOrderAddressSerializer()


class CreateOrderItemSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=1)
    price = serializers.FloatField(min_value=0)
    size = serializers.ChoiceField(choices=SIZE_CHOICES)
    order_id = serializers.UUIDField()
    product_id = serializers.UUIDField()

    def validate_order_id(self, value):
        if not Order.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Order not found')
        return value

    def validate_product_id(self, value):
        from apps.products.models import Product
        if not Product.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Product not found')
        return value


class UpdateOrderItemSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=1, required=False)
    price = serializers.FloatField(min_value=0, required=False)
    size = serializers.ChoiceField(choices=SIZE_CHOICES, required=False)
    order_id = serializers.UUIDField(required=False)
    product_id = serializers.UUIDField(required=False)
