from django.shortcuts import render
from app.models import card
def carddetails(request):
    data=card.objects.all()
    return render(request,"card.html",{'data':data})



