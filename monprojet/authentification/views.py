from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from collections import defaultdict
from django.contrib.auth.forms import PasswordResetForm
from django.http import Http404
from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Profile, Cours, Module, Progression, Sequence
from .forms import CoursForm
from .models import Cours, Module, Progression, TP, TPSoumis
# 🧑‍🎓 Espace apprenant
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Cours, TP
from .models import Cours, Module, Lecon




# 📝 Vue d'inscription
def inscription(request):
    if request.method == "POST":
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        password_1 = request.POST.get('password_1')
        password_2 = request.POST.get('password_2')
        role = request.POST.get('role')

        if password_1 != password_2:
            return render(request, 'authentification/inscription.html', {'erreur': 'Les mots de passe ne correspondent pas'})

        if User.objects.filter(username=nom).exists():
            return render(request, 'authentification/inscription.html', {'erreur': 'Ce nom d’utilisateur existe déjà'})

        if User.objects.filter(email=email).exists():
            return render(request, 'authentification/inscription.html', {'erreur': 'Cet email est déjà utilisé'})

        user = User.objects.create_user(username=nom, email=email, password=password_1)
        Profile.objects.get_or_create(user=user, defaults={'role': role})

        if role == 'formateur':
            return redirect('espace_formateur')
        else:
            return redirect('espace_apprenant')

    return render(request, 'authentification/inscription.html')


# 🔐 Vue de connexion
def connexion(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = None
        users = User.objects.filter(email=email)

        if users.exists():
            user_obj = users.first()
            user = authenticate(request, username=user_obj.username, password=password)

        if user is not None:
            login(request, user)
            try:
                role = Profile.objects.get(user=user).role
            except Profile.DoesNotExist:
                role = None

            if role == 'formateur':
                return redirect('espace_formateur')
            elif role == 'apprenant':
                return redirect('espace_apprenant')
            else:
                return redirect('connexion')
        else:
            return render(request, 'authentification/connexion.html', {'erreur': 'Identifiants incorrects'})

    return render(request, 'authentification/connexion.html')







@login_required
def espace_apprenant(request):
    user = request.user

    # 🔹 TEST : afficher tous les cours
    cours_disponibles = Cours.objects.all()

    
    context = {
        'cours_disponibles': cours_disponibles,
        'user': user,
    }

    return render(request, 'authentification/espace_apprenant.html', context)


@login_required
def creer_cours_ajax(request):
    if request.method == "POST":
        try:
            titre = request.POST.get("cours-titre")
            niveau = request.POST.get("cours-niveau")
            categorie = request.POST.get("cours-categorie")
            Cours.objects.create(titre=titre, type_formation=categorie, est_publie=True, disponible=True)
            return JsonResponse({"success": True})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})
    return JsonResponse({"success": False, "error": "Méthode non autorisée"})

     
        

       
@login_required
def soumettre_tp(request, tp_id):
    tp = get_object_or_404(TP, id=tp_id)
    
    if request.method == "POST":
        fichier = request.FILES.get('fichier')
        if fichier:
            TPSoumis.objects.create(tp=tp, apprenant=request.user, fichier=fichier)
            return redirect('espace_apprenant')  # redirige vers la page apprenant
    return redirect('espace_apprenant')


@login_required
def s_inscrire_cours(request):
    if request.method == "POST":
        cours_id = request.POST.get("cours_id")
        cours = get_object_or_404(Cours, id=cours_id)

        progression, created = Progression.objects.get_or_create(
            user=request.user,
            cours=cours,
            defaults={'module': cours.modules.first()}  # On choisit le premier module par défaut
        )

        return redirect('mes_cours')

# 📦 Modules par type de formation
@login_required
def modules_par_type(request, type_formation):
    cours_list = Cours.objects.filter(disponible=True, type_formation=type_formation)
    return render(request, 'authentification/modules.html', {
        'type_formation': type_formation,
        'cours_list': cours_list
    })


# 🧑‍🏫 Espace formateur
@login_required
def espace_formateur(request):
    mes_cours = Cours.objects.all()  # Tu peux filtrer par formateur si besoin
    return render(request, 'authentification/espace_formateur.html', {'mes_cours': mes_cours})


