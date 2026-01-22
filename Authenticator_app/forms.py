from django import forms
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):

    first_name = forms.CharField(label = "", widget= forms.TextInput 
                                 (attrs= {'placeholder' : 'First Name' , 'class' : 'f_name'}))
    last_name  = forms.CharField(label = "",widget= forms.TextInput 
                                 (attrs= {'placeholder' : 'Last Name' , 'class' : 'l_name'}))
    username   = forms.CharField(label = "" , widget= forms.TextInput 
                                 (attrs= {'placeholder' : 'Username' , 'class' : 'username'}))
    email      = forms.EmailField(label = "" , widget= forms.EmailInput
                                 (attrs= {'placeholder' : 'Email' , 'class' : 'email'}))
    password1  = forms.CharField(label = "" , widget= forms.PasswordInput 
                                 (attrs= {'placeholder' : 'Password' , 'class' : 'password1'}))
    password2  = forms.CharField(label = "" , widget= forms.PasswordInput 
                                 (attrs= {'placeholder' : 'Confirm Password' , 'class' : 'password2'}))


    class Meta:
        model  = CustomUser
        fields = ['first_name' , 'last_name' , 'username' ,  'email' , 'password1' , 'password2']

class CustomAuthenticationForm(AuthenticationForm):

    username   = forms.EmailField(widget= forms.EmailInput 
                                 (attrs= {'placeholder' : 'Email Address' , 'class' : 'c_name'}))
    password   = forms.CharField(widget= forms.PasswordInput 
                                 (attrs= {'placeholder' : 'Password' , 'class' : 'c_name'}))

    
