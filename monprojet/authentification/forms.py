from django import forms
from .models import Cours

class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'description', 'video', 'image', 'document']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Rendre les fichiers optionnels
        self.fields['video'].required = False
        self.fields['image'].required = False
        self.fields['document'].required = False
