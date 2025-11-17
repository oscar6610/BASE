# hospital/urls.py
from django.urls import path
from . import views

app_name = "hospital"

urlpatterns = [
    # Doctor
    path("doctores/", views.DoctorListView.as_view(), name="doctor-list"),
    path("doctores/nuevo/", views.DoctorCreateView.as_view(), name="doctor-create"),

    # Madre
    path("madres/", views.MadreListView.as_view(), name="madre-list"),
    path("madres/nuevo/", views.MadreCreateView.as_view(), name="madre-create"),
    path("madres/<int:pk>/editar/", views.MadreUpdateView.as_view(), name="madre-update"),
    path("madres/<int:pk>/", views.MadreDetailView.as_view(), name="madre-detail"),

    # Parto
    path("partos/", views.PartoListView.as_view(), name="parto-list"),
    path("partos/nuevo/", views.PartoCreateView.as_view(), name="parto-create"),

    # Recién Nacidos
    path("reci_nacidos/", views.RecienNacidoListView.as_view(), name="reciennacido-list"),
    path("reci_nacidos/nuevo/", views.RecienNacidoCreateView.as_view(), name="reciennacido-create"),
]
