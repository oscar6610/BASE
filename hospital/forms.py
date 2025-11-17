# hospital/forms.py
from django import forms
from .models import Doctor, Madre, Parto, RecienNacido

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ["nombre", "especialidad", "telefono", "email"]

class MadreForm(forms.ModelForm):
    class Meta:
        model = Madre
        fields = ["rut", "nombre", "fecha_nacimiento", "direccion", "telefono", "email"]

class PartoForm(forms.ModelForm):
    class Meta:
        model = Parto
        fields = ["madre", "doctor", "fecha_parto", "tipo_parto", "observaciones"]
        widgets = {
            "fecha_parto": forms.DateTimeInput(attrs={"type": "datetime-local"})
        }

class RecienNacidoForm(forms.ModelForm):
    class Meta:
        model = RecienNacido
        fields = ["parto", "nombre", "peso_kg", "talla_cm", "apgar_1", "apgar_5"]
