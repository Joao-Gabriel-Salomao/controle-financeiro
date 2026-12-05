from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from django.contrib.auth import login
from .forms import CadastroUsuarioForm

@login_required #impede usuários não autenticados de acessar a página
def home(request):
    return render(request, 'usuarios/home.html')

def cadastro(request):
    if request.method == 'POST': #verificar método http selecionado
        form = CadastroUsuarioForm(request.POST) #construção de formulário

        if form.is_valid(): #validação de dados
            usuario = form.save() #salvo no banco SQLite.
            login(request, usuario) #realiza login automático

            return redirect('home') #manda para home
    else:
        form = CadastroUsuarioForm()

    return render(request, 'usuarios/cadastro.html',{
        'form':form
    })