# ➕ Ajouter un cours
@login_required
def ajouter_cours(request):
    modules = Module.objects.all()

    if request.method == 'POST':
        module_id = request.POST.get('module')
        titre = request.POST.get('titre_cours', '').strip()
        description = request.POST.get('description', '').strip()
        type_formation = request.POST.get('type_formation', '').strip()
        video = request.FILES.get('video')
        image = request.FILES.get('image')
        document = request.FILES.get('document')

        if not module_id or not titre or not description or not type_formation:
            messages.error(request, "❌ Veuillez remplir tous les champs obligatoires.")
            return redirect('ajouter_cours')

        module = get_object_or_404(Module, id=module_id)

        cours = Cours.objects.create(
            titre=titre,
            description=description,
            module=module,
            video=video if video else None,
            image=image if image else None,
            document=document if document else None,
            disponible=True,
            type_formation=type_formation
        )
        messages.success(request, "✅ Cours ajouté avec succès.")
        return redirect('espace_formateur')

    return render(request, 'authentification/ajouter_cours.html', {
        'modules': modules,
        'mes_cours': Cours.objects.all()
    })


# 📘 Détail d’un cours par slug
@login_required
def cours_detail_slug(request, slug):
    cours = get_object_or_404(Cours, slug=slug)

    if hasattr(cours, 'disponible') and not cours.disponible:
        raise Http404()

    # Progression fictive (à remplacer par ta logique)
    progression_obj = Progression.objects.filter(user=request.user, module=cours.module).first()
    progression = progression_obj.pourcentage if progression_obj else 0

    return render(request, 'cours_detail.html', {'cours': cours, 'progression': progression})


# 📘 Détail d’un module
@login_required
def module_detail(request, id):
    module = get_object_or_404(Module, id=id)
    
    # Grouper les cours par séquence
    sequences_dict = defaultdict(list)
    for cours in module.cours.all():
        sequences_dict[cours.sequence].append(cours)
    
    sorted_sequences = sorted(sequences_dict.items())  # [(seq1, [cours]), ...]

    progression_obj = Progression.objects.filter(user=request.user, module=module).first()
    progression = progression_obj.pourcentage if progression_obj else 0

    return render(request, 'authentification/module_detail.html', {
        'module': module,
        'progression': progression,
        'sequences_dict': sorted_sequences,
    })


# 💬 Messagerie
@login_required
def chat_page(request):
    return render(request, 'authentification/chat.html')


# ❌ Supprimer un cours via lien direct
@login_required
def supprimer_cours(request, id):
    cours = get_object_or_404(Cours, id=id)
    cours.delete()
    messages.success(request, "✅ Cours supprimé avec succès.")
    return redirect('espace_formateur')

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)



# ❌ Supprimer un cours via formulaire
@login_required
def supprimer_cours_form(request):
    if request.method == "POST":
        cours_id = request.POST.get("cours_id")
        cours = get_object_or_404(Cours, id=cours_id)
        cours.delete()
        messages.success(request, "✅ Cours supprimé avec succès.")
        return redirect('espace_formateur')


# 🔄 Réinitialisation mot de passe
def password_reset_request(request):
    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            form.save(
                request=request,
                use_https=request.is_secure(),
                email_template_name='password_reset_email.html',
                subject_template_name='password_reset_subject.txt',
            )
            return redirect('password_reset_done')
    else:
        form = PasswordResetForm()
    return render(request, 'password_reset_form.html', {'form': form})

@login_required
def evaluations(request):
    # logique pour récupérer les évaluations de l'apprenant
    return render(request, 'authentification/evaluations.html')

@login_required
def tp(request):
    # Récupérer tous les TP disponibles
    tps = TP.objects.all()

    # Gestion de la soumission
    if request.method == "POST":
        tp_id = request.POST.get("tp_id")
        fichier = request.FILES.get("fichier_tp")
        if tp_id and fichier:
            tp = TP.objects.get(id=tp_id)
            TPSoumis.objects.create(tp=tp, apprenant=request.user, fichier=fichier)
            return redirect('tp_apprenant')

    return render(request, 'apprenant/tp.html', {'tps': tps})
@login_required
def certificates(request):
    # logique pour récupérer les évaluations de l'apprenant
    return render(request, 'authentification/certificates.html')


 

@login_required
def mes_cours(request):
    cours_list = Cours.objects.filter(disponible=True)
    
    # Calculer la progression globale
    progressions = Progression.objects.filter(user=request.user)
    if progressions.exists():
        total = sum(p.pourcentage for p in progressions)
        count = progressions.count()
        progress = total // count  # moyenne des pourcentages
    else:
        progress = 0

    return render(request, 'authentification/mes_cours.html', {
        'cours_list': cours_list,
        'progress': progress
    })



    

@login_required
def settings(request):
    # logique pour récupérer les évaluations de l'apprenant
    return render(request, 'authentification/settings.html')

@login_required
def tp_formateur(request):
    # logique pour récupérer les évaluations de l'apprenant
    return render(request, 'authentification/tp_formateur.html')






# 🌐 Page d’accueil
def index(request):
    return render(request, 'authentification/index.html')
