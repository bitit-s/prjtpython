from django.shortcuts import redirect
from django.shortcuts import render
from django.db.models import Q

from .models import GestionSport, Niveau, Sport

def listsport(request):
    query = request.GET.get('search')
    sports = Sport.objects.all()
    if query:
        sports = sports.filter(
            Q(nom__icontains=query) | Q(niveau__nom__icontains=query)
        )
    contexte = {'sports': sports}
    return render(request, 'listesport.html', {'sports': sports})

# Create your views here.
def ajoutsport(request):
    if request.method == 'POST':
        nom=request.POST.get('nom')
        coach=request.POST.get('coach')
        horaires=request.POST.get('horaires')
        niveau=request.POST.get('niveau')
        niveau_obj, _ = Niveau.objects.get_or_create(nom=niveau)
        nouvel_sport=Sport(nom=nom, coach_id=coach, horaires=horaires, niveau=niveau_obj)
        nouvel_sport.save()
        return redirect('listesport')
    # print(request.POST)
    context={"form":GestionSport()}
    return render(request,'ajoutsport.html',context) 

def editsport(request,sport_id):
    sport=Sport.objects.get(id=sport_id)
    form=GestionSport(request.POST or None, initial={'nom':sport.nom,'coach':sport.coach,'horaires':sport.horaires,'niveau':sport.niveau.nom})
    if form.is_valid():
        sport.nom=form.cleaned_data['nom']
        sport.coach=form.cleaned_data['coach']
        sport.horaires=form.cleaned_data['horaires']
        niveau_obj, _ = Niveau.objects.get_or_create(nom=form.cleaned_data['niveau'])
        sport.niveau=niveau_obj
        sport.save()
        return redirect('listesport')
    context={"form":form}
    return render(request,'editsport.html',context) 

def deletesport(request, sport_id):
    if request.method == "POST":
        acteur = Sport.objects.get(id=sport_id)
        acteur.delete()
    return redirect('listesport')

def searchsport(request):  
    mot=request.GET.get('mot')
    sports=Sport.objects.filter(
        Q(nom__icontains=mot) | Q(niveau__nom__icontains=mot)
    )
    return render(request,'listesport.html',{'sports':sports})