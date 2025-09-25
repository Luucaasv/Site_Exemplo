from django.forms import ModelForm
from novosite.models import carros

class CarrosForm(ModelForm):
    class Meta:
        model = carros
        fields = ['modelo', 'marca', 'ano']
