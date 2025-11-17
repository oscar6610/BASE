# hospital/models.py
from django.db import models

class Doctor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctores"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"


class Madre(models.Model):
    nombre = models.CharField(max_length=150)
    rut = models.CharField(max_length=15, unique=True)
    direccion = models.CharField(max_length=255, blank=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    email = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Madre"
        verbose_name_plural = "Madres"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.nombre} - {self.rut}"


class Parto(models.Model):
    TIPO_CHOICES = [
        ("V", "Vaginal"),
        ("C", "Cesárea"),
    ]
    madre = models.ForeignKey(Madre, on_delete=models.CASCADE, related_name="partos")
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True, related_name="partos")
    fecha_parto = models.DateTimeField()
    tipo_parto = models.CharField(max_length=1, choices=TIPO_CHOICES)
    observaciones = models.TextField(blank=True)

    class Meta:
        verbose_name = "Parto"
        verbose_name_plural = "Partos"
        ordering = ["-fecha_parto"]

    def __str__(self):
        return f"Parto {self.id} - {self.madre}"


class RecienNacido(models.Model):
    parto = models.ForeignKey(Parto, on_delete=models.CASCADE, related_name="reci_nacidos")
    nombre = models.CharField(max_length=150, blank=True)
    peso_kg = models.DecimalField(max_digits=4, decimal_places=2)
    talla_cm = models.DecimalField(max_digits=4, decimal_places=1)
    apgar_1 = models.PositiveSmallIntegerField(null=True, blank=True)
    apgar_5 = models.PositiveSmallIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Recién Nacido"
        verbose_name_plural = "Recién Nacidos"
        ordering = ["-created_at"]

    def __str__(self):
        return f"RN {self.id} - {self.nombre or 'Sin nombre'}"
