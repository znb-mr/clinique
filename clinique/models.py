from django.db import models
from django.contrib.auth.models import User

class Service(models.Model):
    nom = models.CharField(max_length=100)
    etage = models.IntegerField()
    def __str__(self): return self.nom

class Assurance(models.Model):
    nom = models.CharField(max_length=100)
    taux = models.DecimalField(max_digits=5, decimal_places=2)
    def __str__(self): return f"{self.nom} ({self.taux}%)"

class Medecin(models.Model):
    nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    specialite = models.CharField(max_length=100)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='medecins')
    def __str__(self): return self.nom

class Patient(models.Model):
    nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    numero_carte = models.CharField(max_length=20, unique=True)
    date_naissance = models.DateField()
    assurance = models.ForeignKey(Assurance, on_delete=models.SET_NULL, null=True, related_name='patients')
    def __str__(self): return f"{self.nom} - {self.numero_carte}"

class RendezVous(models.Model):
    date = models.DateField()
    heure = models.TimeField()
    motif = models.TextField()
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE, related_name='rendezvous')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='rendezvous')
    secretaire = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='rendezvous')
    def __str__(self): return f"{self.patient} - {self.medecin} le {self.date}"

class Consultation(models.Model):
    diagnostic = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    rendezvous = models.ForeignKey(RendezVous, on_delete=models.CASCADE, related_name='consultations')
    date_creation = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Consultation {self.rendezvous.patient} - {self.prix} MRU"