from rest_framework import serializers
from .models import UserAddress, OrderAddress

ADDRESS_FIELDS = [
    'id', 'first_name', 'last_name', 'address', 'address2',
    'postal_code', 'phone', 'city', 'country_id', 'user_id',
]

ORDER_ADDRESS_FIELDS = [
    'id', 'first_name', 'last_name', 'address', 'address2',
    'postal_code', 'city', 'phone', 'country_id', 'order_id',
]


class UserAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAddress
        fields = ADDRESS_FIELDS
        read_only_fields = ['id']


class CreateUserAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    address = serializers.CharField()
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField()
    phone = serializers.CharField()
    city = serializers.CharField()
    country_id = serializers.CharField()
    user_id = serializers.UUIDField()

    def validate_country_id(self, value):
        from apps.countries.models import Country
        if not Country.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Country not found')
        return value

    def validate_user_id(self, value):
        from apps.users.models import User
        if not User.objects.filter(pk=value).exists():
            raise serializers.ValidationError('User not found')
        return value


class UpdateUserAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField(required=False)
    last_name = serializers.CharField(required=False)
    address = serializers.CharField(required=False)
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField(required=False)
    phone = serializers.CharField(required=False)
    city = serializers.CharField(required=False)
    country_id = serializers.CharField(required=False)
    user_id = serializers.UUIDField(required=False)


class UpsertUserAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    address = serializers.CharField()
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField()
    phone = serializers.CharField()
    city = serializers.CharField()
    country_id = serializers.CharField()

    def validate_country_id(self, value):
        from apps.countries.models import Country
        if not Country.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Country not found')
        return value


class OrderAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderAddress
        fields = ORDER_ADDRESS_FIELDS
        read_only_fields = ['id']


class CreateOrderAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    address = serializers.CharField()
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField()
    city = serializers.CharField()
    phone = serializers.CharField()
    country_id = serializers.CharField()
    order_id = serializers.UUIDField()

    def validate_country_id(self, value):
        from apps.countries.models import Country
        if not Country.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Country not found')
        return value

    def validate_order_id(self, value):
        from apps.orders.models import Order
        if not Order.objects.filter(pk=value).exists():
            raise serializers.ValidationError('Order not found')
        return value


class UpdateOrderAddressSerializer(serializers.Serializer):
    first_name = serializers.CharField(required=False)
    last_name = serializers.CharField(required=False)
    address = serializers.CharField(required=False)
    address2 = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    postal_code = serializers.CharField(required=False)
    city = serializers.CharField(required=False)
    phone = serializers.CharField(required=False)
    country_id = serializers.CharField(required=False)
    order_id = serializers.UUIDField(required=False)
