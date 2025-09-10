from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='connexion'),
    path('apprenant/', views.espace_apprenant, name='espace_apprenant'),
    path('s_inscrire_cours/', views.s_inscrire_cours, name='s_inscrire_cours'),
    path('creer_cours_ajax/', views.creer_cours_ajax, name='creer_cours_ajax'),
    path('soumettre-tp/<int:tp_id>/', views.soumettre_tp, name='soumettre_tp'),
    path('formateur/', views.espace_formateur, name='espace_formateur'),
    path('ajouter_cours/', views.ajouter_cours, name='ajouter_cours'),
    path('mes_cours/', views.mes_cours, name='mes_cours'),
    path('evaluations/', views.evaluations, name='evaluations'),
    path('tp/', views.tp, name='tp'),
    path('formateur/tp/', views.tp_formateur, name='tp_formateur'),
    path('certificates/', views.certificates, name='certificates'),
    path('settings/', views.settings, name='settings'),
    # Supprimer un cours
    path('cours/supprimer/', views.supprimer_cours_form, name='supprimer_cours_form'),
    path('cours/supprimer/<int:id>/', views.supprimer_cours, name='supprimer_cours'),

    # Détail d’un cours via slug
    path('cours/<slug:slug>/', views.cours_detail_slug, name='cours_detail'),

    # Modules
    path('modules/<str:type_formation>/', views.modules_par_type, name='modules_par_type'),
    path('module/<int:id>/', views.module_detail, name='module_detail'),

    # Messagerie
    path('messagerie/', views.chat_page, name='chat'),

    # Réinitialisation mot de passe
   


    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
]

