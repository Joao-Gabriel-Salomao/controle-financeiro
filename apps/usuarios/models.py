from django.db import models
from django.contrib.auth.models import AbstractUser #AbstratUser permite a criação de usuários que ja possuem abstração do Django

class Usuario(AbstractUser):
    email = models.EmailField(
        'e-mail',
        unique=True #Um unico tipo de email
    )

    def __str__(self):
        return self.username
# Create your models here.
