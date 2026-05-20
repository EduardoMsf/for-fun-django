from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from apps.users.urls import auth_urlpatterns, user_urlpatterns
from apps.products.urls import product_urlpatterns, image_urlpatterns
from apps.addresses.urls import user_address_urlpatterns, order_address_urlpatterns
from apps.orders.urls import order_urlpatterns, order_item_urlpatterns

urlpatterns = [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('auth/', include(auth_urlpatterns)),
    path('users/', include(user_urlpatterns)),
    path('categories/', include('apps.categories.urls')),
    path('products/', include(product_urlpatterns)),
    path('product-images/', include(image_urlpatterns)),
    path('countries/', include('apps.countries.urls')),
    path('user-addresses/', include(user_address_urlpatterns)),
    path('orders/', include(order_urlpatterns)),
    path('order-items/', include(order_item_urlpatterns)),
    path('order-addresses/', include(order_address_urlpatterns)),
    path('payments/', include('apps.payments.urls')),
]
