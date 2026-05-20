from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        data = response.data
        if isinstance(data, dict) and 'detail' in data:
            response.data = {'message': str(data['detail'])}
        elif isinstance(data, list):
            response.data = {'message': data[0] if data else 'Error'}

    return response
