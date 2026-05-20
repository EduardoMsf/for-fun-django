from rest_framework.routers import SimpleRouter
from .views import OrderViewSet, OrderItemViewSet

order_router = SimpleRouter(trailing_slash=False)
order_router.register('', OrderViewSet, basename='order')
order_urlpatterns = order_router.urls

item_router = SimpleRouter(trailing_slash=False)
item_router.register('', OrderItemViewSet, basename='order-item')
order_item_urlpatterns = item_router.urls
