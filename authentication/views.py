from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate

def home(request):
    return render(request, 'authentication/home.html')


def register(request):
    form = UserCreationForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('login')
    else: 
        form = UserCreationForm()
    return render(request, 'authentication/registration.html', {'form':form})


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else: 
            error = "Invalid username or password"

    return render(request, 'authentication/login.html', {'error': error})