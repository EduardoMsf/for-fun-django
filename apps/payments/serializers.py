from rest_framework import serializers


class VerifyPaypalPaymentSerializer(serializers.Serializer):
    transaction_id = serializers.CharField()
