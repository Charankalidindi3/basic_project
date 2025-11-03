from django.http import HttpResponse
from django.shortcuts import render
from family.models import Family

def Home(request):
    allData = Family.objects.all()
    # print(allData)
    context={
        'fam':allData,
    }

    return render(request,'Home.html',context)

