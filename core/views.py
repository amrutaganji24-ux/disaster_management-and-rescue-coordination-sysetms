from django.shortcuts import render
from django.http import JsonResponse
from .models import Victim
import json

def home(request):
    return render(request, 'index.html')


# CREATE

from .models import Victim, VictimReport

from .models import VictimReport

def add_victim_report(request):
    print("API HIT")
    if request.method == "POST":
       
        VictimReport.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            location=request.POST.get("location"),
            gps=request.POST.get("gps"),
            injury=request.POST.get("injury"),
            description=request.POST.get("description"),
            reporter=request.POST.get("reporter"),
            phone=request.POST.get("phone"),
            image=request.FILES.get("image")
        )
        return JsonResponse({"status": "saved"})
    return JsonResponse({"status":"Invalid"})
def get_victims(request):
    victims = list(Victim.objects.values())
    return JsonResponse(victims, safe=False)


def rescue_victim(request, id):
    v = Victim.objects.get(id=id)
    v.status = "rescued"
    v.save()
    return JsonResponse({"status": "rescued"})


# UPDATE
def update_victim(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)
        victim = Victim.objects.get(id=id)
        victim.status = data['status']
        victim.save()
        return JsonResponse({"message": "Updated"})


# DELETE
def delete_victim(request, id):
    victim = Victim.objects.get(id=id)
    victim.delete()
    return JsonResponse({"message": "Deleted"})
from django.shortcuts import render, redirect
from .models import Victim

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        location = request.POST.get('location')
        condition = request.POST.get('condition')
        description = request.POST.get('description')

        # ✅ FILE COMES HERE
        image = request.FILES.get('image')

        Victim.objects.create(
            name=name,
            location=location,
            condition=condition,
            description=description,
            image=image
        )

        return redirect('index')

    victims = Victim.objects.all()
    return render(request, 'index.html', {'victims': victims})

