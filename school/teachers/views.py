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
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone_number = form.cleaned_data['phone_number']
            bio = form.cleaned_data['Bio']
            teacher = Teacher.objects.create(name=name,email=email,phone_number=phone_number,bio=bio) 
            return HttpResponseRedirect('/teacher/thank-you') 
    else :
        form = TeachersForm()
    
    return render(request,'teachers/home.html',{'form':form})

def thank(request):
    return HttpResponse("FORM SUBMITTED !!!")