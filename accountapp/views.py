from django.shortcuts import render, get_object_or_404
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Specialty, Doctor, Patient


def home(request, name):
    return render(request, "account/home.html", {"name": name})


class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = "account/liste.html"
    context_object_name = "specialities"


class AddSpecialityView(CreateView):
    model = Specialty
    template_name = "account/form.html"
    fields = '__all__'
    success_url = reverse_lazy('listeSpecialities')


def detailSpeciality(request, id):
    try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc = speciality.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("This speciality doesn't exist")
    return render(request, "account/detail_speciality.html", {
        "spec": speciality,
        "doctors": liste_doc,
    })


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


def ListMedecin(request):
    doctors = Doctor.objects.all().order_by("username")
    return render(request, "account/liste_medecins.html", {"doctors": doctors})


def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    rdvs = doctor.appointments.select_related("patient").all()
    return render(request, "account/detail_medecin.html", {
        "doctor": doctor,
        "rdvs": rdvs,
    })


class ListMedecinView(ListView):
    model = Doctor
    template_name = "account/liste_medecins.html"
    context_object_name = "doctors"
    ordering = ["username"]


class ListPatient(ListView):
    model = Patient
    template_name = "account/liste_patients.html"
    context_object_name = "patients"
    ordering = ["username"]