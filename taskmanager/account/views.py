from django.shortcuts import render, redirect
from .forms import RegisterForm

def home(request):
    return redirect('tasks')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})