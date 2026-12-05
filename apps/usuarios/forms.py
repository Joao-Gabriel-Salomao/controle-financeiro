from django.contrib.auth.forms import UserCreationForm
from .models import Usuario

class CadastroUsuarioForm(UserCreationForm):
    class Meta:
        model = Usuario #informa modelo ultilizado.
        fields = [ #quais campos aparecem no formulário
            'username',
            'email',
            'password1',
            'password2',
        ]