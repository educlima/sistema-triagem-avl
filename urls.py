"""
URLs para o app de triagem.
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('inserir/', views.inserir_paciente, name='inserir'),
    path('buscar/', views.buscar_paciente, name='buscar'),
    path('atender/', views.atender_paciente, name='atender'),
    path('remover/<int:id_paciente>/', views.remover_paciente, name='remover'),
    path('gerar-exemplo/', views.gerar_pacientes_exemplo, name='gerar_exemplo'),
    path('api/arvore/', views.visualizar_arvore, name='visualizar_arvore'),
    path('arvore/', views.pagina_arvore, name='pagina_arvore'),
]
