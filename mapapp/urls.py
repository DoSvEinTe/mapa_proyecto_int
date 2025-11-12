from django.urls import path
from . import views

urlpatterns = [
    # Cuando visitemos la raíz de nuestra app (ej. localhost:8000/mapa/)
    # se ejecutará la vista 'mostrar_mapa'
    path('', views.mostrar_mapa, name='mostrar_mapa'),
]