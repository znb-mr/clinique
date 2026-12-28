from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = '__all__'

class AssuranceForm(forms.ModelForm):
    class Meta:
        model = Assurance
        fields = '__all__'

class MedecinForm(forms.ModelForm):
    class Meta:
        model = Medecin
        fields = '__all__'

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'
    widgets = {'date_naissance': forms.DateInput(attrs={'type': 'date'})}

class RendezVousForm(forms.ModelForm):
    class Meta:
        model = RendezVous
        fields = ['date', 'heure', 'motif', 'medecin', 'patient']
    widgets = {'date': forms.DateInput(attrs={'type': 'date'}), 'heure': forms.TimeInput(attrs={'type': 'time'})}

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['rendezvous', 'diagnostic', 'prix']

class InscriptionForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']