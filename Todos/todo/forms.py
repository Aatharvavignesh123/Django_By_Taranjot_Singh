from django import forms 
from .models import Todos

class TodoForm(forms.ModelForm):
    class Meta:
        models = Todos
        fields ='__all__'
         