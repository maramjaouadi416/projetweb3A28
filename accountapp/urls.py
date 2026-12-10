from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/', views.ListMedecin.as_view(), name='liste_medecins'),
    path('medecins/<int:doctor_id>/', views.DetailMedecin, name='detail_medecin'),
    path('patients/', views.ListPatient.as_view(), name='liste_patients'),
    path(
        'login/',
        LoginView.as_view(template_name='appointment/login_form.html'),
        name='login',
    ),
    path(
        'logout/',
        LogoutView.as_view(next_page='login'),
        name='logout',
    ),
]