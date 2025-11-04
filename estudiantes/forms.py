from django import forms
from .models import Estudiante
import re

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'apellido', 'edad', 'correo']
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'edad': 'Edad',
            'correo': 'Correo electrónico',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Introduce el nombre'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Introduce el apellido'
            }),
            'edad': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Edad (mínimo 5 años)'
            }),
            'correo': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ejemplo@correo.com'
            }),
        }

    # --- Validación del nombre ---
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if not nombre:
            raise forms.ValidationError("El nombre es obligatorio.")
        if re.search(r'\d', nombre):
            raise forms.ValidationError("El nombre no puede contener números.")
        if len(nombre) < 2:
            raise forms.ValidationError("El nombre debe tener al menos 2 caracteres.")
        return nombre

    # --- Validación del apellido ---
    def clean_apellido(self):
        apellido = self.cleaned_data.get('apellido', '').strip()
        if not apellido:
            raise forms.ValidationError("El apellido es obligatorio.")
        if re.search(r'\d', apellido):
            raise forms.ValidationError("El apellido no puede contener números.")
        if len(apellido) < 2:
            raise forms.ValidationError("El apellido debe tener al menos 2 caracteres.")
        return apellido

    # --- Validación de la edad ---
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad is None:
            raise forms.ValidationError("La edad es obligatoria.")
        if edad < 5:
            raise forms.ValidationError("La edad debe ser mayor o igual a 5.")
        if edad > 100:
            raise forms.ValidationError("Introduce una edad válida.")
        return edad

    # --- Validación del correo ---
    def clean_correo(self):
        correo = self.cleaned_data.get('correo', '').strip().lower()
        if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', correo):
            raise forms.ValidationError("Introduce un correo electrónico válido.")
        if Estudiante.objects.filter(correo__iexact=correo).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return correo
