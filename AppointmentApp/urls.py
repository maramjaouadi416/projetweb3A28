from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.AppointmentListView.as_view(), name='liste_rdv'),
    path('detail/<int:pk>/', views.AppointmentDetailView.as_view(), name='detail_rdv_global'),
    re_path(r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$', views.rdv_par_statut, name='rdv_par_statut'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
    path('<int:patient_id>/', views.MesRdv, name='mes_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
    path('<int:patient_id>/<int:pk>/update/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('<int:patient_id>/<int:pk>/annuler/', views.annuler_rdv, name='annuler_rdv'),
    path('<int:patient_id>/<int:pk>/delete/', views.DeleteRdv.as_view(), name='delete_rdv'),
]