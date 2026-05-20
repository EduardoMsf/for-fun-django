from rest_framework.routers import SimpleRouter
from .views import ProductViewSet, ProductImageViewSet

product_router = SimpleRouter(trailing_slash=False)
product_router.register('', ProductViewSet, basename='product')
product_urlpatterns = product_router.urls

image_router = SimpleRouter(trailing_slash=False)
image_router.register('', ProductImageViewSet, basename='product-image')
image_urlpatterns = image_router.urls
