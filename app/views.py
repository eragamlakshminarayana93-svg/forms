from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.models import *


def formsdata(request):
    if request.method=='POST':
        username=request.POST['un']
        password=request.POST['pw']
        return HttpResponse(username)
        #return HttpResponse('Form Submitted Success fully')
    return render(request,'formsdata.html')