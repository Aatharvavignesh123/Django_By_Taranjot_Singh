from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
# Create your views here.
def home(request):
    return HttpResponse("Hello World")

class HomeView(View):
    def get(self,request):
        return render(request,"todo/index.html") 
        # return HttpResponse("Hello World From Class Based Views")

class AddView(View):
    def get(self,request):
        return render(request,"todo/add.html")
    
    