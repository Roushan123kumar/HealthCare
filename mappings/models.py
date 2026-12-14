from django.db import models


class Mapping(models.Model):
    patient = models.ForeignKey("patients.Patient", on_delete=models.CASCADE, related_name="mappings")
    doctor = models.ForeignKey("doctors.Doctor", on_delete=models.CASCADE, related_name="mappings")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
        constraints = [models.UniqueConstraint(fields=["patient", "doctor"], name="unique_patient_doctor")]
