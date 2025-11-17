# hospital/admin.py
from django.contrib import admin
from .models import Doctor, Madre, Parto, RecienNacido

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "especialidad", "email", "telefono")
    search_fields = ("nombre", "especialidad", "email")

@admin.register(Madre)
class MadreAdmin(admin.ModelAdmin):
    list_display = ("rut", "nombre", "telefono", "email", "created_at")
    search_fields = ("rut", "nombre")
    list_filter = ("created_at",)

@admin.register(Parto)
class PartoAdmin(admin.ModelAdmin):
    list_display = ("id", "madre", "fecha_parto", "tipo_parto", "doctor")
    list_filter = ("tipo_parto", "fecha_parto")
    search_fields = ("madre__nombre", "doctor__nombre")

@admin.register(RecienNacido)
class RecienNacidoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "peso_kg", "talla_cm", "parto")
    search_fields = ("nombre",)
