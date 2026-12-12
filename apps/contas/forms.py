from django import forms
from .models import Conta

class ContaForm(forms.ModelForm):   
    class Meta:
        model = Conta #informa de qual model vem os campos
        fields = ['nome', 'saldo'] #Define quais campos o usuário pode preencher