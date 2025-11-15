from django import forms
from .models import Cliente, Tienda, Compra

# formulario Cliente
class ClienteForm(forms.Form):
    nombre = forms.CharField(label="Nombre Cliente", required=True)
    correo = forms.EmailField(label="Correo", required=True)

# formulario Tienda
class TiendaForm(forms.Form):
    nombre = forms.CharField(label='Nombre Tienda', required=True)
    direccion = forms.CharField(label='Dirección', required=True)

# formulario Compra
class CompraForm(forms.Form):
    fecha = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label="Fecha",
        required=True
    )
    monto = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        label="Monto",
        required=True
    )
    # Uso los mismos nombres de campo que aparecen en tu SQL / vistas: id_cliente e id_tienda
    id_cliente = forms.ModelChoiceField(queryset=Cliente.objects.all(), label="Cliente")
    id_tienda = forms.ModelChoiceField(queryset=Tienda.objects.all(), label="Tienda")