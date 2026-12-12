from django.contrib import admin
from .models import Conta #importa nosso model

admin.site.register(Conta) #registra o model no painel administrativo