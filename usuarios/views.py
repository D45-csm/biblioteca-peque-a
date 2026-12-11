from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm
from .models import Usuario

# Create your views here.
def login_view(request): 
    if request.method == 'POST':
        form= LoginForm(request, data=request.POST)
        if form.is_valid():
            usuario= form.get_user()
            login(request, usuario)
        return redirect('inicio')
    else:
        form= LoginForm()
        
    context= {
        'form': form
    }
    return render(request, 'login.html',context )

def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('inicio')

@login_required
def ver_perfil(request, pk):
    usuario= get_object_or_404(Usuario, pk=pk)
    context= { 'usuario': usuario }
    return render(request, 'perfil_usuario.html', context)
