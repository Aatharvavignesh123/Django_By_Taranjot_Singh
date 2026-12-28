from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from .forms import UserDataForm
# Create your views here.

def home(request):
    # return HttpResponse("Home Page")
    if request.method == "POST":
        print(request.FILES['file'])
        form = UserDataForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/f/home")
    else:
        form = UserDataForm()
        return render(request,'fileuploads/home.html',{'form':form})