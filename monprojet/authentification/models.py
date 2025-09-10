from django.db import models
from django.contrib.auth.models import User

# 🔐 Profil utilisateur avec rôle
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(
        max_length=10,
        choices=[('formateur', 'Formateur'), ('apprenant', 'Apprenant')]
    )

    def __str__(self):
        return f"{self.user.username} ({self.role})"


# 🎓 Formation
class Formation(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


# Module
class Module(models.Model):
    titre = models.CharField(max_length=200)
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE, related_name="modules")

    def __str__(self):
        return self.titre


# Cours
class Cours(models.Model):
    TYPE_FORMATION_CHOICES = [
        ('perlerie', 'Perlerie'), ('tricotage', 'Tricotage'),
        ('patisserie', 'Patisserie'), ('savonnerie', 'Savonnerie'),
        ('photographie', 'Photographie'), ('couture', 'Couture'),
        ('mack-up', 'Mack-up'),
    ]

    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, null=True)
    description = models.TextField()
    type_formation = models.CharField(max_length=50, choices=TYPE_FORMATION_CHOICES, null=True)
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='cours', blank=True, null=True)
    est_publie = models.BooleanField(default=False)
    disponible = models.BooleanField(default=False)
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    document = models.FileField(upload_to='documents/', blank=True, null=True)
    sequence = models.IntegerField(default=1)

    def save(self, *args, **kwargs):
        if self.est_publie:
            self.disponible = True
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre


# Leçon
class Lecon(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lecons")
    titre = models.CharField(max_length=200)
    contenu = models.TextField(blank=True)

    def __str__(self):
        return self.titre


# Progression
class Progression(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE, blank=True, null=True)
    lecon_actuelle = models.IntegerField(default=1)
    pourcentage = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.cours.titre}"


# Travaux pratiques
class TP(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date_limite = models.DateField()

    def __str__(self):
        return self.titre


class TPSoumis(models.Model):
    tp = models.ForeignKey(TP, on_delete=models.CASCADE)
    apprenant = models.ForeignKey(User, on_delete=models.CASCADE)
    fichier = models.FileField(upload_to='tp_soumis/')
    date_soumission = models.DateTimeField(auto_now_add=True)
    corrige = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.apprenant.username} - {self.tp.titre}"


# Séquence
class Sequence(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE, related_name="sequences")
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    video = models.FileField(upload_to="videos/", blank=True, null=True)

    def __str__(self):
        return self.titre
