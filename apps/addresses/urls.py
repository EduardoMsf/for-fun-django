from rest_framework.routers import SimpleRouter
from .views import UserAddressViewSet, OrderAddressViewSet

ua_router = SimpleRouter(trailing_slash=False)
ua_router.register('', UserAddressViewSet, basename='user-address')
user_address_urlpatterns = ua_router.urls

oa_router = SimpleRouter(trailing_slash=False)
oa_router.register('', OrderAddressViewSet, basename='order-address')
order_address_urlpatterns = oa_router.urls
