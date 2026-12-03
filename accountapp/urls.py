from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>', home, name="homePage"),
    path('specialities/', ListSpecialitiesView.as_view(), name="listeSpecialities"),
    path('specialities/<int:id>', detailSpeciality, name="detailSpeciality"),
    path('specialities/create', AddSpecialityView.as_view(), name="addSpeciality"),
    path('bonjour/<str:classe>', bonjour, name="bonjour"),
    path('medecins/', ListMedecin, name="liste_medecins"),
    path('medecins/v2/', ListMedecinView.as_view(), name="liste_medecins_v2"),
    path('medecins/<int:doctor_id>/', DetailMedecin, name="detail_medecin"),
    path('patients/', ListPatient.as_view(), name="liste_patients"),
]