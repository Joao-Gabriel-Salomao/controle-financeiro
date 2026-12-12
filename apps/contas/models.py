from django.db import models
from django.conf import settings

class Conta(models.Model): #models.Model faz a classe virar uma tabela no banco.
    nome = models.CharField(max_length=100)
    saldo = models.DecimalField(max_digits=9, decimal_places=2)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    def __str__(self):
        return self.nome