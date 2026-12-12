from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Conta
from .forms import ContaForm

@login_required
def listar_contas(request):
    contas = Conta.objects.filter(usuario=request.user)
    return render(request, 'contas/listar.html', { #aqui o render prepara uma página inteira para visualização
        'contas':contas
    })


@login_required
def cadastrar_contas(request):
    if request.method == 'POST':
        form = ContaForm(request.POST)

        if form.is_valid():
            conta = form.save(commit=False) #cria o objeto Conta com os dados enviados, mas ainda não grava no banco.
            conta.usuario = request.user #esta conta pertence ao usuário que está autenticado.
            conta.save()

            return redirect('listar_contas')

    else:
        form = ContaForm()

    return render(request, 'contas/cadastrar.html', {
        'form': form
    })
