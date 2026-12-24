from django import forms

class TeachersForm(forms.Form):
    name = forms.CharField(min_length=5,label="Your Name")
    email = forms.EmailField(label="Your Email")
    phone_number = forms.IntegerField(label="Contact Number")