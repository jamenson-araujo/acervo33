from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

# Personalização dos títulos da interface gráfica administrativa
admin.site.site_header = "Acervo33 - Gestão de Coleções Musicais"
admin.site.site_title = "Acervo33 Admin"
admin.site.index_title = "Painel de Controle do Acervo"

urlpatterns = [
    path('admin/', admin.site.urls),
    # Redireciona a raiz (http://127.0.0.1:8000/) direto para a interface gráfica
    path('', RedirectView.as_view(url='/admin/', permanent=False)),
]