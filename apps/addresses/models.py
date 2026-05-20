import uuid
from django.db import models


class UserAddress(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    address2 = models.CharField(max_length=500, null=True, blank=True)
    postal_code = models.CharField(max_length=20)
    phone = models.CharField(max_length=30)
    city = models.CharField(max_length=100)
    country = models.ForeignKey(
        'countries.Country',
        on_delete=models.RESTRICT,
        related_name='user_addresses',
    )
    user = models.OneToOneField(
        'users.User',
        on_delete=models.CASCADE,
        related_name='address',
    )

    class Meta:
        db_table = 'user_addresses'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class OrderAddress(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    address2 = models.CharField(max_length=500, null=True, blank=True)
    postal_code = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    country = models.ForeignKey(
        'countries.Country',
        on_delete=models.RESTRICT,
        related_name='order_addresses',
    )
    order = models.OneToOneField(
        'orders.Order',
        on_delete=models.CASCADE,
        related_name='order_address',
    )

    class Meta:
        db_table = 'order_addresses'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
