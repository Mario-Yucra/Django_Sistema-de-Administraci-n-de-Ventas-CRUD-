from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Tienda, Compra
from .forms import ClienteForm, TiendaForm, CompraForm
from django.contrib.auth.decorators import login_required
from .decoradores import solo_usuarios_autorizados, solo_admin
from django.contrib.auth import logout
from django.contrib.auth.models import User

def custom_logout(request):
    logout(request)
    return redirect('pagina_inicial')  # Redirige a tu página principal

# Agrega esta vista para la página inicial
def pagina_inicial(request):
    return render(request, 'index.html')

@login_required
@solo_usuarios_autorizados
def listar_clientes(request):
    if request.user.username in ['admin', 'tecnico01']:
        clientes = Cliente.objects.all() #select * from clientes
        return render(request, 'listar_clientes.html', {'clientes':clientes})
    
@login_required
@solo_usuarios_autorizados
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request,'listar_tiendas.html', {'tiendas':tiendas})

@login_required
@solo_usuarios_autorizados
def listar_compras(request):
    compras = Compra.objects.all()
    return render(request,'listar_compras.html', {'compras':compras})

# crear la vista de nuestro cliente
@login_required
@solo_admin
def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            # equivalente del insert
            Cliente.objects.create(
                nombre = form.cleaned_data['nombre'],
                email = form.cleaned_data['correo']
            )
            return redirect('listar_clientes')

    else:
        form = ClienteForm()
        return render(request, 'nuevo_cliente.html',{'form':form})
    
# eliminar cliente
@login_required
@solo_admin
def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente = id)
    cliente.delete()
    return redirect('listar_clientes')

# modificar cliente
@login_required
@solo_usuarios_autorizados
def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente = id)
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            # equivalente del insert
            cliente.nombre = form.cleaned_data['nombre']
            cliente.email = form.cleaned_data['correo']
            cliente.save()
            return redirect('listar_clientes')
    else:
        form = ClienteForm(initial={
            'nombre' : cliente.nombre,
            'correo' : cliente.email,
        })
        return render(request, 'actualizar_cliente.html',{'form':form})
    
# crear la vista de nuestro Tienda
@login_required
@solo_admin
def crear_tienda(request):
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            Tienda.objects.create(
                nombre = form.cleaned_data['nombre'],
                direccion = form.cleaned_data['direccion']
            )
            return redirect('listar_tiendas')
    else:
        form = TiendaForm()
    return render(request, 'nuevo_tienda.html', {'form': form})

# Tienda: eliminar
@login_required
@solo_admin
def eliminar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda = id)
    tienda.delete()
    return redirect('listar_tiendas')


# Tienda: actualizar
@login_required
@solo_usuarios_autorizados
def actualizar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda = id)
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            tienda.nombre = form.cleaned_data['nombre']
            tienda.direccion = form.cleaned_data['direccion']
            tienda.save()
            return redirect('listar_tiendas')
    else:
        form = TiendaForm(initial={
            'nombre': tienda.nombre,
            'direccion': tienda.direccion,
        })
    return render(request, 'actualizar_tienda.html', {'form': form})


# crear la vista de nuestro Compra
@login_required
@solo_admin
def crear_compra(request):
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            Compra.objects.create(
                fecha = form.cleaned_data['fecha'],
                monto = form.cleaned_data['monto'],
                id_cliente = form.cleaned_data['id_cliente'],  # FK (modelo Cliente)
                id_tienda = form.cleaned_data['id_tienda'],    # FK (modelo Tienda)
            )
            return redirect('listar_compras')
    else:
        form = CompraForm()
    return render(request, 'nuevo_compra.html', {'form': form})

# Compra: eliminar
@login_required
@solo_admin
def eliminar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra = id)
    compra.delete()
    return redirect('listar_compras')

# Compra: actualizar
@login_required
@solo_usuarios_autorizados
def actualizar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra = id)
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            compra.fecha = form.cleaned_data['fecha']
            compra.monto = form.cleaned_data['monto']
            compra.id_cliente = form.cleaned_data['id_cliente']
            compra.id_tienda = form.cleaned_data['id_tienda']
            compra.save()
            return redirect('listar_compras')
    else:
        form = CompraForm(initial={
            'fecha': compra.fecha,
            'monto': compra.monto,
            'id_cliente': compra.id_cliente,
            'id_tienda': compra.id_tienda,
        })
    return render(request, 'actualizar_compra.html', {'form': form})


def pagina_inicial(request):
    from .models import Cliente, Tienda, Compra
    from django.contrib.auth.models import User
    
    context = {
        'clientes_count': Cliente.objects.count(),
        'tiendas_count': Tienda.objects.count(),
        'compras_count': Compra.objects.count(),
        'usuarios_autorizados_count': User.objects.filter(is_active=True).count(),
    }
    return render(request, 'index.html', context)