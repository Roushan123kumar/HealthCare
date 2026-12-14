from django.db import IntegrityError
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_handler


def exception_handler(exc, context):
    # Covers races that slip past serializer uniqueness checks.
    if isinstance(exc, IntegrityError):
        return Response({"detail": "This record conflicts with an existing one."}, status=409)
    return drf_handler(exc, context)
