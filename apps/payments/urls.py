from django.urls import path
from .views import VerifyPaypalPaymentView

urlpatterns = [
    path('paypal/verify', VerifyPaypalPaymentView.as_view(), name='paypal-verify'),
]
