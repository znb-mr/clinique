from django.contrib import admin
from .models import Service, Assurance, Medecin, Patient, RendezVous, Consultation

admin.site.register(Service)
admin.site.register(Assurance)
admin.site.register(Medecin)
admin.site.register(Patient)
admin.site.register(RendezVous)
admin.site.register(Consultation)