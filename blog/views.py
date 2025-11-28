from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.views.generic import (
    TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.contrib import messages

from .models import Principal
from .forms import PrincipalForm
from .mixins import CreatorRequiredMixin

class HomeView(TemplateView):
    template_name = "blog/home.html"

class AboutView(TemplateView):
    template_name = "blog/about.html"

class PrincipalListView(ListView):
    model = Principal
    template_name = "blog/principal_list.html"
    context_object_name = "objetos"

    def get_queryset(self):
        qs = Principal.objects.all()
        q = self.request.GET.get("q", "")
        if q:
            qs = qs.filter(modelo__icontains=q)
            if not qs.exists():
                messages.info(self.request, "No se encontraron coincidencias.")
        if not qs.exists():
            messages.info(self.request, "Todavía no hay objetos creados.")
        return qs

class PrincipalDetailView(DetailView):
    model = Principal
    template_name = "blog/principal_detail.html"

class PrincipalCreateView(CreateView):
    model = Principal
    template_name = "blog/principal_form.html"
    form_class = PrincipalForm

    def form_valid(self, form):
        form.instance.creado_por = self.request.user
        messages.success(self.request, "Objeto creado correctamente.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("principal_list")

class PrincipalUpdateView(CreatorRequiredMixin, UpdateView):
    model = Principal
    template_name = "blog/principal_form.html"
    form_class = PrincipalForm

    def get_success_url(self):
        messages.success(self.request, "Objeto actualizado.")
        return reverse_lazy("principal_list")

class PrincipalDeleteView(CreatorRequiredMixin, DeleteView):
    model = Principal
    template_name = "blog/principal_confirm_delete.html"

    def get_success_url(self):
        messages.success(self.request, "Objeto eliminado.")
        return reverse_lazy("principal_list")

# --- VIEW FUNCIONAL CON DECORADOR ---
@staff_member_required
def staff_only_view(request):
    return render(request, "blog/staff_only.html")
