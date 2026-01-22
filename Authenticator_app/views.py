from django.shortcuts import render,redirect
from django.contrib.auth import login , logout , authenticate
from .forms import CustomUserCreationForm , CustomAuthenticationForm

def home(request):
    return render(request, 'home.html')

def registration(request):
    form = CustomUserCreationForm(request.POST)
    if request.method == 'POST':       
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('login_form')
        else:
            form = CustomUserCreationForm()
    return render(request, 'register.html' , {'form' : form })


def user_login(request):
    form = CustomAuthenticationForm(request , request.POST)
    if request.method == 'POST':
        form = CustomAuthenticationForm(request , request.POST)
        if form.is_valid():
            email = form.cleaned_data['username']
            password = form.cleaned_data['password']
        user = authenticate(request , email = email , password = password )

        if user is not None :
            login(request , user)
            return redirect('home')
        else:
            form = CustomAuthenticationForm()
    return render(request , 'login.html' , {'form':form })


def user_logout(request):
    logout(request)
    return redirect('home')
