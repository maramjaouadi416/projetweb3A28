from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>', home, name="homePage"),
    path('specialities/', ListSpecialitiesView.as_view(), name="listeSpecialities"),
    path('specialities/<int:id>', detailSpeciality, name="detailSpeciality"),
    path('specialities/create', AddSpecialityView.as_view(), name="addSpeciality"),
]