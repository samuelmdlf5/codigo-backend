from django import forms
from.models import Tarea
class tareFroms(forms.ModelForm):
    class meta:
        model= Tarea
        Fields = ['titulo', 'descripcion', 'estado' ]
        