from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.db.models import Count, Sum, Q
from django.db.models.functions import TruncMonth
from .models import *
from .forms import *

def accueil(request):
    return render(request, 'clinique/accueil.html', {
        'medecins': Medecin.objects.all()[:6],
        'services': Service.objects.all(),
        'nb_patients': Patient.objects.count(),
        'nb_rdv': RendezVous.objects.count(),
    })

def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save(); login(request, user); return redirect('accueil')
    else:
        form = InscriptionForm()
    return render(request, 'clinique/inscription.html', {'form': form})

def liste_medecins(request):
    return render(request, 'clinique/liste_medecins.html', {'medecins': Medecin.objects.all()})

def detail_medecin(request, pk):
    return render(request, 'clinique/detail_medecin.html', {'m': get_object_or_404(Medecin, pk=pk)})

@login_required
def ajouter_medecin(request):
    form = MedecinForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect('liste_medecins')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Ajouter Médecin'})

@login_required
def modifier_medecin(request, pk):
    obj = get_object_or_404(Medecin, pk=pk); form = MedecinForm(request.POST or None, instance=obj)
    if form.is_valid(): form.save(); return redirect('liste_medecins')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Modifier Médecin'})

@login_required
def supprimer_medecin(request, pk):
    obj = get_object_or_404(Medecin, pk=pk)
    if request.method == 'POST': obj.delete(); return redirect('liste_medecins')
    return render(request, 'clinique/confirm_supprimer.html', {'obj': obj})

@login_required
def liste_patients(request):
    q = request.GET.get('q','')
    patients = Patient.objects.filter(Q(nom__icontains=q) | Q(numero_carte__icontains=q)) if q else Patient.objects.all()
    return render(request, 'clinique/liste_patients.html', {'patients': patients, 'q': q})

@login_required
def ajouter_patient(request):
    form = PatientForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect('liste_patients')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Ajouter Patient'})

@login_required
def modifier_patient(request, pk):
    obj = get_object_or_404(Patient, pk=pk); form = PatientForm(request.POST or None, instance=obj)
    if form.is_valid(): form.save(); return redirect('liste_patients')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Modifier Patient'})

@login_required
def supprimer_patient(request, pk):
    obj = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST': obj.delete(); return redirect('liste_patients')
    return render(request, 'clinique/confirm_supprimer.html', {'obj': obj})

@login_required
def liste_rdv(request):
    medecin_id = request.GET.get('medecin'); date = request.GET.get('date')
    rdv = RendezVous.objects.all().order_by('date','heure')
    if medecin_id: rdv = rdv.filter(medecin_id=medecin_id)
    if date: rdv = rdv.filter(date=date)
    return render(request, 'clinique/liste_rdv.html', {'rdv': rdv, 'medecins': Medecin.objects.all()})

@login_required
def ajouter_rdv(request):
    form = RendezVousForm(request.POST or None)
    if form.is_valid():
        r = form.save(commit=False); r.secretaire = request.user; r.save()
        return redirect('liste_rdv')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Nouveau Rendez-vous'})

@login_required
def liste_consultations(request):
    return render(request, 'clinique/liste_consultations.html', {'consultations': Consultation.objects.all().order_by('-date_creation')})

@login_required
def ajouter_consultation(request):
    form = ConsultationForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect('liste_consultations')
    return render(request, 'clinique/form.html', {'form': form, 'titre': 'Nouvelle Consultation'})

@login_required
def planning(request):
    medecin_id = request.GET.get('medecin'); date = request.GET.get('date')
    rdv = RendezVous.objects.all().order_by('date','heure')
    if medecin_id: rdv = rdv.filter(medecin_id=medecin_id)
    if date: rdv = rdv.filter(date=date)
    return render(request, 'clinique/planning.html', {'rdv': rdv, 'medecins': Medecin.objects.all()})

@login_required
def tableau_bord(request):
    rdv_par_service = RendezVous.objects.values('medecin__service__nom').annotate(total=Count('id'))
    rdv_par_mois = RendezVous.objects.annotate(mois=TruncMonth('date')).values('mois').annotate(total=Count('id')).order_by('mois')
    total_recettes = Consultation.objects.aggregate(total=Sum('prix'))['total'] or 0
    par_assurance = Consultation.objects.values('rendezvous__patient__assurance__nom', 'rendezvous__patient__assurance__taux').annotate(total=Sum('prix'))
    for a in par_assurance:
        taux = a['rendezvous__patient__assurance__taux'] or 0
        a['part_assurance'] = float(a['total'] or 0) * float(taux) / 100
        a['part_patient'] = float(a['total'] or 0) - a['part_assurance']
    return render(request, 'clinique/tableau_bord.html', {
        'rdv_par_service': rdv_par_service, 'rdv_par_mois': rdv_par_mois,
        'total_recettes': total_recettes, 'par_assurance': par_assurance,
    })

@login_required
def dossier_patient(request):
    patient = None; numero = request.GET.get('numero_carte','')
    if numero:
        patient = Patient.objects.filter(numero_carte=numero).first()
    return render(request, 'clinique/dossier_patient.html', {'patient': patient, 'numero': numero})

@login_required
def gestion_references(request):
    return render(request, 'clinique/references.html', {'services': Service.objects.all(), 'assurances': Assurance.objects.all()})