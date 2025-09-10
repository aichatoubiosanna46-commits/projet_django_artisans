import django
import os

# Configurer Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monprojet.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

# Tester l'envoi
try:
    send_mail(
        subject='Test email Django',
        message='Ceci est un test d’envoi depuis Django avec Gmail.',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=['ton_email@gmail.com'],  # Mets ton email réel ici
        fail_silently=False,
    )
    print("Email envoyé avec succès !")
except Exception as e:
    print("Erreur lors de l'envoi :", e)
