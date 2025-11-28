from django.core.exceptions import PermissionDenied

class CreatorRequiredMixin:
    """Solo permite acceder/editar si el usuario creó el objeto."""
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.creado_por != request.user:
            raise PermissionDenied("No tienes permiso para editar este objeto.")
        return super().dispatch(request, *args, **kwargs)
