from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def set(request):
    request.session['name']={'name1':'vignesh','name2':'R'}
    # request.session['name']='vignesh'
    request.session['fatherName'] = 'Rajamoorthy'
    request.session.set_expiry(10)
    return HttpResponse("Hello World")

def get(request):
    name = request.session['name']
    father_name = request.session['fatherName']
    print(name)
    print(father_name)
    return HttpResponse(f'<h1> Get View </h1>{name}') 

def delete(request):
    # del request.session['name']
    # del request.session['fatherName']
    request.session.flush()
    request.session.clear_expired()
    return HttpResponse("<h1> Delete View </h1>")

def update(request):
    request.session['name']['name1'] = 'John'
    request.session.modified= True
    return HttpResponse("Update Page")