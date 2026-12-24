from django.shortcuts import render
from .forms import TeachersForm
from django.http import HttpResponseRedirect, HttpResponse
# Create your views here.
def home(request):
    if request.method == "POST":
        print(request.POST)
        form = TeachersForm(request.POST)
        print(form.is_valid())
        if form.is_valid():
            print(form.cleaned_data) 
            print(form.cleaned_data['name'])
            return HttpResponseRedirect('/teacher/thank-you') 
    else :
        form = TeachersForm()
    
    return render(request,'teachers/home.html',{'form':form})

def thank(request):
    return HttpResponse("FORM SUBMITTED !!!")