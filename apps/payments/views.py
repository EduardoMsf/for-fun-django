import requests as http_requests
from django.conf import settings
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.orders.models import Order
from .serializers import VerifyPaypalPaymentSerializer


class VerifyPaypalPaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = VerifyPaypalPaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        transaction_id = serializer.validated_data['transaction_id']

        try:
            auth_response = http_requests.post(
                settings.PAYPAL_OAUTH_URL,
                data={'grant_type': 'client_credentials'},
                auth=(settings.PAYPAL_CLIENT_ID, settings.PAYPAL_SECRET),
                timeout=10,
            )
            auth_response.raise_for_status()
            access_token = auth_response.json().get('access_token')

            order_response = http_requests.get(
                f'{settings.PAYPAL_ORDERS_URL}/{transaction_id}',
                headers={'Authorization': f'Bearer {access_token}'},
                timeout=10,
            )
            order_response.raise_for_status()
            order_data = order_response.json()

            if order_data.get('status') != 'COMPLETED':
                return Response({'ok': False})

            purchase_units = order_data.get('purchase_units', [])
            invoice_id = purchase_units[0].get('invoice_id') if purchase_units else None

            if invoice_id:
                Order.objects.filter(id=invoice_id).update(
                    is_paid=True,
                    paid_at=timezone.now(),
                    transaction_id=transaction_id,
                )

            return Response({'ok': True})

        except http_requests.HTTPError as exc:
            return Response(
                {'message': f'PayPal API error: {exc}'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception as exc:
            return Response(
                {'message': f'Internal error: {exc}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
