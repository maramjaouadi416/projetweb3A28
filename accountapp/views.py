from django.shortcuts import render
from django.http import Http404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Specialty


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