from django.shortcuts import render,get_object_or_404
from family.models import Family
from django.http import Http404,HttpResponse
# Create your views here.
def family_details(request, pk):
    person=get_object_or_404(Family, pk=pk)
    # print(person)
    # return HttpResponse(person)
    context={
        'per_data':person
    }
    return render(request, 'family_details.html',context)
