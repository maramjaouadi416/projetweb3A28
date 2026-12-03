from django.urls import path, re_path
from . import views

urlpatterns = [
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
            views.rdv_par_statut, name="rdv_par_statut"),
    path('', views.ListRdv.as_view(), name="liste_rdv"),
    path('detail/<int:pk>/', views.DetailRdvView.as_view(), name="rdv_detail_generic"),
    path('<int:patient_id>/mes-rdv/', views.MesRdv, name="mes_rdv"),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name="prendre_rdv"),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name="detail_rdv"),
    path('modifier/<int:pk>/', views.UpdateRdv.as_view(), name="update_rdv"),
    path('annuler/<int:pk>/', views.annuler_rdv, name="annuler_rdv"),
    path('supprimer/<int:pk>/', views.DeleteRdv.as_view(), name="delete_rdv"),
]