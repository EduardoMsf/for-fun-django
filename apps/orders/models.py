import uuid
from django.db import models

SIZE_CHOICES = [
    ('XS', 'XS'), ('S', 'S'), ('M', 'M'), ('L', 'L'),
    ('XL', 'XL'), ('XXL', 'XXL'), ('XXXL', 'XXXL'),
]


class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sub_total = models.FloatField()
    tax = models.FloatField()
    total = models.FloatField()
    items_in_order = models.IntegerField()
    is_paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='orders')
    transaction_id = models.CharField(max_length=255, null=True, blank=True, unique=True)

    class Meta:
        db_table = 'orders'
        ordering = ['-created_at']

    def __str__(self):
        return str(self.id)


class OrderItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    quantity = models.IntegerField()
    price = models.FloatField()
    size = models.CharField(max_length=5, choices=SIZE_CHOICES)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    product = models.ForeignKey('products.Product', on_delete=models.RESTRICT, related_name='order_items')

    class Meta:
        db_table = 'order_items'

    def __str__(self):
        return f'Order {self.order_id} - {self.product_id}'
