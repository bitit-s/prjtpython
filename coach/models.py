from django import forms
from django.db import models

# Create your models here.
class Coach(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nom + ' ' + self.prenom


class GestionCoach(forms.ModelForm):
    class Meta:
        model = Coach
        fields = ['nom', 'prenom', 'specialite']