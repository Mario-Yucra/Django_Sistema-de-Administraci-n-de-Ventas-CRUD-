from django.http import HttpResponseForbidden
from django.shortcuts import redirect

def solo_usuarios_autorizados(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.username in ['admin', 'tecnico01']:
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponseForbidden("No tiene permisos para acceder a esta página")
    return wrapper

def solo_admin(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.username == 'admin':
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponseForbidden("Solo el administrador puede realizar esta acción")
    return wrapper