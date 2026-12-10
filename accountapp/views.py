
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView
from .models import Doctor, Patient


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")



class ListMedecin(ListView):
    model = Doctor
    template_name = 'AccountApp/liste_medecins.html'
    context_object_name = 'medecins'
    queryset = Doctor.objects.prefetch_related('specialties').order_by('username')


def DetailMedecin(request, doctor_id):
    medecin = get_object_or_404(
        Doctor.objects.prefetch_related('specialties', 'appointments__patient'),
        pk=doctor_id
    )
    rendez_vous = medecin.appointments.select_related('patient').all()
    patients = Patient.objects.filter(appointments__doctor=medecin).distinct()
    return render(request, 'AccountApp/detail_medecin.html', {
        'medecin': medecin,
        'rendez_vous': rendez_vous,
        'patients': patients,
    })


class ListPatient(ListView):
    model = Patient
    template_name = 'AccountApp/liste_patients.html'
    context_object_name = 'patients'