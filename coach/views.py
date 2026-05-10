from django.shortcuts import render,redirect
from django.db.models import Q

from .models import Coach
from .models import GestionCoach

def listcoach(request):
    query = request.GET.get('search')
    coaches = Coach.objects.all()

    if query:
        coaches = coaches.filter(
            Q(nom__icontains=query) | Q(specialite__icontains=query)
        )
        
    return render(request, 'listecoach.html', {'coaches': coaches})

def ajoutcoach(request):
    if request.method == 'POST':
        nom=request.POST.get('nom')
        prenom=request.POST.get('prenom')
        specialite=request.POST.get('specialite')
        nouvel_coach=Coach(nom=nom, prenom=prenom, specialite=specialite)
        nouvel_coach.save()
        return redirect('listcoach')
    # print(request.POST)
    context={"form":GestionCoach()}
    return render(request,'ajoutcoach.html',context) 

def editcoach(request,coach_id):
    coach=Coach.objects.get(id=coach_id)
    form=GestionCoach(request.POST or None, instance=coach)
    if form.is_valid():
        coach.nom=form.cleaned_data['nom']
        coach.prenom=form.cleaned_data['prenom']
        coach.specialite=form.cleaned_data['specialite']
        coach.save()
        return redirect('listcoach')
    context={"form":form}
    return render(request,'editcoach.html',context) 

def deletecoach(request, coach_id):

    if request.method == "POST":
        coach = Coach.objects.get(id=coach_id)
        coach.delete()
    return redirect('listcoach')

def searchcoach(request):
    mot=request.GET.get('mot')
    coaches=Coach.objects.filter(
        Q(nom__icontains=mot) | Q(specialite__icontains=mot)
    )
    return render(request,'listecoach.html',{'coaches':coaches})