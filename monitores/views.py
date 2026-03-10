from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def monitorlist(request):
   #return HttpResponse('<h1>Bienvenido a la página de inicio</h1>')
     return render(request,'monitores/monitorlist.html')
     
