from rest_framework import serializers

from doctors.serializers import DoctorSerializer
from patients.models import Patient

from .models import Mapping


class OwnPatientField(serializers.PrimaryKeyRelatedField):
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.context["request"].user)


class MappingSerializer(serializers.ModelSerializer):
    patient = OwnPatientField()
    doctor_details = DoctorSerializer(source="doctor", read_only=True)

    class Meta:
        model = Mapping
        fields = ["id", "patient", "doctor", "doctor_details", "created_at"]
