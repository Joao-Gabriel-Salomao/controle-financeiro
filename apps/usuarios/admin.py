from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario) #registra modelo de usuario no painel
class UsuarioAdmin(UserAdmin): #cria uma classe que herda UserAdmin
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("email",)}),
    )