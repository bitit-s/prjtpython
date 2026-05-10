from django import forms
from django.db import models

from coach.models import Coach

# Create your models here.
class Niveau(models.Model):
    nom = models.CharField(max_length=100)
    def __str__(self):
        return self.nom

class Sport(models.Model):
    nom = models.CharField(max_length=100)
    coach = models.ForeignKey('coach.Coach', on_delete=models.CASCADE)
    horaires = models.CharField(max_length=100)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE)
    def __str__(self):
        return self.nom
    

class GestionSport(forms.Form):
    nom=forms.CharField(max_length=100)
    coach=forms.ModelChoiceField(queryset=Coach.objects.all())  
    horaires=forms.CharField(max_length=100)
    niveau=forms.ChoiceField(
        choices=(
            ("debutant", "Debutant"),
            ("expert", "Expert"),
        )
    )    
  
    def clean(self):
        cleaned_data = super().clean()
        nom = cleaned_data.get('nom')
        coach = cleaned_data.get('coach')
        horaires = cleaned_data.get('horaires')
        niveau = cleaned_data.get('niveau')

        if not nom or not coach or not horaires or not niveau:
            raise forms.ValidationError("Tous les champs sont obligatoires.")  
    
    