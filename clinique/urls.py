from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('inscription/', views.inscription, name='inscription'),
    path('login/', auth_views.LoginView.as_view(template_name='clinique/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='accueil'), name='logout'),
    path('medecins/', views.liste_medecins, name='liste_medecins'),
    path('medecins/<int:pk>/', views.detail_medecin, name='detail_medecin'),
    path('medecins/ajouter/', views.ajouter_medecin, name='ajouter_medecin'),
    path('medecins/<int:pk>/modifier/', views.modifier_medecin, name='modifier_medecin'),
    path('medecins/<int:pk>/supprimer/', views.supprimer_medecin, name='supprimer_medecin'),
    path('patients/', views.liste_patients, name='liste_patients'),
    path('patients/ajouter/', views.ajouter_patient, name='ajouter_patient'),
    path('patients/<int:pk>/modifier/', views.modifier_patient, name='modifier_patient'),
    path('patients/<int:pk>/supprimer/', views.supprimer_patient, name='supprimer_patient'),
    path('rendezvous/', views.liste_rdv, name='liste_rdv'),
    path('rendezvous/ajouter/', views.ajouter_rdv, name='ajouter_rdv'),
    path('consultations/', views.liste_consultations, name='liste_consultations'),
    path('consultations/ajouter/', views.ajouter_consultation, name='ajouter_consultation'),
    path('planning/', views.planning, name='planning'),
    path('tableau-bord/', views.tableau_bord, name='tableau_bord'),
    path('dossier-patient/', views.dossier_patient, name='dossier_patient'),
    path('references/', views.gestion_references, name='references'),
]