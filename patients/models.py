from django.conf import settings
from django.core.validators import MaxValueValidator, RegexValidator
from django.db import models

phone_validator = RegexValidator(r"^\+?\d{7,15}$", "Enter 7 to 15 digits, optionally starting with +.")


class Patient(models.Model):
    class Gender(models.TextChoices):
        MALE = "male"
        FEMALE = "female"
        OTHER = "other"

    name = models.CharField(max_length=150)
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(130)])
    gender = models.CharField(max_length=10, choices=Gender.choices)
    phone = models.CharField(max_length=16, blank=True, validators=[phone_validator])
    address = models.TextField(blank=True)
    medical_history = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="patients")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id"]
