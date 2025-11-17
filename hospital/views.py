# hospital/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from .models import Doctor, Madre, Parto, RecienNacido
from .forms import DoctorForm, MadreForm, PartoForm, RecienNacidoForm

# Doctores
class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = "hospital/doctor_list.html"
    context_object_name = "doctores"
    paginate_by = 12

class DoctorCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "hospital.add_doctor"
    model = Doctor
    form_class = DoctorForm
    template_name = "hospital/doctor_form.html"
    success_url = reverse_lazy("hospital:doctor-list")

# Madres
class MadreListView(LoginRequiredMixin, ListView):
    model = Madre
    template_name = "hospital/madre_list.html"
    context_object_name = "madres"
    paginate_by = 12

class MadreCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "hospital.add_madre"
    model = Madre
    form_class = MadreForm
    template_name = "hospital/madre_form.html"
    success_url = reverse_lazy("hospital:madre-list")

class MadreUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "hospital.change_madre"
    model = Madre
    form_class = MadreForm
    template_name = "hospital/madre_form.html"
    success_url = reverse_lazy("hospital:madre-list")

class MadreDetailView(LoginRequiredMixin, DetailView):
    model = Madre
    template_name = "hospital/madre_detail.html"
    context_object_name = "madre"

# Partos
class PartoListView(LoginRequiredMixin, ListView):
    model = Parto
    template_name = "hospital/parto_list.html"
    context_object_name = "partos"
    paginate_by = 12

class PartoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "hospital.add_parto"
    model = Parto
    form_class = PartoForm
    template_name = "hospital/parto_form.html"
    success_url = reverse_lazy("hospital:parto-list")

# Recién Nacidos
class RecienNacidoListView(LoginRequiredMixin, ListView):
    model = RecienNacido
    template_name = "hospital/reciennacido_list.html"
    context_object_name = "reciennacidos"
    paginate_by = 12

class RecienNacidoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "hospital.add_reciennacido"
    model = RecienNacido
    form_class = RecienNacidoForm
    template_name = "hospital/reciennacido_form.html"
    success_url = reverse_lazy("hospital:reciennacido-list")
