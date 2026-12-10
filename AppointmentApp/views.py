from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from accountapp.models import Patient
from .forms import AppointmentForm, PrendreRdvForm
from .models import Appointment, Status

STATUS_MAP = {
    'en-attente': Status.PENDING,
    'confirme': Status.CONFIRMED,
    'annule': Status.CANCELLED,
}


def rdv_par_statut(request, status):
    db_status = STATUS_MAP.get(status)
    if not db_status:
        raise Http404("Statut introuvable")
    rdvs = Appointment.objects.select_related('doctor', 'patient').filter(status=db_status)
    return render(request, 'AppointmentApp/rdv_par_statut.html', {
        'rdvs': rdvs,
        'status_slug': status,
    })


def DetailRdv(request, patient_id, rdv_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdv = get_object_or_404(
        Appointment.objects.select_related('doctor', 'patient'),
        pk=rdv_id,
        patient=patient
    )
    return render(request, 'AppointmentApp/detail_rdv.html', {
        'patient': patient,
        'rdv': rdv,
    })


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdvs = Appointment.objects.select_related('doctor').filter(patient=patient).order_by('appointment_date')
    return render(request, 'AppointmentApp/mes_rdv.html', {
        'patient': patient,
        'rdvs': rdvs,
    })


class UpdateRdv(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'AppointmentApp/update_rdv.html'

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id'],
            status=Status.PENDING
        )

    def get_success_url(self):
        return reverse('mes_rdv', kwargs={'patient_id': self.kwargs['patient_id']})


@require_POST
def annuler_rdv(request, patient_id, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient_id=patient_id)
    if rdv.status != Status.CANCELLED:
        rdv.status = Status.CANCELLED
        rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'AppointmentApp/delete_rdv.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('liste_patients')

    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.kwargs['patient_id'])


class AppointmentListView(ListView):
    model = Appointment
    template_name = 'AppointmentApp/appointment_list.html'
    context_object_name = 'appointments'


class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'AppointmentApp/appointment_detail.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = PrendreRdvForm
    template_name = 'AppointmentApp/prendre_rdv.html'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

    def form_valid(self, form):
        form.instance.patient = self.patient
        form.instance.status = Status.PENDING
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('mes_rdv', kwargs={'patient_id': self.patient.pk})