from django.shortcuts import get_object_or_404
from rest_framework.generics import GenericAPIView, ListCreateAPIView
from rest_framework.response import Response

from patients.models import Patient

from .models import Mapping
from .serializers import MappingSerializer


def own_mappings(user):
    return Mapping.objects.filter(patient__created_by=user).select_related("doctor")


class MappingListCreateView(ListCreateAPIView):
    serializer_class = MappingSerializer

    def get_queryset(self):
        return own_mappings(self.request.user)


class MappingDetailView(GenericAPIView):
    """The spec shares one URL: GET reads <pk> as a patient id, DELETE as a mapping id."""

    serializer_class = MappingSerializer

    def get(self, request, pk):
        patient = get_object_or_404(Patient, pk=pk, created_by=request.user)
        mappings = own_mappings(request.user).filter(patient=patient)
        page = self.paginate_queryset(mappings)
        return self.get_paginated_response(self.get_serializer(page, many=True).data)

    def delete(self, request, pk):
        get_object_or_404(own_mappings(request.user), pk=pk).delete()
        return Response(status=204)
