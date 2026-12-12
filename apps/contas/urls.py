from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.listar_contas,
        name = 'listar_contas'
    ),
    path (
        'cadastrar/',
        views.cadastrar_contas,
        name = 'cadastrar_contas'
    )
]