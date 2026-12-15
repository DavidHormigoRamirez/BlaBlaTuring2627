from django import forms

class UserRequestForm(forms.Form):
    email = forms.EmailField()
    first_name = forms.CharField()
    last_name = forms.CharField()
    user_type = forms.CharField()
    course = forms.CharField()