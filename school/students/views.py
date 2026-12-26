from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def set(request):
    response = render(request,"students/home.html")
    print("Set view is called")
    # response = HttpResponse("Set")
    response.set_cookie("theme","dark",max_age=20)
    response.set_cookie("name","vicky")
    return response

def get(request):
    theme = request.COOKIES['theme']
    return HttpResponse(f"<h1>GET</h1>{theme}")

def delete(request):
    response = HttpResponse("Deleted")
    response.delete_cookie("name")
    return response

def update(request):
    response = HttpResponse('<h1>Updated</h1>')
    response.set_cookie('name','simar')
    return response     