from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from accountapp.models import Patient
from .forms import RdvForm, RdvUpdateForm
from .models import Appointment

STATUS_MAP = {
    "en-attente": Appointment.Status.PENDING,
    "confirme": Appointment.Status.CONFIRMED,
    "annule": Appointment.Status.CANCELLED,
}


def rdv_par_statut(request, status):
    rdvs = Appointment.objects.filter(status=STATUS_MAP[status])
    return render(request, "appointment/rdv_par_statut.html", {
        "rdvs": rdvs,
        "status": status,
    })


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    return render(request, "appointment/detail_rdv.html", {"rdv": rdv})


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdvs = Appointment.objects.filter(patient=patient).order_by("appointment_date")
    return render(request, "appointment/mes_rdv.html", {
        "patient": patient,
        "rdvs": rdvs,
    })


class UpdateRdv(UpdateView):
    model = Appointment
    form_class = RdvUpdateForm
    template_name = "appointment/form_rdv.html"
    queryset = Appointment.objects.filter(status=Appointment.Status.PENDING)

    def get_success_url(self):
        return reverse("mes_rdv", args=[self.object.patient_id])


@require_POST
def annuler_rdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    Appointment.objects.filter(pk=pk).update(status=Appointment.Status.CANCELLED)
    return redirect("mes_rdv", patient_id=rdv.patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = "appointment/rdv_confirm_delete.html"
    context_object_name = "rdv"
    success_url = reverse_lazy("liste_patients")


class ListRdv(ListView):
    model = Appointment
    template_name = "appointment/liste_rdv.html"
    context_object_name = "rdvs"


class DetailRdvView(DetailView):
    model = Appointment
    template_name = "appointment/detail_rdv.html"
    context_object_name = "rdv"


class PrendreRdv(CreateView):
    model = Appointment
    form_class = RdvForm
    template_name = "appointment/form_rdv.html"

    def form_valid(self, form):
        form.instance.patient = get_object_or_404(Patient, pk=self.kwargs["patient_id"])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("mes_rdv", args=[self.kwargs["patient_id"]])